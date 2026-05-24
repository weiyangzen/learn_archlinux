# Research: sources/desktop/plasma-workspace/doc/kcontrol/componentchooser/CMakeLists.txt

Source group: `group-012524-3f954cc425aa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/doc/kcontrol/componentchooser/CMakeLists.txt`

### Purpose
Defines installation/build wiring for the Component Chooser handbook documentation in Plasma Workspace.

### Important symbols / configuration
- `kdoctools_create_handbook(...)`
  - KDE DocTools CMake macro used to process DocBook into installed help content.
- `index.docbook`
  - Source handbook entry file.
- `INSTALL_DESTINATION ${KDE_INSTALL_DOCBUNDLEDIR}/en`
  - Installs generated docs under the English doc bundle path.
- `SUBDIR kcontrol/componentchooser`
  - Places docs in the help hierarchy for the System Settings component chooser module.

### Dependencies
- KDE ECM/DocTools macro availability (`kdoctools_create_handbook`).
- `KDE_INSTALL_DOCBUNDLEDIR` CMake install path variable.
- Presence of `index.docbook` and valid DocBook toolchain.

### Integration role
This file is the bridge between source docs and runtime-help packaging: without it, the module’s handbook would not be built/installed into KDE Help locations.

### Risks
- Hardcoded `/en` destination means localization install handling relies on broader doc infrastructure; this file itself only explicitly targets English.
- Build/install failure if DocTools macro or DocBook dependencies are missing.

### Study notes
- Verify where `kdoctools_create_handbook` is defined in the workspace/toolchain to understand optional flags and localization behavior.
- Check sibling doc `CMakeLists.txt` files for consistency patterns (especially multilingual setup).

---

## FILE: `sources/desktop/plasma-workspace/doc/kcontrol/componentchooser/index.docbook`

### Purpose
End-user handbook page for the “Default Applications” (Component Chooser) System Settings module.

### Important symbols / configuration
- Doc type and entities:
  - KDE DocBook variant DTD: `kdedbx45.dtd`.
  - Language/index entities: `% English "INCLUDE"`, `% addindex "IGNORE"`.
- Root metadata:
  - `<article id="default-components">`
  - `<title>Default Applications</title>`
  - `<date>2022-01-12</date>`
  - `<releaseinfo>Plasma 5.24</releaseinfo>`
- Functional content:
  - Explains configurable default component categories:
    - Web Browser, File Manager, Email Client, Terminal Emulator, Map, Dialer.
  - Mentions manual app selection via `Other...` and `Choose Application` dialog.

### Dependencies
- KDE documentation entity set (`&kde;`, author entities like `&Burkhard.Lueck;`).
- KDE Help/DocBook rendering pipeline.
- UI module behavior matching described component types and labels.

### Integration role
Provides user-facing guidance that should align with actual Component Chooser UI and capabilities. It is the canonical help text installed via the corresponding CMake doc rule.

### Risks
- Documentation drift risk: listed component types or UI labels can diverge from current code (notably “Map”/“Dialer,” which are niche and may change).
- Stale release metadata (`Plasma 5.24`, dated 2022) may reduce trust if shipped in newer releases without update.
- Localization or entity-resolution issues if shared entities/DTD paths change.

### Study notes
- Cross-check current System Settings Component Chooser implementation for:
  - Exact available component categories.
  - Current wording of `Other...` and `Choose Application`.
- If doing code-doc consistency research, compare this page against recent Plasma release notes or module source changes.

