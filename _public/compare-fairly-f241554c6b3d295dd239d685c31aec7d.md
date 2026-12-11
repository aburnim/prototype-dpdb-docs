---
title: Scores compare fairly only across matched data, programs and settings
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

Two scores of the same {term}`metric` compare only when both models were evaluated against the same experimental data, with the same definition and compatible program settings.

## Brief example: four R-free values from two programs

The four models of PDB entry 7C24 report R-free values that span 0.0123 (0.1883 to 0.2006). The deposited value comes from REFMAC, and the other three values come from PHENIX:

```bash
$ curl -s -H 'Accept: application/vnd.api+json' \
    'https://dynamicpdb.com/api/v1/entries/dpdb_ube2dzua/models?limit=100' \
  | jq -r '.data[] | [.id, .attributes.metadata.model_type,
      (.attributes.metrics[] | select(.key == "r_free")
        | .value, .software_name, .software_version)] | @tsv'
dpdb_ube2dzua_m_001  Deposited       0.1894  REFMAC  5.8.0258
dpdb_ube2dzua_m_002  Multiconformer  0.2006  PHENIX  2.0_5824
dpdb_ube2dzua_m_004  Multiconformer  0.1949  Phenix  2.0_5824
dpdb_ube2dzua_m_003  Ensemble        0.1883  PHENIX  2.0_5824
```

The runs of models `m_002`, `m_003` and `m_004` all read the same reflection file, `7c24-sf.cif`, with SHA-256 prefix `8b69b04a6c36`. Those three R-free values share one input file and one program version. The deposited value was computed by a different program, so a difference of 0.011 between `m_001` and `m_002` mixes the model difference with the program difference.

**You'll learn**

- Which five conditions make two scores comparable.
- How to check each condition from the records.
- Which values are never quality rankings.

## Five conditions make two scores comparable

| Condition | Check in the records | Why the condition matters |
|---|---|---|
| Same experimental data | Same {term}`entry`, and the same L1 input checksum on each run | R factors and map correlations depend on the reflections used |
| Same R-free test set | Free-flag column of the input reflection file; settings in the run log | R-free compares only over the same held-out reflections ([Brünger 1992](https://doi.org/10.1038/355472a0)) |
| Same definition | Metric `key`, and the `run_id` of computed values | Two RSCC definitions are in use; see [](what-rscc-means.md) |
| Same program and version | `software_name`, `software_version` on each metric | Bulk-solvent, scaling and outlier handling differ between programs and versions |
| Same coverage | Chains and residues in each model; `residue_data` | A model with fewer residues or waters is scored over a different atom set |

The test-set flags, refinement strategy and weights are not structured fields yet. The schema states that those details stay in run `parameters` or reports until structured fields are specified.

## Missing scores are unranked, not poor

A model with no value for a metric is unranked for that metric. A missing value means the score is unavailable, never zero. Two of the four 7C24 models report no clashscore:

```bash
$ curl -s -H 'Accept: application/vnd.api+json' \
    'https://dynamicpdb.com/api/v1/entries/dpdb_ube2dzua/models?limit=100' \
  | jq -r '.data[] | select([.attributes.metrics[].key] | index("clashscore") | not) | .id'
dpdb_ube2dzua_m_004
dpdb_ube2dzua_m_003
```

Across the whole registry, the `metric_missing` filter of `GET /v1/models` returns every model that lacks at least one of the named metrics, for example `metric_missing=clashscore`.

## Ensemble means and heterogeneity counts are not single-model rankings

- **Ensemble geometry scores.** Clashscore and MolProbity score of an {term}`ensemble` are means over members, each member scored alone at occupancy 1. Do not rank an Ensemble mean against the value of a single model.
- **Ensemble fit scores.** R factors and whole-model RSCC score all members together as one model. The value describes the ensemble, not any one member.
- **Heterogeneity counts.** {term}`altloc fraction`, {term}`conformer count` and {term}`member count` describe how much heterogeneity a model represents. More conformers do not establish better fit or greater physical motion.
- **Context values.** Wilson B and RMSF describe the data or the spread of an ensemble. Neither is a quality ranking.

## The website marks the best value among models, not a good value

The website shows each score on one fixed scale for every entry, and a purple mark on the best value among the models of the entry. The thresholds are display aids and do not adjust for resolution, method or molecule size:

| Metric | Good | Poor |
|---|---|---|
| R-work, R-free | below 0.25 | 0.30 and above |
| RSCC | 0.90 and above | below 0.80 |
| Clashscore | below 10 | 20 and above |
| MolProbity score | below 2 | 3 and above |

Best among the models of one entry is not the same as good.

## Read more: provenance, RSCC and metric definitions

- How runs record programs and inputs: [](provenance.md)
- What RSCC measures, and which definition a value uses: [](what-rscc-means.md)
- Every metric with the defining dictionary item: [](dictionary.md)

**Checked against:** main `895ad21`, Schema v0.4.0, API 1.3.0, production API on 2026-12-10.
