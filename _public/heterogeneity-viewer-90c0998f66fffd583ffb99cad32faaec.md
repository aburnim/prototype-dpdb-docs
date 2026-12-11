---
title: The heterogeneity viewer has five areas, and this page explains every control
short_title: Heterogeneity viewer
options:
  audiences: [biologist, computational, method-developer]
  tier: 3
  checked_against:
    main: e47ceea
    hetstar: ab7b58a
    schema: 0.4.0
    api: 1.3.0
    date: 2026-12-10
---

```{include} _draft.md
```

The {term}`heterogeneity` viewer opens on the Structure tab of a {term}`model`. The viewer shows three things together: the models of one {term}`entry` in 3D, the electron density, and per-residue values along the sequence.

This page is a reference: look up a control by panel. To learn by doing, start with [Walkthrough: an alternate conformation](walkthrough-alternate-conformation.md).

:::{note} Version and source of the screenshots
The viewer is a prototype under active development, so controls can move or change name. This page describes the viewer version pinned in main `e47ceea` (hetstar `ab7b58a`). The screenshots show the {term}`qFit model` of PDB 6B8X on dev.dynamicpdb.com on 2026-12-10, as a logged-out visitor.
:::

**You'll learn**

- What each button, menu and panel of the viewer does.
- How to select residues in the 3D view and in the sequence lanes.

## The viewer has five areas

The numbers match the screenshot, and each link opens the section on that area.

```{image} images/gui/hs-overview.png
:alt: The heterogeneity viewer with five numbered areas.
:width: 690px
```

1. **[Entry panel](#viewer-entry-panel).** The {term}`entry` and the main {term}`model` in brief.
2. **3D view.** The models of the entry.
   - Drag to rotate, and scroll or pinch to zoom.
   - Click a residue to select the residue.
   - Right-click without dragging to open the [selection panel](#viewer-selection-panel).
3. **[Toolbar](#viewer-toolbar).** The style board, the density maps, the selection details and full screen.
4. **[Models switchboard](#viewer-switchboard).** One card per model of the entry.
5. **[Sequence panel](#viewer-sequence).** One chain at a time, with lanes of per-residue values, linked to the 3D view.

Three words come up on every panel:

- **Main model:** the model the tools act on, drawn in solid color. The default is the {term}`qFit model`. Clicks in the 3D view, the sequence lanes and the {term}`conformer` tools all apply to the main model.
- **Ghost:** any other model of the entry, drawn translucent. The {term}`deposited model` is shown as a ghost when the viewer loads.
- **Collapsed residue:** a residue drawn with only the highest-occupancy {term}`conformer`. Every residue of the main model starts collapsed, and can be expanded.

(viewer-toolbar)=
## The toolbar opens the style board, the maps and the selection details

```{image} images/gui/hs-toolbar-map.png
:alt: The four toolbar buttons, numbered.
:width: 318px
```

1. **Style board.** How each {term}`model` is drawn and colored, and how the 2Fo-Fc map is colored.
2. **Density.** Click to show or hide the 2Fo-Fc and Fo-Fc maps. Hover for the map menu. After loading, the viewer computes the maps in the browser from the deposited {term}`structure factors`.
3. **Selection and conformer states.** Hover for the details of the selected residues.
4. **Full screen.** The viewer alone, filling the screen.

A fifth button, the loci stack, appears after you save a selection as a locus (item 5 of the [selection panel](#viewer-selection-panel)), and lists every locus.

## The density menu sets the maps

Hover over the **Density** button:

```{image} images/gui/hs-density-flyout.png
:alt: The density menu with six numbered controls.
:width: 509px
```

1. **Maps.** The menu title.
2. **2Fo-Fc.** The checkbox shows the map, and the slider sets the contour level in σ (here 1.5σ).
3. **Fo-Fc.** The difference map, drawn at +3σ in green and −3σ in red.
4. **Opacity.** Map transparency, from 0 to 100%.
5. **Grid.** The detail of the map mesh: low, auto or high.
6. **Color.** What colors the 2Fo-Fc surface, such as a per-residue {term}`metric`. Opens the style board.

(viewer-selection-panel)=
## The selection panel acts on the selected residues

Select a residue, then right-click in the 3D view without dragging:

```{image} images/gui/hs-right-click-map.png
:alt: The selection panel for Phe196, with ten numbered controls.
:width: 500px
```

1. **Selection.** The residue or ranges the panel acts on.
2. **Selection modes.** Select by residue, select by atom or bond, or measure. To measure, click two atoms in the 3D view.
3. **Conformer chips.** One chip per {term}`altloc` letter, in the colors the 3D view uses. Click a chip to hide or show that {term}`conformer` and the conformer's bonds.
4. **Show conformers and conformer distances.** The first button expands the residue into all conformers, in the colors of the chips. The second draws the distances between the copies of every split atom.
5. **Create locus.** Saves the selection as a locus: a region with a color, a row in the loci stack, and an {term}`RSCC` against the density for each loaded {term}`model`.
6. **Clip around selection.** Off, clip the density, or clip the density and the model to a sphere around the selection.
7. **Radius.** The radius of the clip sphere, in Å.
8. **Bonds.** The non-covalent bonds of the selection, as dashed lines colored by the conformer that forms each bond.
9. **Representation.** Draws the selection as atoms (spacefill) or sticks (ball and stick), whatever the global style.
10. **Reset all.** Returns to the look the viewer loaded with. Loci stay.

## The selection details report conformer support in the density

Hover over the **Selection and conformer states** button. For one selected residue, with the maps loaded:

```{image} images/gui/hs-selection-flyout.png
:alt: The selection details for Phe196, with five numbered parts.
:width: 566px
```

1. **Selection.** The residue and the number of {term}`conformers <conformer>`.
2. **Conformer support, main model.** One row per conformer: the {term}`occupancy`, the number of atoms, and the mean 2Fo-Fc and Fo-Fc values in σ over the conformer's atoms. **Per unit occupancy** divides each value by the occupancy, so conformers of different occupancy can be compared.
3. **Occupancy floor.** Rows below the floor are greyed out, because so little occupancy is too weak to test.
4. **Bonds.** Hydrogen bonds of the selection, with the conformers that form each bond.
5. **Conformer state.** One button per {term}`altloc` letter, with the number of residues that carry the letter. Click a letter to collapse every split residue to that letter. **top occ** returns to the highest-occupancy conformer everywhere.

:::{warning} Altloc letters are not states
The conformer state buttons treat letter A at one residue and letter A at another as one state. qFit assigns letters per residue, so the two need not occur together; see {term}`alternate conformation`. Use a conformer state as a display aid, not as a physical state of the protein.
:::

For a range of residues, the details show the residues with alternates, the mean occupancy of the alternate atoms and the mean {term}`B-factor`.

## The style board sets how each model and the map look

Click the **Style board** button. **Esc** closes the board:

```{image} images/gui/hs-style-board-map.png
:alt: The style board on the Colour tab, with nine numbered parts.
:width: 579px
```

1. **Colour.** The tab shown here: what the {term}`models <model>` are colored by.
2. **Representation.** The other tab: the drawing style (cartoon, cartoon with side chains, sticks or atoms), and {term}`ligands <ligand>` and ions on or off.
3. **Reference.** The {term}`model` every comparison is made against. To choose another, click **REF** on that model's card.
4. **all.** Switches a row on for every model that can show the row.
5. **One column per model**, and one for the 2Fo-Fc map. Each cell switches one row on for one model.
6. **Shown.** The eye under a column's name shows or hides that model.
7. **Colour groups.** The rows, in six groups: Look (none, ghost, {term}`conformers <conformer>`, model, element, chain), then Motion, {term}`Heterogeneity <heterogeneity>`, Across the compared models, Against the reference and Fit to the map. A {term}`metric` uses one colour range in every 3D view, printed at the end of the row.
8. **Mesh.** The mesh detail of every model.
9. **Close.** Closes the board.

The legend at the bottom explains the cell marks: shown, available, computed on choosing, or not available. {term}`RSCC` and Q-score are computed only when you choose them. Hover over an unavailable cell for the reason.

(viewer-switchboard)=
## Each switchboard card controls one model

Each card has four buttons:

```{image} images/gui/hs-card-buttons.png
:alt: The four buttons of a model card, numbered.
:width: 238px
```

1. **Main view.** Makes the {term}`model` the main model. The maps, camera, selection and clip sphere stay where they are.
2. **Shown.** Shows or hides the model in the 3D view.
3. **Replica.** Shows or hides the replica, a small view of this model alone, turned like the main view.
4. **Style.** Opens the style board for this model alone.

The switchboard as a whole has five parts:

```{image} images/gui/hs-switchboard-map.png
:alt: The models switchboard with five numbered parts.
:width: 600px
```

1. **Fold away.** Hides the switchboard to give the 3D view more room.
2. **Replicas.** How many replicas are on, out of the maximum.
3. **Member stepper.** For an {term}`ensemble`, steps through the {term}`members <member>` (here member 1 of 8). The 3D view, the lanes and the support table follow the member.
4. **REF.** Marks the reference model that comparisons are made against.
5. **The main model's card**, outlined in the accent color. Each card lists the kind of model, the software, {term}`R-work` and {term}`R-free`, the {term}`altlocs <altloc>` or members, and the offset from the main model.

(viewer-sequence)=
## The sequence panel selects residues along one chain

On the left side of the panel:

```{image} images/gui/hs-sequence-left.png
:alt: The left part of the sequence panel, with five numbered controls.
:width: 689px
```

1. **Fold away.** Hides the sequence panel.
2. **Chain.** The chain shown, with the residue count and the entity.
3. **Counts.** Residues in the chain, unmodeled residues, residues with alternate {term}`conformers <conformer>` (here 250, 83%), and the mean B.
4. **Lanes.** Chooses which lanes are shown.
5. **Hide a lane.** The × beside a lane hides the lane; **Lanes** brings the lane back.

On the right side of the panel:

```{image} images/gui/hs-sequence-right.png
:alt: The right part of the sequence panel, with six numbered controls.
:width: 635px
```

1. **Selection chip.** The selected residues.
2. **Clear selection.**
3. **Color.** What the residue letters are colored by. Opens the style board.
4. **Zoom out.**
5. **Fit.** Fits the whole chain in the lanes.
6. **Zoom in.**

To use the lanes:

| To | Do this |
|---|---|
| Select one residue | Click the residue |
| Select a range | Drag |
| Add to the selection | Shift-click or Shift-drag |
| Select the span of an annotation | Click the annotation |
| Zoom | Pinch, or use the zoom buttons. A zoomed chain scrolls sideways |
| Resize the lanes | Drag the edge. Double-click the edge to fit |
| Read one residue | Hover. The line under the lanes shows the residue, the position and the number of conformers, such as `PHE A/196 (pos 196) · 3 conformers` |

Residues selected in the lanes are also selected in the 3D view, and the reverse.

The lanes available include:

- Secondary structure.
- PDBe domain and modification annotations.
- {term}`Ligand <ligand>` contacts.
- Per-residue {term}`metrics <metric>`, such as {term}`conformer count`, {term}`occupancy` entropy, mean B, {term}`ensemble` {term}`RMSF` and Fo-Fc statistics.
- {term}`RSCC` and Q-score, computed when chosen.

(viewer-entry-panel)=
## The entry panel summarizes the entry and the main model

```{image} images/gui/hs-entry-panel.png
:alt: The entry panel with seven numbered parts.
:width: 463px
```

1. **Hide the entry panel.**
2. **Experiment.** Method, {term}`resolution`, {term}`space group`, temperature and pH.
3. **Source.** Organism, UniProt accession, links to RCSB and PDBe, the {term}`entry` ID, authors and paper.
4. **Main model.** Atoms, residues, residues with alternates, and {term}`R-work` and {term}`R-free`.
5. **Catalogue metrics.** The stored scores of each {term}`model` of the entry.
6. **What a metric is.** Hover over the ✱ beside a column name for the definition.
7. **Files.** The {term}`files <file>` behind the view, folded; click to open the list.

## Read more: the walkthrough, the interface guide and the RSCC page

- One question answered with these controls: [Walkthrough: an alternate conformation](walkthrough-alternate-conformation.md)
- The rest of the website, screen by screen: [Interface guide](interface-guide.md)
- What {term}`RSCC` measures, and the two definitions in use: [What RSCC means](what-rscc-means.md)

**Checked against:** main `e47ceea` (hetstar `ab7b58a`), Schema v0.4.0, API 1.3.0. Screenshots from dev.dynamicpdb.com, 2026-12-10; controls and tooltips read from the hetstar source at `ab7b58a`.
