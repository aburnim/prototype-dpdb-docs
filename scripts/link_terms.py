"""Wrap the first use of each glossary term in each section in a {term} role, so the term shows a hover definition.

Terms come from the :::{glossary} blocks in docs/dictionary.md. Skips front matter, headings, code, directives,
epigraphs, links, math, existing roles and a glossary entry's own term. Usage: python3 scripts/link_terms.py [--check]
"""
import re, sys, pathlib

DOCS = pathlib.Path("docs")
# Words too ambiguous to link automatically (common English or a different sense in prose).
SKIP = {"purpose", "origin", "relation", "identifier"}
# Display variants that point at a glossary term.
ALIASES = {
    "Single Conformer": "model type", "Multiconformer": "model type",
    "reflection file": "structure factors", "structure-factor file": "structure factors",
    "test set": "free set", "2mFo-DFc": "2mFo-DFc map", "mFo-DFc": "mFo-DFc map",
    "ensemble refinement": "ensemble refinement model", "sequence similarity": "sequence similarity match",
}
# Sections left unlinked: the reference list, and the section where "entry" means a dictionary entry.
SKIP_SECTIONS = ("## Every definition traces to a dictionary or a DOI", "## Every entry follows one pattern")
# Pages where a term means something else: "selection" is a set of residues in the viewer, a saved download elsewhere.
SKIP_ON_PAGE = {"heterogeneity-viewer.md": {"selection"}, "walkthrough-alternate-conformation.md": {"selection"}}
# (target, regex) pairs that must not link: a different sense of the same word.
NOT_BEFORE = r"(?![-_\w])"
EXCLUDE_AFTER = {
    "model": r"(?!\s+(?:map|bias|phases|building|Building|density)\b)",
    "entry": r"(?!\s+(?:cites|says|gives|follows))", "checksum": r"(?!\s+job)",
    "validation report": r"(?!\s+dictionary)",
}
EXCLUDE_BEFORE = {"entry": r"(?<!PDB )(?<!dictionary )(?<!glossary )", "model": r"(?<!atomic )(?<!-)(?<!file )(?<!rarely )",
                  "conformer": r"(?<!Single )", "record state": r"(?<!file )",
                  "file": r"(?<!configuration )(?<!state )"}


def glossary_terms():
    terms, inside = [], False
    lines = (DOCS / "dictionary.md").read_text().split("\n")
    for i, line in enumerate(lines):
        if line.startswith(":::{glossary}"):
            inside = True
        elif line.startswith(":::"):
            inside = False
        elif inside and line and not line[0].isspace() and not line.startswith(":") \
                and i + 1 < len(lines) and lines[i + 1].startswith(": "):
            terms.append(line.strip())
    return terms


def pattern(display, target):
    case_sensitive = any(c.isupper() for c in display[1:]) or display[0].isdigit() or display[0].isupper()
    if display.endswith("y") and display[-2] not in "aeiou":
        body = re.escape(display[:-1]) + "(?:y|ies)"
    else:
        body = re.escape(display) + "(?:s|es)?"
    if not case_sensitive:
        body = f"[{display[0].upper()}{display[0].lower()}]" + body[len(re.escape(display[0])):]
    pre = EXCLUDE_BEFORE.get(target, "") if display == target else ""
    post = EXCLUDE_AFTER.get(target, "") if display == target else ""
    return re.compile(rf"(?<![-\w]){pre}({body}){NOT_BEFORE}{post}")


PROTECT = re.compile(r"\{[a-z]+\}`[^`]*`|`[^`]*`|\[[^\]]*\]\([^)]*\)|\$[^$]+\$|https?://\S+|<[^>]+>|\*\*[^*]+\*\*")
RUN = re.compile(r"\b([Aa]|[Tt]he|[Oo]ne|[Ee]ach|[Ee]very|[Tt]hat|[Tt]his|[Nn]o|[Aa]t least one) (runs?)\b(?! on\b| the\b| but\b)")


def role(text, target):
    return f"{{term}}`{text}`" if text == target else f"{{term}}`{text} <{target}>`"


def link_line(line, specs, done, own):
    """Link the first unlinked use of each term. Longer terms claim their spans first, so a shorter term
    never links inside a longer one ("altloc" inside "altloc fraction"), even when the longer one is already linked."""
    taken = [(m.start(), m.end()) for m in PROTECT.finditer(line)]
    free = lambda a, b: all(b <= s or a >= e for s, e in taken)
    edits = []
    for display, target, rx in specs:
        if target == "run":
            matches = [(m.start(2), m.end(2), m.group(2)) for m in RUN.finditer(line)]
        else:
            matches = [(m.start(1), m.end(1), m.group(1)) for m in rx.finditer(line)]
        for a, b, text in matches:
            if not free(a, b):
                continue
            taken.append((a, b))
            if target not in done and target != own:
                edits.append((a, b, role(text, target))); done.add(target)
    for a, b, new in sorted(edits, reverse=True):
        line = line[:a] + new + line[b:]
    return line


def process(path, terms):
    targets = [t for t in terms if t not in SKIP | SKIP_ON_PAGE.get(path.name, set())]
    specs = [(t, t, pattern(t, t)) for t in targets] + [(a, tgt, pattern(a, tgt)) for a, tgt in ALIASES.items()]
    specs.sort(key=lambda s: -len(s[0]))  # longest display text first, so "model type" wins over "model"
    lines = path.read_text().split("\n")
    out, fence, front, directive_skip, done, own = [], False, False, 0, set(), None
    in_glossary = skip_section = False
    for i, line in enumerate(lines):
        s = line.strip()
        if i == 0 and s == "---":
            front = True; out.append(line); continue
        if front:
            front = s != "---"; out.append(line); continue
        if s.startswith(("```", "~~~")):
            fence = not fence; out.append(line); continue
        if fence:
            out.append(line); continue
        if s.startswith(":::{epigraph}"):
            directive_skip = 1; out.append(line); continue
        if directive_skip:
            if s == ":::":
                directive_skip = 0
            out.append(line); continue
        if s.startswith(":::{glossary}"):
            in_glossary = True; out.append(line); continue
        if s.startswith(":::"):
            in_glossary = False; out.append(line); continue
        if line.startswith("#"):
            done = set(); skip_section = line.startswith(SKIP_SECTIONS); out.append(line); continue
        if skip_section:
            out.append(line); continue
        if re.match(r"^\(.*\)=$", s) or re.match(r"^:[\w-]+:", s) or re.match(r"^\|[-| ]+\|$", s):
            out.append(line); continue
        if in_glossary and line and not line[0].isspace() and not line.startswith(":") \
                and i + 1 < len(lines) and lines[i + 1].startswith(": "):
            own = s; out.append(line); continue
        for m in re.finditer(r"\{term\}`(?:[^`<]*<)?([^`>]+)>?`", line):
            done.add(m.group(1).strip())
        out.append(link_line(line, specs, done, own))
    return "\n".join(out)


if __name__ == "__main__":
    terms = glossary_terms()
    changed = 0
    for path in sorted(DOCS.glob("*.md")):
        if path.name.startswith("_"):
            continue
        new = process(path, terms)
        if new != path.read_text():
            changed += 1
            if "--check" not in sys.argv:
                path.write_text(new)
            print(f"{'would update' if '--check' in sys.argv else 'updated'} {path}")
    print(f"{len(terms)} glossary terms, {changed} page(s) changed")
