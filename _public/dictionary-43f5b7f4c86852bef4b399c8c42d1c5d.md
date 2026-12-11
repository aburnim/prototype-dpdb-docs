---
title: Each term links to the source that defines the term
short_title: Dictionary
options:
  audiences: [all]
  tier: 2
  checked_against:
    main: 895ad21
    schema: 0.4.0
    api: 1.3.0
    pdbx_mmcif: "5.420"
    pdb_ihm: "1.29"
    date: 2026-12-10
---

```{include} _draft.md
```

This dictionary lists each term, field and score in the Dynamic PDB, with the source that defines each one. Where a public dictionary or a paper defines the term, the {term}`entry` links to that source. A term defined only here is labeled a Dynamic PDB extension.

**You'll learn**

- What each term means, and which published source defines the term.
- Which API field holds each value, and where the value comes from.
- Which values are not on production yet.

**Jump to a section**

- [Records](#dict-records): entry, {term}`model`, {term}`revision`, {term}`file`, run.
- [Heterogeneity](#dict-heterogeneity): {term}`alternate conformation`, {term}`occupancy`, {term}`conformer`, {term}`ensemble`, {term}`B-factor`.
- [Kinds of model](#dict-model-type): {term}`model type`, purpose, {term}`deposited model`, {term}`re-refinement`.
- [Files and levels](#dict-levels): {term}`L0` to {term}`L3`, {term}`structure factors`, {term}`checksum`, {term}`related dataset`.
- [Experiment](#dict-experiment): method, {term}`resolution`, {term}`mutation`, {term}`ligand`, {term}`UniProt mapping`.
- [Residue values](#dict-residues): {term}`residue row`, {term}`residue RSCC`, {term}`RMSF`.
- [Scores](#score-thresholds): {term}`R-work`, {term}`R-free`, {term}`RSCC`, {term}`clashscore`, {term}`MolProbity score`.
- [Downloads and submissions](#dict-downloads): {term}`selection`, manifest, {term}`reuse terms`.
- [Versions](#dict-versions): {term}`schema version`, {term}`API version`.
- [What is on production](#production-status), and [open questions](#open-questions).

## Every entry follows one pattern

Each entry gives the meaning first, then labeled lines. Four labels carry the definition and the data:

- **Defined by:** the source of the definition, as listed on [](terms.md): PDBx/mmCIF, PDB-IHM, wwPDB validation, Publication, Proposed, or Dynamic PDB extension.
- **Fields:** the API field names that hold the value.
- **Values come from:** usually one of four sources, named as in the API field `residue_data_sources`:
  - `rcsb`: copied unchanged from the PDB archive through the RCSB PDB Data API.
  - `computed`: calculated from the stored file. The value names the program, the program version and the run.
  - `depositor`: supplied by the person who submitted the model.
  - `file`: sent by the submitter as read from a file the submitter uploaded.
- **Status:** what is switched on in production on 2026-12-10, where production differs from the schema.

Three more labels appear where they help: **Calculation** (the formula or rule), **Example** (a worked case, often from PDB entry 7C24) and **Caution** (a common misreading). A short entry that only names a version or points to a related term can leave out the labels.

On this page, "archive" means the PDB archive.

Two rules apply to every value:

- **Missing means unavailable, never zero.** A model with no value for a score is unranked for that score.
- **Scores describe agreement with data and geometry, not truth.** A deposited model is a peer of the other models, not the preferred answer.

(dict-records)=
## One entry holds many models, and every record keeps revisions

:::{glossary}
entry
: One experimental context, such as one crystal dataset. An entry has a stable ID, a history of {term}`entry revisions <entry revision>`, and one or more {term}`models <model>`.

  - **Defined by:** Dynamic PDB extension. A PDB entry pairs one dataset with one {term}`deposited model`, so no PDB term names one experiment that holds many models.
  - **Fields:** `id`, such as `dpdb_ube2dzua`; `external_refs.pdb`, the {term}`PDB ID` of the deposition, unique across active entries.

entry revision
: One version of the experimental metadata of an {term}`entry`: title, method, {term}`resolution`, crystal conditions, {term}`polymer entities <polymer entity>`, compound lists and {term}`related datasets <related dataset>`. See {term}`revision`.

model
: One structural interpretation of the data of an entry. A model belongs to exactly one entry and has a stable ID and a history of {term}`model revisions <model revision>`.

  - **Defined by:** Dynamic PDB extension. In PDBx/mmCIF, a model is one coordinate frame in a {term}`file` ([`_atom_site.pdbx_PDB_model_num`](https://mmcif.wwpdb.org/dictionaries/mmcif_pdbx_v50.dic/Items/_atom_site.pdbx_PDB_model_num.html)). Here, one model can hold many frames, and each frame is a {term}`member`.
  - **Fields:** `id`, such as `dpdb_ube2dzua_m_002`.

model revision
: One version of the metadata, files, scores, runs and residue data of a model. See {term}`revision`.

revision
: One version of the metadata of one entry or one model. Each revision has a required title, a revision number that only increases, a link to the parent revision, a publication date once published, and an optional change summary. At most one revision of an entry or model is active.

  - **Defined by:** Dynamic PDB extension. PDBx/mmCIF [`_pdbx_audit_revision_history`](https://mmcif.wwpdb.org/dictionaries/mmcif_pdbx_v50.dic/Categories/pdbx_audit_revision_history.html) versions a whole deposition, not one model among many.
  - **Fields:** revision state `pending`, `in_review`, `active`, `rejected` or `archived`.
  - **Status:** publishing a revision on production needs a second reviewer.

record state
: Whether an entry or model is `new`, `active` or `deleted`. `deleted` is a soft delete: the record is hidden, not erased.

  - **Defined by:** Dynamic PDB extension.

identifier
: The stable name of an entry or a model. Entry IDs are `dpdb_` followed by eight lowercase letters or digits. Model IDs add `_m_` and a three-digit number. IDs are assigned at creation and are not DOIs.

  - **Defined by:** Dynamic PDB extension.
  - **Status:** an ID names the record, not one version of the record. Identifiers for exact published revisions are required by the schema but not built yet.

file
: One stored or linked file, such as coordinates, reflections or a report. The API calls a file an {term}`artifact`. One file can belong to several revisions and runs.

  - **Defined by:** Dynamic PDB extension. Compare PDB-IHM [`_ihm_external_files`](https://mmcif.wwpdb.org/dictionaries/mmcif_ihm_ext.dic/Categories/ihm_external_files.html), which also records files by location.
  - **Fields:** `name`, `level`, `type`, `format`, `sha256`, and a URI or accession that resolves to the exact file.

artifact
: The API name for a {term}`file` record, as in the `/artifacts` routes and the field `primary_artifact_id`.

  - **Defined by:** Dynamic PDB extension.

PDB ID
: The accession code the wwPDB assigns to one deposition, such as `7C24`. One PDB ID belongs to one entry. A {term}`re-refinement` deposited under a new PDB ID is a model of the entry that holds the original data.

  - **Defined by:** PDBx/mmCIF [`_database_2.database_code`](https://mmcif.wwpdb.org/dictionaries/mmcif_pdbx_v50.dic/Items/_database_2.database_code.html), with [`_database_2.database_id`](https://mmcif.wwpdb.org/dictionaries/mmcif_pdbx_v50.dic/Items/_database_2.database_id.html) `PDB`.
  - **Fields:** `external_refs.pdb`, on entries and on deposited models.

run
: One execution of one program, with the software name and version, the input and output files, and the exact command and parameters where available. Model building, refinement and later processing are separate runs, in the order the runs happened.

  - **Defined by:** PDBx/mmCIF [`_software`](https://mmcif.wwpdb.org/dictionaries/mmcif_pdbx_v50.dic/Categories/software.html) names the software. The link from one execution to the inputs and outputs is a Dynamic PDB extension. Compare PDB-IHM [`_ihm_modeling_protocol`](https://mmcif.wwpdb.org/dictionaries/mmcif_ihm_ext.dic/Categories/ihm_modeling_protocol.html).
  - **Fields:** `software_name`, `software_version`, input and output files (direction `input` or `output`).

metric
: One number that describes one model revision, with the software that produced the number and, where possible, the software version. The metrics are listed under [scores](#score-thresholds).

polymer entity
: One distinct polymer sequence. Several chains can share one entity, such as the two alpha chains of hemoglobin.

  - **Defined by:** PDBx/mmCIF [`_entity`](https://mmcif.wwpdb.org/dictionaries/mmcif_pdbx_v50.dic/Categories/entity.html), with [`_entity.type`](https://mmcif.wwpdb.org/dictionaries/mmcif_pdbx_v50.dic/Items/_entity.type.html) `polymer`.

interaction set
: A searchable list of residue-ligand contacts for one model revision. Connections imported from the file are kept apart from contacts computed from coordinates. A finished set that is empty means no contacts matched the recorded criteria. A missing set means the contacts were not assessed. Neither shows that binding does not occur.

  - **Defined by:** Dynamic PDB extension, built on PDBx/mmCIF [`_struct_conn`](https://mmcif.wwpdb.org/dictionaries/mmcif_pdbx_v50.dic/Categories/struct_conn.html).
  - **Values come from:** `mmcif_struct_conn` or `computed`.
  - **Status:** specified in Schema v0.4.0. No API 1.3.0 route returns interaction sets.
:::

(dict-heterogeneity)=
## Heterogeneity terms build on the atom_site category

:::{glossary}
heterogeneity
: Differences among the copies of a molecule in one sample. Conformational heterogeneity is a difference in shape, from a single atom to entire domain movements. Compositional heterogeneity is a difference in what is present, from an ion to a protein subunit. Most X-ray and cryoEM measurements hold only time-averaged heterogeneity, so these docs avoid the word dynamics.

  - **Defined by:** no single item. PDBx/mmCIF records heterogeneity through [`_atom_site.label_alt_id`](https://mmcif.wwpdb.org/dictionaries/mmcif_pdbx_v50.dic/Items/_atom_site.label_alt_id.html), [`_atom_site.occupancy`](https://mmcif.wwpdb.org/dictionaries/mmcif_pdbx_v50.dic/Items/_atom_site.occupancy.html), [`_atom_site.pdbx_PDB_model_num`](https://mmcif.wwpdb.org/dictionaries/mmcif_pdbx_v50.dic/Items/_atom_site.pdbx_PDB_model_num.html) and [`_entity_poly_seq.hetero`](https://mmcif.wwpdb.org/dictionaries/mmcif_pdbx_v50.dic/Items/_entity_poly_seq.hetero.html).

alternate conformation
: One of two or more positions modeled for the same atoms in one {term}`model`. Each position carries an alternate location letter ({term}`altloc`), such as A or B, and an {term}`occupancy`. Atoms without a letter are shared by all conformations.

  - **Defined by:** PDBx/mmCIF [`_atom_site.label_alt_id`](https://mmcif.wwpdb.org/dictionaries/mmcif_pdbx_v50.dic/Items/_atom_site.label_alt_id.html): "The alternate conformation can be an entire polymer chain, or several residues or partial residue (several atoms within one residue)."
  - **Caution:** a letter belongs to one residue. Letter B at two residues need not be one physical state.

altloc
: Short for alternate location indicator, the letter of an {term}`alternate conformation`.

occupancy
: The fraction of copies in the sample in which an atom is present at the modeled position. The alternate conformations of one residue usually add up to about 1.

  - **Defined by:** PDBx/mmCIF [`_atom_site.occupancy`](https://mmcif.wwpdb.org/dictionaries/mmcif_pdbx_v50.dic/Items/_atom_site.occupancy.html).

conformer
: One alternate conformation of one residue, named by the residue and the altloc letter.

conformer count
: The number of distinct alternate positions of one residue.

  - **Calculation:** count the altloc letters on the heavy (non-hydrogen) atoms of the residue. A letter counts only when the highest occupancy of any atom with that letter is at least 0.1. The minimum is 1. Letters found only on hydrogens never count. The count is not defined (null) for {term}`ensembles <ensemble>`.
  - **Example:** a serine with {term}`conformers <conformer>` A (occupancy 0.6) and B (0.4) has a count of 2. A valine with A (0.95) and B (0.05) has a count of 1, because B is below the 0.1 floor.
  - **Defined by:** Dynamic PDB extension, built on [`_atom_site.label_alt_id`](https://mmcif.wwpdb.org/dictionaries/mmcif_pdbx_v50.dic/Items/_atom_site.label_alt_id.html). No dictionary item counts conformers per residue or sets an occupancy floor.
  - **Fields:** `conformer_count`, on the whole-residue row.
  - **Values come from:** `computed`.

altloc fraction
: The share of the polymer residues of a model that are modeled in more than one conformation. The fraction measures how much local {term}`heterogeneity` the model chose to represent, not how much the protein moves.

  - **Calculation:** polymer residues of the first model with a {term}`conformer count` of 2 or more, divided by all polymer residues of the first model. Residues are counted, not atoms. Water, hydrogens and non-polymer compounds are left out.
  - **Example:** for PDB entry 7C24, the {term}`deposited model` has 0.013 and one multiconformer model has 0.277.
  - **Defined by:** Dynamic PDB extension, with the same rule as {term}`conformer count`.
  - **Fields:** `altloc_fraction`.
  - **Values come from:** `computed`, for archive and uploaded models alike. Values stored before version 1.5.1 of the {term}`file` reader (`lib/cif`) used an older rule, and a recompute job replaces them.

microheterogeneity
: Two or more residue types modeled at one sequence position. Each residue type counts as one residue.

  - **Defined by:** PDBx/mmCIF [`_entity_poly_seq.hetero`](https://mmcif.wwpdb.org/dictionaries/mmcif_pdbx_v50.dic/Items/_entity_poly_seq.hetero.html).

ensemble
: One model that encodes multiple complete copies of the system, fitted together to the data of one experiment. Each copy is a {term}`member`.

  - **Defined by:** Dynamic PDB extension, as the `model_type` value Ensemble. Two dictionaries use the word differently: PDB-IHM [`_ihm_ensemble_info`](https://mmcif.wwpdb.org/dictionaries/mmcif_ihm_ext.dic/Categories/ihm_ensemble_info.html) describes clusters of models obtained after sampling, and PDBx/mmCIF [`_atom_sites_alt_ens`](https://mmcif.wwpdb.org/dictionaries/mmcif_pdbx_v50.dic/Categories/atom_sites_alt_ens.html) describes an ensemble generated from alternate conformations.

member
: One whole-model state within an Ensemble: one coordinate frame ([`_atom_site.pdbx_PDB_model_num`](https://mmcif.wwpdb.org/dictionaries/mmcif_pdbx_v50.dic/Items/_atom_site.pdbx_PDB_model_num.html)), or one altloc letter that traces one conformer along the entire chain.

member count
: The number of members in an Ensemble. Set only for Ensembles, and at least 2. Not a quality measure.

  - **Calculation:** the number of model frames when the file has two or more. Otherwise, the number of altloc letters present on every polymer residue. Omitted when the file could not be read to the end.
  - **Example:** the 7C24 Ensemble has 67 members.
  - **Defined by:** Dynamic PDB extension. Compare PDB-IHM [`_ihm_ensemble_info.num_ensemble_models`](https://mmcif.wwpdb.org/dictionaries/mmcif_ihm_ext.dic/Items/_ihm_ensemble_info.num_ensemble_models.html), which counts the models in a cluster.
  - **Fields:** `member_count`.

multi-state model
: A model made of distinct states, each with a population fraction.

  - **Defined by:** PDB-IHM [`_ihm_multi_state_modeling`](https://mmcif.wwpdb.org/dictionaries/mmcif_ihm_ext.dic/Categories/ihm_multi_state_modeling.html).
  - **Status:** no registry field uses this category yet.

B-factor
: The atomic displacement parameter: how far an atom is smeared about the modeled position by motion or disorder, in Å². For one atom, $B = 8\pi^2\langle u^2\rangle$, where $\langle u^2\rangle$ is the mean-square displacement along one direction. High values mean weak, spread-out density.

  - **Defined by:** PDBx/mmCIF [`_atom_site.B_iso_or_equiv`](https://mmcif.wwpdb.org/dictionaries/mmcif_pdbx_v50.dic/Items/_atom_site.B_iso_or_equiv.html).

heterogeneity state
: One concrete combination of alternates, together with the fraction of copies in that combination.

  - **Defined by:** Proposed. `_pdbx_het_state` in a proposed PDBx/mmCIF extension for structural heterogeneity. The category is not in PDBx/mmCIF 5.420.
:::

(dict-model-type)=
## Model type describes representation, and origin marks archive copies

:::{glossary}
model type
: How the coordinates of a {term}`model` represent the structure.

  - **Single Conformer:** one position for each atom, with no {term}`alternate conformations <alternate conformation>`.
  - **Multiconformer:** represents conformational diversity locally, without duplicating the entire macromolecule, using alternate location ({term}`altloc`) identifiers.
  - **Ensemble:** multiple complete copies of the system. See {term}`ensemble`.
  - **Deposited:** an unchanged import of a PDB archive model.
  - **Defined by:** Dynamic PDB extension.
  - **Caution:** the list mixes representation (the first three values) with origin (Deposited), as the schema states. The `origin` field separates the two.
  - **Fields:** `model_type`.

origin
: Marks an unchanged PDB archive deposition whose {term}`model type` keeps the representation, such as a {term}`re-refinement` deposited as an Ensemble. `archive` is the only value. Absent means the model is not an archive deposition.

  - **Defined by:** Dynamic PDB extension.
  - **Fields:** `origin`.

purpose
: What a model was made for: Model Building, Refinement or Reference. Archive imports use Reference, which means context for comparison, not the correct answer.

  - **Defined by:** Dynamic PDB extension.
  - **Fields:** `purpose`.

model source
: Where the coordinate {term}`file` came from: `pdb` or `ext` (external).

  - **Defined by:** Dynamic PDB extension.
  - **Fields:** `model_source`.

re-refinement
: A new model fitted to the data of an earlier deposition, usually with a newer or uniform protocol. A re-refinement of the data of an {term}`entry` is a model of that entry, not a new entry. One {term}`PDB ID` belongs to one entry only.

  - **Defined by:** PDBx/mmCIF [`_pdbx_database_related.content_type`](https://mmcif.wwpdb.org/dictionaries/mmcif_pdbx_v50.dic/Items/_pdbx_database_related.content_type.html), value `re-refinement`.
  - **Fields:** `related_entries[]`, with the dictionary item names `db_name`, `db_id` and `content_type`. For a re-refinement, `db_id` names the original deposition.
:::

Four common names describe how a model was made. They are everyday names, not `model_type` values:

:::{glossary}
deposited model
: The coordinates as archived in the PDB. Typed Deposited, or typed by representation with `origin: archive`. Purpose Reference.

  - **Defined by:** Dynamic PDB extension, a common name for the PDB archive model of an entry.

re-refined model
: The {term}`deposited model` refined again against the same data. Usually Single Conformer or Multiconformer, purpose Refinement.

  - **Defined by:** Dynamic PDB extension, a common name. See {term}`re-refinement`.

qFit model
: A multiconformer model built by qFit, which adds alternate conformations for side chains and backbone segments where the density supports them. Typed Multiconformer, purpose Model Building.

  - **Defined by:** Publication: qFit 3, [Riley et al. 2021](https://doi.org/10.1002/pro.4001).

ensemble refinement model
: Many whole-model copies from time-averaged refinement, which combines molecular dynamics with X-ray restraints. Typed Ensemble.

  - **Defined by:** Publication: [Burnley et al. 2012](https://doi.org/10.7554/eLife.00311).
:::

(dict-levels)=
## Processing levels place each file between raw data and evaluation

:::{glossary}
processing level
: Where a {term}`file` sits in the processing chain. A level describes the role of a file, not the quality. An {term}`entry` need not hold files at every level. Every {term}`L2` {term}`model` declares the data the model was built from, even when those data are held elsewhere.

  - **L0, source:** measurements before processing choices that affect interpretation, such as raw diffraction images.
  - **L1, processed:** processed experimental data, such as {term}`reflection files <structure factors>` and density maps.
  - **L2, modeled:** structural interpretations, such as coordinates, {term}`alternate conformations <alternate conformation>`, {term}`ensembles <ensemble>` and trajectories.
  - **L3, evaluated:** evaluations against experimental data or expected geometry, such as fit statistics and {term}`validation reports <validation report>`.
  - **Defined by:** Dynamic PDB extension.
  - **Fields:** `level`.

L0
: Source measurements before processing choices that affect interpretation, such as raw diffraction images and detector datasets. The first {term}`processing level`.

  - **Defined by:** Dynamic PDB extension.
  - **Fields:** `level` value `L0`.

L1
: Processed experimental data, such as reflection files ({term}`structure factors`) and density maps. The {term}`run` that produced an L1 file records the processing and any model dependence.

  - **Defined by:** Dynamic PDB extension.
  - **Fields:** `level` value `L1`.

L2
: Structural interpretations: coordinates, alternate conformations, ensembles and trajectories, with the refinement logs written alongside them. Every L2 model declares the data the model was built from.

  - **Defined by:** Dynamic PDB extension.
  - **Fields:** `level` value `L2`.

L3
: Evaluations against experimental data or expected geometry, such as fit statistics and {term}`validation reports <validation report>`.

  - **Defined by:** Dynamic PDB extension.
  - **Fields:** `level` value `L3`.

structure factors
: The reflection data of an X-ray experiment: one row per reflection (Miller indices h, k, l) with the measured amplitude or intensity, the uncertainty and a status flag. Stored as an {term}`L1` file of type `structure_factors`, usually in format `structure_factors_cif` or `mtz`. Also called a reflection file.

  - **Defined by:** PDBx/mmCIF [`_refln`](https://mmcif.wwpdb.org/dictionaries/mmcif_pdbx_v50.dic/Categories/refln.html).

validation report
: The wwPDB report that evaluates a {term}`deposited model` against the experimental data and against expected geometry, with whole-model and per-residue values. An {term}`L3` file.

  - **Defined by:** wwPDB validation report dictionary [`mmcif_pdbx_vrpt`](https://mmcif.wwpdb.org/dictionaries/mmcif_pdbx_vrpt.dic/Index/); Publication: [Gore et al. 2017](https://doi.org/10.1016/j.str.2017.10.009).

file type
: The role of a file: `model`, `structure_factors`, `fasta` or `other`. Type is role, level is processing, and format is encoding. A reflection file is type `structure_factors`, level L1, format `structure_factors_cif`.

  - **Defined by:** Dynamic PDB extension.
  - **Fields:** `type`.

file format
: The encoding of a file, in lowercase, from an open list: `mmcif`, `mtz`, `mrc`, `fasta`, `structure_factors_cif` and others. An unfamiliar format is recorded, not refused.

  - **Defined by:** Dynamic PDB extension.
  - **Fields:** `format`.

checksum
: A SHA-256 digest of the exact bytes of a file: 64 lowercase hexadecimal characters. Two identical checksums prove two files are byte-for-byte identical. Identical checksums do not show that two models were evaluated the same way.

  - **Defined by:** Publication: SHA-256 in [NIST FIPS 180-4](https://doi.org/10.6028/NIST.FIPS.180-4).
  - **Fields:**
    - `checksum.sha256`: the digest computed from the bytes of every file, external files included, by the checksum job (a background process that reads each file).
    - `checksum.status`: `pending`, `verified`, `mismatch` or `failed`.
    - `sha256`: the digest the uploader declared, which can be null.
  - **Values come from:** `computed` for `checksum.sha256`; `depositor` for `sha256`.

copy limit
: The largest external file that is copied, 1 GiB. Every external file is read to compute the {term}`checksum`. A file up to the limit is also copied. A larger file is only linked, and the file record says why no copy was kept. Original files are never changed, and a converted file is stored as a separate file.

  - **Defined by:** Dynamic PDB extension.

related dataset
: A dataset held elsewhere that relates to the entry, such as raw diffraction images in a data repository. A related dataset is a reference, not a file: the dataset is not copied and not checksummed. Only people set related datasets, and the archive sync never changes them. Cite the version DOI of a dataset, not a concept DOI that moves to the newest version.

  - **Defined by:** PDBx/mmCIF [`_pdbx_related_exp_data_set`](https://mmcif.wwpdb.org/dictionaries/mmcif_pdbx_v50.dic/Categories/pdbx_related_exp_data_set.html).
  - **Fields:** `related_datasets[]`: `data_type`, a `doi` or an `accession` or both, and optional `landing_url`, `repository` and `details`.

relation
: How a {term}`related dataset` relates to the experiment. `source_data`: the deposited coordinates were refined against data reduced from the dataset. `similar_sample`: collected from comparable crystals or samples, not the deposited one. `other`: `details` must say what.

  - **Defined by:** Dynamic PDB extension, in the category `_dpdb_related_exp_data_set`. No PDBx/mmCIF item states the relation. For interoperability, `source_data` maps to DataCite IsDerivedFrom and PROV `prov:wasDerivedFrom`, and `similar_sample` maps to DataCite References.
  - **Fields:** `related_datasets[].relation`.

link evidence
: What shows the link between an entry and a related dataset: `pdb_record`, `repository_record`, `repository_text`, `publication` or `depositor_statement`. Required when a relation is set. `pdb_record` does not imply `source_data`, because a PDB entry can cite a control sample or one of several collections.

  - **Defined by:** Dynamic PDB extension.
  - **Fields:** `related_datasets[].link_evidence`.
:::

(dict-experiment)=
## Experimental metadata keep the item names of the archive

:::{glossary}
experimental method
: The experimental method of the {term}`entry`. A depositor chooses X-ray crystallography or cryoEM. An archive entry keeps the archive text, such as NEUTRON DIFFRACTION.

  - **Defined by:** PDBx/mmCIF [`_exptl.method`](https://mmcif.wwpdb.org/dictionaries/mmcif_pdbx_v50.dic/Items/_exptl.method.html).
  - **Fields:** `method`, required.
  - **Status:** ontology identifiers (OBI, EFO) are planned, not built.

resolution
: The highest resolution of the data, in ångströms (Å). A smaller number means finer detail. Omitted when the method has no resolution.

  - **Defined by:** PDBx/mmCIF, through the item of each method, such as [`_refine.ls_d_res_high`](https://mmcif.wwpdb.org/dictionaries/mmcif_pdbx_v50.dic/Items/_refine.ls_d_res_high.html) for X-ray and [`_em_3d_reconstruction.resolution`](https://mmcif.wwpdb.org/dictionaries/mmcif_pdbx_v50.dic/Items/_em_3d_reconstruction.resolution.html) for cryoEM.
  - **Fields:** `resolution`.
  - **Values come from:** `rcsb`, as `rcsb_entry_info.resolution_combined`.

space group
: The crystal symmetry in Hermann-Mauguin notation, such as `P 21 21 21`.

  - **Defined by:** PDBx/mmCIF [`_symmetry.space_group_name_H-M`](https://mmcif.wwpdb.org/dictionaries/mmcif_pdbx_v50.dic/Items/_symmetry.space_group_name_H-M.html).
  - **Fields:** `space_group`.

collection temperature
: The temperature during data collection, in kelvins. This value answers "cryogenic or room temperature?". Most crystal structures are collected near 100 K, where cooling can shift or freeze out minor conformations. Data collected near room temperature (about 273 to 310 K) can show conformations that cryo-cooling hides.

  - **Defined by:** PDBx/mmCIF [`_diffrn.ambient_temp`](https://mmcif.wwpdb.org/dictionaries/mmcif_pdbx_v50.dic/Items/_diffrn.ambient_temp.html): "The mean temperature in kelvins at which the intensities were measured."
  - **Fields:** `crystallography.crystals[].diffractions[].temperature_kelvin`. Values stay per crystal and are never flattened into one value.

growth conditions
: The pH and temperature of crystal growth, kept separate from the collection conditions.

  - **Defined by:** PDBx/mmCIF [`_exptl_crystal_grow.pH`](https://mmcif.wwpdb.org/dictionaries/mmcif_pdbx_v50.dic/Items/_exptl_crystal_grow.pH.html) and [`_exptl_crystal_grow.temp`](https://mmcif.wwpdb.org/dictionaries/mmcif_pdbx_v50.dic/Items/_exptl_crystal_grow.temp.html).
  - **Fields:** `crystallography.crystals[].growth.ph`, `crystallography.crystals[].growth.temperature_kelvin`.

mutation
: A substitution in the construct, written as reference residue, position and new residue, such as `C54T`.

  - **Defined by:** PDBx/mmCIF [`_struct_ref_seq_dif`](https://mmcif.wwpdb.org/dictionaries/mmcif_pdbx_v50.dic/Categories/struct_ref_seq_dif.html) rows with [`_struct_ref_seq_dif.details`](https://mmcif.wwpdb.org/dictionaries/mmcif_pdbx_v50.dic/Items/_struct_ref_seq_dif.details.html) `engineered mutation`. The original [`_entity.pdbx_mutation`](https://mmcif.wwpdb.org/dictionaries/mmcif_pdbx_v50.dic/Items/_entity.pdbx_mutation.html) text is kept.
  - **Fields:** `mutations[]`, in UniProt numbering. A row that cannot be mapped is listed as unmapped, and the entity is flagged needs review.

UniProt mapping
: A link from a {term}`polymer entity` to a UniProt accession, at residue level, such as `P00720:42`.

  - **Defined by:** the source named on each mapping: `sifts` (SIFTS, [Velankar et al. 2013](https://doi.org/10.1093/nar/gks1258); [Dana et al. 2019](https://doi.org/10.1093/nar/gky1114)), `struct_ref` (PDBx/mmCIF [`_struct_ref`](https://mmcif.wwpdb.org/dictionaries/mmcif_pdbx_v50.dic/Categories/struct_ref.html)) or `alignment`.
  - **Fields:** `uniprot_mappings[]`, and `uniprot_position` on {term}`residue rows <residue row>`. `sifts` and `alignment` mappings name the UniProt release used (`unp_release`, such as `2026_03`), because UniProt sequences change between releases.

sequence similarity match
: A pair of aligned polymer sequences from two entries, as listed by `GET /v1/entries/{entry_id}/similar-entries`. Each match records the tool and the alignment statistics: fractional identity (`fident`), query coverage (`qcov`), target coverage (`tcov`), E-value (`evalue`) and the aligned sequences (`qaln`, `taln`).

  - **Defined by:** Publication: MMseqs2, [Steinegger and Söding 2017](https://doi.org/10.1038/nbt.3988). Field names are the MMseqs2 output column names.
  - **Fields:** `matches[].tool`, `matches[].metadata`.

CCD identifier
: The Chemical Component Dictionary ID that names a compound, such as `HEM` (heme) or `ZN` (zinc ion).

  - **Defined by:** PDBx/mmCIF [`_chem_comp`](https://mmcif.wwpdb.org/dictionaries/mmcif_pdbx_v50.dic/Categories/chem_comp.html).

ligand
: A compound in the sample that matters scientifically, listed on the {term}`entry revision`. An empty list means known to be absent. An omitted list means unknown.

  - **Calculation:** each copy of each compound in a coordinate {term}`file` passes through these rules in order. Water and polymer residues are not compounds.
    1. The depositor's flag: SUBJECT OF INVESTIGATION keeps a compound, and NO FUNCTIONAL ROLE leaves the compound out.
    2. Integrative-model probes are left out.
    3. Glycans and macrolides are ligands. Each glycan keeps the WURCS descriptor.
    4. Reference lists decide the rest. Solvents, buffers and cryoprotectants are left out. Ambiguous compounds, such as sulfate and chloride, are kept and flagged. Metal ions and listed {term}`cofactors <cofactor>` are cofactors. Anything else is a ligand.
  - **Defined by:** Dynamic PDB extension, built on PDBx/mmCIF [`_pdbx_entity_instance_feature`](https://mmcif.wwpdb.org/dictionaries/mmcif_pdbx_v50.dic/Categories/pdbx_entity_instance_feature.html) and [`_struct_conn`](https://mmcif.wwpdb.org/dictionaries/mmcif_pdbx_v50.dic/Categories/struct_conn.html). The reference lists (version `2026.10.0`) were approved by Prism researchers on 2026-10-28 and 2026-10-29.
  - **Fields:** `ligands`. Every decision records the rule that placed the compound and the reference-list version.

cofactor
: A metal ion or listed cofactor (heme, NAD, FAD and others) in the sample. A metal ion is a cofactor when a metal-coordination record links the ion to a kept partner. Covalently bound cofactors are added from modified residues: `LLP` adds `PLP`.

  - **Defined by:** Dynamic PDB extension, built on PDBx/mmCIF [`_struct_conn`](https://mmcif.wwpdb.org/dictionaries/mmcif_pdbx_v50.dic/Categories/struct_conn.html) (type `metalc`). See {term}`ligand`.
  - **Fields:** `cofactors`. An empty cofactor list alone does not show the sample is apo.

modeled compound
: Every compound a coordinate file models outside the polymer chains, buffers included. Only water is left out. Nobody edits the list by hand.

  - **Defined by:** PDBx/mmCIF [`_pdbx_nonpoly_scheme`](https://mmcif.wwpdb.org/dictionaries/mmcif_pdbx_v50.dic/Categories/pdbx_nonpoly_scheme.html) and [`_pdbx_branch_scheme`](https://mmcif.wwpdb.org/dictionaries/mmcif_pdbx_v50.dic/Categories/pdbx_branch_scheme.html), which list these compounds in full.
  - **Fields:** one record per copy: {term}`CCD identifier`, chain, residue number, entity, and the category the copy was read from. The entry page tags each compound Ligand, Cofactor, Buffer, Needs review, or no tag.
:::

(dict-residues)=
## Residue values are keyed by label numbering and state how each was averaged

:::{glossary}
residue key
: The three values that name one polymer residue: chain, sequence position and residue type.

  - **Defined by:** PDBx/mmCIF [`_atom_site.label_asym_id`](https://mmcif.wwpdb.org/dictionaries/mmcif_pdbx_v50.dic/Items/_atom_site.label_asym_id.html), [`_atom_site.label_seq_id`](https://mmcif.wwpdb.org/dictionaries/mmcif_pdbx_v50.dic/Items/_atom_site.label_seq_id.html) and [`_atom_site.label_comp_id`](https://mmcif.wwpdb.org/dictionaries/mmcif_pdbx_v50.dic/Items/_atom_site.label_comp_id.html). Author chain, author residue number and insertion code ([`_atom_site.auth_seq_id`](https://mmcif.wwpdb.org/dictionaries/mmcif_pdbx_v50.dic/Items/_atom_site.auth_seq_id.html), [`_atom_site.pdbx_PDB_ins_code`](https://mmcif.wwpdb.org/dictionaries/mmcif_pdbx_v50.dic/Items/_atom_site.pdbx_PDB_ins_code.html)) are kept with every residue, because papers and viewers use those numbers.
  - **Fields:** `residue_key` records `label` (from the {term}`file`) or `mapped` (author numbering mapped through [`_pdbx_poly_seq_scheme`](https://mmcif.wwpdb.org/dictionaries/mmcif_pdbx_v50.dic/Categories/pdbx_poly_seq_scheme.html) of the deposited mmCIF). A residue that no mapping can number is left out and counted in the read warnings.

residue row
: One set of values for one residue of one {term}`model`. Each residue has one whole-residue row, with no {term}`altloc` letter. A split residue also has one {term}`conformer` row for each altloc letter found on a heavy atom. A value for the whole residue is on the whole-residue row, and a value for one conformer is on that conformer row. Never sum or count rows to get a value for the residue.

  - **Defined by:** Dynamic PDB extension. Conformer rows are provisional: wwPDB per-residue values do not split by altloc, so no reference exists for a per-conformer value.
  - **Status:** rows derived from model files are new in Schema v0.4.0 and off on production on 2026-12-10. {term}`Deposited models <deposited model>` show rows imported from RCSB.

residue B-factor
: The {term}`B-factor` of one residue, averaged by one of two named definitions. Every value states the definition.

  - **`weighted_mean`:** $\sum(\text{occupancy} \times B) / \sum \text{occupancy}$ over the heavy atoms of the residue, in all conformers. Empty when the {term}`occupancies <occupancy>` sum to 0. Used on rows derived from model files.
  - **`owab`:** occupancy-weighted average B, $\sum(\text{occupancy} \times B)$ divided by the number of atoms in the residue. Used on rows imported from RCSB.
  - **Defined by:** `owab` is wwPDB validation [`_pdbx_vrpt_model_instance_geometry.OWAB`](https://mmcif.wwpdb.org/dictionaries/mmcif_pdbx_vrpt.dic/Items/_pdbx_vrpt_model_instance_geometry.OWAB.html). `weighted_mean` is a Dynamic PDB extension.
  - **Fields:** `b_iso` on {term}`residue rows <residue row>`.

residue occupancy
: The mean occupancy of the heavy atoms of a residue (`average_occupancy`). Given on the whole-residue row of a residue without alternate locations, and on each conformer row of a split residue.

  - **Defined by:** wwPDB validation [`_pdbx_vrpt_model_instance_geometry.average_occupancy`](https://mmcif.wwpdb.org/dictionaries/mmcif_pdbx_vrpt.dic/Items/_pdbx_vrpt_model_instance_geometry.average_occupancy.html).
  - **Fields:** `occupancy` on residue rows.

ensemble residue values
: An {term}`Ensemble <ensemble>` has one whole-residue row per residue, keyed by the residues of the first {term}`member`. `b_iso` is pooled over all members with equal weights, and each value records "pooled over N members". Per-member values go to a report file keyed as wwPDB keys validation rows.

  - **Defined by:** Dynamic PDB extension. The per-member report follows wwPDB validation [`_pdbx_vrpt_model_instance`](https://mmcif.wwpdb.org/dictionaries/mmcif_pdbx_vrpt.dic/Categories/pdbx_vrpt_model_instance.html).

residue RSCC
: How well the model density matches the experimental density around one residue. See {term}`RSCC`.

  - **Defined by:** wwPDB validation [`_pdbx_vrpt_model_instance_density.RSRCC`](https://mmcif.wwpdb.org/dictionaries/mmcif_pdbx_vrpt.dic/Items/_pdbx_vrpt_model_instance_density.RSRCC.html).
  - **Values come from:** `rcsb`, for deposited models.
  - **Status:** per-residue RSCC from mmtbx (cctbx) only, for every {term}`model type`, is decided and not built (issue #241).

RSRCC
: The wwPDB name for {term}`residue RSCC`: the real-space correlation coefficient of one residue in the {term}`validation report`.

  - **Defined by:** wwPDB validation [`_pdbx_vrpt_model_instance_density.RSRCC`](https://mmcif.wwpdb.org/dictionaries/mmcif_pdbx_vrpt.dic/Items/_pdbx_vrpt_model_instance_density.RSRCC.html).

RMSF
: Root-mean-square fluctuation: how far the atoms of a residue spread across the members of an ensemble, in Å. For atom $i$ over $N$ members, $\mathrm{RMSF}_i = \sqrt{\tfrac{1}{N}\sum_k \lvert r_{ik} - \langle r_i\rangle\rvert^2}$, averaged over the heavy atoms of the residue.

  - **Calculation (computed values):**
    1. Take each heavy atom of the polymer residues of the first member.
    2. Match that atom in the other members, within the residue, by atom name and altloc letter. The members are not superposed first. At least two members must hold the atom.
    3. Compute the root-mean-square deviation from the mean position, with equal weight for each member.
    4. Average over the heavy atoms of the residue, unweighted.

    Members are defined as for {term}`member count`.
  - **Defined by:** Dynamic PDB extension. No dictionary item holds per-residue RMSF. The formula is the standard positional fluctuation over members.
  - **Fields:** `rmsf`, on the whole-residue row, returned only for Ensembles of X-ray crystallography {term}`entries <entry>`. Not a quality ranking.
  - **Values come from:** `depositor`, or `computed` by the coordinate-index job (main `895ad21`).
  - **Status:** computed RMSF is merged and returns nothing on production until file-derived residue rows are switched on.

residue data source
: How the values of one residue field were obtained, for the whole {term}`revision`: `rcsb`, `depositor`, `file` or `computed`. A field never mixes sources. A field without a source is not stated.

  - **Defined by:** Dynamic PDB extension.
  - **Fields:** `residue_data_sources`, beside `residue_data`.
  - **Status:** off on production on 2026-12-10.
:::

(score-thresholds)=
## Scores describe fit and geometry, not truth

Each score belongs to one {term}`model revision`. The website colors each score by the same thresholds for every {term}`entry`. These thresholds are display aids and do not adjust for {term}`resolution`, method or molecule size:

- {term}`R-work` and {term}`R-free`: good below 0.25, poor at 0.30 and above.
- {term}`RSCC`: good at 0.90 and above, poor below 0.80.
- {term}`Clashscore <clashscore>`: good below 10, poor at 20 and above.
- {term}`MolProbity score`: good below 2, poor at 3 and above.

The purple "best" mark shows the best value among the {term}`models <model>` of one entry. Best among these models is not the same as good.

:::{glossary}
R-work
: How well the predicted diffraction of a model matches the measured diffraction, over the reflections the refinement fitted. Lower is better.

  - **Calculation:** $R = \sum \lvert\, |F_\text{obs}| - k|F_\text{calc}| \,\rvert / \sum |F_\text{obs}|$, where $F_\text{obs}$ are measured structure-factor amplitudes, $F_\text{calc}$ are amplitudes calculated from the model, and $k$ is a scale factor.
  - **Defined by:** PDBx/mmCIF [`_refine.ls_R_factor_R_work`](https://mmcif.wwpdb.org/dictionaries/mmcif_pdbx_v50.dic/Items/_refine.ls_R_factor_R_work.html).
  - **Fields:** {term}`metric` key `r_work`.
  - **Values come from:** `rcsb` for {term}`deposited models <deposited model>`, stored to full precision; `depositor` or the same item in an uploaded {term}`file` for other models.

R-free
: The same R factor over a {term}`test set <free set>` of reflections held out from refinement, typically 5 to 10%. Because the model never saw those reflections, R-free detects over-fitting. A large gap between R-free and R-work is a warning sign.

  - **Defined by:** PDBx/mmCIF [`_refine.ls_R_factor_R_free`](https://mmcif.wwpdb.org/dictionaries/mmcif_pdbx_v50.dic/Items/_refine.ls_R_factor_R_free.html); Publication: [Brünger 1992](https://doi.org/10.1038/355472a0).
  - **Fields:** metric key `r_free`.
  - **Caution:** R-free values can be compared only when models use the same test-set reflections and compatible settings.

free set
: The reflections held out from refinement to compute R-free, also called the test set. Each reflection carries a status flag, and the value `f` marks the free set.

  - **Defined by:** PDBx/mmCIF [`_refln.status`](https://mmcif.wwpdb.org/dictionaries/mmcif_pdbx_v50.dic/Items/_refln.status.html), value `f`; the count is [`_refine.ls_number_reflns_R_free`](https://mmcif.wwpdb.org/dictionaries/mmcif_pdbx_v50.dic/Items/_refine.ls_number_reflns_R_free.html).
  - **Caution:** a {term}`reflection file <structure factors>` can carry the free flags of the original deposition or new flags from a later program. Compare R-free only across models refined with the same flags.

RSCC
: Real-space correlation coefficient: how well the model density matches the experimental density. 1.0 is a perfect match. Higher is better. In general, the Pearson correlation between two maps over a set of grid points ([Jones et al. 1991](https://doi.org/10.1107/S0108767390010224)).

  - **Calculation (whole model):** {term}`CC_mask` with one pinned version of cctbx/mmtbx (2026.10). The experimental map is the {term}`2mFo-DFc map` of the model, from the model and the deposited structure factors. The model map is the calculated map from every non-hydrogen atom, alternate {term}`conformers <conformer>` weighted by {term}`occupancy`, at the data resolution. Grid points lie inside a mask around the atoms. The {term}`members <member>` of an {term}`Ensemble <ensemble>` are scored together as one model, not averaged. Scope: X-ray models whose entry links deposited structure factors.
  - **Defined by:** Publication: CC_mask, [Afonine et al. 2018](https://doi.org/10.1107/S2059798318009324). Not the same as PDBx/mmCIF [`_refine.pdbx_density_correlation`](https://mmcif.wwpdb.org/dictionaries/mmcif_pdbx_v50.dic/Items/_refine.pdbx_density_correlation.html), which samples density at atoms rather than over a mask.
  - **Fields:** metric key `rscc`. Each computed value links the {term}`run`, with the command, settings, input files and full report. An `rscc` value with no run came with the model and may follow another definition.
  - **Status:** the calculation job runs on production but writes no values yet, so production shows no computed values.

CC_mask
: The correlation between the experimental map and the model map over the grid points inside a mask around the model atoms. The whole-model {term}`RSCC` definition for computed values.

  - **Defined by:** Publication: [Afonine et al. 2018](https://doi.org/10.1107/S2059798318009324).

2mFo-DFc map
: An electron density map from the Fourier coefficients $2m|F_\text{obs}| - D|F_\text{calc}|$ with model phases, where $m$ is the figure of merit and $D$ accounts for model error. The map shows the modeled structure and features the model lacks, with reduced model bias.

  - **Defined by:** Publication: [Read 1986](https://doi.org/10.1107/S0108767386099622).

mFo-DFc map
: A difference map from the coefficients $m|F_\text{obs}| - D|F_\text{calc}|$ with model phases. Positive peaks mark density the model lacks, and negative peaks mark modeled atoms the data do not support.

  - **Defined by:** Publication: [Read 1986](https://doi.org/10.1107/S0108767386099622).

Fmodel
: The structure factors calculated from the atomic model together with bulk-solvent and overall anisotropic scaling contributions. The CC_mask calculation computes the 2mFo-DFc map from the Fmodel of the model being scored.

  - **Defined by:** Publication: bulk-solvent correction and anisotropic scaling, [Afonine et al. 2005](https://doi.org/10.1107/S0907444905007894). The name follows cctbx/mmtbx.

clashscore
: The number of serious clashes per 1,000 atoms, hydrogens included. A serious clash is two non-bonded atoms that overlap by 0.4 Å or more. Lower is better.

  - **Defined by:** wwPDB validation [`_pdbx_vrpt_summary_geometry.clashscore`](https://mmcif.wwpdb.org/dictionaries/mmcif_pdbx_vrpt.dic/Items/_pdbx_vrpt_summary_geometry.clashscore.html); Publication: [Word et al. 1999](https://doi.org/10.1006/jmbi.1998.2400), [Chen et al. 2010](https://doi.org/10.1107/S0907444909042073).
  - **Fields:** metric key `clashscore`.
  - **Values come from:** `rcsb` for deposited models (software "wwPDB validation pipeline"); `computed` with MolProbity tools in cctbx for other models.
  - **Caution:** each Ensemble member is scored alone at occupancy 1, and the model value is the mean over members. Do not rank an Ensemble mean against the value of a single model.
  - **Status:** the calculator is off on production.

Ramachandran outliers
: The percentage of residues whose backbone angles (phi, psi) fall in regions almost never seen in well-determined structures. Each residue is judged against the distribution for the residue category, so glycine and proline are evaluated. Lower is better.

  - **Defined by:** wwPDB validation [`_pdbx_vrpt_summary_geometry.percent_ramachandran_outliers`](https://mmcif.wwpdb.org/dictionaries/mmcif_pdbx_vrpt.dic/Items/_pdbx_vrpt_summary_geometry.percent_ramachandran_outliers.html); Publication: [Lovell et al. 2003](https://doi.org/10.1002/prot.10286), [Williams et al. 2018](https://doi.org/10.1002/pro.3330).
  - **Fields:** metric key `ramachandran_outliers`.
  - **Values come from:** `rcsb` for deposited models; `depositor` for other models.

side-chain outliers
: The percentage of side chains in unusual rotamer conformations. Lower is better.

  - **Defined by:** wwPDB validation [`_pdbx_vrpt_summary_geometry.percent_rotamer_outliers`](https://mmcif.wwpdb.org/dictionaries/mmcif_pdbx_vrpt.dic/Items/_pdbx_vrpt_summary_geometry.percent_rotamer_outliers.html).
  - **Fields:** metric key `side_chain_outliers`.
  - **Values come from:** `depositor`. The archive value is not imported yet.

MolProbity score
: One combined geometry score, scaled to read roughly like the resolution (in Å) at which such geometry would be typical. Lower is better.

  - **Calculation:** $0.426\ln(1+\text{clashscore}) + 0.33\ln(1+\max(0, \text{rotamer outliers \%} - 1)) + 0.25\ln(1+\max(0, \text{Ramachandran not-favored \%} - 2)) + 0.5$. The third term uses Ramachandran not-favored (100% minus favored), not outliers.
  - **Defined by:** Publication: [Chen et al. 2010](https://doi.org/10.1107/S0907444909042073). No dictionary item holds this score.
  - **Fields:** metric key `molprobity_score`. An Ensemble value is the mean over members.
  - **Status:** the calculator is off on production.

Wilson B
: An overall {term}`B-factor` estimated from how fast diffraction intensity falls off with resolution. Wilson B describes the data, not the model, and is not a quality ranking.

  - **Defined by:** PDBx/mmCIF [`_reflns.B_iso_Wilson_estimate`](https://mmcif.wwpdb.org/dictionaries/mmcif_pdbx_v50.dic/Items/_reflns.B_iso_Wilson_estimate.html).
  - **Fields:** metric key `wilson_b`.
  - **Values come from:** `depositor`.

overall correlation
: Overall correlation with data or density.

  - **Defined by:** none yet. The schema lists the key without a calculation or a producer.
  - **Fields:** metric key `cc`.
:::

(dict-downloads)=
## Downloads and submissions use selections and manifests

:::{glossary}
selection
: A saved, frozen list of {term}`models <model>` and the exact {term}`file` versions each model had at save time. A selection is kept indefinitely and is the input of every {term}`download archive`.

  - **Defined by:** Dynamic PDB extension.
  - **Fields:** created with `POST /v1/selections`; per file, `recorded_sha256` and `recorded_sha256_source` (`declared`, `computed`, `not_recorded`).

download archive
: One zip of the files of a {term}`selection`, of at most 10 GB, offered for 7 days. The file choice is `original_mmcif`, `modified_coordinates` or `all_files`. Every included file is checked against the recorded SHA-256.

  - **Defined by:** Dynamic PDB extension.
  - **Fields:** created with `POST /v1/downloads`; `archive_sha256`, `manifest_url`.

download manifest
: The `manifest.tsv` file of a download archive: one row per file with availability (`included`, `linked`, `unavailable`), the reason for any file left out, the SHA-256 and the {term}`reuse terms`. The header names the Schema and {term}`API versions <API version>`.

  - **Defined by:** Dynamic PDB extension.

reuse terms
: What a file may be reused under. `cc0`: PDB archive files and Prism models, under CC0 1.0. `not_confirmed`: files other people deposited, until the depositor confirms terms. `repository`: files another repository holds, under the terms of that repository.

  - **Defined by:** Dynamic PDB extension. CC0 1.0 is the Creative Commons public-domain dedication.
  - **Fields:** `reuse_terms`, and the license column of the {term}`download manifest`.

submission manifest
: The YAML file that the `dynamic-pdb` CLI writes with `upload manifest init` and reads with `upload start`. The manifest lists every {term}`entry`, model, file, {term}`metric` and run to upload, with the source of each value.

  - **Defined by:** Dynamic PDB extension.

upload state file
: The append-only JSONL file `dynamic-pdb.manifest.upload.jsonl`, written next to the {term}`submission manifest`. Each line records one entry as uploading or completed, so a restarted upload skips completed entries.

  - **Defined by:** Dynamic PDB extension.
:::

(dict-versions)=
## Schema and API versions are separate, and every response names both

:::{glossary}
schema version
: The version of the scientific specification, the Dynamic PDB schema document. Released as git tags `schema-vX.Y.Z`.

  - **Fields:** response header `Dynamic-PDB-Schema-Version`, and the header of every {term}`download manifest`.

API version
: The version of the enforced API contract, `openapi.yaml`. Released as git tags `api-vX.Y.Z`.

  - **Fields:** response header `Dynamic-PDB-API-Version`.
:::

A version step says what kind of change happened:

- **PATCH:** wording only, no rule changes.
- **MINOR:** a new optional field or a new vocabulary value. Readers must accept vocabulary values added in a later minor version and show an unknown value as text.
- **MAJOR:** a new required field, a removed field or value, or a changed meaning.

A deprecated feature stays for at least two sprints and 90 days.

(production-status)=
## Some values reach production later than the schema defines them

Checked against `backend/config/production.yml` at `895ad21`, 2026-12-10:

- **On:** {term}`conformer counts <conformer count>` and {term}`altloc fractions <altloc fraction>` from {term}`files <file>`; {term}`Ensemble <ensemble>` {term}`member counts <member count>`; related-dataset relation and {term}`link evidence`; archive per-residue values from RCSB ({term}`RSCC`, OWAB, average {term}`occupancy`); a second reviewer to publish.
- **Runs, writes nothing:** the whole-model RSCC ({term}`CC_mask`) job. The job counts the {term}`models <model>` to score and writes no values.
- **Off:** the {term}`MolProbity score` and {term}`clashscore` calculator; {term}`residue rows <residue row>` derived from model files, ensemble {term}`member` reports, computed Ensemble {term}`RMSF` and {term}`residue data sources <residue data source>` (Schema v0.4.0).
- **Decided, not built:** per-residue RSCC from mmtbx for every {term}`model type` (issue #241).

(open-questions)=
## Open questions are listed here, not resolved

- **FASTA level.** The schema defines {term}`L0` as measurements before processing and assigns FASTA {term}`files <file>` no level. The live docs page "Data organization" lists FASTA sequences as L0. Affects `level` for `type: fasta`.
- **{term}`Overall correlation <overall correlation>`.** The schema lists `cc` with no calculation or producer. Affects {term}`metric` `cc`.
- **Two {term}`B-factor` definitions.** Archive rows use `owab`, and rows derived from files use `weighted_mean`. Each value names the definition, but the two cannot be compared directly. Affects `residue_data.b_iso`.
- **Residue {term}`RSCC`.** Archive values come from the wwPDB pipeline. The decision is mmtbx only (issue #241). Until that is built, per-residue RSCC on {term}`deposited models <deposited model>` uses a different calculation from any future computed value. Affects `residue_data.rscc`.
- **{term}`Mutation <mutation>` numbering.** The schema says the reference sequence and numbering rule still need an explicit rule. The file reader already uses UniProt numbering. Affects `mutations[]`.
- **{term}`Model type <model type>`.** The `model_type` list mixes representation and origin, as the schema states. `origin` partly separates the two. Affects `model_type`, `origin`.
- **Ontology terms.** OBI and EFO identifiers for method, and release pinning for organism ontologies, are planned, not built. Affects `method`, `source_organisms[]`.

## Every definition traces to a dictionary or a DOI

**Dictionaries and project sources**

- PDBx/mmCIF dictionary, version 5 (checked at 5.420): https://mmcif.wwpdb.org/dictionaries/mmcif_pdbx_v50.dic/Index/
- PDB-IHM dictionary (checked at 1.29): https://mmcif.wwpdb.org/dictionaries/mmcif_ihm_ext.dic/Index/
- wwPDB validation report dictionary (checked at 0.072): https://mmcif.wwpdb.org/dictionaries/mmcif_pdbx_vrpt.dic/Index/
- Westbrook JD et al. (2022) PDBx/mmCIF ecosystem. *J Mol Biol* 434:167599. https://doi.org/10.1016/j.jmb.2022.167599
- Dynamic PDB schema v0.4.0 (tag `schema-v0.4.0`), API contract 1.3.0 (`backend/api/openapi.yaml`) and file-reading rules (`docs/cif-extraction.md`), in the `prism-science/dynamic-pdb` repository.

**FAIR data and checksums**

- Wilkinson MD et al. (2016) The FAIR Guiding Principles. *Sci Data* 3:160018. https://doi.org/10.1038/sdata.2016.18
- NIST (2015) Secure Hash Standard, FIPS 180-4. https://doi.org/10.6028/NIST.FIPS.180-4

**R-free, real-space correlation and validation**

- Brünger AT (1992) Free R value. *Nature* 355:472-475. https://doi.org/10.1038/355472a0
- Jones TA, Zou JY, Cowan SW, Kjeldgaard M (1991) *Acta Cryst A* 47:110-119. https://doi.org/10.1107/S0108767390010224
- Afonine PV et al. (2018) CC_mask and real-space validation. *Acta Cryst D* 74:814-840. https://doi.org/10.1107/S2059798318009324
- Gore S et al. (2017) Validation of structures in the PDB. *Structure* 25:1916-1927. https://doi.org/10.1016/j.str.2017.10.009
- Read RJ (1986) Improved Fourier coefficients for maps. *Acta Cryst A* 42:140-149. https://doi.org/10.1107/S0108767386099622
- Afonine PV, Grosse-Kunstleve RW, Adams PD (2005) Bulk-solvent correction and anisotropic scaling. *Acta Cryst D* 61:850-855. https://doi.org/10.1107/S0907444905007894

**Clashscore, Ramachandran and MolProbity score**

- Word JM et al. (1999) Probe and all-atom contacts. *J Mol Biol* 285:1711-1733. https://doi.org/10.1006/jmbi.1998.2400
- Lovell SC et al. (2003) Ramachandran validation. *Proteins* 50:437-450. https://doi.org/10.1002/prot.10286
- Chen VB et al. (2010) MolProbity. *Acta Cryst D* 66:12-21. https://doi.org/10.1107/S0907444909042073
- Williams CJ et al. (2018) MolProbity updates. *Protein Sci* 27:293-315. https://doi.org/10.1002/pro.3330

**UniProt mapping**

- Velankar S et al. (2013) SIFTS. *Nucleic Acids Res* 41:D483-D489. https://doi.org/10.1093/nar/gks1258
- Dana JM et al. (2019) SIFTS updates. *Nucleic Acids Res* 47:D482-D489. https://doi.org/10.1093/nar/gky1114

**Sequence similarity**

- Steinegger M, Söding J (2017) MMseqs2. *Nat Biotechnol* 35:1026-1028. https://doi.org/10.1038/nbt.3988

**Modeling methods named as examples**

- Riley BT et al. (2021) qFit 3. *Protein Sci* 30:270-285. https://doi.org/10.1002/pro.4001
- Burnley BT, Afonine PV, Adams PD, Gros P (2012) Ensemble refinement. *eLife* 1:e00311. https://doi.org/10.7554/eLife.00311

**Checked against:** main `895ad21`, Schema v0.4.0, API 1.3.0, PDBx/mmCIF 5.420, PDB-IHM 1.29, wwPDB validation dictionary 0.072, 2026-12-10. Production reported API 1.3.0 and Schema 0.4.0 on 2026-12-10.
