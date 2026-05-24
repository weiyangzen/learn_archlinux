# Research: sources/desktop/plasma-workspace/doc/kcontrol/fontinst/edit-delete.png

Source group: `group-012528-9285b33742a0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/doc/kcontrol/fontinst/CMakeLists.txt`

- **Purpose**: Installs the Font Management handbook into KDE documentation output during build/install.
- **Important symbols/config**:  
  - `kdoctools_create_handbook(...)`: KDE docs macro that processes DocBook and installs it.
  - `INSTALL_DESTINATION ${KDE_INSTALL_DOCBUNDLEDIR}/en`: hardcodes English docs path.
  - `SUBDIR kcontrol/fontinst`: final handbook subpath under the doc bundle.
- **Dependencies**: KDE ECM/KDocTools (`kdoctools_*` macros), CMake, and a valid `index.docbook` in this doc directory.
- **Integration role**: Connects this module’s DocBook content into Plasma Workspace’s installable help system.
- **Risks**: English-only destination in this line; localization flow depends on broader KDE doc tooling conventions.
- **Study notes**: Verify where translated handbooks are wired (likely outside this single-line file) and confirm install tree expectations in package outputs.

### `sources/desktop/plasma-workspace/doc/kcontrol/fontinst/edit-delete.png`

- **Purpose**: UI icon asset referenced in handbook text for the uninstall/delete button.
- **Important symbols/config**: Binary PNG; header indicates a small image (`IHDR` suggests 22x22 RGBA).
- **Dependencies**: Referenced by `index.docbook` via `fileref="edit-delete.png"`.
- **Integration role**: Inline visual cue in user documentation, improving discoverability of the delete action.
- **Risks**: If renamed/missing, DocBook rendering may show broken media; icon meaning can drift from current UI if application iconography changes.
- **Study notes**: Confirm image still matches actual Plasma Font Management UI button/icon in current release.

### `sources/desktop/plasma-workspace/doc/kcontrol/fontinst/index.docbook`

- **Purpose**: Main end-user handbook for Plasma Font Management KCM (install/remove/preview/group/filter fonts, duplicates, GHNS flow).
- **Important symbols/config**:
  - DocBook setup: `<!DOCTYPE ... kdedbx45.dtd>`, language entity pattern, `<article id="fontinst">`.
  - Metadata: `<date>2021-04-09</date>`, `<releaseinfo>Plasma 5.20</releaseinfo>`.
  - Asset link: `<imagedata fileref="edit-delete.png" .../>`.
  - Cross-help link: `help:/kfontviewer/index.html`.
  - Structured sections: groups, enabling/disabling, list/filtering, get new fonts, duplicates, preview.
- **Dependencies**: KDE DocBook DTD/entity set, KHelpCenter/help URI resolution, bundled image assets, and runtime feature parity with the Font Management module.
- **Integration role**: Canonical user-facing documentation shipped with Plasma Workspace; likely shown via Help in System Settings/KCM context.
- **Risks**:
  - **Version drift**: release info is Plasma 5.20; behavior/UI may differ in later Plasma versions.
  - **Privilege assumptions**: system-font operations require admin rights; policy/auth backend changes may affect accuracy.
  - **Feature naming drift**: labels like “Get New Fonts...” or context-menu entries can become stale.
- **Study notes**:
  - Cross-check against current KCM UI strings/actions for documentation accuracy.
  - Validate help link target (`kfontviewer`) still exists and path is unchanged.
  - Review localization/entity handling if extending content across languages.

