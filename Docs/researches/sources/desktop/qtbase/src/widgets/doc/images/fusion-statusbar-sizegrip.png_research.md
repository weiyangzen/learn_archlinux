# Research: sources/desktop/qtbase/src/widgets/doc/images/fusion-statusbar-sizegrip.png

Source group: `group-014759-e5bff301ef82`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/widgets/doc/images/dummy_tree.png`
- **Purpose**: Model/View docs image for tree view example (“table data with no hierarchy”).
- **Important symbols/config**: PNG, 370×104, RGBA, non-interlaced.
- **Dependencies**: Referenced by `modelview.qdoc` via `\image`.
- **Integration role**: Static visual aid in generated Qt Widgets docs.
- **Risks**: Screenshot-style artifact can drift from current UI style/platform rendering.
- **Study notes**: Treat as documentation fixture, not runtime asset.

## FILE: `sources/desktop/qtbase/src/widgets/doc/images/example_model.png`
- **Purpose**: Diagram image for model structure in docs.
- **Important symbols/config**: PNG, 250×174, RGBA.
- **Dependencies**: Referenced by `modelview.qdoc`.
- **Integration role**: Explains conceptual model relationships.
- **Risks**: Easy for diagram semantics to lag behind prose/API evolution.
- **Study notes**: Verify with nearby qdoc text when updating model docs.

## FILE: `sources/desktop/qtbase/src/widgets/doc/images/expanded_combobox.png`
- **Purpose**: Combo box expanded-state UI screenshot asset.
- **Important symbols/config**: PNG, 221×137, RGBA.
- **Dependencies**: No direct reference found in current `doc/src` subset.
- **Integration role**: Likely gallery/support image for widgets docs.
- **Risks**: Potential dead/orphan asset or referenced from files outside scanned scope.
- **Study notes**: Confirm usage via full-repo image reference search before deletion/rename.

## FILE: `sources/desktop/qtbase/src/widgets/doc/images/filedialogurls.png`
- **Purpose**: File dialog URL-related screenshot.
- **Important symbols/config**: PNG, 542×434, indexed color.
- **Dependencies**: No direct `doc/src` reference in this tree slice.
- **Integration role**: Likely used in docs page outside current subset or legacy section.
- **Risks**: Indexed palette may degrade if edited in tools that auto-convert badly.
- **Study notes**: Preserve color mode unless intentionally modernizing.

## FILE: `sources/desktop/qtbase/src/widgets/doc/images/frames.png`
- **Purpose**: Frames widget visual reference.
- **Important symbols/config**: PNG, 656×664, truecolor.
- **Dependencies**: No direct `doc/src` reference found.
- **Integration role**: Likely broad widget showcase/support image.
- **Risks**: Large raster can inflate doc package size and be stale stylistically.
- **Study notes**: Consider regeneration from canonical demo if docs are refreshed.

## FILE: `sources/desktop/qtbase/src/widgets/doc/images/fusion-calendarwidget.png`
- **Purpose**: Fusion-style calendar widget screenshot.
- **Important symbols/config**: PNG, 312×207, RGBA.
- **Dependencies**: Referenced in `widgets.qdoc`.
- **Integration role**: Demonstrates Fusion style controls in gallery/list.
- **Risks**: Platform/theme drift across Qt versions.
- **Study notes**: Keep consistent with other Fusion images’ visual language.

## FILE: `sources/desktop/qtbase/src/widgets/doc/images/fusion-checkbox.png`
- **Purpose**: Fusion checkbox sample.
- **Important symbols/config**: PNG, 175×30, truecolor.
- **Dependencies**: No direct reference found in current subset.
- **Integration role**: Fusion widget gallery/support.
- **Risks**: Might be stale or indirectly included via aggregate pages.
- **Study notes**: Batch-check alongside all `fusion-*` files.

## FILE: `sources/desktop/qtbase/src/widgets/doc/images/fusion-colordialog.png`
- **Purpose**: Fusion color dialog screenshot.
- **Important symbols/config**: PNG, 556×423, RGBA.
- **Dependencies**: No direct reference found here.
- **Integration role**: Dialog gallery/documentation illustration.
- **Risks**: Dialog visuals are high-drift between style/theme updates.
- **Study notes**: Re-capture from example app if style docs are updated.

## FILE: `sources/desktop/qtbase/src/widgets/doc/images/fusion-combobox.png`
- **Purpose**: Fusion combo box screenshot.
- **Important symbols/config**: PNG, 133×36, truecolor.
- **Dependencies**: Referenced in `widgets.qdoc`.
- **Integration role**: Baseline control image in widgets list.
- **Risks**: Size-sensitive inline usage; dimension changes can break layout.
- **Study notes**: Preserve exact footprint unless qdoc layout is adjusted.

## FILE: `sources/desktop/qtbase/src/widgets/doc/images/fusion-dateedit.png`
- **Purpose**: Fusion date edit control image.
- **Important symbols/config**: PNG, 126×41, RGBA.
- **Dependencies**: No direct reference found.
- **Integration role**: Likely control gallery/support.
- **Risks**: Orphan risk.
- **Study notes**: Validate with full docs build image manifest.

## FILE: `sources/desktop/qtbase/src/widgets/doc/images/fusion-datetimeedit.png`
- **Purpose**: Fusion date-time edit control image.
- **Important symbols/config**: PNG, 210×39, RGBA.
- **Dependencies**: No direct reference found.
- **Integration role**: Control catalog screenshot.
- **Risks**: Similar to dateedit; possible duplicate/unused.
- **Study notes**: Compare with spinbox/dateedit references before cleanup.

## FILE: `sources/desktop/qtbase/src/widgets/doc/images/fusion-dial.png`
- **Purpose**: Fusion dial widget screenshot.
- **Important symbols/config**: PNG, 121×109, truecolor.
- **Dependencies**: No direct `doc/src` reference found.
- **Integration role**: Widget gallery asset.
- **Risks**: Style mismatch with newer Fusion rendering.
- **Study notes**: Regenerate in same DPI/theme as peer assets.

## FILE: `sources/desktop/qtbase/src/widgets/doc/images/fusion-doublespinbox.png`
- **Purpose**: Fusion double spin box control image.
- **Important symbols/config**: PNG, 118×37, indexed color.
- **Dependencies**: No direct reference found.
- **Integration role**: Small control screenshot in docs ecosystem.
- **Risks**: Indexed mode + antialiasing edits can artifact.
- **Study notes**: Prefer lossless edits preserving palette if kept.

## FILE: `sources/desktop/qtbase/src/widgets/doc/images/fusion-fontdialog.png`
- **Purpose**: Fusion font dialog screenshot.
- **Important symbols/config**: PNG, 502×383, truecolor.
- **Dependencies**: No direct reference found.
- **Integration role**: Dialog illustration.
- **Risks**: High maintenance visual; likely stale over time.
- **Study notes**: Re-capture when text/style examples change.

## FILE: `sources/desktop/qtbase/src/widgets/doc/images/fusion-groupbox.png`
- **Purpose**: Fusion group box screenshot.
- **Important symbols/config**: PNG, 191×188, truecolor.
- **Dependencies**: No direct reference found.
- **Integration role**: Widget showcase asset.
- **Risks**: Potentially unused.
- **Study notes**: Check if included indirectly via `fusion-style.png` composition workflows.

## FILE: `sources/desktop/qtbase/src/widgets/doc/images/fusion-label.png`
- **Purpose**: Fusion label screenshot.
- **Important symbols/config**: PNG, 77×19, RGBA.
- **Dependencies**: Referenced in `widgets.qdoc`.
- **Integration role**: Fundamental control example.
- **Risks**: Tiny text image; susceptible to blur if rescaled.
- **Study notes**: Avoid resizing; replace with crisp recapture if needed.

## FILE: `sources/desktop/qtbase/src/widgets/doc/images/fusion-lcdnumber.png`
- **Purpose**: Fusion LCD number widget image.
- **Important symbols/config**: PNG, 147×77, indexed color.
- **Dependencies**: No direct reference found.
- **Integration role**: Widget gallery/support.
- **Risks**: Indexed palette editing artifacts.
- **Study notes**: Keep binary-stable where possible for docs diffs.

## FILE: `sources/desktop/qtbase/src/widgets/doc/images/fusion-lineedit.png`
- **Purpose**: Fusion line edit control screenshot.
- **Important symbols/config**: PNG, 297×42, RGBA.
- **Dependencies**: No direct reference found.
- **Integration role**: Input-control docs illustration.
- **Risks**: Orphan asset risk.
- **Study notes**: Validate against full docs build output.

## FILE: `sources/desktop/qtbase/src/widgets/doc/images/fusion-listview.png`
- **Purpose**: Fusion list view screenshot.
- **Important symbols/config**: PNG, 139×140, RGBA.
- **Dependencies**: No direct reference found.
- **Integration role**: Model/view or gallery companion image.
- **Risks**: Can become inconsistent with current item delegates/theme.
- **Study notes**: Keep synchronized with tree/list examples.

## FILE: `sources/desktop/qtbase/src/widgets/doc/images/fusion-menu.png`
- **Purpose**: Fusion menu screenshot.
- **Important symbols/config**: PNG, 225×86, RGBA.
- **Dependencies**: No direct reference found.
- **Integration role**: Menu/control visual docs aid.
- **Risks**: Theme and platform rendering drift.
- **Study notes**: Consider scripted screenshot generation for determinism.

## FILE: `sources/desktop/qtbase/src/widgets/doc/images/fusion-progressbar.png`
- **Purpose**: Fusion progress bar image.
- **Important symbols/config**: PNG, 247×39, indexed color.
- **Dependencies**: No direct reference found.
- **Integration role**: Progress widget gallery asset.
- **Risks**: Palette edits can degrade gradient quality.
- **Study notes**: If replacing, keep consistent dimensions with neighboring controls.

## FILE: `sources/desktop/qtbase/src/widgets/doc/images/fusion-progressdialog.png`
- **Purpose**: Fusion progress dialog screenshot.
- **Important symbols/config**: PNG, 202×122, RGBA.
- **Dependencies**: No direct reference found.
- **Integration role**: Dialog docs illustration.
- **Risks**: Dialog text may be locale/theme dependent if regenerated.
- **Study notes**: Freeze locale/font settings for reproducible captures.

## FILE: `sources/desktop/qtbase/src/widgets/doc/images/fusion-pushbutton-menu.png`
- **Purpose**: Fusion push button with menu state screenshot.
- **Important symbols/config**: PNG, 128×110, RGBA.
- **Dependencies**: No direct reference found.
- **Integration role**: Menu-button behavior illustration.
- **Risks**: Potential duplication with plain pushbutton/menu assets.
- **Study notes**: Keep semantic naming; avoid ambiguous replacements.

## FILE: `sources/desktop/qtbase/src/widgets/doc/images/fusion-pushbutton.png`
- **Purpose**: Fusion push button control screenshot.
- **Important symbols/config**: PNG, 167×42, RGBA.
- **Dependencies**: No direct reference found.
- **Integration role**: Core control gallery image.
- **Risks**: Small visual differences across Qt style revisions.
- **Study notes**: Useful anchor image when auditing style regressions.

## FILE: `sources/desktop/qtbase/src/widgets/doc/images/fusion-radiobutton.png`
- **Purpose**: Fusion radio button screenshot.
- **Important symbols/config**: PNG, 96×61, truecolor.
- **Dependencies**: No direct reference found.
- **Integration role**: Selection control docs asset.
- **Risks**: Unused/legacy risk similar to checkbox.
- **Study notes**: Verify together with checkbox asset lineage.

## FILE: `sources/desktop/qtbase/src/widgets/doc/images/fusion-slider.png`
- **Purpose**: Fusion slider screenshot.
- **Important symbols/config**: PNG, 174×30, indexed color.
- **Dependencies**: No direct reference found.
- **Integration role**: Range-control gallery image.
- **Risks**: Very small dimensions; anti-aliasing loss on edits.
- **Study notes**: Keep exact pixel geometry for crisp rendering.

## FILE: `sources/desktop/qtbase/src/widgets/doc/images/fusion-spinbox.png`
- **Purpose**: Fusion spin box screenshot.
- **Important symbols/config**: PNG, 118×37, indexed color.
- **Dependencies**: No direct reference found.
- **Integration role**: Numeric input control docs asset.
- **Risks**: Could overlap semantically with doublespinbox asset.
- **Study notes**: Compare usage intent before pruning.

## FILE: `sources/desktop/qtbase/src/widgets/doc/images/fusion-statusbar-sizegrip.png`
- **Purpose**: Fusion status bar with size grip screenshot.
- **Important symbols/config**: PNG, 266×31, RGBA.
- **Dependencies**: No direct reference found.
- **Integration role**: Statusbar-specific style illustration.
- **Risks**: Easy to become obsolete if style metrics change.
- **Study notes**: Keep if docs discuss resize affordance; otherwise candidate for cleanup audit.

