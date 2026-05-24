# Research: sources/desktop/plasma-desktop/doc/kcontrol/kcm_recentFiles/CMakeLists.txt

Source group: `group-011796-5de7de1863e6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-desktop/doc/kcontrol/kcm_recentFiles/CMakeLists.txt`

- **Purpose**: Wires the Recent Files KCM handbook into KDE’s docs build/install pipeline.
- **Important symbols/configuration**:
  - `kdoctools_create_handbook(index.docbook ...)`: declares `index.docbook` as the handbook source.
  - `INSTALL_DESTINATION ${KDE_INSTALL_DOCBUNDLEDIR}/en`: installs under the English doc bundle path.
  - `SUBDIR kcontrol/kcm_recentFiles`: places docs in the KControl/KCM-specific subtree.
- **Dependencies**:
  - KDE CMake tooling providing `kdoctools_create_handbook`.
  - KDE install dir variable `KDE_INSTALL_DOCBUNDLEDIR`.
  - Local `index.docbook`.
- **Integration role**: Connects this KCM’s DocBook file to Plasma Desktop documentation packaging so help appears in the expected module path.
- **Risks**:
  - Hardcoded `/en` destination can be misread as “English-only” if localization flow is not understood.
  - Build/install failure if kdoctools macros or KDE install vars are unavailable in the parent build context.
- **Study notes**:
  - No custom logic; this is a thin registration file.
  - If docs appear missing at runtime, this is the first place to verify install path/subdir alignment.

## `sources/desktop/plasma-desktop/doc/kcontrol/kcm_recentFiles/index.docbook`

- **Purpose**: User-facing handbook page for the **Recent Files** System Settings module.
- **Important symbols/configuration**:
  - DocBook article id: `kcm_recentFiles`.
  - Metadata: `<date>2023-11-30</date>`, `<releaseinfo>Plasma 6.0</releaseinfo>`.
  - Language/entity setup via KDE DocBook DTD and `&language;`.
  - UI terms documented: **Keep history**, **Clear History** options, application-scoped remembering modes, and blacklist behavior.
- **Dependencies**:
  - KDE DocBook DTD (`kdedbx45.dtd`).
  - KDE entity set (e.g., `&plasma;`, `&language;`) expected from the docs toolchain.
- **Integration role**: Defines the canonical help text for the KCM; consumed by kdoctools and installed via the companion CMake file.
- **Risks**:
  - UI/documentation drift: labels and options in text can become outdated as KCM UI evolves.
  - Release/date metadata may become stale if not updated with later Plasma changes.
  - Translation/index behavior depends on entity/DTD conventions; misconfiguration can break localized output.
- **Study notes**:
  - Content is short and behavior-oriented; good checkpoint for verifying current KCM UX parity.
  - Mentions per-app tracking toggle semantics and blacklist mode, which are likely key functional expectations for QA.

