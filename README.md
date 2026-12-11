# Dynamic PDB documentation: local MyST preview

Draft documentation pages for the Dynamic PDB (Prism project), written in [MyST Markdown](https://mystmd.org) and built into a static site. The source is in the repo `aburnim/prototype-dpdb-docs`, and the built draft is published for review at https://aburnim.github.io/prototype-dpdb-docs/ (unlisted, not production).

## What is here

| Path | Contents |
|---|---|
| `docs/` | One `.md` file per page, named by slug. Tier 1: `purpose`, `what-you-can-do`, `scope`. Tier 2: `terms`, `dictionary`, `data-organization`, `provenance`, `compare-fairly`. Tier 4: `tutorial-pdb-to-metrics`, `tutorial-four-routes` (executed; route 4 is shown, not run, because saving a selection writes to production). `docs/images/` holds dated screenshots of production. Tier 3: `what-do-you-want-to-do` (clickable Mermaid map), `find-entry-by-pdb-id`, `what-rscc-means`, `download-and-checksum`, `submit-a-manifest` |
| `docs/_draft.md` | The "Draft, not production" banner, included at the top of every page |
| `myst.yml` | Project config: table of contents in page-map order, abbreviations, bibliography |
| `references.bib` | Citation data for every DOI cited, pinned from doi.org on 2026-12-10 |
| `assets/dpdb.css` | The dynamicpdb.com look for the MyST book theme: tokens from `website/src/app/globals.css` (main `895ad21`), IBM Plex Sans and Mono, dark ink header, purple accent only, flat 2px panels |
| `assets/prism-mark-white.png`, `assets/icon.png` | Logo and favicon, copied unchanged from `website/public/` on main |
| `scripts/gui/` | Interface guide screenshots: `shots.json` (views, actions, numbered targets), `capture.cjs` (read-only Playwright capture into `raw/`), `annotate.py` (a map of each view with numbered markers, plus a sharp close-up of each marked control, into `docs/images/gui/`), `insert_details.py` (puts each close-up under its numbered item in the guide) |
| `scripts/link_terms.py` | Wraps the first use of each glossary term in each section in a `{term}` role, so the term shows a hover definition |
| `scripts/style_check.py` | Checks the docs style rules (no "its", no actor "Dynamic PDB <verb>", "cryoEM", no em dashes) |

## How to use it

```zsh
conda env create -f environment.yml && conda activate dpdb-docs   # or any Node 18+ and Python 3
npm install            # installs mystmd (pinned in package-lock.json)
npm run terms          # link new term uses to the glossary (hover definitions)
npm run lint           # style rules, and a check that no term link is missing
npm run build          # static HTML in _build/html
conda run -n dpdb-docs npm run build:execute   # same, and run the tutorial cells against production (read-only)
npm start              # live preview at http://localhost:3000
npm run check          # build and check every external link
npm run deploy         # build with executed tutorials and publish to GitHub Pages (gh-pages branch)
npm run gdoc           # after deploy: one .docx of every page in _build/gdoc/, for upload to Google Drive
```

## Conventions

- **Frontmatter.** `title` is a statement. Custom keys (`audiences`, `tier`, `checked_against`) sit under `options:` so MyST keeps them without warnings. The audience card blocks will read `options.audiences`.
- **Terms.** `{term}` roles link to glossary entries in `docs/dictionary.md`. Every glossary entry has a **Defined by** line that names a PDBx/mmCIF, PDB-IHM or wwPDB validation item, a DOI, a proposal, or "Dynamic PDB extension".
- **Review markers.** The Google Doc "Dynamic PDB Documentation (review draft)" uses bracketed markers. They map to MyST like this: `[note: ...]` to `:::{note}`, `[quote: text | source]` to `:::{epigraph}`, `[term: x]` to `` {term}`x` ``, `[code: bash]` to a fenced block, `[diagram: ...]` to `{mermaid}`.
- **Look.** `myst.yml` points `site.options.style` at `assets/dpdb.css` and sets the logo, logo text and favicon. The bar notice ("Draft docs · not production") is the `navbar_end` part. The live site has no dark mode, so the theme toggle is hidden. IBM Plex loads from Google Fonts, the same faces the live site loads through `next/font`. When `globals.css` changes on main, copy the new token values into the `:root` block of `dpdb.css`.
- **Tutorials.** A tutorial is a MyST page with `kernelspec` frontmatter and `{code-cell} python` cells. `build:execute` runs the cells in the `dpdb-docs` conda env, sending production requests one at a time, and bakes the outputs into the HTML. `npm start` does not run cells, so the live preview shows no outputs. Each tutorial ends with a versions block: retrieval time, the API and Schema headers, and library versions.
- **Interface guide.** `PLAYWRIGHT=<path to playwright> node scripts/gui/capture.cjs [view ...]`, then `conda run -n dpdb-docs python scripts/gui/annotate.py` and `python3 scripts/gui/insert_details.py`. Captures are taken at 2x pixel density, so each close-up is shown at native CSS size and stays sharp; each section shows the whole view as a small map, then one close-up per numbered item. The capture sends GET requests only and answers the Umami script with an empty script, so captures never save anything or count as traffic. Captures come from dev.dynamicpdb.com (same code as production, separate database) to keep load off production; retries handle the intermittent error pages and unstyled loads. Text targets resolve from the saved positions, so moving or adding a text marker needs no new capture.
- **Viewer pages.** `heterogeneity-viewer.md` (reference: every control) and `walkthrough-alternate-conformation.md` (one task, step by step) use the `hetstar` session in `shots.json`: one load of the 6B8X qFit Structure tab on dev, then ordered snapshots after hover, click, right-click, lane-click and wheel actions. The `views` list cuts more annotated images from those snapshots. Controls and tooltips were read from the hetstar source at the commit main pins (`git show`, no checkout change).
- **Map links.** The Mermaid `click` lines in `what-do-you-want-to-do.md` use relative slugs, so they work locally, on GitHub Pages and under a future `BASE_URL=/docs`.
- **Publishing.** `main` holds the source. `npm run deploy` builds locally (tutorial cells run here, not in CI, so no automated job sends production requests) and force-pushes only the HTML to `gh-pages`. Push source changes to `main` with git as usual.
- **Google Doc review copy.** `npm run gdoc` combines the built pages into one HTML file (`scripts/gdoc_export.py`: page map, one Heading 1 per sidebar group, one Heading 2 per page, links and images pointing at the Pages preview), then pandoc writes `_build/gdoc/Dynamic PDB Documentation (review draft, YYYY-MM-DD).docx` with the screenshots embedded. Upload the file to Drive and open it with Google Docs. Run it after `npm run deploy`, because the images come from the live preview. The Drive connector's upload limit (between 50 KB and 340 KB) is too small for the combined file, so the upload is done by hand.
- **Hover definitions.** Every glossary term links to `docs/dictionary.md` on first use in each section, which gives a hover preview. Add a new term to a `{glossary}` block first, then run `npm run terms`. Ambiguous words (purpose, origin, relation, identifier) and wrong-sense uses are excluded in the script.
- **Code examples.** Commands go in a ```` ```bash ```` block with no `$` prompt, so a copy takes only the command. The response follows in a separate ```` ```text ```` block after an "Output:" line.
- **Features.** Pages use only features that both planned render paths support: admonitions, glossary, figures, cross-references, Mermaid, math and code cells.

## How this was developed

- Tier 1 pages were exported from the review Google Doc on 2026-12-10 (checked against main `60c261d`, Schema 0.3.0, API 1.2.0).
- `terms` and `dictionary` were drafted on 2026-12-10 against main `278d41c`, Schema 0.4.0, API 1.3.0. Every cited dictionary item was confirmed in the downloaded PDBx/mmCIF 5.420, PDB-IHM 1.29 and wwPDB validation 0.072 dictionaries.
- On 2026-12-10, `data-organization`, `provenance`, `compare-fairly` and the four Tier 3 idea pages were drafted against main `895ad21`, Schema 0.4.0, API 1.3.0. Every example request was run once against production, one request at a time, and the printed output is the production response. Tier 1 pages were revised into technical language and re-checked at the same commit, and every "not drafted yet" link now points to a page.
- Plan: `docs/plans/2026-12-10 documentation suite plan.md` in the project home.
