---
title: Four routes give the same models, R-free values and coordinate files for PDB entry 7C24
short_title: "Tutorial: one question, four routes"
kernelspec:
  name: python3
  display_name: Python 3
options:
  audiences: [all]
  tier: 4
  checked_against:
    main: e47ceea
    schema: 0.4.0
    api: 1.3.0
    date: 2026-12-10
---

```{include} _draft.md
```

The same data can be reached four ways: the website, the API with `curl` and `jq`, the API from Python, and a bulk download. This tutorial answers one question by each route, so you can pick the route that fits your task.

:::{note} The question
Which {term}`models <model>` exist for PDB entry 7C24, what {term}`R-free` does each model report, and which {term}`file` holds the coordinates of each model?
:::

**You'll learn**

- How to answer one question on the website, from the shell and from Python.
- How to download every file of the models in one archive or by script, with {term}`checksums <checksum>`.
- Which route fits which task.

## Each route fits a different task

| Route | Best for | Output | {term}`Checksums <checksum>` | You need |
|---|---|---|---|---|
| 1. Website | Looking at one {term}`entry`, the structure and the scores | Pages, single-file downloads | Shown per {term}`file` | A web browser |
| 2. API with `curl` and `jq` | Shell scripts and quick checks | Tab-separated text | In every file record | `curl` and `jq` |
| 3. API from Python | Analysis, tables and notebooks | A `pandas` table | In every file record | Python 3.10 or later, `requests` and `pandas` |
| 4. Bulk download | The files of many {term}`models <model>` at once | One zip with `manifest.tsv`, or a folder from the script | Every file checked against the recorded SHA-256 | A web browser, or Python 3.8 or later for the script |

No route needs an account. The `dynamic-pdb` command-line client is not a route here, because the client only submits models.

## Route 1: the website shows the models, scores and files of the entry

1. Search for `7C24` at [dynamicpdb.com/browse?query=7C24](https://dynamicpdb.com/browse?query=7C24). One card matches: **PDB 7C24**, `dpdb_ube2dzua`.
2. Open the card. The **Models** panel lists four {term}`models <model>`: {term}`Deposited model <deposited model>`, Rerefined model, {term}`qFit model` and {term}`Ensemble refinement model <ensemble refinement model>`, each with {term}`R-work`, {term}`R-free`, {term}`RSCC`, {term}`clashscore` and {term}`MolProbity score`.
3. Select a model. The **Data** row lists the {term}`files <file>` of the model by {term}`processing level`, from {term}`L0` to {term}`L3`. The {term}`L2` cell is the coordinate file.
4. Download one file from the **Download files** menu, or add models to a bulk download with **Select for download** (route 4).

:::{figure} images/7c24-entry-page-2026-12-10.png
:alt: The entry page of PDB 7C24, with four models in the Models panel and the files of the selected model in the Data row.
:width: 100%

The {term}`entry` page of PDB 7C24 on 2026-12-10, with the Ensemble refinement model selected. The Models panel shows each R-free to three decimals; the API returns the stored value.
:::

## Route 2: three `curl` requests answer the question from the shell

Resolve the {term}`PDB ID` to the {term}`entry`:

```bash
curl -s -H 'Accept: application/vnd.api+json' \
  'https://dynamicpdb.com/api/v1/entries?pdb_id=7C24' \
  | jq -r '.data[] | [.id, .attributes.title, .attributes.resolution] | @tsv'
```

Output:

```text
dpdb_ube2dzua  Glycosidase F290Y at pH8.0  1.71
```

List each {term}`model` with the title and the {term}`R-free`:

```bash
curl -s -H 'Accept: application/vnd.api+json' \
  'https://dynamicpdb.com/api/v1/entries/dpdb_ube2dzua/models?limit=100' \
  | jq -r '.data[] | [.id, .attributes.title,
      (.attributes.metrics[] | select(.key == "r_free") | .value)] | @tsv'
```

Output:

```text
dpdb_ube2dzua_m_001  Deposited model            0.1894
dpdb_ube2dzua_m_002  Rerefined model            0.2006
dpdb_ube2dzua_m_004  qFit model                 0.1949
dpdb_ube2dzua_m_003  Ensemble refinement model  0.1883
```

Name the coordinate {term}`file` of each model, with the first 12 characters of the SHA-256. The loop sends one request per model, one at a time:

```bash
for m in $(curl -s -H 'Accept: application/vnd.api+json' \
    'https://dynamicpdb.com/api/v1/entries/dpdb_ube2dzua/models?limit=100' | jq -r '.data[].id'); do
  curl -s -H 'Accept: application/vnd.api+json' \
    "https://dynamicpdb.com/api/v1/entries/dpdb_ube2dzua/models/$m/artifacts?levels=L2&limit=100" \
    | jq -r --arg m "$m" '.data[] | select(.attributes.type == "model")
        | [$m, .attributes.name, .attributes.checksum.sha256[0:12]] | @tsv'
done
```

Output:

```text
dpdb_ube2dzua_m_001  7c24.cif                 65bf5a4c3f4b
dpdb_ube2dzua_m_002  7c24_020.pdb             35daf7a5f48b
dpdb_ube2dzua_m_004  7c24_qFit_010.cif        f4e643f67cb0
dpdb_ube2dzua_m_003  7c24_final_ensemble.pdb  a2b46b46757f
```

The download address of each file is `.attributes.uri` in the same record. [Download and checksum](download-and-checksum.md) shows how to download one file and verify the {term}`checksum`.

## Route 3: Python builds the same answer as one table

The code below ran against production when this page was built. First, a helper sends each request and keeps the version headers:

```{code-cell} python
import datetime
import platform

import pandas as pd
import requests

API = "https://dynamicpdb.com/api/v1"
session = requests.Session()
session.headers["Accept"] = "application/vnd.api+json"
versions = {}


def get(path, **params):
    """Send one GET request and keep the Dynamic-PDB version headers."""
    response = session.get(f"{API}{path}", params=params, timeout=60)
    response.raise_for_status()
    versions.update({k: v for k, v in response.headers.items() if k.lower().startswith("dynamic-pdb-")})
    return response.json()
```

Next, find the {term}`entry`, list the {term}`models <model>`, and look up the coordinate {term}`file` of each model:

```{code-cell} python
entry_id = get("/entries", pdb_id="7C24")["data"][0]["id"]
models = get(f"/entries/{entry_id}/models", limit=100)["data"]

rows = []
for model in models:
    attributes = model["attributes"]
    r_free = next((m for m in attributes["metrics"] if m["key"] == "r_free"), None)
    files = get(f"/entries/{entry_id}/models/{model['id']}/artifacts", levels="L2", limit=100)["data"]
    for f in (f["attributes"] for f in files if f["attributes"]["type"] == "model"):
        rows.append({
            "model": model["id"],
            "title": attributes["title"],
            "model_type": attributes["metadata"]["model_type"],
            "r_free": r_free["value"] if r_free else None,
            "r_free_from": f"{r_free['software_name']} {r_free['software_version']}" if r_free else None,
            "coordinate_file": f["name"],
            "sha256": f["checksum"]["sha256"][:12],
        })

answer = pd.DataFrame(rows).sort_values("model").reset_index(drop=True)
answer
```

Last, record the date and versions behind the answer:

```{code-cell} python
print("Retrieved (UTC):", datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M"))
for name, value in sorted(versions.items()):
    print(f"{name}: {value}")
print(f"Python {platform.python_version()} | requests {requests.__version__} | pandas {pd.__version__}")
```

## Route 4: one selection downloads every file of the four models

A bulk download starts from a saved {term}`selection`: a frozen list of {term}`models <model>` and the exact {term}`file` versions each model had at save time. A selection can be saved on the website or through the API, and no account is needed.

**On the website:** open the {term}`entry` page, choose **Select for download**, and open the download panel. The panel previews the archive, then builds one zip of at most 10 GB with a `manifest.tsv` that lists every file, the SHA-256 and the {term}`reuse terms`. The archive is offered for 7 days.

**From the shell:** save a selection of the four models, then run the download script on the selection. The script has no size limit, checks every file against the recorded SHA-256, and resumes after a break.

```bash
ids=$(curl -s -H 'Accept: application/vnd.api+json' \
  'https://dynamicpdb.com/api/v1/entries/dpdb_ube2dzua/models?limit=100' | jq -c '[.data[].id]')
sel=$(curl -s -X POST \
  -H 'Content-Type: application/vnd.api+json' -H 'Accept: application/vnd.api+json' \
  -d "{\"model_ids\": $ids}" \
  'https://dynamicpdb.com/api/v1/selections' | jq -r '.data.id')
curl -fsSLO https://dynamicpdb.com/download/dynamic-pdb-download.py
python3 dynamic-pdb-download.py --selection "$sel" --files all_files --out 7c24-files
```

:::{important} Not run when this page is built
Saving a selection writes a record on production, so the build does not run route 4 and the page shows no output for route 4. Every other route on this page is read-only.
:::

The files land in `7c24-files/dynamic-pdb-<selection id>/`, one folder per entry and one subfolder per model, with `manifest.tsv` at the top. The script exits with status 0 when every file was saved and verified.

The `--files` option chooses the file set:

- `original_mmcif`: the PDB coordinate files of {term}`Deposited models <deposited model>`.
- `modified_coordinates`: the coordinate files of the other models.
- `all_files`: every file of the models and the entry.

## All four routes return the same answer

| {term}`Model <model>` | Title | {term}`R-free` (API) | R-free (website) | Coordinate {term}`file` |
|---|---|---|---|---|
| `dpdb_ube2dzua_m_001` | {term}`Deposited model <deposited model>` | 0.1894 | 0.189 | `7c24.cif` |
| `dpdb_ube2dzua_m_002` | Rerefined model | 0.2006 | 0.201 | `7c24_020.pdb` |
| `dpdb_ube2dzua_m_004` | {term}`qFit model` | 0.1949 | 0.195 | `7c24_qFit_010.cif` |
| `dpdb_ube2dzua_m_003` | {term}`Ensemble refinement model <ensemble refinement model>` | 0.1883 | 0.188 | `7c24_final_ensemble.pdb` |

The website rounds to three decimals, and the API returns the stored value. Not all of these R-free values can be compared with each other: see [Tutorial: PDB ID to compared metrics](tutorial-pdb-to-metrics.md) and [Compare fairly](compare-fairly.md).

## Read more: downloads, comparison and the first tutorial

- Download one {term}`file` and verify the {term}`checksum`: [Download and checksum](download-and-checksum.md)
- When scores of two {term}`models <model>` can be compared: [Compare fairly](compare-fairly.md)
- Group these {term}`R-free` values by program and input file: [Tutorial: PDB ID to compared metrics](tutorial-pdb-to-metrics.md)

**Checked against:** main `e47ceea`, Schema v0.4.0, API 1.3.0. Routes 1 and 2 were checked against production on 2026-12-10; route 3 ran when the page was built.
