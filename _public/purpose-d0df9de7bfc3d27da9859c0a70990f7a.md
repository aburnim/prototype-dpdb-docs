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

The Dynamic PDB is a living, open registry for heterogeneity-aware structural biology: one experimental dataset can be compared to ensemble models, where all models are deposited and versioned.

## Brief example: one dataset, four models, four R-free values

PDB entry 7C24 is one X-ray experiment. The entry in the Dynamic PDB has four models: the deposited model, two multiconformer models and an ensemble. This request lists each model's type and R-free:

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

One experiment, four models, four R-free values. A lower R-free indicates better agreement with held-out reflections only when the models share the same test set and comparable refinement settings. Here the deposited value comes from REFMAC and the other three from PHENIX ([](compare-fairly.md)).

**You'll learn**

- Why one experimental dataset supports more than one structural model.
- Why those models sit side by side as peers instead of one being selected.
- Which records (files, runs, metrics) let a reader evaluate each model.

## One experiment supports many models

Diffraction data and cryoEM reconstructions are averages over every molecule in the sample and over the duration of the measurement. A single-conformer model fits one coordinate set to that average, so the model represents the dominant conformation and omits minor states.

Current modeling methods represent more of the signal. Multiconformer methods assign partial occupancies to two or more positions of a residue or segment, each an {term}`alternate conformation` (`_atom_site.label_alt_id`). Ensemble methods fit several complete copies of the system jointly to the data, as one {term}`ensemble`. A {term}`re-refinement` fits a new model to previously deposited data with a newer or uniform protocol. A PDB entry holds one deposited model, so these additional models are distributed through publications, lab servers and supplementary files.

Records follow the FAIR principles: Findable, Accessible, Interoperable and Reusable ([Wilkinson et al., 2016](https://doi.org/10.1038/sdata.2016.18)). Each entry and model has a stable identifier and is indexed for search. Every public record is retrievable through a JSON:API interface without authentication. Coordinates stay in the original PDBx/mmCIF files, and field names follow the wwPDB dictionaries. Each file carries a SHA-256 checksum, a processing history and reuse terms.

The registry is federated, in the spirit of open science. A file can remain in the repository of first publication, with the location and checksum recorded in the registry. Each new model of the same data is added to the same entry, next to the existing models, for open comparison.

## Heterogeneity is the point

Differences between models that fit the same data equally well carry information about conformational and compositional {term}`heterogeneity`. Each experiment is one {term}`entry`. Every model fitted to the data of that experiment is a {term}`model` of that entry. The PDB deposited model is one of these models, with `purpose: Reference` and no preferred status.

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

## Each model shows associated evidence but no model is "the one"

No model is ranked as correct. Each model record holds the evidence for an independent assessment:

- The exact files, each with a SHA-256 {term}`checksum` ([](download-and-checksum.md)).
- The {term}`processing level` of each file, from source measurements (L0) to evaluations (L3) ([](data-organization.md)).
- Every software {term}`run` that produced the model, with program version, inputs and outputs ([](provenance.md)).
- Each quality {term}`metric` reported for the model, with the producing software, and each metric that is missing.

:::{note}
A model is accepted when the model sources and processing are documented. Acceptance does not mean the model is correct, and acceptance does not mean wwPDB endorses the model. A missing score means the score is unavailable, not zero or poor.
:::

## The PDB was built for static structures

The Protein Data Bank (PDB) ushered in the era of static structure deposition and curation. Yet the molecules are anything but static. Both X-ray crystallography and cryo-electron microscopy (cryoEM) inherently contain signals from the millions of conformations sampled by a protein. Routinely collected structural datasets encode substantial information about protein conformational ensembles, yet researchers rarely model or use this information.

The PDB is structured as a one-to-one repository, pairing each experimental dataset with a single deposited model. Experimental data provide the ground truth, but any single model of those data is imperfect. As data processing and modeling algorithms multiply, comparing their outputs on the same data will be essential for algorithm development and data provenance.

The Dynamic PDB is a live database for continuous improvement in modeling heterogeneity in experimental structural biology data and for large-scale comparisons. Rather than releasing an imperfect model and never revisiting that model, we can reanalyze the data as algorithms improve. The same records give a transparent way to test new metrics for how models align with experimental data. We aim to build a searchable, queryable database of ensemble models and metrics. We are building Dynamic PDB as a federated database, enabling distributed data storage while maintaining a unified registry and evaluation framework.

The Dynamic PDB is a sandbox for developing the data representations, validation standards, and governance practices that ensemble models require. This effort is intended to integrate with the PDB, following the examples of PDB-IHM and EMDB. Our goal is to make this data as accessible and usable as possible for the community. The registry is built for biologists checking a conformation, computational users who need many models of one experiment, and method developers comparing their methods on the same data.

## Three more pages finish the overview

- Operations available without an account: [](what-you-can-do.md)
- Methods, model types and limits in scope today: [](scope.md)
- How terms are defined: [](terms.md)

**Cite this:** name the Dynamic PDB, list the entry and model IDs, the SHA-256 of each file used and the retrieval date, and cite the publications and dataset DOIs of the depositors. No registry publication exists to cite yet.

**Checked against:** main `895ad21`, Schema v0.4.0, API 1.3.0, production API on 2026-12-10.
