# Research: sources/desktop/plasma-desktop/doc/kcontrol/keys/CMakeLists.txt

Source group: `group-011802-510a3ec94c16`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-desktop/doc/kcontrol/keys/CMakeLists.txt`
- **Purpose**: Installs the Shortcuts handbook DocBook for Plasma/KControl docs.
- **Important symbols/config**: `kdoctools_create_handbook(index.docbook INSTALL_DESTINATION ${KDE_INSTALL_DOCBUNDLEDIR}/en SUBDIR kcontrol/keys)`.
- **Dependencies**: KDE ECM/KDocTools macro support; `index.docbook` must exist and be valid.
- **Integration role**: Build-system hook that publishes this module’s documentation into the bundled docs tree under English locale.
- **Risks**: Hardcoded `en` destination can hide missing localization wiring here; DocBook validation/build failures will block doc packaging.
- **Study notes**: This file is intentionally minimal; most behavior comes from the KDocTools macro implementation.

### `sources/desktop/plasma-desktop/doc/kcontrol/keys/index.docbook`
- **Purpose**: User-facing handbook page for configuring Standard and Global keyboard shortcuts in Plasma/System Settings.
- **Important symbols/config**:  
  - DocBook article id: `keys`  
  - Sections: intro, standard vs global shortcuts, standard page, global page, configuring bindings  
  - Metadata: `<date>2018-03-25</date>`, `<releaseinfo>Plasma 5.12</releaseinfo>`  
  - UI image refs: `list-add.png`, `remove.png`
- **Dependencies**: KDE DocBook DTD (`kdedbx45.dtd`), entity definitions (`&plasma;`, `&Ctrl;`, etc.), referenced PNG assets.
- **Integration role**: Primary documentation content consumed by KDE docs toolchain and shipped with the Shortcuts KCM docs.
- **Risks**: Content/version drift (text still tied to Plasma 5.12-era UI); broken entity/image refs can fail rendering or produce incomplete docs.
- **Study notes**: Good source for expected UX terminology (`Standard Shortcuts`, `Global Shortcuts`, `Component`, `Alternate`) useful when aligning UI labels or tests.

### `sources/desktop/plasma-desktop/doc/kcontrol/keys/list-add.png`
- **Purpose**: Icon asset shown in docs for adding a component in Global Shortcuts page.
- **Important symbols/config**: PNG header indicates RGBA image; IHDR suggests **22×22**.
- **Dependencies**: Referenced directly from `index.docbook` via `fileref="list-add.png"`.
- **Integration role**: Inline visual aid in handbook text.
- **Risks**: Missing/corrupt asset breaks doc image rendering; size/style may look inconsistent with newer icon themes.
- **Study notes**: Binary asset; no semantic metadata beyond header-level properties in provided snippet.

### `sources/desktop/plasma-desktop/doc/kcontrol/keys/remove.png`
- **Purpose**: Icon asset shown in docs for removing a component in Global Shortcuts page.
- **Important symbols/config**: PNG header indicates RGBA image; IHDR suggests **24×24**.
- **Dependencies**: Referenced directly from `index.docbook` via `fileref="remove.png"`.
- **Integration role**: Inline visual aid paired with add icon in shortcut-component management instructions.
- **Risks**: Same as above: missing/corrupt file causes broken inline media; visual mismatch possible if UI evolved.
- **Study notes**: Binary-only in this work item; deeper style/icon-set provenance not available from provided content.

