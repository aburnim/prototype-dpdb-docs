---
title: Six steps check the density behind the three qFit conformers of Phe196 in PTP1B
short_title: "Walkthrough: an alternate conformation"
options:
  audiences: [biologist, method-developer]
  tier: 4
  checked_against:
    main: e47ceea
    hetstar: ab7b58a
    schema: 0.4.0
    api: 1.3.0
    date: 2026-12-10
---

```{include} _draft.md
```

Phe196 belongs to the allosteric network of the phosphatase PTP1B ([Keedy et al. 2018](https://doi.org/10.7554/eLife.36307)). In PDB 6B8X, the {term}`deposited model` splits Phe196 into two {term}`alternate conformations <alternate conformation>`, and the {term}`qFit model` splits Phe196 into three. This walkthrough uses the {term}`heterogeneity` viewer to ask one question: does the electron density support each of the three qFit {term}`conformers <conformer>`?

**You'll learn**

- How to find a split residue in the sequence lanes and select the residue.
- How to show the conformers of one residue inside the density, clipped to the residue's surroundings.
- How to read the conformer support table, and how to compare with another {term}`model` of the same {term}`entry`.

**You need:** a web browser with WebGL. No account and no software. The screenshots show the qFit model of PDB 6B8X on dev.dynamicpdb.com on 2026-12-10, in the viewer version pinned in main `e47ceea` (hetstar `ab7b58a`). [](heterogeneity-viewer.md) names every control used here.

## Step 1: open the Structure tab of the qFit model

Open the {term}`qFit model` of the {term}`entry`, then the **Structure** tab. The viewer loads the {term}`models <model>` of the entry, with the qFit model as the main model in solid colour and the {term}`deposited model` as a translucent ghost.

```{image} images/gui/hs-overview.png
:alt: The heterogeneity viewer on the qFit model of PDB 6B8X.
:width: 690px
```

The five numbered areas are described in [](heterogeneity-viewer.md). The sequence panel at the bottom (5) is where step 3 starts.

## Step 2: turn on the density maps

Click the **Density** button in the toolbar. The viewer computes the 2Fo-Fc and Fo-Fc maps in the browser from the deposited {term}`structure factors`, so the maps can take several seconds to appear.

```{image} images/gui/hs-density-on.png
:alt: The 3D view with the 2Fo-Fc map shown over the whole model; the Density button is marked 1.
:width: 690px
```

The maps cover the whole {term}`model` at first. Step 4 clips them to one residue.

## Step 3: find Phe196 in the Conformers lane and select the residue

In the **Conformers** lane, the height of each bar is the {term}`conformer count` of that residue, from 1 to 4; taller bars are residues split into more {term}`conformers <conformer>`. Click the bar at position 196. The residue is selected in the lanes and in the 3D view.

```{image} images/gui/hs-residue.png
:alt: The sequence panel with Phe196 selected: the selection chip (1) and the readout line (2).
:width: 690px
```

1. The {term}`selection` chip names the residue: `PHE A/196`.
2. The readout line confirms the choice: `PHE A/196 (pos 196) · 3 conformers`.

To find a residue by number on a long chain, zoom in with `+` first, then click; the readout always names the residue under the pointer.

## Step 4: show the three conformers, clipped to the residue's surroundings

Right-click in the 3D view without dragging. The {term}`selection` panel opens on Phe196:

```{image} images/gui/hs-right-click-map.png
:alt: The selection panel for Phe196.
:width: 500px
```

1. Click the **show conformers** button (4, first button) to expand Phe196 into the three {term}`conformers <conformer>`, coloured as the chips A, B and D (3).
2. Under **Clip around selection** (6), choose **density + model**. The map and the {term}`model` are clipped to a sphere of the set **radius** (7) around Phe196.
3. Close the panel with **Esc**, then scroll in the 3D view to zoom in on the clipped region.

```{image} images/gui/hs-clipped-zoom.png
:alt: Phe196 and the strand around the residue, inside the clipped 2Fo-Fc map.
:width: 595px
```

The 2Fo-Fc map now shows only the density near Phe196, so each conformer can be checked against the density around the conformer.

## Step 5: read the conformer support table

Hover over the **Selection and conformer states** button in the toolbar:

```{image} images/gui/hs-selection-flyout.png
:alt: The selection details for Phe196, with the conformer support table.
:width: 566px
```

The **Conformer support, main model** table (2) gives one row per {term}`conformer`. For Phe196:

| Conformer | {term}`Occupancy <occupancy>` | Mean 2Fo-Fc (σ) | Mean Fo-Fc (σ) | 2Fo-Fc per unit occupancy |
|---|---|---|---|---|
| A | 0.35 | 0.45 | 0.61 | 1.29 |
| B | 0.25 | 0.64 | 0.35 | 2.56 |
| D | 0.40 | 0.34 | 0.44 | 0.85 |

The last column is the 2Fo-Fc mean divided by the occupancy: the viewer shows the same values with **per unit occupancy** ticked.

How to read the table:

- **Mean 2Fo-Fc.** The density at the conformer's atoms, in σ. A split residue shares the residue's electrons among the conformers, so each conformer's density is weaker than the density of a single-conformer residue. All three conformers of Phe196 sit in density below the 1.5σ contour of the map.
- **Mean Fo-Fc.** Positive values mean more density at the conformer's atoms than the {term}`model` accounts for; negative values mean modeled atoms the data do not support. No conformer of Phe196 sits in negative difference density, so the data contradict none of the three.
- **Per unit occupancy.** Conformer B has the lowest occupancy but the most density per unit occupancy; conformer D has the highest occupancy but the least. When conformers differ this much per unit occupancy, the occupancies are worth a second look in the refinement.
- **Occupancy floor.** Rows below the floor (3, here 0.20) are greyed, because a conformer with that little occupancy is too weak to test. All three conformers of Phe196 are above the floor.

The **Bonds** list (4) shows two hydrogen bonds, Leu192 to Phe196 and Phe196 to Glu200, each formed by conformers A, B and D.

## Step 6: compare with the deposited model of the same data

The {term}`deposited model` splits Phe196 into two {term}`conformers <conformer>`, A at {term}`occupancy` 0.52 and B at 0.48 (read from the deposited coordinate {term}`file`). To check those conformers against the same maps, make the deposited model the main {term}`model`: click the **Main view** button (1) on the **Deposited model** card in the models switchboard.

```{image} images/gui/hs-card-buttons.png
:alt: The four buttons of a model card; Main view is marked 1.
:width: 238px
```

The maps, the camera, the {term}`selection` and the clip sphere stay where they are, so steps 4 and 5 now report on the deposited conformers of Phe196 in the same view. The replicas in the switchboard show each model alone, turned like the main view, with the clipped region marked:

```{image} images/gui/hs-replicas.png
:alt: The switchboard replicas of the deposited model (1) and the qFit model (2).
:width: 592px
```

## What this check shows, and what it does not show

- **Shown:** the density and difference density at the atoms of each {term}`conformer`, in one map computed from the deposited {term}`structure factors`, for one residue at a time.
- **Not shown:** whether the conformers of Phe196 move together with the conformers of neighbouring residues. {term}`Altloc <altloc>` letters are assigned per residue, so conformer A of Phe196 and conformer A of Leu192 need not be one state of the protein.
- **Not a verdict:** a residue with weak density in every conformer can still be modeled correctly, and the support values depend on the map and the contour. Use the table to find conformers worth a closer look, then check the refinement.
- **Score of the whole model:** [](compare-fairly.md) and [](what-rscc-means.md) explain how to compare whole-model and per-residue scores between the two {term}`models <model>`.

## Read more: viewer controls, terms and the paper

- Every control used here: [](heterogeneity-viewer.md)
- {term}`Alternate conformation <alternate conformation>`, {term}`occupancy` and {term}`conformer count`: [](dictionary.md)
- The allosteric network that includes Phe196: Keedy DA et al. (2018) *eLife* 7:e36307, https://doi.org/10.7554/eLife.36307

**Checked against:** main `e47ceea` (hetstar `ab7b58a`), Schema v0.4.0, API 1.3.0. Screenshots and table values from the viewer on dev.dynamicpdb.com, 2026-12-10; deposited occupancies read from the coordinate {term}`file` of PDB 6B8X.
