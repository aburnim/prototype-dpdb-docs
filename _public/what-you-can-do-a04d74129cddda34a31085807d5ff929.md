---
title: Anyone can find, compare and download models without an account
short_title: What you can do
options:
  audiences: [all]
  tier: 1
  checked_against:
    main: 895ad21
    schema: 0.4.0
    api: 1.3.0
    date: 2026-12-10
---

```{include} _draft.md
```

Every public record can be searched, inspected, compared, traced and downloaded without an account, on the website and through the API at `https://dynamicpdb.com/api/v1`. Only submission needs an account with permission, because external submissions are closed.

**You'll learn**

- The six operations, and which one needs an account.
- Which page explains each operation.

## Six operations cover reading, downloading and submitting

| Operation | What you get | Account | Page |
|---|---|---|---|
| Search | Entries and models that match an ID, text, a sequence or a score | Not needed | [](find-entry-by-pdb-id.md) |
| Inspect | The structure, files, history and scores of one model | Not needed | [](data-organization.md) |
| Compare | The models of one entry, side by side | Not needed | [](compare-fairly.md) |
| Trace | The software, version and input files behind a model | Not needed | [](provenance.md) |
| Download | One file, one archive, or any number of files by script | Not needed | [](download-and-checksum.md) |
| Submit | New entries, models and revisions, sent to review | With permission | [](submit-a-manifest.md) |

## Example questions show what the operations answer

- Which models exist for PDB entry 7C24, and what are the R-free values? Read more: [](find-entry-by-pdb-id.md)
- Which software, version and inputs produced this model? Read more: [](provenance.md)
- What does RSCC mean, and can two RSCC values be compared? Read more: [](what-rscc-means.md)
- Can per-residue RSCC confirm an alternate conformation? Read more: [](what-rscc-means.md), [](walkthrough-alternate-conformation.md)
- How do I download every file for these models and check each checksum? Read more: [](download-and-checksum.md)

For a question not listed here, see the map: [](what-do-you-want-to-do.md).

## Search finds entries by PDB ID, text, sequence or model attributes

- **By PDB ID:** `GET /v1/entries?pdb_id=` matches the ID exactly.
- **By text:** `GET /v1/entries?query=` searches entries, models and files.
- **By model attributes:** `GET /v1/models` filters by method, resolution, UniProt accession, model type, ligand, conformer count and metric ranges.
- **By sequence:** sequence similarity search (MMseqs2) lists related entries with fractional identity, coverage, E-value and the alignment.

Read more: [](find-entry-by-pdb-id.md)

## Each model page shows the structure, files, history and scores

A model page shows:

- The coordinates, in the 3D viewer.
- The files, each with a processing level and a checksum.
- The processing history, as runs.
- The per-residue data.
- Each quality metric, with the value and the software that produced the value.

The API returns the same record from `GET /v1/entries/{entry_id}/models/{model_id}`.

Read more: [](data-organization.md), [](interface-guide.md)

## Models of one entry are the starting set for comparison

All models of one entry were fitted to data from the same experiment. Two scores can be compared only when the models were evaluated against the same reflections, with the same metric definition and compatible program settings.

Read more: [](compare-fairly.md), [](what-rscc-means.md)

## Every computed model traces back to source data and software

Each software run record lists the program, version, input files and output files. The file list of a model returns these runs and links in `meta`. Each file carries a SHA-256 checksum computed from the stored bytes.

Read more: [](provenance.md)

## Files download one at a time, in bulk or by script

- **One file:** download from an entry or model page, or from the `uri` of a file record.
- **Up to 10 GB:** select models in search results or on entry pages. The download panel builds one zip archive, with a `manifest.tsv` that lists every file with availability, SHA-256 and reuse terms.
- **More than 10 GB:** save a selection, then run the script on the Download page. The script downloads the selection file by file.

Scripts and LLM agents can read every public record through the API without an account. The OpenAPI specification is at `https://dynamicpdb.com/api/openapi.yaml`.

Read more: [](download-and-checksum.md)

## Every submission is checked against the schema before anything is saved

Accounts with permission submit entries, models and new revisions through the `dynamic-pdb` command-line client or the API. Each submission is validated against Schema v0.4.0 first. A submission that breaks a rule saves nothing and receives HTTP `422`, with every broken field listed by location (JSON pointer).

Read more: [](submit-a-manifest.md)

**Checked against:** main `895ad21`, Schema v0.4.0, API 1.3.0, production API on 2026-12-10.
