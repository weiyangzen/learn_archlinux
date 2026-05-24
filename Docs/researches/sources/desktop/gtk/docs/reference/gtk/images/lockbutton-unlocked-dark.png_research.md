# Research: sources/desktop/gtk/docs/reference/gtk/images/lockbutton-unlocked-dark.png

Source group: `group-010431-6514547ca49b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gtk/docs/reference/gtk/images/inspector.png`
- **Purpose**: Static screenshot asset for GTK Inspector docs.
- **Key data**: PNG, RGBA, `852x599`; metadata includes `Software=gnome-screenshot` and `Creation Time=Fri 22 May 2020 12:37:20 PM EDT`.
- **Dependencies / integration**: Referenced as an image in GTK reference documentation; no runtime code dependency.
- **Risks / study notes**: Large binary blob is hard to diff-review; screenshot may age as Inspector UI changes.

### `sources/desktop/gtk/docs/reference/gtk/images/label-dark.png`
- **Purpose**: Dark-theme rendered doc image for `GtkLabel`.
- **Key data**: PNG, `280x120` (matches demo window sizing pattern).
- **Dependencies / integration**: Pairs with `label.png` and `label.ui`; likely generated from the `.ui` under different theme variants.
- **Risks / study notes**: Theme-specific visual fidelity can drift across GTK/theme versions.

### `sources/desktop/gtk/docs/reference/gtk/images/label.png`
- **Purpose**: Light/default-theme rendered doc image for `GtkLabel`.
- **Key data**: PNG, `280x120`.
- **Dependencies / integration**: Counterpart of `label-dark.png`; linked conceptually to `label.ui`.
- **Risks / study notes**: Binary diff opacity; best verified via regeneration from `.ui`.

### `sources/desktop/gtk/docs/reference/gtk/images/label.ui`
- **Purpose**: Minimal Builder UI defining a centered `GtkLabel` in a framed preview window.
- **Important symbols/config**:
  - `GtkWindow`: `decorated=0`, `resizable=0`, `default-width=280`, `default-height=120`.
  - Style class: `nobackground` on window; `shadow/background/frame` on container.
  - `GtkLabel` properties: centered alignments, `hexpand/vexpand=1`, label text `"Label"`.
- **Dependencies / integration**: Depends on GTK Builder/object types; likely input for screenshot generation.
- **Risks / study notes**: Hardcoded pixel size and style classes assume specific CSS/theme support.

---

### `sources/desktop/gtk/docs/reference/gtk/images/layout-btlr.png`
- **Purpose**: Diagram image for layout direction/order case “BTLR”.
- **Key data**: PNG, roughly `101x145`; `Comment=Created with GIMP`.
- **Dependencies / integration**: Static docs image in layout section.
- **Risks / study notes**: Semantic meaning is filename-driven; no embedded textual legend.

### `sources/desktop/gtk/docs/reference/gtk/images/layout-btrl.png`
- **Purpose**: Layout-order diagram “BTRL”.
- **Key data**: PNG, roughly `102x145`; GIMP-created comment present.
- **Dependencies / integration**: Companion in layout permutations set.
- **Risks / study notes**: Keep naming aligned with doc references; visual-only validation.

### `sources/desktop/gtk/docs/reference/gtk/images/layout-lrbt.png`
- **Purpose**: Layout-order diagram “LRBT”.
- **Key data**: PNG, roughly `102x145`; GIMP-created comment.
- **Dependencies / integration**: One of directional mapping assets.
- **Risks / study notes**: Easy to swap/mislabel due to similar visuals.

### `sources/desktop/gtk/docs/reference/gtk/images/layout-lrtb.png`
- **Purpose**: Layout-order diagram “LRTB”.
- **Key data**: PNG, roughly `102x145`; GIMP-created comment.
- **Dependencies / integration**: Static layout documentation.
- **Risks / study notes**: Must verify filename-to-diagram correctness when editing.

### `sources/desktop/gtk/docs/reference/gtk/images/layout-rlbt.png`
- **Purpose**: Layout-order diagram “RLBT”.
- **Key data**: PNG, roughly `102x145`; GIMP-created comment.
- **Dependencies / integration**: Part of complete layout-order matrix.
- **Risks / study notes**: Binary assets are not self-describing; rely on naming/doc context.

### `sources/desktop/gtk/docs/reference/gtk/images/layout-rltb.png`
- **Purpose**: Layout-order diagram “RLTB”.
- **Key data**: PNG, roughly `102x145`; GIMP-created comment.
- **Dependencies / integration**: Used in directional/layout reference docs.
- **Risks / study notes**: Regression checks should include visual snapshot compare.

### `sources/desktop/gtk/docs/reference/gtk/images/layout-tblr.png`
- **Purpose**: Layout-order diagram “TBLR”.
- **Key data**: PNG, roughly `102x145`; GIMP-created comment.
- **Dependencies / integration**: Static doc image.
- **Risks / study notes**: Similarity across set increases accidental replacement risk.

### `sources/desktop/gtk/docs/reference/gtk/images/layout-tbrl.png`
- **Purpose**: Layout-order diagram “TBRL”.
- **Key data**: PNG, roughly `101x145`; GIMP-created comment.
- **Dependencies / integration**: Companion asset in layout direction family.
- **Risks / study notes**: Keep resolution/style consistent across all eight layout images.

---

### `sources/desktop/gtk/docs/reference/gtk/images/left-center.png`
- **Purpose**: Alignment/positioning demo image (“left-center” state).
- **Key data**: PNG `152x114`; GIMP comment chunk.
- **Dependencies / integration**: Static docs illustration for alignment behavior.
- **Risks / study notes**: Likely part of a positional series; verify consistent baseline art.

### `sources/desktop/gtk/docs/reference/gtk/images/left-end.png`
- **Purpose**: Alignment/positioning demo (“left-end”).
- **Key data**: PNG `152x113`; GIMP comment chunk.
- **Dependencies / integration**: Companion to other left-* positioning images.
- **Risks / study notes**: Off-by-one dimensions vs peers can affect visual grids in docs.

### `sources/desktop/gtk/docs/reference/gtk/images/left-start.png`
- **Purpose**: Alignment/positioning demo (“left-start”).
- **Key data**: PNG `152x111`; GIMP comment chunk.
- **Dependencies / integration**: Used with `left-center` / `left-end` for comparative examples.
- **Risks / study notes**: Series consistency should be checked manually.

---

### `sources/desktop/gtk/docs/reference/gtk/images/levelbar-dark.png`
- **Purpose**: Dark-theme screenshot of `GtkLevelBar` example.
- **Key data**: PNG `280x120`.
- **Dependencies / integration**: Pairs with `levelbar.png` and `levelbar.ui`.
- **Risks / study notes**: Numeric level fill appearance is theme-sensitive.

### `sources/desktop/gtk/docs/reference/gtk/images/levelbar.png`
- **Purpose**: Light/default-theme screenshot of `GtkLevelBar` example.
- **Key data**: PNG `280x120`.
- **Dependencies / integration**: Companion asset to dark variant and `.ui`.
- **Risks / study notes**: Must remain visually synchronized with `value=0.3333` in UI source.

### `sources/desktop/gtk/docs/reference/gtk/images/levelbar.ui`
- **Purpose**: Builder UI for level bar docs preview.
- **Important symbols/config**:
  - Window shell same standard: undecorated, non-resizable, `280x120`.
  - Inner vertical `GtkBox`, spacing `3`, margins `start/end=10`.
  - `GtkLevelBar` with `value=0.3333`, plus label `"Level Bar"`.
- **Dependencies / integration**: Depends on GTK Builder and `GtkLevelBar`; source for screenshot rendering.
- **Risks / study notes**: Hardcoded value/text can desync from prose examples.

---

### `sources/desktop/gtk/docs/reference/gtk/images/linear.png`
- **Purpose**: Larger explanatory graphic (likely conceptual/algorithmic “linear” illustration).
- **Key data**: PNG `600x480`.
- **Dependencies / integration**: Standalone static docs figure.
- **Risks / study notes**: Large image with no adjacent source vector; edits likely destructive/manual.

---

### `sources/desktop/gtk/docs/reference/gtk/images/link-button-dark.png`
- **Purpose**: Dark-theme screenshot of `GtkLinkButton`.
- **Key data**: PNG `280x120`.
- **Dependencies / integration**: Pairs with `link-button.png` and `link-button.ui`.
- **Risks / study notes**: Link styling/visited state may vary by theme and runtime settings.

### `sources/desktop/gtk/docs/reference/gtk/images/link-button.png`
- **Purpose**: Light/default-theme screenshot of `GtkLinkButton`.
- **Key data**: PNG `280x120`.
- **Dependencies / integration**: Companion to dark variant and UI source.
- **Risks / study notes**: Binary-only updates are hard to audit without generated baseline.

### `sources/desktop/gtk/docs/reference/gtk/images/link-button.ui`
- **Purpose**: Builder UI for link button preview.
- **Important symbols/config**:
  - Standard preview window/container classes (`nobackground`, `shadow/background/frame`).
  - `GtkLinkButton` centered with label `"Link Button"` and URI `http://www.gtk.org`.
- **Dependencies / integration**: GTK Builder + `GtkLinkButton`.
- **Risks / study notes**: Uses `http` URI (not `https`); might be intentional historical artifact.

---

### `sources/desktop/gtk/docs/reference/gtk/images/list-and-tree-dark.png`
- **Purpose**: Dark-theme screenshot for combined list/tree example.
- **Key data**: PNG `280x120`.
- **Dependencies / integration**: Pairs with light image and `list-and-tree.ui`.
- **Risks / study notes**: Tree expand visuals and row styling can vary across themes.

### `sources/desktop/gtk/docs/reference/gtk/images/list-and-tree.png`
- **Purpose**: Light/default-theme screenshot for list/tree example.
- **Key data**: PNG `280x120`.
- **Dependencies / integration**: Companion to dark variant and UI definition.
- **Risks / study notes**: Must track any column/title/data changes in `.ui`.

### `sources/desktop/gtk/docs/reference/gtk/images/list-and-tree.ui`
- **Purpose**: Builder UI defining a `GtkTreeStore` model and `GtkTreeView` preview.
- **Important symbols/config**:
  - `GtkTreeStore id="store"` with 3 columns: `gchararray`, `gboolean`, `gchararray`.
  - Seed data rows: `Line One/False/A`; `Line Two/True/B`; child row `Line Three/False/C`.
  - `GtkTreeView` with 3 columns (`List`, `and`, `Tree`) and cell renderers text/toggle/text.
  - `enable-tree-lines=0`, `enable-grid-lines=0`.
- **Dependencies / integration**: GTK model-view classes; likely rendered to docs screenshots.
- **Risks / study notes**: Data is inline XML, so edits affect both content and visual expected output.

---

### `sources/desktop/gtk/docs/reference/gtk/images/list-box-dark.png`
- **Purpose**: Dark-theme screenshot of `GtkListBox` example.
- **Key data**: PNG `280x152`.
- **Dependencies / integration**: Pairs with light image and `list-box.ui`.
- **Risks / study notes**: Interactive control affordances (check/button/entry) are theme-dependent.

### `sources/desktop/gtk/docs/reference/gtk/images/list-box.png`
- **Purpose**: Light/default-theme screenshot of `GtkListBox` example.
- **Key data**: PNG `280x152`.
- **Dependencies / integration**: Companion to dark variant and UI source.
- **Risks / study notes**: Taller height than many other examples; layout drift is more visible.

### `sources/desktop/gtk/docs/reference/gtk/images/list-box.ui`
- **Purpose**: Builder UI for a multi-row list box demo with mixed row widgets.
- **Important symbols/config**:
  - Standard preview window shell (`280x120`, undecorated, non-resizable).
  - `GtkListBox` with `selection-mode=single`.
  - Rows include:
    - Header-like non-selectable `GtkListBoxRow` with centered `"List Box"` label.
    - Row with `"Line One"` + active `GtkCheckButton`.
    - Row with `"Line Two"` + `GtkButton` label `"2"`.
    - Row with `"Line Three"` + expanding trailing `GtkEntry`.
- **Dependencies / integration**: GTK Builder, `GtkListBox` row composition.
- **Risks / study notes**: Mixed direct child object types can be fragile if API expectations change.

---

### `sources/desktop/gtk/docs/reference/gtk/images/lockbutton-dark.png`
- **Purpose**: Dark-theme screenshot for `GtkLockButton`.
- **Key data**: PNG `280x120`.
- **Dependencies / integration**: Base lock button visual set; tied to `lockbutton.ui`.
- **Risks / study notes**: Auth state visuals can vary by backend/session policy.

### `sources/desktop/gtk/docs/reference/gtk/images/lockbutton-sorry-dark.png`
- **Purpose**: Dark-theme variant showing “sorry/disabled/unavailable” lock-button state.
- **Key data**: PNG `280x120`.
- **Dependencies / integration**: Variant in lock button state documentation.
- **Risks / study notes**: State meaning inferred from filename; no explicit machine-readable state tag.

### `sources/desktop/gtk/docs/reference/gtk/images/lockbutton-sorry.png`
- **Purpose**: Light-theme “sorry” state screenshot for lock button.
- **Key data**: PNG `280x120`.
- **Dependencies / integration**: Companion to dark “sorry” image.
- **Risks / study notes**: Must remain state-aligned with dark counterpart and prose.

### `sources/desktop/gtk/docs/reference/gtk/images/lockbutton-unlocked-dark.png`
- **Purpose**: Dark-theme “unlocked” lock-button state screenshot.
- **Key data**: PNG `280x120`.
- **Dependencies / integration**: Lock button state set.
- **Risks / study notes**: Subtle icon/text differences can be lost without visual regression tooling.

### `sources/desktop/gtk/docs/reference/gtk/images/lockbutton-unlocked.png`
- **Purpose**: Light-theme “unlocked” lock-button state screenshot.
- **Key data**: PNG `280x120`.
- **Dependencies / integration**: Companion to dark unlocked variant.
- **Risks / study notes**: Keep parity with dark asset and actual runtime lock state behavior.

### `sources/desktop/gtk/docs/reference/gtk/images/lockbutton.ui`
- **Purpose**: Builder UI for lock button preview.
- **Important symbols/config**:
  - Standard preview window setup (`280x120`, undecorated/resizable false).
  - Centered `GtkLockButton id="lockbutton"` in framed container.
- **Dependencies / integration**: GTK Builder + lock infrastructure (`GtkLockButton` behavior typically needs a `GPermission` at runtime, not encoded here).
- **Risks / study notes**: UI alone does not encode permission state; screenshots likely come from external harness/state injection.

