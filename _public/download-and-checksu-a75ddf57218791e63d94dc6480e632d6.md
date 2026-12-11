---
title: Every downloaded file can be checked against the recorded SHA-256
short_title: Download and checksum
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

Each {term}`file` record carries a SHA-256 {term}`checksum` computed from the stored bytes. Comparing that checksum with your own copy proves the download is complete and unchanged. No account is needed.

**You'll learn**

- How to download and verify one {term}`file`.
- Which {term}`checksum` field to trust, and what each status means.
- How to download many files at once.

## Brief example: one file, one checksum, one `OK`

First, get the name, the {term}`checksum` and the download address of the coordinate {term}`file` of one {term}`model`:

```bash
curl -s -H 'Accept: application/vnd.api+json' \
    'https://dynamicpdb.com/api/v1/entries/dpdb_ube2dzua/models/dpdb_ube2dzua_m_002/artifacts?levels=L2&limit=100' \
  | jq -r '.data[] | select(.attributes.type == "model")
      | .attributes.name, .attributes.checksum.sha256, .attributes.uri'
```

Output:

```text
7c24_020.pdb
35daf7a5f48b4c4e3bc7cb418d08696378f0fc7f38fac2b80f3e44d541a54d16
https://files.dynamicpdb.com/6f40445b-9823-46bc-915f-ba2d5fbf476d/models/8d421598-0f3f-4979-be62-fa6f1284ed49/artifacts/e6ba985b-8e2e-4608-be72-aac80237d1a7/7c24_020.pdb
```

Then download the file and compare the checksum:

```bash
curl -fsSL \
    'https://files.dynamicpdb.com/6f40445b-9823-46bc-915f-ba2d5fbf476d/models/8d421598-0f3f-4979-be62-fa6f1284ed49/artifacts/e6ba985b-8e2e-4608-be72-aac80237d1a7/7c24_020.pdb' \
    -o 7c24_020.pdb
echo '35daf7a5f48b4c4e3bc7cb418d08696378f0fc7f38fac2b80f3e44d541a54d16  7c24_020.pdb' | shasum -a 256 -c
```

Output:

```text
7c24_020.pdb: OK
```

On Linux, `sha256sum -c` replaces `shasum -a 256 -c`.

## Use `checksum.sha256` to verify a download

A {term}`file` record has two SHA-256 fields. `sha256` is what the uploader declared, and `checksum.sha256` is computed from the bytes of the file. The checksum job, a background process, reads each file and fills in the `checksum` fields:

| Field | Set by | Meaning |
|---|---|---|
| `sha256` | The uploader | The value declared when the {term}`file` was added. Can be null, such as for a file linked from the PDB archive |
| `checksum.sha256` | The checksum job | The value computed from the bytes of the file. **Use this value to verify a download** |
| `checksum.status` | The checksum job | `verified`: the bytes match the declared value and size, or nothing was declared. `mismatch`: the bytes differ from the declared values. `pending`: not read yet. `failed`: the bytes could not be read |
| `checksum.copy_status` | The checksum job | `own_storage`: uploaded to registry storage. `copied`: an external file with a registry copy at `checksum.stored_uri`. `over_limit`: larger than 1 GiB, linked only. `mismatch`, `copy_failed`, `copy_off`: no copy kept, with the reason |

A SHA-256 value is 64 lowercase hexadecimal characters ([NIST FIPS 180-4](https://doi.org/10.6028/NIST.FIPS.180-4)). Two identical values prove that two files are identical. They do not show that two {term}`models <model>` were evaluated the same way.

## For a linked file, download the stored copy

The web address of a linked {term}`file` can later serve different bytes. The copy at `checksum.stored_uri` holds the exact bytes that were checked.

For example, the {term}`reflection file <structure factors>` of 7C24 is linked from RCSB. The uploader declared no {term}`checksum`, so `sha256` is null. The checksum job read the file, computed the checksum and stored a copy:

```bash
curl -s -H 'Accept: application/vnd.api+json' \
    'https://dynamicpdb.com/api/v1/entries/dpdb_ube2dzua/models/dpdb_ube2dzua_m_002/artifacts?levels=L1&limit=100' \
  | jq -c '.data[].attributes | {name, uri, sha256, status: .checksum.status,
      copy: .checksum.copy_status, computed: .checksum.sha256[0:12]}'
```

Output:

```text
{"name":"7c24-sf.cif","uri":"https://files.rcsb.org/download/7C24-sf.cif","sha256":null,"status":"verified","copy":"copied","computed":"8b69b04a6c36"}
```

## Download many files as one zip, or by script

1. Select {term}`models <model>` in [search results](https://dynamicpdb.com/browse) or on {term}`entry` pages.
2. Open the download panel, and choose which {term}`files <file>` to include (table below).
3. For up to 10 GB, download one zip. For more, use the script on the [Download](https://dynamicpdb.com/download) page, which downloads file by file with no size limit.

| Choice | Files included |
|---|---|
| `original_mmcif` | PDB archive mmCIF files |
| `modified_coordinates` | Registry model files |
| `all_files` | Every file of the selected models and entries |

The API does the same: save a {term}`selection` with `POST /v1/selections`, then request the zip with `POST /v1/downloads`. To preview the counts, sizes and missing files first, send `prepare: false`.

- **How long downloads last:** a zip is offered for 7 days. A selection is kept indefinitely, and always gives the {term}`file` versions saved with the selection.
- **Verification:** every included file is checked against the recorded SHA-256 while the zip is built. `archive_sha256` checks the finished zip.

## `manifest.tsv` says what each zip contains and how to reuse each file

The zip includes a `manifest.tsv` with one row per {term}`file`: the availability (`included`, `linked` or `unavailable`), the reason for any file left out, the SHA-256 and the {term}`reuse terms`. The header names the Schema and {term}`API versions <API version>`.

| Reuse terms | Applies to |
|---|---|
| `cc0` | PDB archive files and Prism {term}`models <model>`, under CC0 1.0 |
| `not_confirmed` | Files other people deposited, until the depositor confirms terms |
| `repository` | Files another repository holds, under the terms of that repository |

## Record IDs, digests and the retrieval date for reproducible work

An {term}`entry` or {term}`model` ID resolves to the active {term}`revision`, and a newer revision can replace the {term}`files <file>`. For a reproducible analysis, record the entry and model IDs, the SHA-256 of every file used, the retrieval date and the `Dynamic-PDB-API-Version` and `Dynamic-PDB-Schema-Version` response headers.

## Read more: provenance and record types

- How runs link input and output {term}`files <file>`: [Provenance](provenance.md)
- {term}`File type <file type>`, level and format: [Data organization](data-organization.md)
- {term}`Checksum <checksum>` and {term}`copy limit` definitions: [Dictionary](dictionary.md)

**Checked against:** main `895ad21`, Schema v0.4.0, API 1.3.0, production API on 2026-12-10.
