# Research: sources/desktop/qtbase/src/tools/configure.cmake

Source group: `group-014712-4aeefe554cb2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/tools/CMakeLists.txt`

**Purpose**
- Top-level build orchestration for QtBase `src/tools`: decides which tool subdirectories are included in the build based on evaluated feature flags.

**Important symbols / configuration**
- `include("${CMAKE_CURRENT_SOURCE_DIR}/configure.cmake")` and `qt_feature_evaluate_features(...)` force local feature definitions to be loaded and evaluated (explicitly noted as not auto-picked).
- Unconditional tool dirs: `uic`, `qlalr`, `qvkgen`.
- Feature-gated tool dirs:
- `QT_FEATURE_dbus` -> `qdbuscpp2xml`, `qdbusxml2cpp`
- `QT_FEATURE_commandlineparser` -> `qtpaths`
- `QT_FEATURE_androiddeployqt` -> `androiddeployqt`
- `QT_FEATURE_gui && QT_FEATURE_process && QT_FEATURE_systemsemaphore` (and androiddeployqt enabled) -> `androidtestrunner`
- `QT_FEATURE_macdeployqt` / `QT_FEATURE_wasmdeployqt` / `QT_FEATURE_windeployqt` / `QT_FEATURE_harmonydeployqt` -> corresponding deploy tools
- `QT_FEATURE_qtwaylandscanner` -> `qtwaylandscanner`

**Dependencies**
- Depends on Qt’s CMake feature system (`qt_feature_*` macros, feature cache state).
- Indirectly depends on per-tool subdirectory `CMakeLists.txt` and tool-specific prerequisites.

**Integration role**
- Acts as the switchboard connecting feature detection (from `configure.cmake`) to actual tool build inclusion.
- Keeps platform/deployment tools optional and platform-aware.

**Risks**
- If `configure.cmake` is not included/evaluated first, feature flags may be stale/undefined and tool inclusion may drift.
- Feature-condition drift between this file and `configure.cmake` can cause confusing enable/disable behavior.
- Compound conditions (e.g., `androidtestrunner`) increase chance of accidental exclusion in minimal builds.

**Study notes**
- Read alongside `src/tools/configure.cmake` as a pair: that file defines features, this file consumes them.
- For missing tool binaries in a build, first inspect resolved `QT_FEATURE_*` values at configure time.

---

## FILE: `sources/desktop/qtbase/src/tools/configure.cmake`

**Purpose**
- Defines tool-related Qt features and their enablement conditions for `src/tools`, plus configure-time summary reporting.

**Important symbols / configuration**
- Package probe:
- `qt_find_package(WaylandScanner MODULE PROVIDED_TARGETS Wayland::Scanner)` on Linux (or forced package search mode).
- Feature definitions via `qt_feature(... PRIVATE ...)`:
- Deployment tools: `androiddeployqt`, `macdeployqt`, `wasmdeployqt`, `windeployqt`, `harmonydeployqt`
- Other tools: `qmake`, `qtwaylandscanner`
- Representative conditions:
- `androiddeployqt` / `harmonydeployqt`: require non-cross-compiling + regex + settings support
- `macdeployqt`: `MACOS && QT_FEATURE_thread` with `AUTODETECT CMAKE_HOST_APPLE`
- `windeployqt`: `WIN32` with `AUTODETECT CMAKE_HOST_WIN32`
- `qtwaylandscanner`: requires `Wayland::Scanner` target and excludes several platforms (`ANDROID`, `WASM`, `IOS`, `QNX`, `VXWORKS`, `OHOS`, `INTEGRITY`)
- Configure summaries:
- “Core tools” section entries for major deployment tools + `qmake`
- “Wayland tools” section entry for `qtwaylandscanner`

**Dependencies**
- Qt configure framework macros (`qt_feature`, `qt_configure_add_summary_*`, `qt_find_package`).
- Platform variables (`LINUX`, `WIN32`, `MACOS`, `CMAKE_HOST_*`, `CMAKE_CROSSCOMPILING`).
- Other Qt feature flags (e.g., `QT_FEATURE_process`, `QT_FEATURE_settings`, `QT_FEATURE_regularexpression`).

**Integration role**
- Central policy layer that controls which tool features are logically available before `src/tools/CMakeLists.txt` maps them to concrete subdirectories.
- Also controls user-visible configure output for tooling capabilities.

**Risks**
- Host/target nuance: use of `CMAKE_HOST_*` and `CMAKE_CROSSCOMPILING` can be surprising in cross builds.
- Private feature scope means downstream assumptions about availability can break if not routed through Qt’s feature APIs.
- Long exclusion lists (for `qtwaylandscanner`) may require maintenance as platform matrix evolves.

**Study notes**
- Treat this as the authoritative source for “why a tool is enabled/disabled.”
- When debugging tool availability, verify both prerequisite package discovery (`Wayland::Scanner`) and prerequisite Qt features (`settings`, `process`, etc.).

