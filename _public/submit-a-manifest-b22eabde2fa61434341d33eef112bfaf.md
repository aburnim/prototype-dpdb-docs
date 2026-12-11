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

The `dynamic-pdb` command-line client builds a YAML manifest from a data folder, checks the manifest against the schema, and uploads each {term}`entry` as in-review {term}`revisions <revision>`.

:::{note} Submission needs permission
External submissions are closed. Only accounts with permission to submit can upload, and every upload creates revisions in review, not public records.
:::

## The CLI installs from dynamicpdb.com and authenticates through GitHub

```zsh
curl -fsSL https://dynamicpdb.com/install.sh | bash   # install a release build
dynamic-pdb update                                    # update in place
dynamic-pdb login                                     # store a token after GitHub device authorization
```

The configuration file is `$XDG_DATA_HOME/dynamic-pdb/config.toml`, or `~/.local/share/dynamic-pdb/config.toml` when `XDG_DATA_HOME` is unset. `dynamic-pdb logout` clears the stored token.

## Brief example: two commands from data folder to in-review revisions

```zsh
dynamic-pdb upload manifest init ./qfit-results \
  --out ./qfit-results/dynamic-pdb.manifest.yaml    # write the plan
dynamic-pdb upload start ./qfit-results/dynamic-pdb.manifest.yaml
```

`manifest init` prints a summary, such as `PDB IDs: 2` and `Local files: 9`. `upload start` prints the counts uploaded, such as `Uploaded 1 entries, 3 models, 7 artifacts.`, and writes an {term}`upload state file` next to the manifest.

**You'll learn**

- Which fields a manifest needs for each {term}`model`.
- How a computed model declares the {term}`run` that produced the model.
- How the CLI and the API report errors, and how to resume an upload.

## Each model in the manifest names a type, a purpose, files and metrics

`manifest init` scans the folder, nested folders and zip archives for coordinate {term}`files <file>` (`.pdb`, `.ent`, `.cif`, `.mmcif`), logs (`.log`) and {term}`structure factors` (`.mtz`, structure-factor `.cif`), and groups the files by {term}`PDB ID`. A file without a PDB ID match is left out of the plan. `--include-rcsb-model` adds the deposited PDB {term}`model` as the first model of each {term}`entry`.

Edit the fields the CLI cannot infer. This model entry adds a {term}`re-refined model` with one local coordinate file, one log, the archive reflection file, and two {term}`metrics <metric>` read from the coordinate header:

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

`{{ pdb_id }}` is template syntax that the CLI fills for each entry. Each metric holds a list of extractions, tried in order until one finds a value. Sources can be local files, paths inside a zip (`archive.zip#path/in/archive`), RCSB resources (`rcsb.resource: entry`) or RCSB files (`rcsb.file`). Tables use `extract.csv` or `extract.tsv`. `filter.include` and `filter.skip` limit the upload to listed PDB IDs.

## Every computed model declares a run with software, inputs and outputs

Every {term}`model` that is not `model_type: Deposited` counts as computed and needs a {term}`run`: the program name and version, at least one input {term}`file` and at least one output file. By default, the CLI reads the program from `REMARK 3 PROGRAM` (PDB format) or `_software` and `_computing` (mmCIF). Coordinate and log files become outputs. Reflection and map files (`mtz`, `structure_factors_cif`, `map`, `ccp4`, `mrc`) become inputs. A `run` block overrides any default:

```yaml
    run:
      software_name: qFit
      software_version: "2024.1"    # example value from cli/README.md; use the version qFit reports
      inputs: [starting_model, structure_factors_1]
      outputs: [coordinates]
```

A {term}`metric` read from another file names the producing program with `software` on the extraction, such as `software: { name: MolProbity, version: 4.5.2 }`. See [](provenance.md) for the run record.

## Errors are listed in full before anything is saved

The CLI and the API both report every broken rule at once.

| Stage | Check | Result on failure |
|---|---|---|
| Before reading data {term}`files <file>` | {term}`Metric <metric>` keys, `level`, `type`, `model_type`, `purpose` against the closed vocabularies | The CLI stops and lists every problem |
| After reading the files of one {term}`entry` | Run, method and file rules for that entry | Nothing of that entry is uploaded; fix the manifest and run `upload start` again |
| At the API | Schema v0.4.0 rules | HTTP `422`, nothing saved. Each error has a `source.pointer`, such as `/model/runs/0/software_version` |

API error codes:

- `UNKNOWN_FIELD`: a key the request does not define, such as `/entry/colour`. Keys are case-sensitive. Free-form data goes in `extensions`, inside the `metadata` of a {term}`model`, file or run.
- `RESERVED_KEY`: a key that starts with `__`.
- `CONSTRAINT_VIOLATION`: a database check refused a value. The error names the check and has no `source.pointer`.
- HTTP `409`: an active entry already holds the {term}`PDB ID`, or the request resends the ID of a stored file, run or metric.

## The upload state file makes an interrupted upload resumable

`upload start` appends events to `dynamic-pdb.manifest.upload.jsonl` next to the manifest:

```json
{"event":"entry_uploading","pdb_id":"1YJO","at":"2026-08-10T12:00:00Z"}
{"event":"entry_completed","pdb_id":"1YJO","entry_id":"...","model_ids":["..."],"artifact_ids":["..."],"run_ids":["..."],"metric_ids":["..."],"at":"2026-08-10T12:03:00Z"}
```

A restart skips completed {term}`entries <entry>`. An entry left at `entry_uploading` with no `entry_completed` stops the next upload until the entry is fixed and the line is removed from the state file.

## In-review revisions become public after a second review

`POST /v1/entries` creates the {term}`entry`, an in-review {term}`entry revision` and one in-review {term}`model revision` per {term}`model`. Publishing a {term}`revision` on production needs a second reviewer. Values that match the PDB archive for the named {term}`PDB ID` are recorded with source `rcsb`, and the weekly archive sync keeps those values current. Every other value is recorded as the depositor's.

## Read more: provenance, record types and fair comparison

- What a {term}`run` record holds: [](provenance.md)
- {term}`Entries <entry>`, {term}`models <model>`, {term}`files <file>` and levels: [](data-organization.md)
- Allowed values for every field: [](dictionary.md)

**Checked against:** main `895ad21` (`cli/README.md`, `backend/api/openapi.yaml`), Schema v0.4.0, API 1.3.0, 2026-12-10.
