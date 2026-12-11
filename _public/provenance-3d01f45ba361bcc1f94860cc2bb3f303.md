---
title: Every computed model links to the runs, inputs and outputs that produced the model
short_title: Provenance
options:
  audiences: [biologist, computational, method-developer, contributor]
  tier: 2
  checked_against:
    main: 895ad21
    schema: 0.4.0
    api: 1.3.0
    date: 2026-12-10
---

```{include} _draft.md
```

A {term}`run` records one execution of one program: the program name, the version, the input {term}`files <file>` and the output files. Following the runs traces a {term}`model` back to the experimental data.

**Objective**

- Identify which fields a run record holds, and which fields are required.
- Understand how the API returns runs and the input and output links.
- Know what the records cannot show.

## Brief example: one run turns one reflection file into one model and one log

The {term}`run` behind {term}`model` `dpdb_ube2dzua_m_002` (PDB entry 7C24) reads one {term}`L1` {term}`reflection file <structure factors>` and writes two {term}`L2` {term}`files <file>`. This request lists those files, with the first 12 characters of the SHA-256 {term}`checksum` of each:

```bash
curl -s -H 'Accept: application/vnd.api+json' \
    'https://dynamicpdb.com/api/v1/entries/dpdb_ube2dzua/models/dpdb_ube2dzua_m_002/artifacts?limit=100' \
  | jq -r '.meta.relations[] as $r
      | (.data[] | select(.id == $r.artifact_id) | .attributes) as $a
      | (.meta.runs[] | select(.id == $r.run_id)) as $run
      | [$run.software_name, $run.software_version, $r.direction, $a.name, $a.checksum.sha256[0:12]] | @tsv'
```

Output:

```text
PHENIX  2.0_5824  input   7c24-sf.cif   8b69b04a6c36
PHENIX  2.0_5824  output  7c24_020.log  916fe4fea5fa
PHENIX  2.0_5824  output  7c24_020.pdb  35daf7a5f48b
```

## A run record names the software, the files and, where available, the command

| Field | Required | Content |
|---|---|---|
| `software_name` | Yes | Program name, such as `PHENIX`, `REFMAC` or `qFit` |
| `software_version` | Yes | Exact program version, such as `2.0_5824` |
| Input links | Yes, at least one | {term}`Files <file>` the {term}`run` read, with `direction: input` |
| Output links | Yes, at least one | Files the run wrote, with `direction: output` |
| `command` | Where available | The verbatim command line |
| `parameters` | Where available | Structured JSON parameters |
| `started_at`, `finished_at` | No | Execution times |

Every {term}`model` needs at least one run, with one exception. A {term}`deposited model` is an unchanged import from the PDB archive, so the {term}`PDB ID` serves as the provenance, and the model can have no run. Model building, refinement and later processing are separate runs, recorded in the order they happened.

When a submission names no program, the command-line client reads the name and version from PDBx/mmCIF [`_software`](https://mmcif.wwpdb.org/dictionaries/mmcif_pdbx_v50.dic/Categories/software.html) or the PDB `REMARK 3 PROGRAM` record of the coordinate file. The link from one execution to the input and output files is a Dynamic PDB extension, comparable to PDB-IHM [`_ihm_modeling_protocol`](https://mmcif.wwpdb.org/dictionaries/mmcif_ihm_ext.dic/Categories/ihm_modeling_protocol.html).

## The file list of a model returns the runs and links in `meta`

`GET /v1/entries/{entry_id}/models/{model_id}/artifacts` returns the {term}`files <file>` of the {term}`model` in `data`, and two arrays in `meta` on every page:

- `meta.runs[]`: each {term}`run` record of the {term}`model revision`.
- `meta.relations[]`: one row per link, with `run_id`, `artifact_id` and `direction` (`input` or `output`).

Join the two arrays on `run_id` and `artifact_id`, as the example above does. Entry-level files, such as a FASTA file, come from `GET /v1/entries/{entry_id}/artifacts`.

## Each metric names the software that produced the value

Every {term}`metric` records `software_name` and, where possible, `software_version`. The `run_id` shows where the value came from:

- **With a `run_id`:** a registry job computed the value. That {term}`run` holds the command, settings, input {term}`files <file>` and full report.
- **With no `run_id`:** the value came with the {term}`model` from the source, and may follow another definition.

For PDB entry 7C24, the {term}`deposited model` reports {term}`R-free` from `REFMAC 5.8.0258` and {term}`clashscore` from `wwPDB validation pipeline`. The three other models report every score from `PHENIX 2.0_5824`. Scores from different programs cannot be compared directly; see [Compare fairly](compare-fairly.md).

## Provenance records show what ran, not whether the result is correct

- **Shown:** which program and version produced each {term}`file` and score, which files went in and came out, and the exact bytes of every stored file.
- **Not shown as fields:** the {term}`R-free` test-set flags, the refinement strategy and the restraint weights. Those details sit in the {term}`run` `parameters`, the `command` or the output log. For the 7C24 run above, `command` is null and `parameters` is empty, so the log file is the only record of the settings.
- **Not a judgment:** a complete run record means the sources and the processing are documented, not that the {term}`model` is correct.

## Read more: record types, file checks and fair comparison

- How {term}`entries <entry>`, {term}`models <model>`, {term}`files <file>` and runs link: [Data organization](data-organization.md)
- Download a file and check the SHA-256: [Download and checksum](download-and-checksum.md)
- When scores of two models can be compared: [Compare fairly](compare-fairly.md)

**Checked against:** main `895ad21`, Schema v0.4.0, API 1.3.0, production API on 2026-12-10.
