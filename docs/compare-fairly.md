---
title: Two scores can be compared only with matched data, programs and settings
short_title: Compare fairly
options:
  audiences: [biologist, computational, method-developer]
  tier: 2
  checked_against:
    main: 895ad21
    schema: 0.4.0
    api: 1.3.0
    date: 2026-12-10
---

```{include} _draft.md
```

Two scores of the same {term}`metric` can be compared only when both {term}`models <model>` were evaluated against the same experimental data, with the same definition and compatible program settings. Otherwise, a difference between the scores can come from the data or the program instead of the models.

**Objective**

- Identify which five conditions make two scores comparable.
- Check each condition from the records.
- Identify which values never rank quality.

## Brief example: three of four R-free values can be compared

The four {term}`models <model>` of PDB entry 7C24 report {term}`R-free` values that span 0.0123 (0.1883 to 0.2006). This request adds the program behind each value:

```bash
curl -s -H 'Accept: application/vnd.api+json' \
    'https://dynamicpdb.com/api/v1/entries/dpdb_ube2dzua/models?limit=100' \
  | jq -r '.data[] | [.id, .attributes.metadata.model_type,
      (.attributes.metrics[] | select(.key == "r_free")
        | .value, .software_name, .software_version)] | @tsv'
```

Output:

```text
dpdb_ube2dzua_m_001  Deposited       0.1894  REFMAC  5.8.0258
dpdb_ube2dzua_m_002  Multiconformer  0.2006  PHENIX  2.0_5824
dpdb_ube2dzua_m_004  Multiconformer  0.1949  Phenix  2.0_5824
dpdb_ube2dzua_m_003  Ensemble        0.1883  PHENIX  2.0_5824
```

The {term}`runs <run>` of all four models read the same {term}`reflection file <structure factors>`, `7c24-sf.cif`, with SHA-256 prefix `8b69b04a6c36`. The runs of `m_002`, `m_003` and `m_004` also share one program version, PHENIX 2.0_5824, so those three R-free values can be compared with each other. One check remains before publishing: the same {term}`file` does not prove the same {term}`test set <free set>`, so read the free-set flags in each refinement log.

The run of the {term}`deposited model` is the archived REFMAC 5.8.0258 refinement. The difference of 0.011 between `m_001` and `m_002` therefore mixes the model difference with the program difference.

[Tutorial: PDB ID to compared metrics](tutorial-pdb-to-metrics.md) reproduces this grouping in Python.

## Five conditions make two scores comparable

| Condition | Check in the records | Why the condition matters |
|---|---|---|
| Same experimental data | Same {term}`entry`, and the same {term}`L1` input {term}`checksum` on each {term}`run` | R factors and map correlations depend on the reflections used |
| Same {term}`R-free` {term}`test set <free set>` | Free-flag column of the input {term}`reflection file <structure factors>`; settings in the run log | R-free values can be compared only over the same held-out reflections ([Brünger 1992](https://doi.org/10.1038/355472a0)) |
| Same definition | {term}`Metric <metric>` `key`, and the `run_id` of computed values | Two {term}`RSCC` definitions are in use; see [What RSCC means](what-rscc-means.md) |
| Same program and version | `software_name`, `software_version` on each metric | Bulk-solvent, scaling and outlier handling differ between programs and versions |
| Same coverage | Chains and residues in each {term}`model`; `residue_data` | A model with fewer residues or waters is scored over a different atom set |

:::{note} Two conditions need the log
The test-set flags, refinement strategy and weights are not structured fields yet. Until they are, those details stay in the run `parameters` or the reports.
:::

## Missing scores are unranked, not poor

A {term}`model` with no value for a {term}`metric` is unranked for that metric. A missing value means the score is unavailable, never zero. This request finds the two 7C24 models that report no {term}`clashscore`:

```bash
curl -s -H 'Accept: application/vnd.api+json' \
    'https://dynamicpdb.com/api/v1/entries/dpdb_ube2dzua/models?limit=100' \
  | jq -r '.data[] | select([.attributes.metrics[].key] | index("clashscore") | not) | .id'
```

Output:

```text
dpdb_ube2dzua_m_004
dpdb_ube2dzua_m_003
```

To search the whole registry, use the `metric_missing` filter of `GET /v1/models`. For example, `metric_missing=clashscore` returns every model with no clashscore.

## Ensemble means and heterogeneity counts do not rank models

- **Ensemble geometry scores.** {term}`Clashscore <clashscore>` and {term}`MolProbity score` of an {term}`ensemble` are means over {term}`members <member>`, each member scored alone at {term}`occupancy` 1. Do not rank an Ensemble mean against the value of a single {term}`model`.
- **Ensemble fit scores.** R factors and whole-model {term}`RSCC` score all members together as one model. The value describes the ensemble, not any one member.
- **{term}`Heterogeneity <heterogeneity>` counts.** {term}`altloc fraction`, {term}`conformer count` and {term}`member count` describe how much heterogeneity a model represents. More {term}`conformers <conformer>` do not establish better fit or greater physical motion.
- **Context values.** {term}`Wilson B` and {term}`RMSF` describe the data or the spread of an ensemble. Neither is a quality ranking.

## The purple mark means best of these models, not good

On the website, a purple mark shows the best value among the {term}`models <model>` of one {term}`entry`. The best of several poor values is still poor.

The color scale behind each score is the same for every entry. The good and poor thresholds are listed in the [dictionary](#score-thresholds). The thresholds are display aids and do not adjust for {term}`resolution`, method or molecule size.

## Read more: provenance, RSCC and metric definitions

- How runs record programs and inputs: [Provenance](provenance.md)
- What {term}`RSCC` measures, and which definition a value uses: [What RSCC means](what-rscc-means.md)
- Every {term}`metric` with the defining dictionary item: [Dictionary](dictionary.md)

**Checked against:** main `895ad21`, Schema v0.4.0, API 1.3.0, production API on 2026-12-10.
