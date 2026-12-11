---
title: "Current scope: X-ray and cryoEM models, with more methods planned"
short_title: Scope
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

Most {term}`entries <entry>` today are X-ray crystallography, and cryoEM is the other method in scope. The Dynamic PDB is under active development, so this page describes production on 2026-12-10 (API 1.3.0, Schema v0.4.0).

**Objective**

- Identify which {term}`experimental methods <experimental method>`, {term}`model types <model type>` and {term}`file` levels are in the registry today.
- Know what is out of scope, and the current limits on identifiers.
- Understand why files, residue data and scores differ between entries.

:::{note} External submissions are closed
Only accounts with permission to submit can add data, and every submission enters review before publication. Every public record and stored file is readable without an account, on the website and through the API.
:::

## X-ray and cryoEM are the current experimental scope

A new {term}`entry` declares X-ray crystallography or cryoEM in `method`. An entry imported from the PDB keeps the archive value of `_exptl.method`, such as NEUTRON DIFFRACTION.

NMR is not a focus at this time: {term}`ensemble` representations from NMR capture uncertainty rather than true {term}`heterogeneity`.

## Four model types and four processing levels describe analysis

Each {term}`model` has one {term}`model type`:

| Model type | What the coordinates hold |
|---|---|
| Single Conformer | One position per atom |
| Multiconformer | Conformational diversity represented locally, through alternate location identifiers, without duplicating the entire macromolecule |
| {term}`Ensemble <ensemble>` | Multiple complete copies of the system |
| Deposited | An unchanged import of the PDB archive model |

Each {term}`file` has one {term}`processing level`. An {term}`entry` need not hold every level:

| Level | Contents |
|---|---|
| {term}`L0` | Source measurements, such as diffraction images |
| {term}`L1` | Processed data, such as reflections and maps |
| {term}`L2` | Models: coordinates and logs |
| {term}`L3` | Evaluations, such as {term}`validation reports <validation report>` |

## Files up to 1 GiB are copied, and larger files are linked

The checksum job, a background process, reads every {term}`file`, external files included, and computes the SHA-256. A file up to 1 GiB is also copied into registry storage. A larger file is linked only, with `copy_status: over_limit`.

## Model building and ranking are out of scope

- **No model building.** {term}`Models <model>` come from external software and are stored or linked as produced. Computed values are limited to {term}`checksums <checksum>`, residue counts and validation scores derived from stored {term}`files <file>`.
- **No ranking.** The evidence for each model is recorded, and the assessment belongs to the reader.
- **No replacement for the PDB.** This effort is intended to integrate with the PDB, following the examples of PDB-IHM and EMDB. Each original mmCIF file stays unchanged, and {term}`PDB IDs <PDB ID>` come only from the PDB.

## Identifiers do not yet name a fixed version

{term}`Entry <entry>` IDs look like `dpdb_ube2dzua`, and {term}`model` IDs add a model number, such as `dpdb_ube2dzua_m_002`. Neither is a DOI.

An entry or model ID opens the active {term}`revision`, which can change. Identifiers for exact published revisions are required by the schema and not built yet. For reproducible work, record the IDs, the {term}`file` {term}`checksums <checksum>`, the retrieval date and the API and {term}`Schema version <schema version>` headers.

## Files and scores vary by entry

Some {term}`entries <entry>` hold experimental data and several {term}`models <model>`, and others hold one {term}`deposited model`. Scores and residue data are being switched on in stages:

| Data | Production on 2026-12-10 |
|---|---|
| Values imported from the PDB archive through RCSB | On |
| Whole-model {term}`RSCC` | The job runs, but writes no values yet |
| MolProbity calculator | Off |
| {term}`Residue rows <residue row>` derived from model {term}`files <file>` | Off |

A score can therefore be present on one model and missing on another. A missing file or score means the information is unavailable, not that the model is poor. See the full list in the [dictionary](#production-status).

## More query, encoding and method support is planned

- **Heterogeneity-aware queries.** Examples are retrieving only ligand-bound {term}`models <model>`, or identifying all {term}`entries <entry>` in which a specific loop adopts multiple conformations.
- **Encoding.** Different ways of encoding {term}`heterogeneity` in structural models, released publicly to stress-test their functionality.
- **Visualization and analysis.** Tools such as the ability to search for differences in model heterogeneity.
- **Methods.** More {term}`experimental methods <experimental method>`, labeled with ontology identifiers.
- **New fields.** Fields of their own for glycans, for probes in integrative models, and for datasets a model was refined against.

Contributors can follow the schema items in the [Schema backlog](https://github.com/prism-science/dynamic-pdb/blob/main/docs/schema/dynamic-pdb-schema-v0.4.0.md#schema-backlog) and add issues or GitHub discussions. The goal of this database is to iterate and perform science in the open, towards this goal is the openly accessible repository for community development.

## Read more: operations, terms and levels

- What you can do today: [What you can do](what-you-can-do.md)
- Where the definitions come from: [Terms](terms.md)
- How {term}`entries <entry>`, {term}`models <model>` and {term}`files <file>` link: [Data organization](data-organization.md)

**Checked against:** main `895ad21`, Schema v0.4.0, API 1.3.0, production API on 2026-12-10.
