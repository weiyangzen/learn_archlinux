# Research: sources/desktop/kwin/src/qml/CMakeLists.txt

Source group: `group-011434-1078bc23f4ed`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/kwin/src/qml/CMakeLists.txt`

**Purpose**
- Installs QML asset directories used by KWin Wayland runtime themes/components into the shared data tree.

**Important Symbols / Configuration**
- `install(DIRECTORY ... DESTINATION ...)` (CMake): copies directory trees at install time.
- `${KDE_INSTALL_DATADIR}`: KDE-provided install prefix for architecture-independent data.
- Installed targets:
  - `outline/plasma` → `${KDE_INSTALL_DATADIR}/kwin-wayland/outline`
  - `onscreennotification/plasma` → `${KDE_INSTALL_DATADIR}/kwin-wayland/onscreennotification`
  - `frames/plasma` → `${KDE_INSTALL_DATADIR}/kwin-wayland/frames`

**Dependencies**
- CMake install machinery.
- KDE install dir variables (typically from KDE ECM/tooling).
- Source directories (`outline/plasma`, `onscreennotification/plasma`, `frames/plasma`) must exist and contain required QML/resources.

**Integration Role**
- Bridges source-tree QML resources into packaged/runtime filesystem locations that KWin Wayland expects for visual components (window outlines, OSD notifications, frames).

**Risks**
- Path drift: runtime lookup paths in KWin must match these install destinations.
- Missing/renamed source directories can break packaging or lead to missing UI elements at runtime.
- No explicit file filtering here; unintended files under those dirs may be installed.

**Study Notes**
- Verify corresponding runtime resource loading code expects `kwin-wayland/{outline,onscreennotification,frames}`.
- Check whether packaging policy requires exclusions (e.g., dev/test artifacts) from these directories.
- If theme variants are added, this file is the install registration point.

