---
title: Terms come from the wwPDB dictionaries first
short_title: Terms
options:
  audiences: [all]
  tier: 2
  checked_against:
    main: 895ad21
    schema: 0.4.0
    api: 1.3.0
    pdbx_mmcif: "5.420"
    pdb_ihm: "1.29"
    date: 2026-12-10
---

```{include} _draft.md
```

Every term in these docs links to the published definition the term comes from, and a term defined only here is labeled a Dynamic PDB extension.

**Objective**

- Identify which published sources define the terms in these docs, and in what order.
- Read the "Defined by" label on each dictionary entry.
- Identify which common words mean something different here, such as {term}`entry`, {term}`model` and {term}`ensemble`.

## Brief example: DPDB interoperability and dictionary extensions 

The four {term}`models <model>` of PDB entry 7C24 hold different amounts of {term}`heterogeneity`. This request lists, for each model, the type, the {term}`altloc fraction` (the share of residues modeled in more than one conformation) and the {term}`member count` (the number of complete copies in an {term}`ensemble`):

```bash
curl -s -H 'Accept: application/vnd.api+json' \
    'https://dynamicpdb.com/api/v1/entries/dpdb_ube2dzua/models?limit=100' \
  | jq -r '.data[] | .attributes.metadata | [.model_type,
      (.altloc_fraction * 1000 | round / 1000), (.member_count // "-")] | @tsv'
```

Output:

```text
Deposited       0.013  -
Multiconformer  0.013  -
Multiconformer  0.277  -
Ensemble        0      67
```

Each number rests on a PDBx/mmCIF item. The altloc fraction counts residues that have two or more alternate location letters, the letters of [`_atom_site.label_alt_id`](https://mmcif.wwpdb.org/dictionaries/mmcif_pdbx_v50.dic/Items/_atom_site.label_alt_id.html). The member count counts model frames, the values of [`_atom_site.pdbx_PDB_model_num`](https://mmcif.wwpdb.org/dictionaries/mmcif_pdbx_v50.dic/Items/_atom_site.pdbx_PDB_model_num.html). No dictionary item declares either value, so both are labeled Dynamic PDB extensions. The [dictionary](dictionary.md) states how each is counted.

## Five published sources are prioritized

The Dynamic PDB intenionally builds off of the decades of rigorous work of the wwPDB, the PDB-IHM and multiple working groups. Each term comes from the first source on this list that defines the term. A term is never redefined: the dictionary entry links to the source, and adds only how the term is used here.

1. **The PDBx/mmCIF dictionary** ([wwPDB, version 5](https://mmcif.wwpdb.org/dictionaries/mmcif_pdbx_v50.dic/Index/), checked at 5.420): atoms, {term}`alternate conformations <alternate conformation>`, {term}`occupancy`, experimental metadata and R factors.
2. **The PDB-IHM dictionary** ([mmcif_ihm](https://mmcif.wwpdb.org/dictionaries/mmcif_ihm_ext.dic/Index/), checked at 1.29): integrative {term}`models <model>`, {term}`multi-state models <multi-state model>` and {term}`ensembles <ensemble>` of models.
3. **The wwPDB validation report dictionary** ([mmcif_pdbx_vrpt](https://mmcif.wwpdb.org/dictionaries/mmcif_pdbx_vrpt.dic/Index/), checked at 0.072): validation scores such as {term}`clashscore` and per-residue fit.
4. **mmCIF Working Group decisions** on {term}`heterogeneity`, once adopted into a dictionary.
5. **Published methods**, for a calculation that no dictionary item holds, such as {term}`CC_mask` and the {term}`MolProbity score`. The entry cites the paper by DOI.

A term that none of these sources defines becomes a **Dynamic PDB extension**. The dictionary entry says why no existing item fits.

API field names follow the same rule. Where a dictionary item exists, the field takes the item name, such as `label_alt_id`, `label_asym_id` and the `_pdbx_database_related` names in `related_entries`. Shared names keep the records interoperable with other wwPDB tools.

## Each dictionary entry has a "Defined by" label

| Label | Meaning | Example |
|---|---|---|
| PDBx/mmCIF | A PDBx/mmCIF item or category defines the term. | {term}`occupancy`: `_atom_site.occupancy` |
| PDB-IHM | A PDB-IHM item or category defines the term. | {term}`multi-state model`: `_ihm_multi_state_modeling` |
| wwPDB validation | A wwPDB {term}`validation report` item defines the term. | {term}`clashscore`: `_pdbx_vrpt_summary_geometry.clashscore` |
| Publication | A peer-reviewed paper defines the calculation. | {term}`CC_mask`: Afonine et al. 2018 |
| Proposed | A proposed PDBx/mmCIF extension names the term. No dictionary holds the term yet. | {term}`heterogeneity state` |
| Dynamic PDB extension | No source above defines the term. The entry says why. | {term}`altloc fraction` |

Some terms have two labels: a source that defines the concept, and an extension that defines a count or rule built on that concept. The altloc fraction in the example above is one such term.

## These docs say heterogeneity, not dynamics

The word dynamics implies time. Most X-ray and cryoEM measurements are ensemble-averaged and thus do not contain timescale information, only time-averaged {term}`heterogeneity`.

Heterogeneity has two kinds:

- **Conformational heterogeneity** occurs across length scales, from a single atom, such as a serine hydroxyl partially occupying two locations, to entire domain movements.
- **Compositional heterogeneity** is a difference in what is present, from an ion to a protein subunit, such as a {term}`ligand` bound in some copies and absent in others.

## Four words mean something different here

- **Entry.** In the PDB, one entry is one deposition with one {term}`model`. Here, one {term}`entry` is one experiment and can hold many models. The {term}`PDB ID` of the deposition is recorded on the entry, in `external_refs.pdb`.
- **Model.** In PDBx/mmCIF, a model is one coordinate frame in a {term}`file` (`_atom_site.pdbx_PDB_model_num`). Here, a {term}`model` is one structural interpretation of an entry's data, with a stable ID. A model can therefore hold many coordinate frames. In an {term}`Ensemble <ensemble>`, each frame is called a {term}`member`.
- **Ensemble.** Here, an {term}`ensemble` is one model that encodes multiple complete copies of the system, fitted together to one experiment's data. In PDB-IHM, an ensemble is a cluster of models obtained after sampling (`_ihm_ensemble_info`). In NMR, an ensemble captures uncertainty rather than true {term}`heterogeneity`.
- **Revision.** A PDB revision versions a deposition (`_pdbx_audit_revision_history`). Here, a {term}`revision` versions the metadata of one entry or one model.

## Proposed heterogeneity categories are tracked, not stored

A coordinate {term}`file` records how often each alternate appears, but not which alternates appear together. An alternate location letter belongs to one residue. Letter B at one residue and letter B at another residue need not be the same physical state.

A proposed PDBx/mmCIF extension for structural {term}`heterogeneity` addresses this gap. The proposal adds optional categories that name alternate states (`_pdbx_alt_groups`), say which states exclude one another (`_pdbx_heterogeneity_hierarchy`), and record which states occur together and how often (`_pdbx_het_state`, `_pdbx_het_state_members` and `_pdbx_state_coexistence`).

:::{important} Proposed, not adopted
None of these categories is in PDBx/mmCIF 5.420, and no registry field stores them yet. A term taken from the proposal carries the label Proposed.
:::

## Look up any term in the reference dictionary

- Every term, field and score, with a "Defined by" label: [Dictionary](dictionary.md)
- How {term}`entries <entry>`, {term}`models <model>`, {term}`files <file>` and levels fit together: [Data organization](data-organization.md)

**Checked against:** main `895ad21`, Schema v0.4.0, API 1.3.0, PDBx/mmCIF 5.420, PDB-IHM 1.29, wwPDB validation dictionary 0.072, 2026-12-10. Production reported API 1.3.0 and Schema 0.4.0 on 2026-12-10.
