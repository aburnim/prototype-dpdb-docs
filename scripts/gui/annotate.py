"""Turn the captured views into a map and zoomed details for docs/interface-guide.md.

    conda run -n dpdb-docs python scripts/gui/annotate.py

For each view in shots.json, reads scripts/gui/raw/<name>.png and <name>.json (from capture.cjs) and writes:
  docs/images/gui/<name>.png      the map: the whole view, cropped to the clip, with numbered markers
  docs/images/gui/<name>-<n>.png  detail n: the area around target n at full resolution, outlined
  docs/images/gui/details.json    the display width in CSS pixels of each detail, for the :width: option
  docs/images/gui/widths.json     the display width of each map: its CSS width times its "zoom", at most the column

Marker n sits on the n-th target of the view, so the numbered list in the guide follows shots.json.
Coordinates in raw/<name>.json are CSS pixels; the captures are taken at spec["scale"] device pixels per
CSS pixel, so details stay sharp when shown at CSS size. Colours are the site's own: accent #663BE4, white.
"""
import json
import pathlib

from PIL import Image, ImageDraw, ImageFont

HERE = pathlib.Path(__file__).parent
RAW = HERE / "raw"
OUT = HERE.parent.parent / "docs" / "images" / "gui"
ACCENT, WHITE = (102, 59, 228), (255, 255, 255)
COLUMN = 690          # CSS width of the docs column the map is shown in
DETAIL_PAD = 16       # CSS pixels of context around a target
DETAIL_MIN = (160, 56)


def font(size):
    for name in ("/System/Library/Fonts/SFNS.ttf", "/System/Library/Fonts/Helvetica.ttc", "DejaVuSans-Bold.ttf"):
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            continue
    return ImageFont.load_default()


def from_inventory(target, inventory, labels=()):
    """Find a 'text:', 'prefix:' or 'aria:' target among the saved texts and labels; the smallest match wins."""
    if target.startswith("box:"):
        x, y, w, h = (float(v) for v in target[4:].split(","))
        return {"x": x, "y": y, "w": w, "h": h}
    if target.startswith("aria:"):
        want = target[5:].lower()
        hits = sorted((i for i in labels if (i["label"] or "").lower().startswith(want)), key=lambda i: i["w"] * i["h"])
        return hits[0] if hits else None
    if not target.startswith(("text:", "prefix:")):
        return None
    prefix = target.startswith("prefix:")
    body, _, area = target.split(":", 1)[1].partition("|")
    want = body.strip().lower()
    norm = lambda s: s.strip().rstrip("*").strip().lower()
    inside = lambda i: (not area or (i["x"] < float(area[2:]) if area.startswith("x<") else i["x"] > float(area[2:])))
    hits = [i for i in inventory if inside(i) and (norm(i["text"]).startswith(want) if prefix else norm(i["text"]) == want)]
    hits.sort(key=lambda i: i["w"] * i["h"])
    return hits[0] if hits else None


def clip_box(clip, boxes, page):
    """The view's crop in CSS pixels: (x0, y0, x1, y1)."""
    width, height = page
    if clip == "full":
        return (0, 0, width, height)
    if isinstance(clip, str) and clip.startswith("target:"):
        b = boxes[clip.split(":", 1)[1]]
        return (max(0, b["x"] - 16), max(0, b["y"] - 16), min(width, b["x"] + b["w"] + 16), min(height, b["y"] + b["h"] + 16))
    x, y, w, h = clip
    return (x, y, min(width, x + w), min(height, y + h))


def marker(draw, cx, cy, n, radius, line):
    draw.ellipse((cx - radius, cy - radius, cx + radius, cy + radius), fill=ACCENT, outline=WHITE, width=line)
    draw.text((cx, cy), str(n), fill=WHITE, font=font(int(radius * 1.2)), anchor="mm")


def detail_box(key, flags, boxes, view):
    """The CSS crop of one detail: the target with context, extended down or wide when flagged."""
    x0, y0, x1, y1 = view
    b = boxes[key]
    left, top = b["x"] - DETAIL_PAD, b["y"] - DETAIL_PAD / 2
    right, bottom = b["x"] + b["w"] + DETAIL_PAD, b["y"] + b["h"] + DETAIL_PAD
    if "down" in flags:
        below = [o["y"] for k, o in boxes.items()
                 if o and k != key and o["y"] > b["y"] + b["h"] and o["x"] < b["x"] + b["w"] and o["x"] + o["w"] > b["x"]]
        bottom = (min(below) - 8) if below else min(b["y"] + 420, y1)
    if "wide" in flags:
        left, right = x0, x1
    if right - left < DETAIL_MIN[0]:
        grow = (DETAIL_MIN[0] - (right - left)) / 2
        left, right = left - grow, right + grow
    if bottom - top < DETAIL_MIN[1]:
        grow = (DETAIL_MIN[1] - (bottom - top)) / 2
        top, bottom = top - grow, bottom + grow
    left, right = max(x0, left), min(x1, right)
    top, bottom = max(y0, top), min(y1, bottom)
    return (left, top, right, bottom)


def main():
    spec = json.loads((HERE / "shots.json").read_text())
    OUT.mkdir(parents=True, exist_ok=True)
    manifest, widths = {}, {}
    # A session's snapshots are annotated one by one, each with its own clip, targets and details.
    views = []
    for shot in spec["shots"]:
        if "snapshots" in shot:
            views += [{"clip": "full", "targets": [], **snap} for snap in shot["snapshots"]]
        else:
            views.append(shot)
    # Extra annotated images cut from a captured snapshot ("source"), with no capture of their own.
    views += [{"details": False, **view} for view in spec.get("views", [])]
    for shot in views:
        name = shot["name"]
        source = shot.get("source", name)
        png, meta = RAW / f"{source}.png", RAW / f"{source}.json"
        if not png.exists():
            print(f"{name}: no capture, skipped")
            continue
        saved = json.loads(meta.read_text())
        clean = Image.open(png).convert("RGB")
        s = clean.width / spec["viewport"][0]
        boxes = dict(saved["boxes"])
        targets = [(t[0], t[1], t[2].split(",") if len(t) > 2 else []) for t in shot["targets"]]
        for key, target, _ in targets:
            if not boxes.get(key) or "|x" in target or target.startswith("box:"):
                boxes[key] = from_inventory(target, saved.get("inventory", []), saved.get("labels", []))
        if shot["clip"] == "targets":
            found = [boxes[k] for k, _, _ in targets if boxes.get(k)]
            pad = shot.get("pad", 24)
            view = (max(0, min(b["x"] for b in found) - pad), max(0, min(b["y"] for b in found) - pad),
                    min(spec["viewport"][0], max(b["x"] + b["w"] for b in found) + pad),
                    min(clean.height / s, max(b["y"] + b["h"] for b in found) + pad))
        else:
            view = clip_box(shot["clip"], boxes, (spec["viewport"][0], clean.height / s))
        x0, y0, x1, y1 = view

        # The map: the whole view, with markers sized for the width it is shown at.
        # On-screen width: the view's CSS width times its zoom, at most the docs column.
        display = min(COLUMN, (x1 - x0) * shot.get("zoom", 1))
        shown = display / (x1 - x0)                    # CSS px on screen per CSS px of the view
        widths[name] = round(display)
        radius, line = 11 / shown, max(1, round(2 / shown * s / 2))
        image = clean.copy()
        below = shot.get("markers") == "below"
        if below:
            band = Image.new("RGB", (image.width, int((y1 + 2 * radius + 12) * s)), WHITE)
            band.paste(image.crop((0, 0, image.width, int(y1 * s))), (0, 0))
            image = band
        draw = ImageDraw.Draw(image)
        missing = []
        for n, (key, _, flags) in enumerate(targets, start=1):
            b = boxes.get(key)
            if not b:
                missing.append(key)
                continue
            left, top, right, bottom = b["x"] - 3, b["y"] - 3, b["x"] + b["w"] + 3, b["y"] + b["h"] + 3
            draw.rounded_rectangle([v * s for v in (left, top, right, bottom)], radius=3 * s, outline=ACCENT, width=line)
            if below:
                cx, cy = (left + right) / 2, y1 + radius + 6
                draw.line([(cx * s, bottom * s), (cx * s, (cy - radius) * s)], fill=ACCENT, width=line)
            elif "above" in flags:
                cx, cy = (left + right) / 2, max(top - radius - 6, y0 + radius + 2)
                draw.line([(cx * s, top * s), (cx * s, (cy + radius) * s)], fill=ACCENT, width=line)
            else:
                cx = min(max(left - radius - 2, x0 + radius + 2), x1 - radius - 2)
                cy = min(max(top + min(bottom - top, 2 * radius + 4) / 2, y0 + radius + 2), y1 - radius - 2)
            marker(draw, cx * s, cy * s, n, radius * s, line)
        bottom_edge = image.height / s if below else y1
        image.crop([round(v * s) for v in (x0, y0, x1, bottom_edge)]).save(OUT / f"{name}.png", optimize=True)

        # The details: each target at full resolution, outlined, with a small marker.
        details = {}
        if shot.get("details", True):
            for n, (key, _, flags) in enumerate(targets, start=1):
                if not boxes.get(key):
                    continue
                left, top, right, bottom = detail_box(key, flags, boxes, view)
                if right - left < 20 or bottom - top < 20:
                    print(f"{name}: target {key} lies outside the view, no detail")
                    continue
                crop = clean.crop([round(v * s) for v in (left, top, right, bottom)])
                d = ImageDraw.Draw(crop)
                b = boxes[key]
                box = [(b["x"] - 3 - left) * s, (b["y"] - 3 - top) * s, (b["x"] + b["w"] + 3 - left) * s, (b["y"] + b["h"] + 3 - top) * s]
                d.rounded_rectangle(box, radius=3 * s, outline=ACCENT, width=round(2 * s))
                r = 10
                cx = max(r + 2, box[0] / s - r - 3)
                cy = min(max(box[1] / s + r, r + 2), (bottom - top) - r - 2)
                marker(d, cx * s, cy * s, n, r * s, round(2 * s))
                crop.save(OUT / f"{name}-{n}.png", optimize=True)
                details[n] = {"key": key, "width": round(right - left)}
        manifest[name] = details
        note = f"; no marker for {', '.join(missing)}" if missing else ""
        print(f"{name}: {len(targets) - len(missing)} marker(s), {len(details)} detail(s){note}")
    (OUT / "details.json").write_text(json.dumps(manifest, indent=1) + "\n")
    (OUT / "widths.json").write_text(json.dumps(widths, indent=1) + "\n")


if __name__ == "__main__":
    main()
