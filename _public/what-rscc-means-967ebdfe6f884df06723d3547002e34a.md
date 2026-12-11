---
title: RSCC measures map agreement, and two RSCC definitions are in use
short_title: What RSCC means
options:
  audiences: [biologist, computational, method-developer]
  tier: 3
  checked_against:
    main: 895ad21
    schema: 0.4.0
    api: 1.3.0
    date: 2026-12-10
---

```{include} _draft.md
```

The real-space correlation coefficient ({term}`RSCC`) measures how well a {term}`model` agrees with the experimental map. RSCC is the Pearson correlation between an experimental map and a map calculated from the model, over a defined set of grid points ([Jones et al. 1991](https://doi.org/10.1107/S0108767390010224)). A value of 1.0 is perfect agreement.

**Objective**

- Identify which two RSCC definitions appear in the records, and where each value comes from.
- Know when two RSCC values can be compared.
- Know what per-residue RSCC can and cannot say about an {term}`alternate conformation`.

## Brief example: two of 372 residues in the deposited 7C24 model fall below 0.80

In the deposited 7C24 {term}`model`, the median {term}`residue RSCC` is 0.968. This request lists the residues below 0.80, with the chain, residue number, residue type, {term}`RSCC` and {term}`B-factor` (Å²):

```bash
curl -s -H 'Accept: application/vnd.api+json' \
    'https://dynamicpdb.com/api/v1/entries/dpdb_ube2dzua/models/dpdb_ube2dzua_m_001' \
  | jq -r '.data.attributes.residue_data[]
      | select(.rscc != null and .rscc < 0.8)
      | [.label_asym_id, .auth_seq_id, .label_comp_id, .rscc, .b_iso] | @tsv'
```

Output:

```text
A  9    GLY  0.74   69.28
A  380  PRO  0.674  82.6
```

Both residues are chain termini with high B-factors. Per-residue values (`residue_data`) are returned only for a single-model request, not in model lists.

## Two RSCC definitions are in use

| | Whole-model {term}`RSCC` | Per-residue RSCC (current, and changing) |
|---|---|---|
| Answers | Does the {term}`model` as a whole agree with the map? | Does one residue agree with the map? |
| Definition | {term}`CC_mask` ([Afonine et al. 2018](https://doi.org/10.1107/S2059798318009324)) | wwPDB {term}`RSRCC` |
| API field | {term}`Metric <metric>` `rscc` | `residue_data[].rscc` |
| Where the value comes from | Computed with cctbx/mmtbx 2026.10 | The wwPDB {term}`validation report`, through RCSB |
| On production, 2026-12-10 | No computed values yet: the job runs but writes nothing | {term}`Deposited models <deposited model>` only |

Per-residue RSCC, currently imported through wwPDB linkage, will be computed across the DPDB to allow for direct comparison. 

The two definitions give different numbers, so a whole-model value cannot be compared with a per-residue value.

## Whole-model RSCC is CC_mask from one fixed program version

- **Experimental map:** the {term}`2mFo-DFc map` from the {term}`Fmodel` of the {term}`model`, with the deposited {term}`structure factors` of the {term}`entry`, bulk solvent and scaling. Missing reflections are filled with DFc, and the map is isotropized.
- **Model map:** the calculated (Fc) map from every non-hydrogen atom, waters and {term}`ligands <ligand>` included, at the {term}`resolution` of the data. Alternate {term}`conformers <conformer>` are weighted by {term}`occupancy`.
- **Grid points:** inside a mask around the model atoms.
- **Ensembles:** all {term}`members <member>` are scored together as one model, with one Fmodel and one calculated map. The value is not a mean of per-member values.
- **Scope:** X-ray models whose entry links deposited structure factors.

Each computed value links the {term}`run` that holds the command, settings, input {term}`files <file>` and full report. An `rscc` value with no `run_id` came with the model from the source, and may follow another definition.

## Per-residue RSCC is the wwPDB RSRCC

`residue_data[].rscc` on a {term}`deposited model` is the wwPDB validation item [`_pdbx_vrpt_model_instance_density.RSRCC`](https://mmcif.wwpdb.org/dictionaries/mmcif_pdbx_vrpt.dic/Items/_pdbx_vrpt_model_instance_density.RSRCC.html), imported from RCSB (`residue_data_sources` value `rcsb`).

Per-residue {term}`RSCC` from mmtbx, for every {term}`model type`, is decided and not built (issue #241). Imported wwPDB values and future mmtbx values will follow different calculations.

## Two RSCC values can be compared only under three conditions

1. **Same definition.** {term}`CC_mask`, wwPDB {term}`RSRCC` and PDBx/mmCIF [`_refine.pdbx_density_correlation`](https://mmcif.wwpdb.org/dictionaries/mmcif_pdbx_v50.dic/Items/_refine.pdbx_density_correlation.html) are different numbers. `_refine.pdbx_density_correlation` samples density at atom centers, within 2.5 Å, rather than over a mask.
2. **Same reflections.** Both {term}`models <model>` read the same {term}`structure-factor file <structure factors>`. To check, compare the input {term}`checksums <checksum>` of the {term}`runs <run>`.
3. **Same program version.** Computed values name the program and version on the {term}`metric`.

Even then, each model is scored against a different {term}`2mFo-DFc map`, because each map takes phases from the model being scored. Part of any difference reflects this model bias, so read {term}`RSCC` together with {term}`R-free`.

See [Compare fairly](compare-fairly.md) for the general rules.

## Per-residue RSCC cannot test one alternate conformation alone

wwPDB gives one {term}`RSRCC` per residue, covering every {term}`conformer` of a split residue. A high {term}`residue RSCC` shows that the conformers together, weighted by {term}`occupancy`, agree with the map. A high value does not show that each conformer is supported.

To judge one {term}`alternate conformation`:

1. Compute {term}`2mFo-DFc <2mFo-DFc map>` and {term}`mFo-DFc maps <mFo-DFc map>` from the {term}`structure factors` of the {term}`entry`.
2. Inspect both maps at the residue in a map viewer such as Coot.
3. Read the occupancy and {term}`B-factor` of each conformer from the coordinate {term}`file`.

Schema v0.4.0 defines provisional conformer-level rows, one per {term}`altloc` letter. These rows are off on production on 2026-12-10.

## A low RSCC at a terminus or loop is expected at any resolution

The website colors {term}`RSCC` as good at 0.90 and above and poor below 0.80, for every {term}`entry`. These thresholds do not adjust for {term}`resolution`, method or molecule size (see the [dictionary](#score-thresholds)). Termini, loops and other high-B regions score lower at any resolution, as the two terminal residues in the example show.

## Read more: comparison rules and the dictionary entry

- When scores of two {term}`models <model>` can be compared: [Compare fairly](compare-fairly.md)
- {term}`RSCC`, {term}`residue RSCC` and related terms: [Dictionary](dictionary.md)
- How a {term}`run` records the command and inputs: [Provenance](provenance.md)

**Checked against:** main `895ad21`, Schema v0.4.0, API 1.3.0, production API on 2026-12-10.
