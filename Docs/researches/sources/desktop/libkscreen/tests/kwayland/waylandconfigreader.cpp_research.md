# Research: sources/desktop/libkscreen/tests/kwayland/waylandconfigreader.cpp

Source group: `group-011523-5bc18afb888d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/libkscreen/tests/kwayland/CMakeLists.txt`
- **Purpose**: Builds a standalone Wayland test server binary for libkscreen test scenarios.
- **Important symbols/config**:
  - Guard: `if (NOT TARGET KF6::WaylandServer)` skips these tests in KF6 environments lacking that target.
  - Compile define: `TEST_DATA` points to `${CMAKE_SOURCE_DIR}/autotests/configs/`.
  - Target: `waylandtestserver` from `main.cpp`, `waylandtestserver.*`, `waylandconfigreader.*`.
- **Dependencies**: `KF6::Screen`, `KF6::WaylandServer`.
- **Integration role**: Provides the executable used to emulate a Wayland output environment from JSON configs.
- **Risks**:
  - Hard dependency on `KF6::WaylandServer` target name/versioning; tests silently skipped otherwise.
  - `TEST_DATA` assumes a specific source-tree layout (`autotests/configs`).

## `sources/desktop/libkscreen/tests/kwayland/main.cpp`
- **Purpose**: Entry point that starts `KScreen::WaylandTestServer` with a chosen JSON config.
- **Important symbols/config**:
  - CLI option: `-c/--config <config>`.
  - Default config fallback: `TEST_DATA + "/multipleoutput.json"`.
- **Dependencies**: Qt Core (`QCoreApplication`, `QCommandLineParser`) and local `WaylandTestServer`.
- **Integration role**: Lightweight launcher for manual/automated backend test runs.
- **Risks**:
  - No validation/error path if config path is invalid; startup behavior depends on downstream reader robustness.

## `sources/desktop/libkscreen/tests/kwayland/waylandconfigreader.cpp`
- **Purpose**: Parses JSON display config and materializes Wayland server-side output objects.
- **Important symbols/config**:
  - `outputsFromConfig(...)`: loads JSON, filters `connected` outputs, creates `OutputDeviceInterface` objects, then `createOutputs(...)`.
  - `createOutputDevice(...)`: maps EDID/manufacturer/model/size, UUID/id, transform, modes, position, enabled state.
  - `createOutputs(...)`: mirrors output-device state into `OutputInterface` objects.
  - Helpers: `sizeFromJson`, `pointFromJson`, `rectFromJson`.
- **Dependencies**:
  - Qt JSON/file/types, `QUuid`.
  - KWayland server interfaces.
  - `edid.h` for EDID parsing.
- **Integration role**: Core translation layer from static JSON fixtures into live Wayland objects used by test server.
- **Risks**:
  - `QFile::open()` and JSON parse results are not checked.
  - `createOutputs`: likely bug using `ModeFlag::Current` for both `isCurrent` and `isPreferred`.
  - `createOutputs`: `m0.flags`/`m0.refreshRate` not populated before `addMode(...)` call.
  - `rectFromJson` sets size and bottom-left from same map; semantics look suspicious.
  - Unused artifacts (`s_outputIds`, `outpus` typo variable) suggest stale code paths.
- **Study notes**:
  - JSON schema implied fields: `outputs[]`, `connected`, `edid`, `sizeMM`, `manufacturer`, `model`, `rotation`, `currentModeId`, `preferredModes`, `modes[]`, `pos`, `enabled`.

## `sources/desktop/libkscreen/tests/kwayland/waylandconfigreader.h`
- **Purpose**: Declares static utility API for JSON-to-Wayland output construction.
- **Important symbols/config**:
  - Main APIs: `outputsFromConfig`, `createOutputDevice`, `createOutputs`.
  - Geometry helpers: `sizeFromJson`, `rectFromJson`, `pointFromJson`.
- **Dependencies**: Qt core geometry/object headers and KWayland server headers.
- **Integration role**: Interface boundary consumed by `WaylandTestServer` startup flow.
- **Risks**:
  - `using namespace KWayland::Server;` in header broadens namespace pollution for includers.
  - Pure static class; no state encapsulation for intermediate validation/errors.

## `sources/desktop/libkscreen/tests/kwayland/waylandtestserver.cpp`
- **Purpose**: Implements a minimal Wayland server for display-configuration tests, including handling runtime config change requests.
- **Important symbols/config**:
  - Logging category: `kscreen.kwayland.testserver`.
  - Default config: `TEST_DATA + "default.json"`.
  - Socket selection: uses `WAYLAND_DISPLAY` env var or fallback `s_socketName`.
  - Creates managers: DPMS manager + output management; connects `configurationChangeRequested`.
  - Change-application flow: updates enabled/mode/transform/position/scale; supports deferred apply via `suspendChanges`.
- **Dependencies**:
  - KWayland server (`Display`, `OutputManagementInterface`, `OutputConfigurationInterface`, DPMS).
  - `WaylandConfigReader`.
  - Qt logging and JSON headers.
- **Integration role**: Runtime harness that exposes configurable outputs and accepts client-side reconfiguration requests for test verification.
- **Risks**:
  - `m_dpmsManager` member exists but local `manager` is used in `start()`; member may remain unused/stale.
  - Potential lifecycle edge case if `m_waiting` outlives expected config object ownership.
  - Signals `started`/`outputsChanged` are declared but not emitted in this implementation.
- **Study notes**:
  - `stop()` deletes output devices and display; server is re-creatable by calling `start()` again.

## `sources/desktop/libkscreen/tests/kwayland/waylandtestserver.h`
- **Purpose**: Declares the test-server QObject API and state for Wayland output simulation.
- **Important symbols/config**:
  - `s_socketName = "libkscreen-test-wayland-backend-0"`.
  - Public control surface: `setConfig`, `start`, `stop`, `suspendChanges`, introspection (`display`, `outputs`, `outputCount`, `showOutputs`).
  - Signals: `configReceived`, `configChanged` (+ `outputsChanged`, `started`).
- **Dependencies**: Multiple KWayland server interfaces and Qt `QObject`.
- **Integration role**: Main test harness object used by the `main.cpp` executable and potentially test code.
- **Risks**:
  - Header includes many server interfaces that may increase compile coupling.
  - `using namespace KWayland::Server;` plus global `s_socketName` in namespace can create broader symbol surface than necessary.

