# Research: sources/desktop/kscreen/tests/osdactions.cpp

Source group: `group-010879-81d3b1d86671`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kscreen/tests/CMakeLists.txt`

**Purpose**
- Defines test targets for KScreen test suite in this directory.
- Builds `osdactions.cpp` as an ECM-managed test executable and conditionally registers a KCM smoke test.

**Important symbols/configuration**
- `ecm_add_tests(osdactions.cpp LINK_LIBRARIES Qt6::Test Qt6::DBus KF6::Screen kscreen_common)`
- `target_compile_definitions(osdactions PRIVATE "-DTEST_DATA=\"${CMAKE_CURRENT_SOURCE_DIR}/\"")` injects test-data root path used by runtime config loading.
- Version gate: `if(KF6KCMUtils_VERSION VERSION_GREATER_EQUAL "6.27.0")` controls whether `kcmshell6 --smoke-test kcm_kscreen` test is added.
- `set_tests_properties(... ENVIRONMENT_MODIFICATION QT_PLUGIN_PATH=path_list_prepend:${CMAKE_BINARY_DIR}/bin)` ensures plugin discovery in test runtime.

**Dependencies**
- Qt test/runtime libs: `Qt6::Test`, `Qt6::DBus`.
- KDE Frameworks: `KF6::Screen`, `KF6KCMUtils_VERSION`.
- Local helper target: `kscreen_common`.
- External runtime binary: `kcmshell6`.

**Integration role**
- Connects unit-style OSD action coverage (`osdactions`) with a lightweight integration smoke check for the KCM plugin.
- Bridges build-time version compatibility and CI behavior by skipping unsupported `--smoke-test` usage on older `kcmshell6`.

**Risks**
- Hardcoded version gate can become stale if behavior changes again in future versions.
- `QT_PLUGIN_PATH` assumption depends on plugin artifacts being under `${CMAKE_BINARY_DIR}/bin`.
- `TEST_DATA` compile definition ties tests to source-tree layout.

**Study notes**
- The TODO explicitly indicates planned cleanup once minimum KF6 version baseline is raised.
- This file is primarily CI/test orchestration logic, not feature logic.

---

## FILE: `sources/desktop/kscreen/tests/osdactions.cpp`

**Purpose**
- Validates `KScreen::OsdAction::applyAction` behavior across common multi-display actions.
- Covers both normal laptop+external and rotated-internal scenarios using fake backend JSON configs.

**Important symbols/configuration**
- Test class: `TestOsdActions` with Qt test slots for actions:
  - `SwitchToExternal`, `SwitchToInternal`, `Clone`, `ExtendLeft`, `ExtendRight`
  - Rotated counterparts on `steamdeckAndExternal.json`.
- Test environment setup in `initTestCase()`:
  - `QStandardPaths::setTestModeEnabled(true)`
  - `KSCREEN_LOGGING=false`
  - `KSCREEN_BACKEND=Fake`
- Helpers:
  - `loadConfig()` resets backend and passes `TEST_DATA` backend arg.
  - `reloadConfig()` executes `GetConfigOperation`.
  - `findScreens()` identifies internal (`Output::Type::Panel`) and another output.
- Assertions check enable state, position (`QPoint`), and rotation (`Output::Right`/`None`).

**Dependencies**
- Internal headers: `../common/globals.h`, `../common/osdaction.h`.
- KScreen API and operations: `Config`, `Output`, `GetConfigOperation`, `SetConfigOperation`, `BackendManager`.
- Qt test framework and path utilities: `QTest`, `QStandardPaths`, `QObject`.

**Integration role**
- Acts as behavior-level regression coverage for OSD display mode switching logic that user-facing shell/UI actions rely on.
- Exercises fake backend + JSON fixtures path, validating end-to-end config mutation and re-read.

**Risks**
- `findScreens()` assumes at least two outputs and dereferences search results without guarding missing external output.
- Geometry expectations are fixture-specific (`1600`, `1280`) and may fail if fixture modes or placement heuristics change.
- `testCloneRotated()` encodes expected null operation for no matching mode; algorithmic improvements could require test update.
- A `qDebug()` line in `testExtendRightRotated()` adds noisy output and may indicate leftover debugging.
- `QTemporaryDir m_temporaryDir` is declared but unused in this file segment.

**Study notes**
- Key behavioral nuance: in rotated setup, internal rotation is preserved for internal-centric and extend actions; external switch resets external rotation to `None`.
- The tests intentionally verify both operation success paths and one expected failure path (`Clone` on rotated mismatch) with “state unchanged” assertions.

