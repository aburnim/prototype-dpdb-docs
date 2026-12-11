---
title: Six API requests show which R-free values of PDB entry 7C24 can be compared
short_title: "Tutorial: PDB ID to compared metrics"
kernelspec:
  name: python3
  display_name: Python 3
options:
  audiences: [computational, method-developer]
  tier: 4
  checked_against:
    main: 895ad21
    schema: 0.4.0
    api: 1.3.0
    date: 2026-12-10
---

```{include} _draft.md
```

PDB entry 7C24 has four {term}`models <model>`, each with an {term}`R-free`. This tutorial works out which of those values can be compared, in four stages:

1. Find the {term}`entry` from the {term}`PDB ID`.
2. Build a table of the {term}`metrics <metric>` of every model.
3. Read which {term}`files <file>` each model was refined against.
4. Group the R-free values that share one input file and one program version.

The code runs in Python against the production API. Every request is read-only, and no account is needed.

**You'll learn**

- How to list every model of an entry, with the metrics.
- How to read the {term}`run` inputs of a model and compare the input {term}`checksums <checksum>`.
- How to record the versions behind a result.

**You need:** Python 3.10 or later, with `requests` and `pandas`.

The outputs below were produced when this page was built. The last block states the date and the API and {term}`Schema versions <schema version>`.

## One helper sends each request and keeps the version headers

Every response carries `Dynamic-PDB-API-Version` and `Dynamic-PDB-Schema-Version`. The helper keeps both for the versions block.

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

## Request 1: the PDB ID leads to one entry

`GET /v1/entries?pdb_id=7C24` matches the {term}`PDB ID` of the {term}`entry` or of any active {term}`model`, and `matched_models` names the model with that PDB ID.

```{code-cell} python
entry = get("/entries", pdb_id="7C24")["data"][0]
entry_id = entry["id"]
a = entry["attributes"]
print(f"{entry_id} | {a['title']} | {a['method']} | {a['resolution']} Å")
print("model with this PDB ID:", [m["model_id"] for m in a["matched_models"]])
```

## Request 2: every model of the entry reports metrics with the producing software

Each {term}`metric` names the software and version that produced the value. A missing cell means the {term}`model` reports no value for that metric, never zero.

```{code-cell} python
models = get(f"/entries/{entry_id}/models", limit=100)["data"]

rows = []
for model in models:
    meta = model["attributes"]["metadata"]
    for metric in model["attributes"]["metrics"]:
        rows.append({
            "model": model["id"],
            "model_type": meta["model_type"],
            "purpose": meta["purpose"],
            "metric": metric["key"],
            "value": metric["value"],
            "software": metric["software_name"],
            "version": metric["software_version"],
        })
metrics = pd.DataFrame(rows)
metrics.pivot_table(index=["model", "model_type", "purpose"], columns="metric", values="value")
```

## The R-free values come from two programs

Keep only the {term}`R-free` rows, with the program behind each value:

```{code-cell} python
rfree = metrics[metrics.metric == "r_free"][["model", "model_type", "value", "software", "version"]]
rfree.sort_values("model").reset_index(drop=True)
```

The {term}`deposited model` reports {term}`R-free` from REFMAC, as archived by the PDB. The other three {term}`models <model>` report R-free from PHENIX. Program names differ in letter case between records (PHENIX and Phenix), so the comparison below ignores case.

## Requests 3 to 6: the run inputs show which models read the same reflection file

The {term}`file` list of each {term}`model` returns the {term}`runs <run>` and the input and output links in `meta`. An input file with the same SHA-256 {term}`checksum` is the same file, byte for byte.

```{code-cell} python
def run_inputs(model_id):
    """List the input files of every run of one model, with the checksum the registry computed."""
    doc = get(f"/entries/{entry_id}/models/{model_id}/artifacts", limit=100)
    files = {f["id"]: f["attributes"] for f in doc["data"]}
    return [
        {
            "model": model_id,
            "input": files[link["artifact_id"]]["name"],
            "level": files[link["artifact_id"]]["level"],
            "file_record": link["artifact_id"][:8],
            "input_sha256": (files[link["artifact_id"]]["checksum"]["sha256"] or "")[:12],
        }
        for link in doc["meta"].get("relations", [])
        if link["direction"] == "input" and link["artifact_id"] in files
    ]


inputs = pd.DataFrame([row for model in models for row in run_inputs(model["id"])],
                      columns=["model", "input", "level", "file_record", "input_sha256"])
inputs.sort_values("model").reset_index(drop=True)
```

All four runs read `7c24-sf.cif`. Each model links a separate file record, so the four record IDs differ. The four checksums are identical, so the bytes are identical. Compare checksums, not file record IDs.

A model with no row in this table has no run with an input file. Only a {term}`deposited model`, an unchanged import from the PDB archive, is allowed to have no run.

## Grouping by program and input file shows which R-free values can be compared

Two {term}`R-free` values fall in one comparison group when both come from the same program and version and from runs that read the same {term}`reflection file <structure factors>`.

```{code-cell} python
table = rfree.merge(inputs[["model", "input_sha256"]], on="model", how="left")
table["input_sha256"] = table["input_sha256"].fillna("not recorded")
table["program"] = table["software"].str.upper() + " " + table["version"].fillna("")
table["group"] = table.groupby(["program", "input_sha256"]).ngroup() + 1
table[["group", "model", "model_type", "value", "program", "input_sha256"]].sort_values(["group", "value"]).reset_index(drop=True)
```

```{code-cell} python
for group, rows in table.groupby("group"):
    spread = rows["value"].max() - rows["value"].min()
    print(f"group {group}: {len(rows)} model(s), R-free {rows['value'].min():.4f} to {rows['value'].max():.4f}, spread {spread:.4f}")
```

Within one group, the {term}`models <model>` share the input {term}`file` and the program version, so their R-free values can be compared. Across groups, a difference mixes the model difference with the program difference.

:::{important} One input file does not prove one free set
A shared reflection file holds the same free-set flags, but a {term}`run` can assign new flags. The flags each run used are recorded only in the run log or parameters. Before publishing a comparison, read the {term}`free set` section of each refinement log. See [Compare fairly](compare-fairly.md).
:::

## The versions block records what this result depends on

```{code-cell} python
print("Retrieved (UTC):", datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M"))
for name, value in sorted(versions.items()):
    print(f"{name}: {value}")
print("Entry:", entry_id, "| Models:", ", ".join(sorted(m["id"] for m in models)))
print(f"Python {platform.python_version()} | requests {requests.__version__} | pandas {pd.__version__}")
```

Keep this block with any result built on these values. An {term}`entry` or {term}`model` ID opens the active {term}`revision`, which can change, so the retrieval date shows which records the result used.

## Read more: fair comparison, provenance and downloads

- The five conditions for comparable scores: [Compare fairly](compare-fairly.md)
- What a {term}`run` record holds: [Provenance](provenance.md)
- Download the {term}`model` {term}`files <file>` and verify each {term}`checksum`: [Download and checksum](download-and-checksum.md)

**Checked against:** main `895ad21`, Schema v0.4.0, API 1.3.0, executed against production when the page was built.
