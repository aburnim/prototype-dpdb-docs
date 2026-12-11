---
title: The density contradicts none of the three qFit conformers of Phe196 in PTP1B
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

Phe196 belongs to the allosteric network of the phosphatase PTP1B ([Keedy et al. 2018](https://doi.org/10.7554/eLife.36307)). In PDB 6B8X, the {term}`deposited model` splits Phe196 into two {term}`alternate conformations <alternate conformation>`, and the {term}`qFit model` splits Phe196 into three. This walkthrough uses the {term}`heterogeneity` viewer to ask one question.

- **Question:** does the electron density support each of the three qFit {term}`conformers <conformer>`?
- **Short answer:** the density is weak for all three, and contradicts none of them. The {term}`occupancies <occupancy>` of conformers B and D are worth checking in the refinement.

**You'll learn**

- How to find and select a residue modeled in several positions.
- How to view the conformers of one residue inside the nearby density.
- How to read the conformer support table, and compare with another {term}`model` of the same {term}`entry`.

**You need:** a web browser with WebGL. No account or other software is needed.

The screenshots show the qFit model of PDB 6B8X on dev.dynamicpdb.com on 2026-12-10, in the viewer version pinned in main `e47ceea` (hetstar `ab7b58a`). [Heterogeneity viewer](heterogeneity-viewer.md) names every control used here.

## Step 1: open the Structure tab of the qFit model

Open the {term}`qFit model` of the {term}`entry`, then the **Structure** tab. The viewer loads the {term}`models <model>` of the entry, with the qFit model in solid color (the main model) and the {term}`deposited model` as a translucent copy.

```{image} images/gui/hs-overview.png
:alt: The heterogeneity viewer on the qFit model of PDB 6B8X.
:width: 690px
```

Step 3 uses the sequence panel at the bottom (5). [Heterogeneity viewer](heterogeneity-viewer.md) describes all five numbered areas.

## Step 2: turn on the density maps

Click the **Density** button in the toolbar. The viewer computes the 2Fo-Fc and Fo-Fc maps in the browser from the deposited {term}`structure factors`, so the maps can take several seconds to appear.

```{image} images/gui/hs-density-on.png
:alt: The 3D view with the 2Fo-Fc map shown over the whole model; the Density button is marked 1.
:width: 690px
```

The maps cover the whole {term}`model` at first. Step 4 limits the view to one residue.

## Step 3: find Phe196 in the Conformers lane and select the residue

In the **Conformers** lane, the height of each bar is the {term}`conformer count` of that residue, from 1 to 4. Click the bar at position 196. Phe196 is now selected in the lanes and in the 3D view.

```{image} images/gui/hs-residue.png
:alt: The sequence panel with Phe196 selected: the selection chip (1) and the readout line (2).
:width: 690px
```

1. The selection chip names the residue: `PHE A/196`.
2. The readout line confirms the choice: `PHE A/196 (pos 196) · 3 conformers`.

To find a residue by number on a long chain, zoom in with `+` first, then click; the readout always names the residue under the pointer.

## Step 4: show the three conformers and the nearby density

Right-click in the 3D view without dragging. The selection panel opens on Phe196:

```{image} images/gui/hs-right-click-map.png
:alt: The selection panel for Phe196.
:width: 500px
```

1. Click the **show conformers** button (4, first button) to show all three {term}`conformers <conformer>`. The colors match the chips A, B and D (3).
2. Under **Clip around selection** (6), choose **density + model**. The view now shows only a sphere around Phe196, with the **radius** set in (7).
3. Close the panel with **Esc**, then scroll in the 3D view to zoom in.

```{image} images/gui/hs-clipped-zoom.png
:alt: Phe196 and the strand around the residue, inside the clipped 2Fo-Fc map.
:width: 595px
```

Only the 2Fo-Fc density near Phe196 remains, so each conformer can be checked against the density around the conformer.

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

The last column is the 2Fo-Fc mean divided by the occupancy. The viewer shows the same values with **per unit occupancy** ticked.

The table says three things about Phe196:

- **All three conformers sit in weak density.** Mean 2Fo-Fc is the density at the conformer's atoms, in σ. All three values are below the 1.5σ contour of the map. Some weakening is expected for a split residue, because the conformers share the electrons of one residue.
- **The data contradict none of the three.** Mean Fo-Fc is the difference density. A positive value means more density than the {term}`model` accounts for, and a negative value means atoms the data do not support. All three values are positive.
- **The occupancies of B and D are worth checking in the refinement.** Conformer B has the lowest occupancy but the most density per unit occupancy. Conformer D has the highest occupancy but the least.

The viewer greys out a conformer below the occupancy floor (3, here 0.20), because so little occupancy is too weak to test. All three conformers of Phe196 are above the floor.

The **Bonds** list (4) shows two hydrogen bonds, Leu192 to Phe196 and Phe196 to Glu200, each formed by conformers A, B and D.

## Step 6: compare with the deposited model of the same data

The {term}`deposited model` splits Phe196 into two {term}`conformers <conformer>`, A at {term}`occupancy` 0.52 and B at 0.48 (read from the deposited coordinate {term}`file`). To check those two against the same maps, find the **Deposited model** card in the {term}`models <model>` switchboard, and click the **Main view** button (1).

```{image} images/gui/hs-card-buttons.png
:alt: The four buttons of a model card; Main view is marked 1.
:width: 238px
```

The maps, the camera, the selection and the sphere stay where they are. Repeat steps 4 and 5 to read the support table for the deposited conformers.

The small views in the switchboard show each model alone, turned like the main view, with the sphere marked:

```{image} images/gui/hs-replicas.png
:alt: The switchboard replicas of the deposited model (1) and the qFit model (2).
:width: 592px
```

## The check covers one residue, and is not a verdict

- **What the check shows:** the density and difference density at the atoms of each {term}`conformer`, for one residue at a time, in maps computed from the deposited {term}`structure factors`.
- **What the check does not show:** whether the conformers of Phe196 move together with the conformers of neighbouring residues. {term}`Altloc <altloc>` letters are assigned per residue, so conformer A of Phe196 and conformer A of Leu192 need not be one state of the protein.
- **How to use the result:** a residue with weak density in every conformer can still be modeled correctly. Use the table to find conformers worth a closer look, then check the refinement.

To compare scores between the two {term}`models <model>`, see [Compare fairly](compare-fairly.md) and [What RSCC means](what-rscc-means.md).

## Read more: viewer controls, terms and the paper

- Every control used here: [Heterogeneity viewer](heterogeneity-viewer.md)
- {term}`Alternate conformation <alternate conformation>`, {term}`occupancy` and {term}`conformer count`: [Dictionary](dictionary.md)
- The allosteric network that includes Phe196: Keedy DA et al. (2018) *eLife* 7:e36307, https://doi.org/10.7554/eLife.36307

**Checked against:** main `e47ceea` (hetstar `ab7b58a`), Schema v0.4.0, API 1.3.0. Screenshots and table values from the viewer on dev.dynamicpdb.com, 2026-12-10; deposited occupancies read from the coordinate {term}`file` of PDB 6B8X.
