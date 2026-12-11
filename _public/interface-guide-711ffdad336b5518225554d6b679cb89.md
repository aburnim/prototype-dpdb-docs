---
title: Every screen of the website has a numbered picture and a key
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

This guide explains the website one screen at a time. Each screenshot has numbered markers, and the list below the screenshot explains each number.

**You'll learn**

- What each part of the top bar, the search page and the {term}`entry` page does.
- How to read the score bars, the 3D view and the sequence lanes.
- Where to start a single-file download and a bulk download.

**Jump to a screen**

- Every page: [top bar](#gui-top-bar).
- Search: [results](#gui-results) and [filters](#gui-filters).
- One entry: [Overview tab](#gui-entry), [file downloads](#gui-download), [Structure tab](#gui-structure), [Experiment tab](#gui-experiment), [Sequence tab](#gui-sequence) and [Versions tab](#gui-versions).

:::{note} The screenshots come from dev, so some values differ from production
The screenshots were taken on 2026-12-10 at dev.dynamicpdb.com, which runs the same website code as production (main `e47ceea`) with a separate database. For example, the computed {term}`RSCC` values shown here are not on production yet. The examples are PDB 6B8X and PDB 3F8X.

All screenshots show a logged-out visitor. Submission and review screens need an account with permission, and are not shown.
:::

(gui-top-bar)=
## The top bar is the same on every page

![The top bar with seven numbered controls.](images/gui/header.png)

1. **Home.** The logo returns to the start page.

   ```{image} images/gui/header-1.png
   :alt: Close-up of Home, marked 1 on the screen above.
   :width: 173px
   :align: left
   ```

2. **Browse.** Opens the [search results](#gui-results) and the [filters](#gui-filters).

   ```{image} images/gui/header-2.png
   :alt: Close-up of Browse, marked 2 on the screen above.
   :width: 160px
   :align: left
   ```

3. **Download.** Explains bulk download, and offers the download script. See [Download and checksum](download-and-checksum.md).

   ```{image} images/gui/header-3.png
   :alt: Close-up of Download, marked 3 on the screen above.
   :width: 160px
   :align: left
   ```

4. **About.** Opens the documentation.

   ```{image} images/gui/header-4.png
   :alt: Close-up of About, marked 4 on the screen above.
   :width: 160px
   :align: left
   ```

5. **Notice.** States that the registry is in development and that external submissions are closed.

   ```{image} images/gui/header-5.png
   :alt: Close-up of Notice, marked 5 on the screen above.
   :width: 341px
   :align: left
   ```

6. **Search.** Finds {term}`entries <entry>` by text or {term}`PDB ID`, and shows the results on the Browse page.

   ```{image} images/gui/header-6.png
   :alt: Close-up of Search, marked 6 on the screen above.
   :width: 337px
   :align: left
   ```

7. **Log in.** Signs in through GitHub. Reading and downloading need no account.

   ```{image} images/gui/header-7.png
   :alt: Close-up of Log in, marked 7 on the screen above.
   :width: 140px
   :align: left
   ```

(gui-results)=
## Search results list one card per entry

A search for 6B8X finds one {term}`entry`:

![Search results for 6B8X as one entry card.](images/gui/browse-cards.png)

1. **Filter models.** Opens the [filters](#gui-filters).

   ```{image} images/gui/browse-cards-1.png
   :alt: Close-up of Filter models, marked 1 on the screen above.
   :width: 157px
   :align: left
   ```

2. **Download hint.** States the two ways to start a bulk download: **Select** on one {term}`entry`, or a filter that selects many {term}`models <model>` at once.

   ```{image} images/gui/browse-cards-2.png
   :alt: Close-up of Download hint, marked 2 on the screen above.
   :width: 1128px
   :align: left
   ```

3. **Layout.** Shows the same results as **Cards**, as a **Table** (below) or as a **Grid** of structure images.

   ```{image} images/gui/browse-cards-3.png
   :alt: Close-up of Layout, marked 3 on the screen above.
   :width: 235px
   :align: left
   ```

4. **Entry.** The {term}`PDB ID` and the entry ID, such as `dpdb_v2rohesu`. Opens the entry page.

   ```{image} images/gui/browse-cards-4.png
   :alt: Close-up of Entry, marked 4 on the screen above.
   :width: 160px
   :align: left
   ```

5. **Experiment facts.** {term}`Experimental method <experimental method>`, {term}`resolution` and {term}`space group`.

   ```{image} images/gui/browse-cards-5.png
   :alt: Close-up of Experiment facts, marked 5 on the screen above.
   :width: 160px
   :align: left
   ```

6. **Select.** Adds models of this entry to the download {term}`selection`. The selection is kept while you move between pages and searches.

   ```{image} images/gui/browse-cards-6.png
   :alt: Close-up of Select, marked 6 on the screen above.
   :width: 318px
   :align: left
   ```

The **Table** layout shows one row per entry, with columns for title, method, resolution, space group, {term}`ligands <ligand>`, the update date and **Select**:

![The same search in the Table layout.](images/gui/browse-table.png)

1. **Layout.** The current layout is highlighted.

(gui-filters)=
## Filters narrow the results to models, and the page address keeps the filters

Here, the Browse page shows only {term}`Multiconformer <model type>` {term}`models <model>`:

![The Browse page filtered to Multiconformer models.](images/gui/browse-filters.png)

1. **Filter models.** The panel has three groups of filters: **Entry**, **Model** and **Scores**.

   ```{image} images/gui/browse-filters-1.png
   :alt: Close-up of Filter models, marked 1 on the screen above.
   :width: 158px
   :align: left
   ```

2. **Entry filters.** Method, {term}`resolution` range, source organism, UniProt accession, and a {term}`CCD identifier` in the {term}`ligand` or {term}`cofactor` lists.

   ```{image} images/gui/browse-filters-2.png
   :alt: Close-up of Entry filters, marked 2 on the screen above.
   :width: 302px
   :align: left
   ```

3. **Model filters.** {term}`Model type <model type>` (Multiconformer is ticked here), {term}`purpose`, source (PDB archive or Dynamic PDB deposit), {term}`PDB ID` of the {term}`model`, data level, compound in the coordinate {term}`file`, protein chains and residues. The Scores group, further down, sets ranges for {term}`R-work`, {term}`R-free`, {term}`RSCC`, {term}`clashscore` and the other {term}`metrics <metric>`.

   ```{image} images/gui/browse-filters-3.png
   :alt: Close-up of Model filters, marked 3 on the screen above.
   :width: 144px
   :align: left
   ```

4. **Result count.** With a filter on, the results are {term}`models <model>`, not entries. Each model is shown with the {term}`entry` the model belongs to.

   ```{image} images/gui/browse-filters-4.png
   :alt: Close-up of Result count, marked 4 on the screen above.
   :width: 708px
   :align: left
   ```

5. **Same search in the API.** The `GET /v1/models` request that returns the same results, with a **Copy** button.

   ```{image} images/gui/browse-filters-5.png
   :alt: Close-up of Same search in the API, marked 5 on the screen above.
   :width: 165px
   :align: left
   ```

6. **Select all results.** Adds every result of the search to the download {term}`selection`.

   ```{image} images/gui/browse-filters-6.png
   :alt: Close-up of Select all results, marked 6 on the screen above.
   :width: 169px
   :align: left
   ```

The filters are part of the page address, such as `/browse?model_type=Multiconformer`, so a filtered search can be bookmarked or shared as a link.

(gui-entry)=
## The entry page shows one model at a time, next to the other models of the entry

Here, the {term}`qFit model` of PDB 6B8X is open on the Overview tab:

![The entry page of PDB 6B8X with the qFit model open on the Overview tab.](images/gui/model-overview.png)

1. **Identity.** The title of the open {term}`model`, the {term}`PDB ID` and the {term}`entry` ID.

   ```{image} images/gui/model-overview-1.png
   :alt: Close-up of Identity, marked 1 on the screen above.
   :width: 189px
   :align: left
   ```

2. **Take the tour.** A step-by-step tour of this page.

   ```{image} images/gui/model-overview-2.png
   :alt: Close-up of Take the tour, marked 2 on the screen above.
   :width: 160px
   :align: left
   ```

3. **Select for download.** Adds models of this entry to the download {term}`selection`.

   ```{image} images/gui/model-overview-3.png
   :alt: Close-up of Select for download, marked 3 on the screen above.
   :width: 193px
   :align: left
   ```

4. **Download files.** Downloads one {term}`file` of the open model. See [below](#gui-download).

   ```{image} images/gui/model-overview-4.png
   :alt: Close-up of Download files, marked 4 on the screen above.
   :width: 177px
   :align: left
   ```

5. **Models panel.** Every model of the entry, with the program, the date and five scores: {term}`R-work`, {term}`R-free`, {term}`RSCC`, {term}`clashscore` and {term}`MolProbity score`. Click a model to open that model. A small purple square marks the best value among these models, which is not the same as good; see [Compare fairly](compare-fairly.md).

   ```{image} images/gui/model-overview-5.png
   :alt: Close-up of Models panel, marked 5 on the screen above.
   :width: 360px
   :align: left
   ```

6. **Tabs.** **Overview** (shown here), [**Structure**](#gui-structure), [**Experiment**](#gui-experiment), [**Sequence**](#gui-sequence) and [**Versions**](#gui-versions). The Sequence tab appears only when the entry has polymer sequences or similar entries.

   ```{image} images/gui/model-overview-6.png
   :alt: Close-up of Tabs, marked 6 on the screen above.
   :width: 1086px
   :align: left
   ```

7. **Evaluations.** Each score of the open model on one fixed scale, from poor (red) through fair (yellow) to good (green). The purple marker is the open model, the grey markers are the other models, and the value is on the right. A dash means no value, not zero.

   ```{image} images/gui/model-overview-7.png
   :alt: Close-up of Evaluations, marked 7 on the screen above.
   :width: 1066px
   :align: left
   ```

8. **Compounds in this file.** Every compound in the coordinate file, except polymer chains and water. Each has the number of copies and a tag: {term}`Ligand <ligand>`, {term}`Cofactor <cofactor>`, Buffer or Needs review. Open a row to list each copy by chain and residue number.

   ```{image} images/gui/model-overview-8.png
   :alt: Close-up of Compounds in this file, marked 8 on the screen above.
   :width: 160px
   :align: left
   ```

9. **Data.** The files of the model, by {term}`processing level`: {term}`L0` raw, {term}`L1` processed, {term}`L2` models and {term}`L3` evaluations. Click a file name to open the file details.

   ```{image} images/gui/model-overview-9.png
   :alt: Close-up of Data, marked 9 on the screen above.
   :width: 1098px
   :align: left
   ```

On entries with {term}`polymer entity` data, a **Macromolecules** table also lists each molecule with chains, length, organism, UniProt accession and {term}`mutations <mutation>`.

(gui-download)=
## The Download files menu gets one file of the open model

The menu lists only the {term}`files <file>` that the open {term}`model` has:

![The Download files menu of the qFit model.](images/gui/model-download-menu.png)

1. **FASTA Sequence.** The polymer sequences of the {term}`entry`.
2. **Coordinates (CIF).** The coordinate {term}`file` of the open {term}`model`.
3. **Structure Factors (CIF).** The reflection data the model was refined against.

To check a downloaded file, compare your SHA-256 with the value in the file details. See [Download and checksum](download-and-checksum.md).

(gui-structure)=
## The Structure tab compares models in 3D, against the experimental data

The tab opens the {term}`heterogeneity` viewer, shown here with three {term}`models <model>` of PDB 6B8X. [Heterogeneity viewer](heterogeneity-viewer.md) explains every control.

![The heterogeneity viewer on the Structure tab, with three models of PDB 6B8X.](images/gui/model-structure.png)

1. **Entry summary.** The experiment (method, {term}`resolution`, {term}`space group`, temperature and pH), the source of the sample, a summary of the main {term}`model`, the scores of each model, and the {term}`files <file>`.

   ```{image} images/gui/model-structure-1.png
   :alt: Close-up of Entry summary, marked 1 on the screen above.
   :width: 280px
   :align: left
   ```

2. **3D view.** Rotate and zoom the structure. Click a residue to expand the alternate {term}`conformers <conformer>`, with {term}`occupancy`, mean {term}`B-factor` and support in the density.

   ```{image} images/gui/model-structure-2.png
   :alt: Close-up of 3D view, marked 2 on the screen above.
   :width: 414px
   :align: left
   ```

3. **Models switchboard.** One card per model of the {term}`entry`. The buttons on a card show or hide the model, and set the reference model (**REF**). For an {term}`ensemble`, the slider steps through the {term}`members <member>` (here 1 of 8).

   ```{image} images/gui/model-structure-3.png
   :alt: Close-up of Models switchboard, marked 3 on the screen above.
   :width: 160px
   :align: left
   ```

4. **Display controls.** Turn on the electron density, and change how the models are drawn and colored. The density maps are computed in the browser from the deposited {term}`structure factors`.

   ```{image} images/gui/model-structure-4.png
   :alt: Close-up of Display controls, marked 4 on the screen above.
   :width: 160px
   :align: left
   ```

5. **Sequence lanes.** One chain at a time, chosen in the chain menu, with lanes of per-residue values such as {term}`conformer count`. Click to select a residue, drag to select a range, and pinch or press `+` and `−` to zoom. Residues selected here are also selected in the 3D view.

   ```{image} images/gui/model-structure-5.png
   :alt: Close-up of Sequence lanes, marked 5 on the screen above.
   :width: 145px
   :align: left
   ```

(gui-experiment)=
## The Experiment tab lists the conditions and statistics of the experiment

Each section appears only when the coordinate {term}`file` holds the values, so the tab is shorter for some {term}`entries <entry>`:

![The Experiment tab of the qFit model of PDB 6B8X.](images/gui/model-experiment.png)

1. **Experimental data snapshot.** Method, {term}`resolution` and R values.

   ```{image} images/gui/model-experiment-1.png
   :alt: Close-up of Experimental data snapshot, marked 1 on the screen above.
   :width: 541px
   :align: left
   ```

2. **Crystal data.** {term}`Space group <space group>` and unit cell.

   ```{image} images/gui/model-experiment-2.png
   :alt: Close-up of Crystal data, marked 2 on the screen above.
   :width: 541px
   :align: left
   ```

3. **Data collection.** Statistics overall and in the highest-resolution shell, such as the {term}`Wilson B`.

   ```{image} images/gui/model-experiment-3.png
   :alt: Close-up of Data collection, marked 3 on the screen above.
   :width: 1066px
   :align: left
   ```

4. **Refinement statistics.** Cross-validation method, resolution range, reflections used, {term}`free set` size, completeness, R values and mean isotropic B.

   ```{image} images/gui/model-experiment-4.png
   :alt: Close-up of Refinement statistics, marked 4 on the screen above.
   :width: 541px
   :align: left
   ```

5. **RMS deviations.** Deviation from ideal geometry for bonds, angles, chirality, planarity and dihedrals, with the number of restraints.

   ```{image} images/gui/model-experiment-5.png
   :alt: Close-up of RMS deviations, marked 5 on the screen above.
   :width: 541px
   :align: left
   ```

6. **Software.** Each program, the purpose and the version.

   ```{image} images/gui/model-experiment-6.png
   :alt: Close-up of Software, marked 6 on the screen above.
   :width: 541px
   :align: left
   ```

When recorded, the crystallization pH and temperature and the {term}`collection temperature` also have sections of their own.

(gui-sequence)=
## The Sequence tab plots per-residue values along each chain

This example is PDB 3F8X on dev:

![The Sequence tab of PDB 3F8X on dev.](images/gui/entry-sequence.png)

1. **Chain.** The chain to plot, with the molecule name, the organism and the chain length.

   ```{image} images/gui/entry-sequence-1.png
   :alt: Close-up of Chain, marked 1 on the screen above.
   :width: 124px
   :align: left
   ```

2. **Fit.** Fits the whole chain in the lanes; `+` and `−` zoom.

   ```{image} images/gui/entry-sequence-2.png
   :alt: Close-up of Fit, marked 2 on the screen above.
   :width: 159px
   :align: left
   ```

3. **Lanes.** Secondary structure, then per-residue lanes such as unobserved residues, {term}`B-factor`, average {term}`occupancy`, {term}`RSCC` and the backbone spread between {term}`models <model>`.

   ```{image} images/gui/entry-sequence-3.png
   :alt: Close-up of Lanes, marked 3 on the screen above.
   :width: 1084px
   :align: left
   ```

Below the lanes, the tab lists any {term}`entries <entry>` with similar sequences, with the identity and coverage of each. See [Find an entry by PDB ID](find-entry-by-pdb-id.md).

(gui-versions)=
## The Versions tab lists the versions of the record

The {term}`qFit model` has one version so far:

![The Versions tab of the qFit model.](images/gui/model-versions.png)

1. **Columns.** Version number, date, type or reason, and the change.
2. **A version.** The reason here is "Initial sync".

An {term}`entry` or {term}`model` ID always opens the newest approved version. Each version is a {term}`revision`; see [Data organization](data-organization.md).

## Read more: tasks, terms and tutorials

- Find the page for a task: [What do you want to do?](what-do-you-want-to-do.md)
- Any word on these screens: [Dictionary](dictionary.md)
- Bulk download of a {term}`selection`, from the panel or by script: [Download and checksum](download-and-checksum.md)
- The same answer from the website, the shell and Python: [Tutorial: one question, four routes](tutorial-four-routes.md)

**Checked against:** main `e47ceea`, Schema v0.4.0, API 1.3.0. Screenshots from dev.dynamicpdb.com, 2026-12-10, regenerated with `scripts/gui/capture.cjs` and `scripts/gui/annotate.py`.
