# Research: sources/desktop/kwin/doc/desktop/CMakeLists.txt

Source group: `group-010920-e1ae3c1f2c2c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/kwin/doc/desktop/CMakeLists.txt`

**Purpose**
- Declares installation/build handling for the Virtual Desktops handbook documentation.

**Important symbols / configuration**
- `kdoctools_create_handbook(...)`: KDE DocTools macro to process DocBook into installable help docs.
- `index.docbook`: source document entrypoint.
- `INSTALL_DESTINATION ${KDE_INSTALL_DOCBUNDLEDIR}/en`: installs into English KDE doc bundle path.
- `SUBDIR kcontrol/desktop`: places this handbook under the `kcontrol/desktop` help subtree.

**Dependencies**
- KDE ECM/DocTools providing `kdoctools_create_handbook`.
- Build-time DocBook toolchain.
- CMake variable `KDE_INSTALL_DOCBUNDLEDIR`.

**Integration role**
- Connects the DocBook source to KDE’s documentation packaging/install flow so Help Center can locate it.

**Risks**
- Hardcoded `/en` destination can drift from translation/locale packaging expectations if not mirrored elsewhere.
- Wrong `SUBDIR` would break discoverability from expected settings/help path.

**Study notes**
- Confirm where `kcontrol/desktop` is referenced in KHelpCenter navigation.
- Check whether localized docs are handled in sibling dirs or separate build logic.

---

### FILE: `sources/desktop/kwin/doc/desktop/index.docbook`

**Purpose**
- End-user handbook page for configuring **Virtual Desktops** in KDE Plasma System Settings.

**Important symbols / configuration**
- Doc type: KDE DocBook XML 4.5 variant (`kdedbx45.dtd`).
- Root metadata:
  - `<article id="desktop" ...>`
  - `<date>2021-04-09</date>`
  - `<releaseinfo>Plasma 5.20</releaseinfo>`
  - keywords: `KDE`, `Systemsettings`, `virtual`, `desktop`.
- Translator/language entities:
  - `% English "INCLUDE"` and `lang="&language;"`.
- Documented UI options:
  - Rename/add/remove desktops.
  - Rows in pager layout.
  - `Navigation wraps around`.
  - `Show animation when switching` with examples (`Slide`, `Desktop Cube Animation`, `Fade Desktop`).
  - `Show on-screen display when switching`.
  - `Show desktop layout indicators`.
  - Mouse-wheel desktop switching behavior and pointer to `Mouse Actions` in `Desktop Settings`.

**Dependencies**
- KDE documentation entity set (`&kde;`, author mail entities, `&language;`).
- DTD file `dtd/kdedbx45.dtd`.
- Runtime relevance depends on Plasma/KWin UI labels matching documented strings.

**Integration role**
- Acts as the canonical help text shipped with KWin/Plasma desktop settings documentation.
- Consumed by KDE help tooling via the CMake handbook macro.

**Risks**
- Version drift: tagged `Plasma 5.20` (2021) while option names/locations may have changed in newer Plasma.
- UI-string mismatch risk (exact labels, shortcut paths) if settings pages evolved.
- Mentions specific animation options that may be plugin-dependent or unavailable in some setups.

**Study notes**
- Cross-check current Plasma settings UI for renamed/removed options.
- Verify shortcuts and settings-path references still resolve in modern releases.
- If updating, keep metadata (`date`, `releaseinfo`) in sync with actual reviewed Plasma version.

