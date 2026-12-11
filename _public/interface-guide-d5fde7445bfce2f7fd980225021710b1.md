---
title: Each screen of the website, with every control numbered
short_title: Interface guide
options:
  audiences: [all]
  tier: 3
  checked_against:
    main: e47ceea
    schema: 0.4.0
    api: 1.3.0
    date: 2026-12-10
---

```{include} _draft.md
```

This guide walks through the website from the top bar to the Download page. Each screenshot carries numbered markers, and the list under each screenshot explains the control with that number.

:::{note} Where the screenshots come from
The screenshots were taken on 2026-12-10 at dev.dynamicpdb.com, which runs the same website code as production (main `e47ceea`) with a separate database. The examples are PDB 6B8X and PDB 3F8X on dev. Dev can show values that production does not show yet: the computed {term}`RSCC` values in these screenshots are one example. All screenshots show a logged-out visitor; submission and review screens need an account with permission and are not shown.
:::

**You'll learn**

- What each part of the top bar, the search page and the {term}`entry` page does.
- How to read the Evaluations bars, the {term}`models <model>` switchboard and the sequence lanes.
- Where to start a single-file download and a bulk download.

## The top bar is the same on every page

![The top bar with seven numbered controls.](images/gui/header.png)

1. **Home.** The logo returns to the start page.
2. **Browse.** Search results and the filter panel; see the next two sections.
3. **Download.** The bulk download page, at the end of this guide.
4. **About.** The documentation.
5. **Notice.** The registry is in development, and external submissions are closed.
6. **Search.** Searches {term}`entries <entry>` by text or by {term}`PDB ID`, and opens the results on the Browse page.
7. **Log in.** Signs in through GitHub. Reading and downloading need no account; only accounts with permission can submit or review.

## Search results list one card per entry

![Search results for 6B8X as one entry card.](images/gui/browse-cards.png)

1. **Filter models.** The filter panel; see the next section.
2. **Download hint.** Bulk download starts from **Select** on an {term}`entry`, or from a filter that selects many {term}`models <model>` at once.
3. **Layout.** Shows the same results as **Cards**, as a **Table** (below) or as a **Grid** of structure images.
4. **Entry.** The {term}`PDB ID` and the entry ID, such as `dpdb_v2rohesu`. Opens the entry page.
5. **Experiment facts.** {term}`Experimental method <experimental method>`, {term}`resolution` and {term}`space group`.
6. **Select.** Adds models of this entry to the download {term}`selection`. The selection stays while you move between pages and searches.

The **Table** layout shows one row per entry, with columns for title, method, resolution, space group, {term}`ligands <ligand>`, the update date and **Select**:

![The same search in the Table layout.](images/gui/browse-table.png)

1. **Layout.** The current layout is highlighted.

## Filters narrow the results to models, and the URL keeps the filters

![The Browse page filtered to Multiconformer models.](images/gui/browse-filters.png)

1. **Filter models.** The panel holds three groups of filters: {term}`Entry <entry>`, {term}`Model <model>` and Scores.
2. **Entry filters.** Method, {term}`resolution` range, source organism, UniProt accession, and a {term}`CCD identifier` in the {term}`ligand` or {term}`cofactor` lists.
3. **Model filters.** {term}`Model type <model type>` (ticked here: Multiconformer), {term}`purpose`, source (PDB archive or Dynamic PDB deposit), the model's own {term}`PDB ID`, data level, compound in the coordinate {term}`file`, protein chains and residues. The Scores group further down sets ranges for {term}`R-work`, {term}`R-free`, {term}`RSCC`, {term}`clashscore` and the other {term}`metrics <metric>`.
4. **Result count.** With a filter set, each result is one {term}`model` shown with the entry, not one entry.
5. **Same search in the API.** The `GET /v1/models` request that returns the same results, with a **Copy** button.
6. **Select all results.** Adds every result of the search to the download {term}`selection`.

The filters are part of the page address, such as `/browse?model_type=Multiconformer`, so a filtered search can be bookmarked or shared as a link.

## The entry page shows one model at a time, next to the other models of the entry

![The entry page of PDB 6B8X with the qFit model open on the Overview tab.](images/gui/model-overview.png)

1. **Identity.** The title of the open {term}`model`, the {term}`PDB ID` and the {term}`entry` ID.
2. **Take the tour.** A step-by-step tour of this page.
3. **Select for download.** Adds models of this entry to the download {term}`selection`.
4. **Download files.** Downloads one {term}`file` of the open model; see the next section.
5. **Models panel.** Every model of the entry, with the program and date, and the {term}`R-work`, {term}`R-free`, {term}`RSCC`, {term}`clashscore` and {term}`MolProbity score`. Click a model to open it; the open model is highlighted. A small purple square marks the best value among the models of the entry. Best among these models is not the same as good; see [](compare-fairly.md).
6. **Tabs.** **Overview**, **Structure**, **Experiment**, **Sequence** and **Versions**, described below. The Sequence tab appears when the entry has polymer sequences or similar entries.
7. **Evaluations.** Each score of the open model on one fixed scale, from poor (red) through fair (yellow) to good (green). The purple marker is the open model, the grey markers are the other models, and the value is on the right. A dash means no value, not zero.
8. **Compounds in this file.** Every compound the coordinate file holds outside the polymer chains, except water, with the number of copies and a tag: {term}`Ligand <ligand>`, {term}`Cofactor <cofactor>`, Buffer or Needs review. Open a row to list each copy by chain and residue number.
9. **Data.** The files of the model by {term}`processing level`: {term}`L0` raw, {term}`L1` processed, {term}`L2` models and {term}`L3` evaluations. Click a file name to open the file details.

On entries with {term}`polymer entity` data, a **Macromolecules** table also lists each molecule with chains, length, organism, UniProt accession and {term}`mutations <mutation>`.

## Download files gets one file of the open model

![The Download files menu of the qFit model.](images/gui/model-download-menu.png)

1. **FASTA Sequence.** The polymer sequences of the {term}`entry`.
2. **Coordinates (CIF).** The coordinate {term}`file` of the open {term}`model`.
3. **Structure Factors (CIF).** The reflection data the model was refined against.

The menu lists only the files the open model has. To check a downloaded file, compare the SHA-256 on the file details with your own: see [](download-and-checksum.md).

## The Structure tab compares models in 3D, against the experimental data

![The heterogeneity viewer on the Structure tab, with three models of PDB 6B8X.](images/gui/model-structure.png)

1. **Entry summary.** The experiment: method, {term}`resolution`, {term}`space group`, temperature and pH. The source: organism, UniProt accession, PDB links, authors and paper. Then the main {term}`model` (atoms, residues, residues with {term}`alternate conformations <alternate conformation>`, {term}`R-work` and {term}`R-free`), the catalogue {term}`metrics <metric>` of each model, and the {term}`files <file>`.
2. **3D view.** Rotate, zoom and click residues. Click a residue to expand the alternate {term}`conformers <conformer>`, with {term}`occupancy`, mean {term}`B-factor` and support in the density.
3. **Models switchboard.** One box per model of the {term}`entry`. The box buttons show or hide the model and set the reference model (**REF**). Each box gives the kind, {term}`member count`, offset from the main model, {term}`altloc` count and file size. For an {term}`ensemble`, the slider steps through the {term}`members <member>` (here 1 of 8).
4. **Display controls.** Electron density and display style. The {term}`2mFo-DFc <2mFo-DFc map>` and {term}`mFo-DFc maps <mFo-DFc map>` are computed in the browser from the deposited {term}`structure factors`; mFo-DFc is drawn at +3σ (green) and −3σ (red). Per-residue metrics can be painted onto the density, and the style controls set representation, coloring and B-factor display.
5. **Sequence lanes.** One chain at a time, chosen in the chain menu, with residue counts (modeled, unmodeled, residues with alternates, mean B) and metric lanes such as {term}`conformer count`. Click to select a residue, drag to select a range, Shift-click to add, and pinch or press `+` and `−` to zoom. {term}`Selections <selection>` are linked to the 3D view.

## The Experiment tab lists the conditions and statistics of the experiment

![The Experiment tab of the qFit model of PDB 6B8X.](images/gui/model-experiment.png)

1. **Experimental data snapshot.** Method, {term}`resolution` and R values.
2. **Crystal data.** {term}`Space group <space group>` and unit cell.
3. **Data collection.** Statistics overall and in the highest-resolution shell, such as the {term}`Wilson B`.
4. **Refinement statistics.** Cross-validation method, resolution range, reflections used, {term}`free set` size, completeness, R values and mean isotropic B.
5. **RMS deviations.** Deviation from ideal geometry for bonds, angles, chirality, planarity and dihedrals, with the number of restraints.
6. **Software.** Each program, the purpose and the version.

Each section appears only when the coordinate {term}`file` holds the values, so the tab is shorter for some {term}`entries <entry>`. Crystallization pH and temperature, and the {term}`collection temperature`, appear in sections of their own when recorded.

## The Sequence tab plots per-residue values along each chain

![The Sequence tab of PDB 3F8X on dev.](images/gui/entry-sequence.png)

1. **Chain.** The chain to plot, with the molecule name, the organism and the chain length.
2. **Fit.** Fits the whole chain in the lanes; `+` and `−` zoom.
3. **Lanes.** Secondary structure, then per-residue lanes such as unobserved residues, {term}`B-factor`, average {term}`occupancy`, {term}`RSCC` and the backbone spread between {term}`models <model>`.

Below the lanes, {term}`entries <entry>` with similar sequences are listed when the search found any, with identity and coverage for each; see [](find-entry-by-pdb-id.md).

## The Versions tab lists the versions of the record

![The Versions tab of the qFit model.](images/gui/model-versions.png)

1. **Columns.** Version number, date, type or reason, and the change.
2. **A version.** Here the first and only version, with the reason "Initial sync".

An {term}`entry` or {term}`model` ID always opens the newest approved version. See [](data-organization.md) for how {term}`revisions <revision>` work.

## Bulk download collects a selection into one archive or a script run

The **Select** buttons on the Browse page and the {term}`entry` page add {term}`models <model>` to one {term}`selection`, which stays while you move between pages. The download panel at the bottom of the page then builds one archive of the selection. The Download page explains each step:

![The first sections of the Download page.](images/gui/download-page.png)

1. **How it works.** Select models, open the download panel and choose the {term}`files <file>`: `original_mmcif` (the PDB coordinate file of {term}`Deposited models <deposited model>`), `modified_coordinates` (the coordinate files of the other models) or `all_files`. The zip holds a `manifest.tsv` with the status and SHA-256 of every file.
2. **Limits.** One archive holds at most 10 GB. Files over 1 GiB are linked, not copied. An archive is kept for 7 days, and a saved selection indefinitely.
3. **Reuse.** PDB archive files and Prism models are CC0 1.0. Files deposited by others show "{term}`Reuse terms <reuse terms>` not yet confirmed by the depositor" until the depositor confirms.
4. **Download with a script.** For more than one archive holds, the Python script downloads the same files one by one and checks each SHA-256.

[](download-and-checksum.md) and [](tutorial-four-routes.md) show the same steps from the API.

## Read more: tasks, terms and tutorials

- Find the page for a task: [](what-do-you-want-to-do.md)
- Any word on these screens: [](dictionary.md)
- The same answer from the website, the shell and Python: [](tutorial-four-routes.md)

**Checked against:** main `e47ceea`, Schema v0.4.0, API 1.3.0. Screenshots from dev.dynamicpdb.com, 2026-12-10, regenerated with `scripts/gui/capture.cjs` and `scripts/gui/annotate.py`.
