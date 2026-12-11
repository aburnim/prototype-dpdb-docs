---
title: Anyone can find, compare and download models without an account
short_title: What you can do
options:
  audiences: [all]
  tier: 1
  checked_against:
    main: 60c261d
    schema: 0.3.0
    api: 1.2.0
    date: 2026-12-10
---

```{include} _draft.md
```

**You'll learn**

- The six things you can do with Dynamic PDB.
- Which of them need an account.
- Where to read more about each one.

You can find, inspect, compare, trace and download public data without an account. Submitting is open only to accounts with permission, because external submissions are closed for now.

:::{tip} Pages marked "not drafted yet"
Links in *italics* name pages that are in the page map but not drafted yet.
:::

## Five common questions each have their own page

- Which models exist for PDB entry 7C24, and what are their R-free values? Read more: *find-entry-by-pdb-id*
- Do the data support this alternate conformation? Read more: *tutorial-alt-conformation*
- Which software, version and inputs produced this model? Read more: *provenance*
- How do I download every file for these models and check each checksum? Read more: *download-and-checksum*
- What does RSCC mean, and can RSCC be compared between models? Read more: *what-rscc-means*

## Search finds entries by PDB ID, protein name or sequence

Search by PDB ID, protein name or other recorded metadata. Sequence similarity search lists related entries, with sequence identity, coverage and an alignment for each match.

Read more: *find-entry-by-pdb-id*

## Each model page shows the structure, files, history and scores

Open a {term}`model` page to see the model structure in the 3D viewer, plus the model files, processing history and score for each quality {term}`metric`.

Read more: *data-organization* (how entries, models and files fit together)

## Models of one entry share the same experimental data

Put the models of one {term}`entry` side by side and compare their scores. All models of an entry were fitted to data from the same experiment. The comparison is fair only when the models were scored against the same data with comparable settings.

Read more: *compare-fairly*, *what-rscc-means*

## Every model traces back to source data and software

Follow a model back to the source data and software. Each software {term}`run` record lists the software version, inputs and outputs, and each file carries a SHA-256 {term}`checksum`.

Read more: *provenance*

## Files download one at a time, in bulk or by script

Download one file from an entry or model page. To download the files of many models, select them in search results or on entry pages. The download panel builds one zip archive, up to 10 GB, with a manifest that lists every file with a SHA-256 checksum and reuse terms. For more than 10 GB, a script on the Download page downloads a saved selection file by file.

Scripts and LLM agents can read every public record through the API without an account.

Read more: *download-and-checksum*

## Every submission is checked against the schema before anything is saved

Add an entry, a model or a new {term}`revision` through the API. Each submission is checked against the Dynamic PDB schema before anything is saved, and a submission that breaks a rule is refused with a list of every broken field.

Read more: *submit-a-manifest*

**Checked against:** main `60c261d`, Schema v0.3.0, API 1.2.0, 2026-12-10.
