# Research: sources/desktop/plasma-workspace/doc/kcontrol/desktopthemedetails/get-new-theme.png

Source group: `group-012527-39170ad8b8a0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/doc/kcontrol/desktopthemedetails/CMakeLists.txt`
- **Purpose**: Build/install wiring for this handbook page.
- **Important symbols/config**:
  - `kdoctools_create_handbook(index.docbook ...)`
  - `INSTALL_DESTINATION ${KDE_INSTALL_DOCBUNDLEDIR}/en`
  - `SUBDIR kcontrol/desktopthemedetails`
- **Dependencies**: KDE DocTools/CMake macros and KDE install-dir variables.
- **Integration role**: Registers `index.docbook` as a bundled English handbook under System Settings docs.
- **Risks**:
  - Hardcoded `en` destination means localization relies on external translation/doc infra.
  - If `index.docbook` or referenced images are missing, doc build/install can fail or ship broken pages.
- **Study notes**: Confirm where this subdir is linked from the parent `doc/kcontrol` CMake and whether translations are generated in sibling l10n pipelines.

## `sources/desktop/plasma-workspace/doc/kcontrol/desktopthemedetails/edit-delete.png`
- **Purpose**: Inline UI icon illustrating “remove style”.
- **Important symbols/config**: PNG asset; tiny square icon (IHDR indicates 22×22).
- **Dependencies**: Referenced by `index.docbook` via `fileref="edit-delete.png"`.
- **Integration role**: Visual cue in deletion workflow paragraph.
- **Risks**:
  - Missing/renamed file breaks image rendering in generated handbook.
  - Small raster size may look blurry under high-DPI scaling in some viewers.
- **Study notes**: Verify icon matches current UI glyph set and theme semantics.

## `sources/desktop/plasma-workspace/doc/kcontrol/desktopthemedetails/edit-undo.png`
- **Purpose**: Inline UI icon illustrating “undo deletion”.
- **Important symbols/config**: PNG asset; tiny square icon (IHDR indicates 22×22).
- **Dependencies**: Referenced by `index.docbook` via `fileref="edit-undo.png"`.
- **Integration role**: Complements delete icon in the apply/undo explanation.
- **Risks**:
  - Same broken-link/high-DPI concerns as above.
  - If UI behavior changed, icon/doc text may become misleading.
- **Study notes**: Cross-check that “undo before Apply” behavior still matches current Plasma module logic.

## `sources/desktop/plasma-workspace/doc/kcontrol/desktopthemedetails/get-new-theme.png`
- **Purpose**: Screenshot for “Get New Plasma Styles...” dialog.
- **Important symbols/config**: PNG screenshot; large dimensions from header (appears ~`0x0346 x 0x0294`).
- **Dependencies**: Referenced in DocBook screenshot block under the “Get New Plasma Styles...” varlist entry.
- **Integration role**: Documents KNewStuff-based install flow visually.
- **Risks**:
  - UI screenshots age quickly; stale capture can mismatch current dialogs.
  - Large image can increase doc package size.
- **Study notes**: Revalidate against current KDE Store/KNewStuff UI and wording.

## `sources/desktop/plasma-workspace/doc/kcontrol/desktopthemedetails/index.docbook`
- **Purpose**: Main handbook article for Plasma Style settings module.
- **Important symbols/config**:
  - DocBook article id: `desktopthemedetails`
  - Metadata: `<date>2021-04-09</date>`, `<releaseinfo>Plasma 5.20</releaseinfo>`
  - Uses KDE entities (`&plasma;`, `&eg;`, `&language;`) and KDE DocBook DTD variant.
  - References images: `main.png`, `edit-delete.png`, `edit-undo.png`, `get-new-theme.png`.
  - External link: KDE developer theme-details page.
- **Dependencies**:
  - KDE DocBook toolchain/entities/DTD.
  - Local PNG assets.
  - Translation flow for translatable content.
- **Integration role**: End-user documentation for selecting, installing, filtering, deleting, and exploring Plasma styles.
- **Risks**:
  - Version drift: release metadata and behavior notes may not match modern Plasma.
  - External URL may change.
  - Text claims (e.g., `plasma-sdk` behavior, delete/undo semantics) can become outdated if UI logic changes.
- **Study notes**:
  - Audit for Plasma 6 terminology/version updates.
  - Verify “Install from File...” and “Get New...” flows still match current UI labels and button text.

## `sources/desktop/plasma-workspace/doc/kcontrol/desktopthemedetails/main.png`
- **Purpose**: Primary screenshot of Plasma Style manager UI.
- **Important symbols/config**: PNG screenshot (large-format, exact dimensions not reliably readable from provided dump).
- **Dependencies**: Referenced by the first screenshot block in `index.docbook`.
- **Integration role**: Gives visual context for the module overview and feature list.
- **Risks**:
  - Likely stale if UI has changed since Plasma 5.20-era docs.
  - Broken/missing file would degrade handbook readability.
- **Study notes**: Compare against current System Settings page layout and refresh if controls/order changed.

