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

One {term}`PDB ID` belongs to one {term}`entry`. A search by PDB ID returns that entry, and names the {term}`model` that carries the ID.

**You'll learn**

- How to search by PDB ID, by text, by score and by sequence.
- Which model a PDB ID names when one entry holds several PDB depositions.

## Brief example: 7C24 leads to one entry and one model

This request returns the {term}`entry` ID, the {term}`PDB ID`, the matching {term}`model`, the method and the {term}`resolution` (Å):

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

So PDB entry 7C24 is entry `dpdb_ube2dzua`, and model `m_001` is the {term}`deposited model`. On the website, the same search is [dynamicpdb.com/browse?query=7C24](https://dynamicpdb.com/browse?query=7C24). No account is needed.

## Entry search matches an exact PDB ID or any text

`GET /v1/entries` takes three search parameters:

| Parameter | Matches | Notes |
|---|---|---|
| `pdb_id` | `external_refs.pdb` of the {term}`entry` or of any active {term}`model` of the entry | Exact, case-insensitive. Repeat the parameter for up to 100 IDs: `?pdb_id=7C24&pdb_id=5Z3D` |
| `query` | Text across entries, models, {term}`files <file>` and file metadata | Up to 256 characters. When the whole text equals the {term}`PDB ID` of an active model, the result names that model in `matched_models` |
| `include_obsolete` | Entries the PDB removed (`obsolete`, `withdrawn`, `removed`, `transferred`) | Default `false`. An entry named by PDB ID is returned either way |

Each response is a JSON:API document and holds at most 100 records. To read a longer list, follow `links.next` until a response has no `links`.

## A re-refinement filed under an older entry still matches the newer PDB ID

A {term}`re-refinement` can be deposited in the PDB under a new {term}`PDB ID`. To keep every {term}`model` of one dataset in one {term}`entry`, the re-refinement becomes a model of the entry that holds the original data. A search for either PDB ID returns that same entry, and `matched_models` names the model with the ID you searched for.

## Model search filters by PDB ID, model type and score

`GET /v1/models` returns one row per {term}`model`, across all active {term}`entries <entry>`. Filters can be combined:

| To filter by | Use |
|---|---|
| Experiment | `method`, `resolution_min`, `resolution_max` |
| Protein or compound | `uniprot`, `ligand_or_cofactor` |
| Kind of model | `model_type`, `purpose`, `residue_conformers_min` |
| Score | Ranges such as `r_free_max` and `rscc_min`, or `metric_missing` for models without a score |
| {term}`PDB ID` of the model itself | `pdb_id` |

The model filter `pdb_id` finds only models deposited in the PDB: a {term}`deposited model`, or a {term}`re-refinement` deposited under a new PDB ID. Computed models carry no {term}`PDB ID` and never match.

## Sequence search lists related entries

`GET /v1/entries/{entry_id}/similar-entries` lists {term}`entries <entry>` whose polymer sequences align to the sequences of the source entry. Each match names the tool (MMseqs2; [Steinegger and Söding 2017](https://doi.org/10.1038/nbt.3988)) and the alignment statistics: fractional identity (`fident`), query coverage (`qcov`), target coverage (`tcov`) and E-value (`evalue`). This request lists the first three matches for 7C24:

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

:::{important} The same sequence does not mean the same conditions
7C24 and 7C27 share one sequence, but the titles name different conditions: "Glycosidase F290Y at pH8.0" and "Glycosidase F290Y at pH4.5". Check the crystal and collection metadata of each entry before treating two matches as one state.
:::

## Read more: models of the entry and fair comparison

- How {term}`entries <entry>`, {term}`models <model>` and {term}`files <file>` link: [Data organization](data-organization.md)
- When scores of two models can be compared: [Compare fairly](compare-fairly.md)
- Download the files of the entry: [Download and checksum](download-and-checksum.md)

**Checked against:** main `895ad21`, Schema v0.4.0, API 1.3.0, production API on 2026-12-10.
