# Research: sources/desktop/plasma-desktop/layout-templates/CMakeLists.txt

Source group: `group-011932-e4fe20c775fa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/layout-templates/CMakeLists.txt`

### Purpose
Defines installation of Plasma desktop **layout template packages** during build/install.

### Important symbols / configuration
- `plasma_install_package(...)` is invoked 3 times.
- Installed template package IDs:
  - `org.kde.plasma.desktop.defaultPanel`
  - `org.kde.plasma.desktop.emptyPanel`
  - `org.kde.plasma.desktop.appmenubar`
- Common target install category/type arguments:
  - destination/group: `layout-templates`
  - package type: `layout-template`

### Dependencies
- Relies on the CMake macro `plasma_install_package`, which is provided by KDE/Plasma CMake tooling (not defined in this file).
- Assumes matching package directories/metadata exist for each listed package ID.

### Integration role
- Acts as the registration point so these templates are included in install artifacts.
- Connects template content to Plasma’s runtime-discoverable layout template system via install-time placement/type labeling.

### Risks
- If a package ID or corresponding directory is missing/mismatched, install/configure may fail or templates may not appear at runtime.
- Changing IDs or install category/type can break discovery/compatibility with expected template lookup paths.

### Study notes
- Next useful check: inspect each listed template package directory (metadata + contents) to understand what each layout configures.
- Also trace where `plasma_install_package` is imported to confirm exact install path and validation behavior.

