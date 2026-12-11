"""Check docs pages against the Dynamic PDB docs style rules.

Rules (Andy, 2026-12-10):
  - "its" never appears, and "it" is not used as a subject.
  - The Dynamic PDB is not an actor: "Dynamic PDB <verb>" and "the registry <verb>" are flagged;
    "is" and noun uses ("Dynamic PDB extension", "registry field") pass.
  - "cryoEM", never "cryo-EM"; no em dashes.
Code blocks and front matter are skipped. Usage: python3 scripts/style_check.py docs
"""
import re, sys, pathlib

OK_AFTER = {"is", "extension", "extensions", "schema", "documentation", "docs", "field", "fields",
            "record", "records", "proposal", "entry", "entries", "model", "models", "and", "or",
            "as", "has", "today", "id", "ids", "api", "in", "page", "pages", "deposit", "deposits"}
RULES = [
    (r"\bits\b", 'uses "its"'),
    (r"(?:^|[.!?:;]\s+|\b(?:and|but|so|because|when|if|that)\s+)[Ii]t\b(?!\s+is\s+(?:not\s+)?(?:possible|useful))", 'uses "it" as a subject'),
    (r"cryo-EM", 'write "cryoEM"'),
    (r"—|\s--\s", "em dash"),
]
ACTOR = re.compile(r"\b(?:Dynamic PDB|[Tt]he registry)\s+([a-z]+)")

def lines(path):
    text = path.read_text()
    if text.startswith("---\n"):
        text = text.split("\n---\n", 1)[1]
    fence = False
    for n, line in enumerate(text.split("\n"), 1):
        if line.lstrip().startswith(("```", "~~~")):
            fence = not fence
            continue
        if not fence:
            yield n, re.sub(r"`[^`]*`|\]\([^)]*\)", "", line)

bad = 0
for path in sorted(pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "docs").glob("*.md")):
    for n, line in lines(path):
        for pat, msg in RULES:
            if re.search(pat, line):
                bad += 1; print(f"{path}:{n}: {msg}: {line.strip()[:110]}")
        for m in ACTOR.finditer(line):
            if m.group(1).lower() not in OK_AFTER:
                bad += 1; print(f"{path}:{n}: actor \"{m.group(0)}\": {line.strip()[:110]}")
print(f"{bad} finding(s)")
sys.exit(1 if bad else 0)
