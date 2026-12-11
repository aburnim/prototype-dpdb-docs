---
title: A PDB ID resolves to one entry and names the matching model
short_title: Find an entry by PDB ID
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

One {term}`PDB ID` belongs to one {term}`entry`. A request by PDB ID returns that entry and names the {term}`model` whose own PDB ID matched.

## Brief example: 7C24 resolves to `dpdb_ube2dzua` and the deposited model

```bash
curl -s -H 'Accept: application/vnd.api+json' \
    'https://dynamicpdb.com/api/v1/entries?pdb_id=7C24' \
  | jq -r '.data[] | [.id, .attributes.external_refs.pdb,
      (.attributes.matched_models | map(.model_id) | join(",")),
      .attributes.method, .attributes.resolution] | @tsv'
```

Output:

```text
dpdb_ube2dzua  7C24  dpdb_ube2dzua_m_001  X-ray crystallography  1.71
```

On the website, the same search is [dynamicpdb.com/browse?query=7C24](https://dynamicpdb.com/browse?query=7C24). No account is needed.

**You'll learn**

- Which API parameter matches a {term}`PDB ID` exactly, and which parameter runs a text search.
- How an {term}`entry` that holds several PDB depositions reports the matching {term}`model`.
- How to list entries with related sequences.

## Three parameters of `GET /v1/entries` cover exact, text and obsolete matches

| Parameter | Matches | Notes |
|---|---|---|
| `pdb_id` | `external_refs.pdb` of the {term}`entry` or of any active {term}`model` of the entry | Exact, case-insensitive. Repeat the parameter for up to 100 IDs: `?pdb_id=7C24&pdb_id=5Z3D` |
| `query` | Text across entries, models, {term}`files <file>` and file metadata | Up to 256 characters. When the whole text equals the {term}`PDB ID` of an active model, the result names that model in `matched_models` |
| `include_obsolete` | Entries the PDB removed (`obsolete`, `withdrawn`, `removed`, `transferred`) | Default `false`. An entry named by PDB ID is returned either way |

Responses are JSON:API documents (`Accept: application/vnd.api+json`). List endpoints return at most 100 records per request. Follow `links.next` until a response has no `links`.

## A re-refinement filed under an older entry still matches the newer PDB ID

A {term}`re-refinement` deposited in the PDB under a new {term}`PDB ID` is a {term}`model` of the {term}`entry` that holds the original experimental data, not a new entry. A request for either PDB ID returns the same entry, and `matched_models` names the model with the requested ID. This rule keeps every model of one dataset in one entry.

## Model search filters by PDB ID, model type and score

`GET /v1/models` returns one row per {term}`model` across all active {term}`entries <entry>`, with entry filters and model filters combined. The model filter `pdb_id` matches only the {term}`PDB ID` of the model itself: a {term}`deposited model`, or a {term}`re-refinement` filed under the entry of the experimental data. Computed models carry no PDB ID and never match that filter. Other filters include `method`, `resolution_min` and `resolution_max`, `uniprot`, `model_type`, `purpose`, `ligand_or_cofactor`, `residue_conformers_min`, {term}`metric` ranges such as `r_free_max` and `rscc_min`, and `metric_missing`.

## Sequence similarity lists related entries with MMseqs2 statistics

`GET /v1/entries/{entry_id}/similar-entries` lists {term}`entries <entry>` whose polymer sequences align to the sequences of the source entry. Each match names the tool (`mmseqs2`; [Steinegger and Söding 2017](https://doi.org/10.1038/nbt.3988)) and the alignment statistics, including fractional identity (`fident`), query coverage (`qcov`), target coverage (`tcov`) and E-value (`evalue`):

```bash
curl -s -H 'Accept: application/vnd.api+json' \
    'https://dynamicpdb.com/api/v1/entries/dpdb_ube2dzua/similar-entries?limit=3' \
  | jq -r '.data[] | .attributes as $s | $s.matches[0].metadata as $m
      | [$s.entry.id, $s.entry.external_refs.pdb, $m.fident, $m.qcov, $m.evalue] | @tsv'
```

Output:

```text
dpdb_cwl0tn59  5Z3D  1      1  1.059E-283
dpdb_uskf5h34  7C27  1      1  1.059E-283
dpdb_1ognmbqb  5Z3A  0.997  1  3.734E-283
```

Identical sequence does not imply identical experimental conditions. 7C24 and 7C27 share one sequence, but the entry titles name different conditions: "Glycosidase F290Y at pH8.0" and "Glycosidase F290Y at pH4.5". Check the crystal and collection metadata of each entry before treating two matches as one state.

## Read more: models of the entry and fair comparison

- How {term}`entries <entry>`, {term}`models <model>` and {term}`files <file>` link: [](data-organization.md)
- When scores of two models compare: [](compare-fairly.md)
- Download the files of the entry: [](download-and-checksum.md)

**Checked against:** main `895ad21`, Schema v0.4.0, API 1.3.0, production API on 2026-12-10.
