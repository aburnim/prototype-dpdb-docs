---
title: Many models of one experiment belong side by side
short_title: Purpose
audiences: [all]
tier: 1
checked_against:
  main: 60c261d
  schema: 0.3.0
  api: 1.2.0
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
$ curl -s -H 'Accept: application/vnd.api+json' \
    'https://dynamicpdb.com/api/v1/entries/dpdb_ube2dzua/models?limit=100' \
  | jq -r '.data[] | [.id, .attributes.metadata.model_type,
      (.attributes.metrics[] | select(.key == "r_free") | .value)] | @tsv'
dpdb_ube2dzua_m_001  Deposited       0.1894
dpdb_ube2dzua_m_002  Multiconformer  0.2006
dpdb_ube2dzua_m_004  Multiconformer  0.1949
dpdb_ube2dzua_m_003  Ensemble        0.1883
```

One experiment, four models, four R-free values. Lower R-free means a better fit only when the models were scored against the same data with comparable settings.

**You'll learn**

- Why one experiment can support more than one structural model.
- Why those models sit side by side instead of one being chosen.
- What each record holds so that you can judge each model yourself.

## One experiment supports many models

A crystal or a cryoEM sample holds many copies of a protein, each in a slightly different conformation, or shape. The data average over all of them. A single model (one set of atom positions) usually shows the most common conformation and leaves out the rest.

Modeling software can now capture more of what the data hold. Some programs place an amino acid's side chain in two positions, each an {term}`alternate conformation`. Others encode several complete copies of the molecule, as an {term}`ensemble`. A later group can also fit a new model to the original data, as a {term}`re-refinement`. Each PDB entry holds one deposited model, so these other models end up in papers, lab servers and supplementary files.

Models shared this way follow the FAIR principles: Findable, Accessible, Interoperable and Reusable ([Wilkinson et al., 2016](https://doi.org/10.1038/sdata.2016.18)). Each entry and model has a stable identifier and can be searched. Every public record is open through the API without an account. Coordinates stay in their original PDBx/mmCIF files, and terms follow the wwPDB dictionaries. Each file carries a checksum, a processing history and reuse terms.

The registry is federated, in the spirit of open science. A file can stay in the repository where the file was first shared, and the file location and checksum are recorded in the registry. As new models of the same data arrive, each sits next to the others for open comparison.

## Heterogeneity is the point

Differences between models are information about the molecule's {term}`heterogeneity`, not noise. Each experiment is one {term}`entry`. Every model fitted to that experiment's data is a {term}`model` of that entry. The model deposited in the PDB is one of these models. The deposited model serves as a reference for comparison and has no preferred status.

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

No model is ranked as right. Each record holds what you need to decide for yourself:

- The exact files, each with a SHA-256 {term}`checksum`.
- The {term}`processing level` of each file, from raw images (L0) to evaluations (L3).
- Every software {term}`run` that produced a model, with the software version, inputs and outputs.
- Each quality {term}`metric` reported for a model, and each metric that is missing.

:::{note}
A model is accepted when the model sources and processing are documented. Acceptance does not mean the model is correct, and acceptance does not mean wwPDB endorses the model. A missing score means the score is unavailable, not zero or poor.
:::

## The PDB was built for static structures

The Protein Data Bank (PDB) ushered in the era of static structure deposition and curation. Yet the molecules are anything but static. Both X-ray crystallography and cryo-electron microscopy (cryoEM) inherently contain signals from the millions of conformations sampled by a protein. Routinely collected structural datasets encode substantial information about protein conformational ensembles, yet researchers rarely model or use this information.

The PDB is structured as a one-to-one repository, pairing each experimental dataset with a single deposited model. Experimental data provide the ground truth, but any single model of those data is imperfect. As data processing and modeling algorithms multiply, comparing their outputs on the same data will be essential for algorithm development and data provenance.

The Dynamic PDB is a live database for continuous improvement in modeling heterogeneity in experimental structural biology data and for large-scale comparisons. Rather than releasing an imperfect model and never revisiting that model, we can reanalyze the data as algorithms improve. The same records give a transparent way to test new metrics for how models align with experimental data. We aim to build a searchable, queryable database of ensemble models and metrics. We are building Dynamic PDB as a federated database, enabling distributed data storage while maintaining a unified registry and evaluation framework.

The Dynamic PDB is a sandbox for developing the data representations, validation standards, and governance practices that ensemble models require. This effort is intended to integrate with the PDB, following the examples of PDB-IHM and EMDB. Our goal is to make this data as accessible and usable as possible for the community. The registry is built for biologists checking a conformation, computational users who need many models of one experiment, and method developers comparing their methods on the same data.

## Three more pages finish the overview

- What you can do with Dynamic PDB: [](what-you-can-do.md)
- What is in scope today: [](scope.md)
- How terms are defined: [](terms.md)

**Cite this:** pending. The citation for Dynamic PDB is not decided yet.

**Checked against:** main `60c261d`, Schema v0.3.0, API 1.2.0, 2026-12-10.
