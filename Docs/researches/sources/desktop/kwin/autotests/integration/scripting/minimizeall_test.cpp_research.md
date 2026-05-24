# Research: sources/desktop/kwin/autotests/integration/scripting/minimizeall_test.cpp

Source group: `group-010909-93bd9c216839`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/kwin/autotests/integration/scripting/CMakeLists.txt`
- **Purpose**: Registers integration tests for KWin scripting behavior in Wayland test suite.
- **Important symbols/config**:
  - `integrationTest(NAME testScriptingScreenEdge SRCS screenedge_test.cpp)`
  - `integrationTest(NAME testMinimizeAllScript SRCS minimizeall_test.cpp LIBS KF6::Package)`
  - `KF6::Package` is explicitly linked only for `minimizeall_test.cpp` (needed for package/script discovery).
- **Dependencies**: KWin test CMake infrastructure (`integrationTest` macro), Qt/KF build graph, KF6 Package module.
- **Integration role**: Build-system entry point that ensures both scripting scenarios (screen-edge and minimize-all script) are executed as integration tests.
- **Risks**:
  - Hidden dependency drift if a test starts requiring extra libs but CMake target is not updated.
  - Name/source mismatch can silently exclude intended coverage if macro usage changes upstream.
- **Study notes**:
  - Keep this file aligned with test source includes; `minimizeall` test’s package lookup explains the `KF6::Package` link requirement.

---

### `sources/desktop/kwin/autotests/integration/scripting/minimizeall_test.cpp`
- **Purpose**: Verifies the `minimizeall` KWin script toggles minimize state for all windows via keyboard shortcut (`Meta+Shift+D`).
- **Important symbols/configuration**:
  - `s_scriptName = "minimizeall"`.
  - `initTestCase()` sets `XDG_DATA_DIRS` to app dir, initializes Wayland server, starts KWin, configures dual outputs.
  - `locateMainScript()` searches `KWin/Script` packages under `kwin-wayland/scripts`, resolves `contents/code/main.js`.
  - `init()/cleanup()` load/run/unload script per test; use `QSignalSpy` on `AbstractScript::runningChanged`.
  - `testMinimizeUnminimize()`:
    - Guarded by `#if !KWIN_BUILD_GLOBALSHORTCUTS`.
    - Creates two xdg-toplevel test windows, synthesizes key press/release sequence, asserts minimize then restore.
- **Dependencies**:
  - KWin internals: `Scripting`, `Workspace`, `Window`, `waylandServer`.
  - Test harness: `kwin_wayland_test.h`, `Test::*` helpers.
  - Wayland client: `KWayland::Client::Surface`.
  - KDE Frameworks package discovery: `KPackage::PackageLoader`.
  - Linux input keycodes (`linux/input.h`).
- **Integration role**:
  - End-to-end validation across script packaging/discovery, script runtime lifecycle, shortcut handling, and window state transitions.
- **Risks**:
  - Environment sensitivity: relies on `XDG_DATA_DIRS` and test-installed script package layout.
  - Timing/flakiness: async state checks use `QTRY_*`; still potentially sensitive under load.
  - Feature-flag gap: test skipped when global shortcuts are disabled, reducing coverage in some builds.
  - Assumes script binding to `Meta+Shift+D` remains stable.
- **Study notes**:
  - This test validates behavior at the integration boundary, not script internals.
  - Dual-output setup may catch regressions tied to multi-screen workspace behavior even though assertions are shortcut-centric.

---

### `sources/desktop/kwin/autotests/integration/scripting/screenedge_test.cpp`
- **Purpose**: Tests script registration and triggering for pointer/touch screen edges, including unregister/reconfigure behavior and declarative (QML) script path.
- **Important symbols/configuration**:
  - `ScreenEdgeTest` slots: `testEdge`, `testTouchEdge`, `testEdgeUnregister`, `testDeclarativeTouchEdge` plus `_data` providers.
  - `initTestCase()`:
    - Initializes Wayland server.
    - Uses simple config; disables all effects (`EffectLoader().listOfKnownEffects()`) to avoid edge conflicts.
    - Disables electric border pushback and touch border activate defaults.
    - Starts KWin with single output.
    - Sets `screenEdges()` thresholds to `0ms` for deterministic triggering.
  - `cleanup()` unloads known test scripts if loaded.
  - Data-driven edge coverage:
    - Pointer: all 8 borders/corners + repeated row for re-register behavior.
    - Touch: cardinal borders + repeated row.
  - Script config pattern: writes `"Edge"` under `Script-<scriptPath>` config group.
  - `testEdgeUnregister()` toggles script mode via config key `"mode"="unregister"` and triggers `workspace()->slotReconfigure()`.
  - Includes private API access hack:
    - `#define private public` around `screenedge.h`.
- **Dependencies**:
  - KWin subsystems: scripting, screen edges, input/pointer, workspace, effect loader, Wayland server.
  - Qt test stack: `QTest`, `QSignalSpy`, data tables.
  - KConfig (`KSharedConfig`, `KConfigGroup`) for runtime behavior injection.
  - Test scripts/QML loaded via `QFINDTESTDATA`.
- **Integration role**:
  - Exercises real interaction path from input events (pointer warp/touch gestures) to scripting callbacks and workspace desktop visibility state changes.
  - Covers imperative JS scripts and declarative QML scripting APIs.
- **Risks**:
  - Private-header exposure (`private public`) can break with internal refactors.
  - Tight coupling to test script assets and config key conventions.
  - Potential flakiness from asynchronous signal waits, though mitigated by zero thresholds and controlled setup.
  - Edge ownership conflicts are proactively mitigated by disabling effects; if that setup regresses, false failures likely.
- **Study notes**:
  - Good reference for KWin script edge registration lifecycle (register, trigger, unregister, reconfigure).
  - The repeated `_data` rows intentionally validate unload/reload idempotence across runs.

