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

Search, inspection, comparison, provenance tracing and download work on every public record without authentication, on the website and through the API at `https://dynamicpdb.com/api/v1`. Submission needs an account with permission to submit, because external submissions are closed.

**You'll learn**

- The six operations available on the website and the API.
- Which operation needs an account with permission.
- Which page documents each operation.

## Five common questions each have a page

The full map of questions to pages is [](what-do-you-want-to-do.md).

- Which {term}`models <model>` exist for PDB entry 7C24, and what are the {term}`R-free` values? Read more: [](find-entry-by-pdb-id.md)
- Can per-residue {term}`RSCC` confirm an {term}`alternate conformation`? Read more: [](what-rscc-means.md), [](walkthrough-alternate-conformation.md)
- Which software, version and inputs produced this model? Read more: [](provenance.md)
- How do I download every {term}`file` for these models and check each {term}`checksum`? Read more: [](download-and-checksum.md)
- What does RSCC mean, and can RSCC be compared between models? Read more: [](what-rscc-means.md)

## Search finds entries by PDB ID, text, sequence or model attributes

`GET /v1/entries?pdb_id=` matches {term}`PDB IDs <PDB ID>` exactly, and `query=` searches text across {term}`entries <entry>`, {term}`models <model>` and {term}`files <file>`. `GET /v1/models` filters models by method, {term}`resolution`, UniProt accession, {term}`model type`, {term}`ligand`, {term}`conformer count` and {term}`metric` ranges. {term}`Sequence similarity <sequence similarity match>` search (MMseqs2) lists related entries with fractional identity, coverage, E-value and the alignment.

Read more: [](find-entry-by-pdb-id.md)

## Each model page shows the structure, files, history and scores

A {term}`model` page shows the coordinates in the 3D viewer, the {term}`files <file>` with level and {term}`checksum`, the processing history as runs, the per-residue data, and the value and producing software of each quality {term}`metric`. The API returns the same record from `GET /v1/entries/{entry_id}/models/{model_id}`.

Read more: [](data-organization.md), [](interface-guide.md)

## Models of one entry share the same experimental data

All {term}`models <model>` of one {term}`entry` were fitted to data from the same experiment, so the models of one entry are the starting set for comparison. Scores compare only when the models were evaluated against the same reflections, with the same {term}`metric` definition and compatible program settings.

Read more: [](compare-fairly.md), [](what-rscc-means.md)

## Every model traces back to source data and software

Each software {term}`run` record lists the program, version, input {term}`files <file>` and output files. The file list of a {term}`model` returns the runs and the input and output links in `meta`, and each file carries a SHA-256 {term}`checksum` computed from the stored bytes.

Read more: [](provenance.md)

## Files download one at a time, in bulk or by script

Download one {term}`file` from an {term}`entry` or {term}`model` page, or from the `uri` of a file record. To download the files of many models, select the models in search results or on entry pages. The download panel builds one zip archive of up to 10 GB, with a `manifest.tsv` that lists every file with availability, SHA-256 and {term}`reuse terms`. For more than 10 GB, the script on the Download page downloads a saved {term}`selection` file by file.

Scripts and LLM agents can read every public record through the API without an account. The OpenAPI specification is at `https://dynamicpdb.com/api/openapi.yaml`.

Read more: [](download-and-checksum.md)

## Every submission is checked against the schema before anything is saved

Accounts with permission submit {term}`entries <entry>`, {term}`models <model>` and new {term}`revision`s through the `dynamic-pdb` CLI or the API. Each submission is validated against Schema v0.4.0 before anything is saved. A submission that breaks a rule receives HTTP `422` with every broken field listed by JSON pointer.

Read more: [](submit-a-manifest.md)

**Checked against:** main `895ad21`, Schema v0.4.0, API 1.3.0, production API on 2026-12-10.
