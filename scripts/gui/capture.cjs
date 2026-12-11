// Capture the views in shots.json from the Dynamic PDB website, read-only.
//
//   PLAYWRIGHT=../outreach/demo-video/node_modules/playwright node scripts/gui/capture.cjs [name ...]
//
// Safety: the browser sends GET requests only (any other method is aborted, so nothing can be saved,
// such as a download selection), and the Umami analytics script is answered with an empty script, so
// captures never count as site traffic. Views load one at a time; an error page is retried up to 4 times.
//
// A view is one page load and one snapshot. A session ("snapshots": [...]) is one page load followed by
// several snapshots, each after its own actions; state carries over from one snapshot to the next. This
// keeps slow pages, such as the heterogeneity viewer, to one load.
//
// Output per snapshot: scripts/gui/raw/<name>.png (full page) and <name>.json: the boxes of the named
// targets, every visible leaf text, and every visible element with an aria-label or title (for 'aria:'
// targets), all in CSS pixels, so annotate.py can place new markers without a new capture.
const fs = require("fs");
const path = require("path");
const { chromium } = require(process.env.PLAYWRIGHT || "playwright");

const HERE = __dirname;
const spec = JSON.parse(fs.readFileSync(path.join(HERE, "shots.json"), "utf8"));
const only = process.argv.slice(2);
const RAW = path.join(HERE, "raw");
fs.mkdirSync(RAW, { recursive: true });

function locate(page, target) {
  if (target.startsWith("box:")) return Promise.resolve(null);  // a literal area: annotate.py places it
  return page.evaluate((t) => {
    const visible = (e) => { const r = e.getBoundingClientRect(); return r.width > 0 && r.height > 0; };
    let el = null;
    if (t.startsWith("text:") || t.startsWith("prefix:")) {
      const prefix = t.startsWith("prefix:");
      const [body, area] = t.slice(prefix ? 7 : 5).split("|");
      const want = body.trim().toLowerCase();
      const inside = (e) => !area || (area.startsWith("x<") ? e.getBoundingClientRect().x < +area.slice(2) : e.getBoundingClientRect().x > +area.slice(2));
      const norm = (s) => (s || "").trim().replace(/\s*\*$/, "").trim().toLowerCase();
      const hits = [...document.querySelectorAll("body *")].filter(
        (e) => visible(e) && inside(e) && (prefix ? norm(e.textContent).startsWith(want) : norm(e.textContent) === want));
      hits.sort((a, b) => a.getBoundingClientRect().width * a.getBoundingClientRect().height
        - b.getBoundingClientRect().width * b.getBoundingClientRect().height);
      el = hits[0] || null;
    } else if (t.startsWith("aria:")) {
      const want = t.slice(5).toLowerCase();
      el = [...document.querySelectorAll("[aria-label], [title]")].find((e) => visible(e)
        && (e.getAttribute("aria-label") || e.getAttribute("title") || "").toLowerCase().startsWith(want)) || null;
    } else {
      el = [...document.querySelectorAll(t)].find(visible) || null;
    }
    if (!el) return null;
    const r = el.getBoundingClientRect();
    return { x: r.x + scrollX, y: r.y + scrollY, w: r.width, h: r.height };
  }, target);
}

async function inventories(page) {
  return page.evaluate(() => {
    const box = (e) => { const r = e.getBoundingClientRect();
      return { x: Math.round(r.x + scrollX), y: Math.round(r.y + scrollY), w: Math.round(r.width), h: Math.round(r.height) }; };
    const shown = (e) => { const r = e.getBoundingClientRect(); return r.width > 0 && r.height > 0; };
    const texts = [...document.querySelectorAll("body *")]
      .filter((e) => { const t = (e.textContent || "").trim(); return shown(e) && t.length > 0 && t.length < 60 && e.children.length === 0; })
      .slice(0, 2000).map((e) => ({ text: e.textContent.trim(), ...box(e) }));
    const labels = [...document.querySelectorAll("[aria-label], [title]")].filter(shown)
      .slice(0, 600).map((e) => ({ label: e.getAttribute("aria-label") || e.getAttribute("title"), ...box(e) }));
    return { texts, labels };
  });
}

async function act(page, name, action) {
  const where = (t) => (t.startsWith("text:") ? page.getByText(t.slice(5), { exact: true }).first()
    : t.startsWith("aria:") ? page.locator(`[aria-label^="${t.slice(5)}"], [title^="${t.slice(5)}"]`).first()
    : page.locator(t).first());
  try {
    // force: the viewer's replica canvases can sit over other controls for the pointer check.
    if (action.click) await where(action.click).click({ timeout: 20000, force: !!action.force });
    if (action.hover) await where(action.hover).hover({ timeout: 20000, force: true });
    if (action.move) await page.mouse.move(...action.move);
    if (action.rightclick) { await page.mouse.move(...action.rightclick); await page.mouse.click(...action.rightclick, { button: "right" }); }
    if (action.press) await page.keyboard.press(action.press);
    if (action.clickrel) {
      // Click beside a labelled control, for a control without a label of its own.
      const box = await where(action.clickrel.of).boundingBox();
      if (!box) throw new Error(`${action.clickrel.of} not found`);
      await page.mouse.click(box.x + box.width / 2 + (action.clickrel.dx || 0), box.y + box.height / 2 + (action.clickrel.dy || 0));
    }
    if (action.wheel) {
      const { at, dy, times } = action.wheel;
      await page.mouse.move(...at);
      for (let i = 0; i < (times || 1); i++) { await page.mouse.wheel(0, dy); await page.waitForTimeout(300); }
    }
    if (action.lane) {
      // Click residue `residue` in the named lane's plot, by its position along a fitted chain.
      const { label, residue, first, last } = action.lane;
      const plot = await page.evaluate((l) => {
        const tag = [...document.querySelectorAll(".hetstar *")].find((e) => e.children.length === 0
          && e.textContent.trim().toLowerCase() === l.toLowerCase());
        if (!tag) return null;
        const y = tag.getBoundingClientRect().y + tag.getBoundingClientRect().height / 2;
        const canvases = [...document.querySelectorAll(".hetstar canvas")].map((c) => c.getBoundingClientRect())
          .filter((r) => r.top <= y && r.bottom >= y && r.width > 300);
        return canvases[0] ? { x: canvases[0].x, y, w: canvases[0].width } : null;
      }, label);
      if (!plot) throw new Error(`lane ${label} not found`);
      await page.mouse.click(plot.x + ((residue - first + 0.5) / (last - first + 1)) * plot.w, plot.y);
    }
    await page.waitForTimeout(action.wait || 1500);
  } catch (error) {
    console.log(`${name}: action ${JSON.stringify(action)} failed (${error.message.split("\n")[0]})`);
  }
}

async function snapshot(page, url, snap) {
  const boxes = {};
  for (const [key, target] of snap.targets || []) boxes[key] = await locate(page, target);  // a third item only places the marker
  const missing = Object.keys(boxes).filter((k) => !boxes[k]);
  if (missing.length) console.log(`${snap.name}: targets not found at capture (resolved later from the inventory if text or aria): ${missing.join(", ")}`);
  const height = await page.evaluate(() => document.documentElement.scrollHeight);
  await page.screenshot({ path: path.join(RAW, `${snap.name}.png`), fullPage: true });
  const { texts, labels } = await inventories(page);
  fs.writeFileSync(path.join(RAW, `${snap.name}.json`), JSON.stringify({
    url, captured_at: new Date().toISOString(), height, boxes, inventory: texts, labels,
  }, null, 1));
  console.log(`${snap.name}: saved`);
}

(async () => {
  for (const shot of spec.shots) {
    const names = [shot.name, ...(shot.snapshots || []).map((s) => s.name)];
    if (only.length && !names.some((n) => only.includes(n))) continue;
    const browser = await chromium.launch(shot.gpu
      ? { channel: "chromium", args: ["--ignore-gpu-blocklist", "--enable-gpu"] }
      : {});
    const context = await browser.newContext({ viewport: { width: spec.viewport[0], height: spec.viewport[1] }, deviceScaleFactor: spec.scale || 1 });
    await context.route("**/*", (route) => {
      const request = route.request();
      if (/umami|analytics/i.test(request.url())) {
        return route.fulfill({ status: 200, contentType: "application/javascript", body: "" });
      }
      if (request.method() !== "GET") return route.abort();
      return route.continue();
    });
    const page = await context.newPage();
    const url = spec.base + shot.url;
    let ok = false;
    for (let attempt = 1; attempt <= 4 && !ok; attempt++) {
      try {
        await page.goto(url, { waitUntil: shot.load || "networkidle", timeout: 120000 });
      } catch (error) {
        console.log(`${shot.name}: attempt ${attempt} timed out`);
      }
      await page.waitForTimeout(shot.wait || 3000);
      const head = await page.evaluate(() => document.body.innerText.slice(0, 120));
      // A page whose stylesheet failed (a 504 on /_next/static) renders unstyled; the header bar is then not dark.
      const styled = await page.evaluate(() => {
        const header = document.querySelector("header");
        return !!header && getComputedStyle(header).backgroundColor === "rgb(26, 30, 42)";
      });
      const ready = !shot.ready || (await page.locator(shot.ready).count()) > 0;
      ok = styled && ready && !/couldn.t load|Gateway Time-out|Bad Gateway/i.test(head);
      console.log(`${shot.name}: attempt ${attempt} ${ok ? "ok" : "error page or not ready"}`);
      if (!ok) await page.waitForTimeout(20000);
    }
    if (!ok) { console.log(`${shot.name}: SKIPPED`); await browser.close(); continue; }
    if (shot.snapshots) {
      for (const snap of shot.snapshots) {
        for (const action of snap.actions || []) await act(page, snap.name, action);
        await snapshot(page, url, snap);
      }
    } else {
      for (const action of shot.actions || []) await act(page, shot.name, action);
      await snapshot(page, url, shot);
    }
    await browser.close();
  }
})();
