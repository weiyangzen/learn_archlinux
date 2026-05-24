# Research: sources/desktop/qtbase/examples/gui/CMakeLists.txt

Source group: `group-013509-4f5f587a67e7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/examples/gui/CMakeLists.txt`

- **Purpose**: Registers GUI example subprojects for CMake builds, but only when the Qt Gui module target is available.
- **Important symbols/configuration**:
  - `if(NOT TARGET Qt6::Gui) return()`: hard gate; skips all GUI examples if `Qt6::Gui` is not present.
  - `qt_internal_add_example(rasterwindow)` and `qt_internal_add_example(rhiwindow)`: adds two example targets into Qt’s internal example build system.
- **Dependencies**:
  - Requires CMake target `Qt6::Gui`.
  - Uses Qt internal CMake API (`qt_internal_add_example`), so behavior depends on Qt’s internal build macros.
- **Integration role**:
  - Acts as the GUI examples entrypoint within the examples tree for CMake-based builds.
  - Keeps example inclusion centralized and conditional.
- **Risks / gotchas**:
  - Silent early `return()` can make examples appear “missing” when `Qt6::Gui` is unavailable.
  - Internal macro usage implies less stability for external/non-Qt-internal reuse patterns.
- **Study notes**:
  - Compare this gating pattern with other Qt example directories to understand module-availability policy.
  - Trace `qt_internal_add_example` definition for exact target wiring/install/test behavior.

## `sources/desktop/qtbase/examples/gui/gui.pro`

- **Purpose**: qmake equivalent of the GUI examples aggregator; defines subdir project composition.
- **Important symbols/configuration**:
  - `requires(qtHaveModule(gui))`: module gate parallel to CMake’s `Qt6::Gui` check.
  - `TEMPLATE = subdirs`: project is a container for child example projects.
  - `QT_FOR_CONFIG += gui`: ensures GUI module availability during configuration checks.
  - `CONFIG += no_docs_target`: disables docs target generation for this project group.
  - `SUBDIRS += rasterwindow \ rhiwindow`: enumerates included example subprojects.
- **Dependencies**:
  - qmake feature/test `qtHaveModule(gui)`.
  - Child projects: `rasterwindow`, `rhiwindow`.
- **Integration role**:
  - Legacy/parallel build-system entrypoint for the same GUI examples set.
  - Maintains consistency between qmake and CMake example inclusion.
- **Risks / gotchas**:
  - If qmake and CMake lists diverge, build-system parity breaks (examples available in one but not the other).
  - `no_docs_target` may surprise users expecting docs artifacts from examples.
- **Study notes**:
  - Keep this file and CMakeLists synchronized when adding/removing GUI examples.
  - Useful reference for Qt’s dual build-system maintenance pattern during migration periods.

