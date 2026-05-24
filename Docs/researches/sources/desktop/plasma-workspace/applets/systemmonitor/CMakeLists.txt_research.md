# Research: sources/desktop/plasma-workspace/applets/systemmonitor/CMakeLists.txt

Source group: `group-012460-4e45ed24391e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/applets/systemmonitor/CMakeLists.txt`

### Purpose
Build-system entrypoint for Plasma System Monitor applets/presets in this directory.  
It both:
1. Includes the `systemmonitor` subproject for compilation/packaging work.
2. Installs a set of predefined Plasma applet packages (CPU, memory, disk, network variants).

### Important symbols / configuration
- `add_subdirectory(systemmonitor)`
  - Pulls in nested CMake logic from `systemmonitor/`.
- `plasma_install_package(<src_dir> <plugin_id>)`
  - Installs package content from local preset folders to Plasma under stable plugin IDs:
  - `coreusage -> org.kde.plasma.systemmonitor.cpucore`
  - `cpu -> org.kde.plasma.systemmonitor.cpu`
  - `memory -> org.kde.plasma.systemmonitor.memory`
  - `diskusage -> org.kde.plasma.systemmonitor.diskusage`
  - `diskactivity -> org.kde.plasma.systemmonitor.diskactivity`
  - `net -> org.kde.plasma.systemmonitor.net`

### Dependencies
- KDE/ECM CMake environment where `plasma_install_package` is defined (Plasma build macros).
- Local directories matching listed package source names (`coreusage`, `cpu`, etc.).
- The `systemmonitor/` subdirectory must contain a valid CMake project.

### Integration role
Acts as the aggregator layer for System Monitor applet delivery inside `plasma-workspace`: it wires submodule build logic and registers multiple preset packages so they are available to Plasma by canonical `org.kde.plasma.systemmonitor.*` IDs.

### Risks
- Folder/ID mismatch can silently break package availability at runtime.
- Renaming plugin IDs would break compatibility for existing user layouts/config references.
- Missing preset directory or malformed package metadata would fail install/package stages.

### Study notes
- Next file to inspect for behavior details: `systemmonitor/CMakeLists.txt` and each preset folder’s `metadata.json`/package structure.
- Verify where `plasma_install_package` is defined in this repo/toolchain to confirm install destination and validation behavior.

