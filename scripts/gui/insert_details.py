"""Put each zoomed detail under its numbered item in docs/interface-guide.md.

    python3 scripts/gui/insert_details.py

A section's map is the image line ![...](images/gui/<view>.png); each numbered item after it ("1. **Name.**")
gets the detail images/gui/<view>-<n>.png at the CSS width in docs/images/gui/details.json. The script first
removes every detail block of an earlier run, then inserts fresh ones, so running it twice changes nothing.
"""
import json
import pathlib
import re

ROOT = pathlib.Path(__file__).parent.parent.parent
PAGE = ROOT / "docs" / "interface-guide.md"
DETAILS = json.loads((ROOT / "docs" / "images" / "gui" / "details.json").read_text())
BLOCK = re.compile(r"\n\n   ```\{image\} images/gui/[a-z-]+-\d+\.png\n(?:   :[^\n]*\n)*   ```\n?")
ITEM = re.compile(r"^(\d+)\. \*\*([^*]+)\*\*")

# Pass 1: remove the detail blocks of an earlier run, with the blank lines around each.
text = BLOCK.sub("\n", PAGE.read_text())

# Pass 2: insert a detail block, set off by blank lines, under each numbered item that has a detail.
out, view = [], None
for line in text.split("\n"):
    out.append(line)
    map_image = re.match(r"!\[[^\]]*\]\(images/gui/([a-z-]+)\.png\)", line)
    if map_image:
        view = map_image.group(1)
    elif line.startswith("#"):
        view = None
    item = ITEM.match(line)
    if item and view and item.group(1) in DETAILS.get(view, {}):
        n, label = item.group(1), item.group(2).rstrip(".")
        out += ["", f"   ```{{image}} images/gui/{view}-{n}.png",
                f"   :alt: Close-up of {label}, marked {n} on the screen above.",
                f"   :width: {DETAILS[view][n]['width']}px", "   :align: left", "   ```", ""]
# Collapse the doubled blank lines that pass 2 leaves where an item was already followed by one.
PAGE.write_text(re.sub(r"\n{3,}", "\n\n", "\n".join(out)))
print(f"{sum(len(v) for v in DETAILS.values())} detail(s) placed")
