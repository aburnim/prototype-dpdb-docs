---
title: A manifest states every entry, model, file and run before any upload
short_title: Submit a manifest
options:
  audiences: [method-developer, contributor]
  tier: 3
  checked_against:
    main: 895ad21
    schema: 0.4.0
    api: 1.3.0
    date: 2026-12-10
---

```{include} _draft.md
```

To submit {term}`models <model>`, you describe them in one YAML {term}`file`, the manifest. The `dynamic-pdb` command-line client (CLI) drafts the manifest from a data folder, checks the manifest against the schema, and uploads the {term}`entries <entry>` for review.

:::{note} Submission needs permission
External submissions are closed. Only accounts with permission to submit can upload, and every upload creates {term}`revisions <revision>` in review, not public records.
:::

**You'll learn**

- How to go from a data folder to an upload in five steps.
- Which fields each model needs, and how a computed model declares the {term}`run` that produced the model.
- How to read the errors, and how to resume an upload.

**You need:** an account with permission to submit, and a folder of coordinate files that can be matched to {term}`PDB IDs <PDB ID>`.

## Brief example: two commands from data folder to in-review revisions

```bash
dynamic-pdb upload manifest init ./qfit-results \
  --out ./qfit-results/dynamic-pdb.manifest.yaml    # write the plan
dynamic-pdb upload start ./qfit-results/dynamic-pdb.manifest.yaml
```

The first command writes the manifest (step 2), and the second uploads the {term}`entries <entry>` (step 5). Between the two, you edit the manifest (steps 3 and 4).

## Step 1: install the CLI and log in

```bash
curl -fsSL https://dynamicpdb.com/install.sh | bash   # install a release build
dynamic-pdb update                                    # update in place
dynamic-pdb login                                     # store a token after GitHub device authorization
```

The configuration file is `$XDG_DATA_HOME/dynamic-pdb/config.toml`, or `~/.local/share/dynamic-pdb/config.toml` when `XDG_DATA_HOME` is unset. `dynamic-pdb logout` clears the stored token.

## Step 2: draft the manifest from the data folder

`dynamic-pdb upload manifest init` scans the folder, nested folders and zip archives, and groups the {term}`files <file>` by {term}`PDB ID`:

| Files found | Extensions |
|---|---|
| Coordinates | `.pdb`, `.ent`, `.cif`, `.mmcif` |
| Logs | `.log` |
| {term}`Structure factors <structure factors>` | `.mtz`, structure-factor `.cif` |

A file without a PDB ID match is left out. Add `--include-rcsb-model` to include the deposited PDB {term}`model` as the first model of each {term}`entry`.

The command prints a summary, such as `PDB IDs: 2` and `Local files: 9`.

## Step 3: edit the fields the CLI cannot infer

Each {term}`model` names a type, a purpose, {term}`files <file>` and {term}`metrics <metric>`. This model {term}`entry` adds a {term}`re-refined model` with one local coordinate file, one log, the archive {term}`reflection file <structure factors>`, and two metrics read from the coordinate header:

```yaml
models:
  - id: model_2
    title: Rerefined model
    model_type: Single Conformer      # Single Conformer | Multiconformer | Ensemble | Deposited
    purpose: Refinement               # Model Building | Refinement | Reference
    artifacts:
      - id: coordinates
        source: { files: ["Rerefined/final_model/{{ pdb_id }}_020.pdb"] }
        level: L2
      - id: log_1
        source: { files: ["Rerefined/final_model/{{ pdb_id }}_020.log"] }
        level: L2
      - id: structure_factors_1
        source: { rcsb: { pdb_id: "{{ pdb_id }}", file: "{{ pdb_id }}-sf.cif" } }
        level: L1
    metrics:
      r_free:
        - source: { artifact: coordinates }
          extract: { pdb: { field: REMARK 3 FREE R VALUE } }
      r_work:
        - source: { artifact: coordinates }
          extract: { pdb: { field: REMARK 3 R VALUE WORKING SET } }
```

- **`{{ pdb_id }}`:** template syntax that the CLI fills for each entry.
- **`source`:** a local file, a path inside a zip (`archive.zip#path/in/archive`), an RCSB resource (`rcsb.resource: entry`) or an RCSB file (`rcsb.file`).
- **`metrics`:** a list of places to look for each value, tried in order until one works. To read a table, use `extract.csv` or `extract.tsv`.
- **`filter.include` and `filter.skip`:** limit the upload to listed {term}`PDB IDs <PDB ID>`.

## Step 4: declare a run for every computed model

Every {term}`model` that is not `model_type: Deposited` counts as computed and needs a {term}`run`: the program name and version, at least one input {term}`file` and at least one output file. See [Provenance](provenance.md) for the run record.

By default, the CLI fills in the run:

- **Program:** read from `REMARK 3 PROGRAM` (PDB format) or `_software` and `_computing` (mmCIF).
- **Inputs:** reflection and map files (`mtz`, `structure_factors_cif`, `map`, `ccp4`, `mrc`).
- **Outputs:** coordinate and log files.

Add a `run` block to override any default:

```yaml
    run:
      software_name: qFit
      software_version: "2024.1"    # example value from cli/README.md; use the version qFit reports
      inputs: [starting_model, structure_factors_1]
      outputs: [coordinates]
```

When a {term}`metric` is read from another file, name the program that produced the value with `software`, such as `software: { name: MolProbity, version: 4.5.2 }`.

## Step 5: upload, and check the counts

`dynamic-pdb upload start` prints the counts uploaded, such as `Uploaded 1 entries, 3 models, 7 artifacts.`

The upload is now in review, not public. Each {term}`entry` has one in-review {term}`entry revision`, and one in-review {term}`model revision` per {term}`model`. Through the API, `POST /v1/entries` creates the same records. Publishing a {term}`revision` on production needs a second reviewer.

Values that match the PDB archive for the named {term}`PDB ID` are recorded with source `rcsb`, and the weekly archive sync keeps those values current. Every other value is recorded as the depositor's.

## To resume an interrupted upload, run `upload start` again

The command skips {term}`entries <entry>` already uploaded. Progress is kept in an {term}`upload state file`, `dynamic-pdb.manifest.upload.jsonl`, next to the manifest:

```json
{"event":"entry_uploading","pdb_id":"1YJO","at":"2026-08-10T12:00:00Z"}
{"event":"entry_completed","pdb_id":"1YJO","entry_id":"...","model_ids":["..."],"artifact_ids":["..."],"run_ids":["..."],"metric_ids":["..."],"at":"2026-08-10T12:03:00Z"}
```

An entry with `entry_uploading` but no `entry_completed` stops the next upload. Fix that entry, then remove the line from the state file.

## Errors are listed in full before anything is saved

The CLI and the API both report every broken rule at once.

| Stage | Check | Result on failure |
|---|---|---|
| Before reading data {term}`files <file>` | {term}`Metric <metric>` keys, `level`, `type`, `model_type`, `purpose` against the allowed values | The CLI stops and lists every problem |
| After reading the files of one {term}`entry` | Run, method and file rules for that entry | Nothing of that entry is uploaded; fix the manifest and run `upload start` again |
| At the API | Schema v0.4.0 rules | HTTP `422`, nothing saved. Each error has a `source.pointer`, such as `/model/runs/0/software_version` |

| API error | Meaning |
|---|---|
| `UNKNOWN_FIELD` | The request has a key that is not defined, such as `/entry/colour`. Keys are case-sensitive. Free-form data goes in `extensions`, inside the `metadata` of a {term}`model`, file or run |
| `RESERVED_KEY` | A key starts with `__` |
| `CONSTRAINT_VIOLATION` | A database check refused a value. The error names the check and has no `source.pointer` |
| HTTP `409` | An active entry already holds the {term}`PDB ID`, or the request resends the ID of a stored file, run or metric |

## Read more: provenance, record types and allowed values

- What a {term}`run` record holds: [Provenance](provenance.md)
- {term}`Entries <entry>`, {term}`models <model>`, {term}`files <file>` and levels: [Data organization](data-organization.md)
- Allowed values for every field: [Dictionary](dictionary.md)

**Checked against:** main `895ad21` (`cli/README.md`, `backend/api/openapi.yaml`), Schema v0.4.0, API 1.3.0, 2026-12-10.
