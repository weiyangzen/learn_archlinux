# Research: sources/desktop/qtbase/tests/manual/examples/widgets/tools/plugandpaint/plugandpaint.pro

Source group: `group-017142-1af4b826ca43`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/manual/examples/widgets/tools/plugandpaint/CMakeLists.txt`

**Purpose**
- Top-level CMake entry for the `plugandpaint` Qt Widgets manual example.
- Defines project structure and delegates build logic to `plugins/` and `app/`.

**Important symbols / configuration**
- `cmake_minimum_required(VERSION 3.16)`: baseline CMake requirement.
- `project(plugandpaint LANGUAGES CXX)`: C++-only project.
- `INSTALL_EXAMPLESDIR` defaulted to `"examples"` when not externally provided.
- `INSTALL_EXAMPLEDIR` set to `examples/widgets/tools/plugandpaint`-style install path.
- `find_package(Qt6 REQUIRED COMPONENTS Core Gui Widgets)`: explicit Qt module requirements.
- `qt_standard_project_setup()`: applies Qt-recommended project defaults.
- `add_subdirectory(plugins)` then `add_subdirectory(app)`: two-part build layout.

**Dependencies**
- Build-time: CMake 3.16+, Qt6 Core/Gui/Widgets.
- Internal: relies on `plugins/CMakeLists.txt` and `app/CMakeLists.txt`.

**Integration role**
- Acts as the root coordinator for this example in the Qt6/CMake build path.
- Ensures plugin and app subprojects are both part of the same build/install context.

**Risks / caveats**
- Hard requirement on Qt6 (not dual-targeting Qt5 here).
- If parent build does not define example install dir variables as expected, install layout may differ.
- Ordering of subdirectories implies plugin/app relationship is handled downstream; missing dependency wiring there could cause runtime/plugin-loading issues.

**Study notes**
- Compare with the `.pro` file to understand dual build-system support (CMake vs qmake).
- Follow into `plugins/` and `app/` for actual target definitions and plugin loading mechanics.

---

## FILE: `sources/desktop/qtbase/tests/manual/examples/widgets/tools/plugandpaint/plugandpaint.pro`

**Purpose**
- qmake top-level project file for the same `plugandpaint` example.
- Organizes build as subprojects and enforces module/feature prerequisites.

**Important symbols / configuration**
- `QT_FOR_CONFIG += widgets`: ensures widgets module is available during config checks.
- `requires(qtConfig(inputdialog))`: build gated on `inputdialog` Qt feature.
- `TEMPLATE = subdirs`: multi-directory project layout.
- `SUBDIRS = plugins app`: build includes plugin and app subprojects.
- `app.depends = plugins`: explicit build-order dependency.

**Dependencies**
- qmake-based Qt build tooling.
- Widgets module and `inputdialog` feature must be enabled.
- Internal subdirs: `plugins` and `app`.

**Integration role**
- Legacy/parallel build-system entrypoint (qmake path) matching the CMake structure.
- Explicitly encodes that app depends on plugin artifacts.

**Risks / caveats**
- Feature gate (`inputdialog`) can silently exclude this example in constrained Qt builds.
- Potential drift risk between qmake and CMake behavior if both aren’t maintained consistently.
- Dependency is build-order only; runtime plugin discovery still depends on plugin path/setup in subprojects.

**Study notes**
- Good reference for mapping qmake concepts to CMake (`SUBDIRS` ↔ `add_subdirectory`, `depends` ↔ target deps).
- Check whether `plugins` output location aligns with app runtime search paths in both build systems.

