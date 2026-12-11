"""Combine the built pages into one HTML file for upload to Google Drive as a Google Doc.

Run after `npm run deploy` (needs the BASE_URL=/prototype-dpdb-docs build in _build/html).
Output: _build/gdoc/dynamic-pdb-docs-review.html. Images and links point at the GitHub Pages preview.
"""
import re, subprocess, datetime, pathlib
from bs4 import BeautifulSoup

ROOT = pathlib.Path(__file__).resolve().parent.parent
HTML = ROOT / "_build/html"
SITE = "https://aburnim.github.io"
BASE = "/prototype-dpdb-docs"
OUT = ROOT / "_build/gdoc/dynamic-pdb-docs-review.html"
MONO = "font-family:'Courier New',monospace;"


def toc():
    """Groups and page slugs in myst.yml order."""
    groups, cur = [], None
    for line in (ROOT / "myst.yml").read_text().splitlines():
        if m := re.match(r"\s+- title: (.+)", line):
            cur = (m.group(1).strip(), []); groups.append(cur)
        elif m := re.match(r"\s+- file: docs/(.+)\.md", line):
            if cur is None:
                cur = ("Start", []); groups.append(cur)
            cur[1].append(m.group(1))
    return groups


def frontmatter(slug):
    text = (ROOT / f"docs/{slug}.md").read_text()
    get = lambda k: (re.search(rf"^{k}:\s*(.+)$", text, re.M).group(1).strip().strip('"'))
    return get("title"), get("short_title")


def page_url(slug):
    return f"{SITE}{BASE}/" if slug == "index" else f"{SITE}{BASE}/docs/{slug}/"


def absolute(href, slug):
    if href.startswith(BASE):
        return SITE + href
    if href.startswith("#"):
        return page_url(slug) + href
    return href


def clean(slug):
    soup = BeautifulSoup((HTML / ("index.html" if slug == "index" else f"docs/{slug}/index.html")).read_text(), "html.parser")
    art = soup.find("article")
    for sel in ["#skip-to-frontmatter", "svg", "button", "script", "style", "nav", "noscript"]:
        for x in art.select(sel):
            x.decompose()
    # Drop the repeated draft banner; the doc intro says it once.
    for d in art.find_all("details"):
        if "Draft, not production" in d.get_text():
            d.decompose()
    # Admonitions become a shaded one-cell table.
    for ad in art.find_all(class_=lambda c: c and "myst-admonition" in c.split()):
        if ad.name not in ("details", "aside", "div") or ad.parent is None:
            continue
        head = ad.find(class_=lambda c: c and "myst-admonition-header" in c.split())
        title = head.get_text(" ", strip=True) if head else ""
        if head:
            head.decompose()
        tbl = soup.new_tag("table", attrs={"border": "0", "cellpadding": "8", "width": "100%"})
        tr = soup.new_tag("tr"); td = soup.new_tag("td", attrs={"bgcolor": "#f1eef8"})
        if title:
            p = soup.new_tag("p"); b = soup.new_tag("b"); b.string = title; p.append(b); td.append(p)
        for child in list(ad.children):
            td.append(child.extract())
        tr.append(td); tbl.append(tr); ad.replace_with(tbl)
    for x in art.find_all(["details", "summary"]):
        x.name = "div"
    # Mermaid renders only in the browser.
    if slug == "what-do-you-want-to-do":
        first = art.find("table")
        if first:
            p = soup.new_tag("p"); i = soup.new_tag("i")
            i.string = "[The clickable map renders on the web page only. The table below gives the same routes.]"
            p.append(i); first.insert_before(p)
    # Page sections sit under the page heading (H2), so shift every heading down one level.
    for h in sorted(art.find_all(re.compile(r"^h[1-5]$")), key=lambda t: -int(t.name[1])):
        h.name = f"h{min(int(h.name[1]) + 1, 6)}"
    for a in art.find_all("a", href=True):
        a["href"] = absolute(a["href"], slug)
    for img in art.find_all("img"):
        src = img.get("src", "")
        img.attrs = {"src": absolute(src, slug), "alt": img.get("alt", "")}
        img["width"] = "600"
    for pre in art.find_all("pre"):
        pre["style"] = MONO + "font-size:9pt;"
    for code in art.find_all("code"):
        if code.find_parent("pre") is None:
            code["style"] = MONO
    for t in art.find_all("table"):
        t.attrs.setdefault("border", "1"); t.attrs.setdefault("cellpadding", "4")
    keep = {"href", "src", "alt", "width", "style", "border", "cellpadding", "bgcolor", "colspan", "rowspan"}
    for tag in art.find_all(True):
        tag.attrs = {k: v for k, v in tag.attrs.items() if k in keep}
    for tag in art.find_all(["div", "span", "section", "article", "main", "figure", "figcaption", "aside"]):
        if tag.name in ("figcaption",):
            tag.name = "p"; continue
        if tag.name in ("figure",):
            continue
        tag.unwrap() if tag.name in ("span", "section") else None
    return art.decode_contents()


def main():
    commit = subprocess.run(["git", "-C", str(ROOT), "rev-parse", "--short", "HEAD"], capture_output=True, text=True).stdout.strip()
    today = datetime.date.today().isoformat()
    groups = toc()
    rows = "".join(
        f"<tr><td>{g}</td><td>{frontmatter(s)[1]}</td><td><a href='{page_url(s)}'>{page_url(s)}</a></td></tr>"
        for g, slugs in groups for s in slugs)
    out = [f"""<html><head><meta charset="utf-8"><title>Dynamic PDB Documentation (review draft, {today})</title></head><body>
<h1>Dynamic PDB Documentation (review draft, {today})</h1>
<p>This document is a review copy of the draft Dynamic PDB documentation. The pages are drafts, not production.</p>
<h2>How to review</h2>
<ul>
<li>Use <b>Suggesting</b> mode for edits, and comments for questions.</li>
<li>The web preview shows the same pages with working links, hover definitions, the clickable map and executed tutorial outputs: <a href="{SITE}{BASE}/">{SITE}{BASE}/</a></li>
<li>The source files are MyST Markdown in the GitHub repo aburnim/prototype-dpdb-docs. Accepted suggestions are copied into those files by hand, so edits made outside Suggesting mode can be missed.</li>
<li>Copied from commit {commit} on {today}. Tables, code and screenshots match the web preview; interactive features do not carry over.</li>
</ul>
<h2>Page map</h2>
<table border="1" cellpadding="4"><tr><td><b>Group</b></td><td><b>Page</b></td><td><b>Web page</b></td></tr>{rows}</table>
"""]
    for group, slugs in groups:
        out.append(f"<h1>{group}</h1>")
        for s in slugs:
            title, short = frontmatter(s)
            out.append(f"<h2>{title}</h2><p><i>Page: {short} · Web: <a href='{page_url(s)}'>{page_url(s)}</a></i></p>")
            out.append(clean(s))
    out.append("</body></html>")
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text("\n".join(out))
    print(OUT, OUT.stat().st_size)


if __name__ == "__main__":
    main()
