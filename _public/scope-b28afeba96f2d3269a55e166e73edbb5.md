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

**You'll learn**

- Which experimental methods, model types and file levels are in the registry today.
- Which functions are out of scope.
- Why files, residue data and scores differ between entries.

The Dynamic PDB is under active development. This page describes production on 2026-12-10 (API 1.3.0, Schema v0.4.0).

## Most entries today are X-ray crystallography

- **Experimental methods.** Most entries are X-ray crystallography. A new entry declares X-ray crystallography or cryoEM in `method`. An entry imported from the PDB keeps the archive value of `_exptl.method`, such as NEUTRON DIFFRACTION. The project focuses on X-ray and cryoEM models: ensemble representations from NMR capture uncertainty rather than true heterogeneity.
- **Model types.** Each model has one {term}`model type`. Single Conformer has one position per atom. Multiconformer represents conformational diversity locally, without duplicating the entire macromolecule, through alternate location identifiers. Ensemble encodes multiple complete copies of the system. Deposited marks an unchanged import of the PDB archive model.
- **Processing levels.** Each file has one {term}`processing level`: L0 source measurements (diffraction images), L1 processed data (reflections, maps), L2 models (coordinates, logs) and L3 evaluations (validation reports). An entry need not hold every level.
- **Copies and links.** The checksum job reads every external file and computes the SHA-256. A file up to 1 GiB is also copied into registry storage. A larger file is linked only, with `copy_status: over_limit`.
- **Public access.** Every public record and stored file is readable without authentication, on the website and through the API.

:::{note}
External submissions are closed. Only accounts with permission to submit can add data, and every submission enters review before publication.
:::

## Model building, judging and DOIs are out of scope

- **Model building is out of scope.** Models come from external software and are stored or linked as produced. Computed values are limited to checksums, residue counts and validation scores derived from stored files.
- **No model is ranked as correct.** The evidence for each model is recorded, and the assessment belongs to the reader.
- **The registry is not a replacement for the PDB.** This effort is intended to integrate with the PDB, following the examples of PDB-IHM and EMDB. Each original mmCIF file stays unchanged, and PDB IDs come only from the PDB.
- **Identifiers are not DOIs.** Entry IDs look like `dpdb_ube2dzua`, and model IDs add a model number, such as `dpdb_ube2dzua_m_002`.
- **IDs do not yet point to a fixed version.** An entry or model ID resolves to the active revision. Identifiers for exact published revisions are required by the schema and not built yet. For reproducible work, record the IDs, the file checksums, the retrieval date and the API and Schema version headers.

## Files, records and scores vary by entry

Some entries hold experimental data and several models, and others hold one deposited model. Scores and residue data arrive in stages: archive values from RCSB are on, while computed whole-model RSCC runs in count-only mode and the MolProbity calculator and file-derived residue rows are off on production. A score can therefore be present on one model and missing on another. A missing file or score means the information is unavailable, not that the model is poor. The full switch list is on [](dictionary.md).

## More query, encoding and method support is planned

- Heterogeneity-aware queries, for example retrieving only ligand-bound state models or identifying all entries in which a specific loop adopts multiple conformations.
- Different ways of encoding heterogeneity in structural models, released publicly to stress-test their functionality.
- Visualization and analysis tools, such as the ability to search for differences in model heterogeneity.
- More experimental methods, labeled with ontology identifiers.
- A record of how an entry relates to a dataset held elsewhere, such as the raw images that the entry's model was refined against. The schema defines this record, and the record will be switched on later.
- Fields of their own for glycans, for probes in integrative models, and for datasets a model was refined against.

Contributors can follow the schema items in the [Schema backlog](https://github.com/prism-science/dynamic-pdb/blob/main/docs/schema/dynamic-pdb-schema-v0.4.0.md#schema-backlog).

**Checked against:** main `895ad21`, Schema v0.4.0, API 1.3.0, production API on 2026-12-10.
