# Research: sources/desktop/qtbase/examples/corelib/time/calendarbackendplugin/calendarbackendplugin.pro

Source group: `group-013488-780db3ffaa11`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/examples/corelib/time/calendarbackendplugin/CMakeLists.txt`

**Purpose**
- Top-level CMake entry for the `JulianGregorianCalendar` example, orchestrating build of two subprojects (`plugin`, `application`) and deployment/install behavior.

**Important symbols / configuration**
- `cmake_minimum_required(VERSION 3.16)`.
- `project(JulianGregorianCalendar VERSION 0.1 LANGUAGES CXX)`.
- `find_package(Qt6 REQUIRED COMPONENTS CorePrivate Widgets)`: requires internal Qt Core APIs plus Widgets.
- `qt_standard_project_setup()`: applies Qt’s standard CMake defaults/conventions.
- `add_subdirectory(plugin)` and `add_subdirectory(application)`: delegates actual target definitions.
- `install(TARGETS calendarPlugin JulianGregorianCalendar ...)`: installs both targets with platform-specific artifact destinations.
- Two `qt_generate_deploy_app_script(...)` calls (one per target), each followed by `install(SCRIPT ${deploy_script})`.

**Dependencies**
- Build-time: CMake 3.16+, Qt6 with `CorePrivate` and `Widgets`.
- Structural: assumes `plugin/` and `application/` subdirs define targets named exactly `calendarPlugin` and `JulianGregorianCalendar`.

**Integration role**
- Acts as aggregator for plugin + host app example and ensures both are installable/deployable in a Qt-style workflow.
- Deployment script generation indicates intent to run example outside build tree with runtime deps bundled/resolved.

**Risks / caveats**
- Reliance on `CorePrivate` couples example to Qt private API surface (less stable across Qt versions).
- Reuse of variable name `deploy_script` is safe sequentially, but easy to misread; later calls overwrite previous variable value.
- Deployment script behavior is platform/toolchain dependent; `NO_UNSUPPORTED_PLATFORM_ERROR` suppresses hard failure, so unsupported platforms may silently skip deploy steps.

**Study notes**
- Check `plugin/CMakeLists.txt` and `application/CMakeLists.txt` for target definitions and plugin loading mechanics.
- Verify whether `calendarPlugin` is executable or module; deploy script usage on non-app targets may be atypical and worth confirming.
- Compare with other Qt example deploy setups to understand intended packaging pattern.

---

## FILE: `sources/desktop/qtbase/examples/corelib/time/calendarbackendplugin/calendarbackendplugin.pro`

**Purpose**
- qmake-era top-level project file mirroring the same two-part structure as CMake.

**Important symbols / configuration**
- `TEMPLATE = subdirs`: container project, no direct build target.
- `SUBDIRS += plugin \ application`: build order/participation of child projects.

**Dependencies**
- qmake toolchain; expects `plugin` and `application` subproject files to exist and be valid.

**Integration role**
- Provides backward/parallel build-system support (qmake) for the same example layout used by CMake.
- Ensures repository example can be built in environments still using `.pro` workflows.

**Risks / caveats**
- Minimal metadata means install/deploy behavior likely defined only in subprojects (or absent compared to CMake path).
- Potential drift risk if qmake subprojects are not maintained in sync with CMake equivalents.

**Study notes**
- Inspect `plugin/*.pro` and `application/*.pro` to compare feature parity with CMake (especially install/deploy).
- Track whether Qt’s current example pipeline still exercises qmake for this path or keeps it mainly for legacy compatibility.

