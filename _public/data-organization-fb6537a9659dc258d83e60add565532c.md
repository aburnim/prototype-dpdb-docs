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

An {term}`entry` is one experiment. A {term}`model` is one structural interpretation of that experiment. A {term}`run` is one execution of a program, and links the {term}`files <file>` that went in to the files that came out.

**Objective**

- Identify which seven record types make up the registry, and how they link.
- Know what each {term}`processing level` ({term}`L0` to {term}`L3`) means for a {term}`file`.
- Understand how {term}`revisions <revision>` version metadata while identifiers stay fixed.

## Brief example: four models share one reflection file

{term}`Entry <entry>` `dpdb_ube2dzua` records the X-ray experiment of PDB entry 7C24 (1.71 Å, {term}`space group` P 4 21 2). The entry has four {term}`models <model>`, and the {term}`runs <run>` of all four read the same {term}`structure-factor file <structure factors>`, `7c24-sf.cif` (SHA-256 prefix `8b69b04a6c36`). This request lists the {term}`files <file>` that the run of model `m_002` read (input) and wrote (output):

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

## Seven record types make up the registry

Most records are versions of an {term}`entry` or a {term}`model`, or attach to one:

| Record | Holds | Links |
|---|---|---|
| {term}`Entry <entry>` | Stable identity of one experimental context | Many {term}`entry revisions <entry revision>`, many {term}`models <model>` |
| Entry revision | Experimental metadata: title, method, {term}`resolution`, crystals, {term}`polymer entities <polymer entity>`, compound lists, {term}`related datasets <related dataset>` | {term}`Files <file>` ({term}`artifacts <artifact>`) and polymer entities of the entry |
| Model | Stable identity of one structural interpretation | Exactly one entry, many {term}`model revisions <model revision>` |
| Model revision | Model metadata, residue data, {term}`metrics <metric>` | Files, metrics, runs, {term}`interaction sets <interaction set>` |
| File (API: artifact) | One file: name, level, type, format, SHA-256, URI | Any number of {term}`revisions <revision>` and runs |
| Run | One software execution: software name and version, command, parameters | Input and output files, model revisions |
| Metric | One number for one model revision: key, value, software, version | One model revision, optionally one {term}`run` |

One file can serve several revisions and several runs. The processing history of a model is not a field of the model: the history follows from the inputs and outputs of the runs. See [Provenance](provenance.md).

The diagram shows these links for model `m_002` of the example:

```{mermaid}
%%{init: {"flowchart": {"rankSpacing": 22, "nodeSpacing": 18, "padding": 8, "wrappingWidth": 120}}}%%
flowchart TD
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

Each {term}`file` carries one {term}`processing level`. The level states the role of the file in the processing chain, not the quality of the file.

| Level | Contents | Examples |
|---|---|---|
| {term}`L0`, source | Measurements before processing choices that affect interpretation | Raw diffraction images, detector datasets |
| {term}`L1`, processed | Processed experimental data, with the processing and any {term}`model` dependence recorded | {term}`Reflection files <structure factors>` (`structure_factors_cif`, `mtz`), density maps (`mrc`) |
| {term}`L2`, modeled | Structural interpretations | Coordinates, {term}`alternate conformations <alternate conformation>`, {term}`ensembles <ensemble>`, trajectories, refinement logs |
| {term}`L3`, evaluated | Evaluations against experimental data or expected geometry | Fit statistics, {term}`validation reports <validation report>` |

An {term}`entry` need not hold every level. Every L2 model declares the source data, even when those data are held elsewhere. A dataset held in another repository, such as raw images under a DOI, is recorded as a {term}`related dataset` on the {term}`entry revision`, not as a file.

:::{note} FASTA level is an open question
The schema assigns no level to FASTA files, while the live "Data organization" page and the CLI manifest template list FASTA as L0. The question is listed with the other [open questions](#open-questions).
:::

## File type, level and format are three independent fields

- **`type`** is the role: `model`, `structure_factors`, `fasta` or `other`.
- **`level`** is the processing stage: `L0` to `L3`.
- **`format`** is the encoding, lowercase, from an open vocabulary: `mmcif`, `pdb`, `mtz`, `mrc`, `structure_factors_cif`, `log` and others.

The original mmCIF {term}`file` is preserved byte for byte. Fields extracted for search do not replace the file, and a converted file is stored as a separate file record.

## Records change through revisions, while identifiers stay fixed

{term}`Entries <entry>` and {term}`models <model>` have stable IDs:

- **Entry ID:** `dpdb_` plus eight lowercase letters or digits, such as `dpdb_ube2dzua`.
- **Model ID:** the entry ID plus `_m_` and a three-digit number, such as `dpdb_ube2dzua_m_002`.

Every change to metadata, {term}`files <file>` or scores creates a new {term}`revision`, with a higher `revision_number` and a link to the parent revision. A revision is `pending`, `in_review`, `active`, `rejected` or `archived`, and at most one revision of an entry or model is `active`. The entry or model itself has a separate {term}`record state`: `new`, `active` or `deleted`. A deleted record is hidden, not erased.

:::{important} An ID does not name one version
An ID opens the active revision. Identifiers for exact published revisions are required by the schema and not built yet. For reproducible work, record the IDs, the file {term}`checksums <checksum>` and the retrieval date.
:::

## Read more: provenance, fair comparison and the dictionary

- How runs record software, inputs and outputs: [Provenance](provenance.md)
- When scores of two {term}`models <model>` can be compared: [Compare fairly](compare-fairly.md)
- Every field and vocabulary value: [Dictionary](dictionary.md)

**Checked against:** main `895ad21`, Schema v0.4.0, API 1.3.0, production API on 2026-12-10.
