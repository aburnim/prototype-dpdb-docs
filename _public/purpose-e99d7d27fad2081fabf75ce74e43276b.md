---
title: Many models of one experiment belong side by side
short_title: Purpose
options:
  audiences: [all]
  tier: 1
  checked_against:
    main: 895ad21
    schema: 0.4.0
    api: 1.3.0
    date: 2026-12-10
---

```{include} _draft.md
```

:::{epigraph}
Essentially, all models are wrong, but some are useful.

George E. P. Box, in Box and Draper (1987), *Empirical Model-Building and Response Surfaces*, p. 424
:::

The Dynamic PDB is a living, open registry for heterogeneity-aware structural biology: one experimental dataset can be compared to {term}`ensemble` {term}`models <model>`, where all models are deposited and versioned.

**You'll learn**

- Why one experiment supports more than one structural model.
- Why the models sit side by side, with none selected as correct.
- Which evidence is recorded for judging each model.

## Brief example: one dataset, four models, four R-free values

PDB entry 7C24 is one X-ray experiment. The {term}`entry` in the Dynamic PDB has four {term}`models <model>`: the {term}`deposited model`, two multiconformer models and an {term}`ensemble`. This request lists each model's type and {term}`R-free`:

```bash
curl -s -H 'Accept: application/vnd.api+json' \
    'https://dynamicpdb.com/api/v1/entries/dpdb_ube2dzua/models?limit=100' \
  | jq -r '.data[] | [.id, .attributes.metadata.model_type,
      (.attributes.metrics[] | select(.key == "r_free") | .value)] | @tsv'
```

Output:

```text
dpdb_ube2dzua_m_001  Deposited       0.1894
dpdb_ube2dzua_m_002  Multiconformer  0.2006
dpdb_ube2dzua_m_004  Multiconformer  0.1949
dpdb_ube2dzua_m_003  Ensemble        0.1883
```

A lower R-free indicates better agreement with held-out reflections, but only between models that share the same {term}`test set <free set>` and comparable refinement settings. These four values cannot all be ranked: the first comes from REFMAC and the other three from PHENIX. [Compare fairly](compare-fairly.md) explains which scores can be compared.

## One experiment supports many models

Diffraction data and cryoEM reconstructions are averages over every molecule in the sample and over the duration of the measurement. A single-conformer {term}`model` fits one coordinate set to that average, so the model represents the dominant conformation and omits minor states.

Three kinds of modeling represent more of the signal:

- **Multiconformer modeling** gives a residue or segment two or more positions. Each position is an {term}`alternate conformation` (`_atom_site.label_alt_id`) with a partial {term}`occupancy`.
- **Ensemble modeling** fits several complete copies of the system jointly to the data.
- **Re-refinement** fits a new model to previously deposited data with a newer or uniform protocol.

A PDB entry holds one {term}`deposited model`, so these additional models are scattered across publications, lab servers and supplementary {term}`files <file>`.

## One entry groups the models of one experiment

Differences between {term}`models <model>` that fit the same data equally well carry information about conformational and compositional {term}`heterogeneity`. Each experiment is one {term}`entry`, and every model fitted to the data of that experiment is a model of that entry. The PDB {term}`deposited model` is one of these models, with `purpose: Reference` and no preferred status.

```{mermaid}
flowchart TD
  E["Entry: one experiment<br/>(experimental data, L0 and L1)"]
  E --> D["Deposited PDB model"]
  E --> M["Multiconformer model"]
  E --> N["Ensemble model"]
  D --> DF["Files, runs, scores"]
  M --> MF["Files, runs, scores"]
  N --> NF["Files, runs, scores"]
```

## Each model carries evidence, and no model is ranked as correct

Each {term}`model` record holds the evidence for an independent assessment:

- The exact {term}`files <file>`, each with a SHA-256 {term}`checksum` ([Download and checksum](download-and-checksum.md)).
- The {term}`processing level` of each file, from source measurements ({term}`L0`) to evaluations ({term}`L3`) ([Data organization](data-organization.md)).
- Every software run that produced the model, with program version, inputs and outputs ([Provenance](provenance.md)).
- Each quality {term}`metric` reported for the model, with the producing software, and each metric that is missing.

:::{note} Accepted does not mean correct
A model is accepted when the sources and the processing of the model are documented. Acceptance is not a judgment that the model is correct, and not an endorsement by the wwPDB. A missing score means the score is unavailable, not zero or poor.
:::

## Records are FAIR, and storage is federated

Records follow the FAIR principles: Findable, Accessible, Interoperable and Reusable ([Wilkinson et al., 2016](https://doi.org/10.1038/sdata.2016.18)).

- **Findable.** Each {term}`entry` and {term}`model` has a stable identifier and is indexed for search.
- **Accessible.** Every public record is retrievable through a JSON:API interface without authentication.
- **Interoperable.** Coordinates stay in the original PDBx/mmCIF {term}`files <file>`, and field names follow the wwPDB dictionaries.
- **Reusable.** Each file carries a SHA-256 {term}`checksum`, a processing history and {term}`reuse terms`.

The registry is federated, in the spirit of open science. A file can remain in the repository of first publication, with the location and checksum recorded in the registry. Each new model of the same data is added to the same entry, next to the existing models, for open comparison.

## Background: the PDB was built for static structures

The Protein Data Bank (PDB) ushered in the era of static structure deposition and curation. Yet the molecules are anything but static. Both X-ray crystallography and cryo-electron microscopy (cryoEM) inherently contain signals from the millions of conformations sampled by a protein. Routinely collected structural datasets encode substantial information about protein conformational {term}`ensembles <ensemble>`, yet researchers rarely model or use this information.

The PDB is structured as a one-to-one repository, pairing each experimental dataset with a single {term}`deposited model`. Experimental data provide the ground truth, but any single {term}`model` of those data is imperfect. As data processing and modeling algorithms multiply, comparing their outputs on the same data will be essential for algorithm development and data provenance.

The Dynamic PDB is a live database for continuous improvement in modeling {term}`heterogeneity` in experimental structural biology data and for large-scale comparisons. Rather than releasing an imperfect model and never revisiting that model, we can reanalyze the data as algorithms improve. The same records give a transparent way to test new {term}`metrics <metric>` for how models align with experimental data.

We aim to build a searchable, queryable database of ensemble models and metrics. We are building Dynamic PDB as a federated database, enabling distributed data storage while maintaining a unified registry and evaluation framework.

The Dynamic PDB is a sandbox for developing the data representations, validation standards, and governance practices that ensemble models require. This effort is intended to integrate with the PDB, following the examples of PDB-IHM and EMDB.

Our goal is to make this data as accessible and usable as possible for the community. The registry is built for biologists checking a conformation, computational users who need many models of one experiment, and method developers comparing their methods on the same data.

## Read more: operations, scope and terms

- The operations available without an account: [What you can do](what-you-can-do.md)
- The methods, {term}`model types <model type>` and limits in scope today: [Scope](scope.md)
- How terms are defined: [Terms](terms.md)

**Cite this:** no registry publication exists to cite yet. Name the Dynamic PDB, and list the {term}`entry` and {term}`model` IDs, the SHA-256 of each {term}`file` used and the retrieval date. Also cite the publications and dataset DOIs of the depositors.

**Checked against:** main `895ad21`, Schema v0.4.0, API 1.3.0, production API on 2026-12-10.
