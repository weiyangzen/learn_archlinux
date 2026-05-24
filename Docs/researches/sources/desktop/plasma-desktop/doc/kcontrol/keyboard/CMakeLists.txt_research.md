# Research: sources/desktop/plasma-desktop/doc/kcontrol/keyboard/CMakeLists.txt

Source group: `group-011801-c051c8c6a7a5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/doc/kcontrol/keyboard/CMakeLists.txt`

### Purpose
Build/install wiring for the Keyboard KCM handbook page.

### Important symbols/configuration
- `kdoctools_create_handbook(index.docbook INSTALL_DESTINATION ${KDE_INSTALL_DOCBUNDLEDIR}/en SUBDIR kcontrol/keyboard)`
- Uses `index.docbook` as the source document.
- Installs into English docs bundle path under `kcontrol/keyboard`.

### Dependencies
- KDE CMake tooling (`kdoctools_create_handbook` macro from KDocTools).
- CMake variable `KDE_INSTALL_DOCBUNDLEDIR` from KDE install config.

### Integration role
- Connects DocBook content to the build/install pipeline so System Settings help can resolve this module’s handbook entry.

### Risks
- Hardcoded `en` destination means this target only installs the English handbook here; localization relies on separate doc packaging flow.
- If `index.docbook` or KDocTools macro behavior changes, docs build/install may silently break.

### Study notes
- Verify where translated handbooks are handled in sibling doc dirs.
- Confirm runtime help lookup path matches `SUBDIR kcontrol/keyboard`.

---

## FILE: `sources/desktop/plasma-desktop/doc/kcontrol/keyboard/index.docbook`

### Purpose
User-facing handbook for the Plasma Keyboard module in System Settings, covering Hardware, Layouts, and Advanced tabs.

### Important symbols/configuration
- DocBook root: `<article id="keyboard" lang="&language;">`
- Metadata:
  - `<date>2020-12-05</date>`
  - `<releaseinfo>Plasma 5.21</releaseinfo>`
- Entity/DTD setup:
  - KDE DocBook DTD: `kdedbx45.dtd`
  - `% English "INCLUDE"` and `lang="&language;"`
- Major sections:
  - `sect1 id="hardware"`: model, NumLock startup behavior, key-hold behavior, repeat delay/rate, test area.
  - `sect1 id="layouts"`: indicator, switching policy, layout switching shortcuts, configure/add layout, spare layouts (X.org 4-layout limit + Plasma-managed spare layouts).
  - `sect1 id="advanced"`: XKB option tree UI and freedesktop link.

### Dependencies
- KDE DocBook entity set (`&plasma;`, `&GUI;`, `&X11;`, author entities, etc.).
- X11/XKB/X.org concepts reflected in text; behavior described depends on underlying platform features.

### Integration role
- Provides contextual help/documentation for the keyboard KCM UI and expected behavior, including distinctions between X.org-handled vs Plasma-handled shortcuts/layout logic.

### Risks
- Potential drift versus current UI/behavior (metadata targets Plasma 5.21; wording may lag newer Plasma versions).
- Platform assumptions are X11-centric; may be incomplete for Wayland behavior.
- Minor content quality issues (e.g., typo “tree options”) can reduce clarity.
- External link dependency (`freedesktop.org`) may age or move.

### Study notes
- Cross-check each documented control against current KCM labels/options, especially shortcut handling and spare-layout limits.
- Validate X11-only caveats against current Wayland support to identify docs needing conditional notes.

