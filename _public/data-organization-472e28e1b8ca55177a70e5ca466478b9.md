---
title: One entry holds many models, and runs link every file to a model
short_title: Data organization
options:
  audiences: [all]
  tier: 2
  checked_against:
    main: 895ad21
    schema: 0.4.0
    api: 1.3.0
    date: 2026-12-10
---

```{include} _draft.md
```

An {term}`entry` is one experimental context, a {term}`model` is one structural interpretation of that context, and a {term}`run` links the input and output files of each software execution.

## Brief example: PDB entry 7C24 is one entry with four models and one shared reflection file

Entry `dpdb_ube2dzua` records the X-ray experiment of PDB entry 7C24 (1.71 Å, space group P 4 21 2). The entry has four models. Three of the four models were refined against the same structure-factor file, `7c24-sf.cif` (SHA-256 prefix `8b69b04a6c36`):

```bash
curl -s -H 'Accept: application/vnd.api+json' \
    'https://dynamicpdb.com/api/v1/entries/dpdb_ube2dzua/models/dpdb_ube2dzua_m_002/artifacts?limit=100' \
  | jq -r '.meta.relations[] as $r
      | (.data[] | select(.id == $r.artifact_id) | .attributes) as $a
      | (.meta.runs[] | select(.id == $r.run_id)) as $run
      | [$run.software_name, $run.software_version, $r.direction, $a.level, $a.name] | @tsv'
```

Output:

```text
PHENIX  2.0_5824  input   L1  7c24-sf.cif
PHENIX  2.0_5824  output  L2  7c24_020.log
PHENIX  2.0_5824  output  L2  7c24_020.pdb
```

**You'll learn**

- Which seven record types make up the registry, and how the record types link.
- What each processing level (L0 to L3) means for a file.
- How revisions version metadata while identifiers stay fixed.

## Seven record types link through join tables

| Record | Holds | Links |
|---|---|---|
| Entry | Stable identity of one experimental context | Many entry revisions, many models |
| Entry revision | Experimental metadata: title, method, resolution, crystals, polymer entities, compound lists, related datasets | Files (artifacts) and polymer entities of the entry |
| Model | Stable identity of one structural interpretation | Exactly one entry, many model revisions |
| Model revision | Model metadata, residue data, metrics | Files, metrics, runs, interaction sets |
| File (API: artifact) | One file: name, level, type, format, SHA-256, URI | Any number of revisions and runs |
| Run | One software execution: software name and version, command, parameters | Input and output files, model revisions |
| Metric | One number for one model revision: key, value, software, version | One model revision, optionally one run |

Many-to-many links are join tables, so one file can serve several revisions and several runs. The processing history of a model is derived from run inputs and outputs, not stored as a separate field. See [](provenance.md).

```{mermaid}
flowchart LR
  E["Entry<br/>dpdb_ube2dzua"] --> ER["Entry revision 4<br/>method, resolution, crystals"]
  E --> M2["Model m_002<br/>Multiconformer"]
  M2 --> MR["Model revision<br/>metadata, metrics, residue data"]
  SF["7c24-sf.cif<br/>L1 structure factors"] -- input --> R["Run<br/>PHENIX 2.0_5824"]
  R -- output --> PDB["7c24_020.pdb<br/>L2 coordinates"]
  R -- output --> LOG["7c24_020.log<br/>L2 log"]
  MR --- R
  MR --- PDB
```

## Four processing levels place each file between measurement and evaluation

Each file carries one {term}`processing level`. The level states the role of the file in the processing chain, not the quality of the file.

| Level | Contents | Examples |
|---|---|---|
| L0, source | Measurements before processing choices that affect interpretation | Raw diffraction images, detector datasets |
| L1, processed | Processed experimental data, with the processing and any model dependence recorded | Reflection files (`structure_factors_cif`, `mtz`), density maps (`mrc`) |
| L2, modeled | Structural interpretations | Coordinates, alternate conformations, ensembles, trajectories, refinement logs |
| L3, evaluated | Evaluations against experimental data or expected geometry | Fit statistics, validation reports |

An entry need not hold every level. Every L2 model declares the source data of the model, even when those data are held elsewhere. Datasets held in another repository, such as raw images under a DOI, are recorded as a {term}`related dataset` on the entry revision, not as files.

:::{note} FASTA level is an open question
The schema assigns no level to FASTA files, while the live "Data organization" page and the CLI manifest template list FASTA as L0. The question is logged on [](dictionary.md) under open questions.
:::

## File type, level and format are three independent fields

- **`type`** is the role: `model`, `structure_factors`, `fasta` or `other`.
- **`level`** is the processing stage: `L0` to `L3`.
- **`format`** is the encoding, lowercase, from an open vocabulary: `mmcif`, `pdb`, `mtz`, `mrc`, `structure_factors_cif`, `log` and others.

The original mmCIF file is preserved byte for byte. Fields extracted for search do not replace the file, and a converted file is stored as a separate file record.

## Revisions version metadata while identifiers stay fixed

Entries and models have stable IDs. Every change to metadata, files or scores creates a new {term}`revision` with an increasing `revision_number` and a link to the parent revision. At most one revision of an entry or model is `active`. Revision states are `pending`, `in_review`, `active`, `rejected` and `archived`. Record state (`new`, `active`, `deleted`) is separate, and `deleted` is a soft delete.

- Entry IDs: `dpdb_` plus eight lowercase letters or digits, such as `dpdb_ube2dzua`.
- Model IDs: entry ID plus `_m_` and a three-digit number, such as `dpdb_ube2dzua_m_002`.
- An ID resolves to the active revision. Identifiers for exact published revisions are required by the schema and not built yet, so record IDs, file checksums and the retrieval date for reproducible work.

## Read more: provenance, fair comparison and the dictionary

- How runs record software, inputs and outputs: [](provenance.md)
- When scores of two models compare: [](compare-fairly.md)
- Every field and vocabulary value: [](dictionary.md)

**Checked against:** main `895ad21`, Schema v0.4.0, API 1.3.0, production API on 2026-12-10.
