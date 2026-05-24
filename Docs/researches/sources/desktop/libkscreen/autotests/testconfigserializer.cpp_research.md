# Research: sources/desktop/libkscreen/autotests/testconfigserializer.cpp

Source group: `group-011467-7d528ac6cff6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/libkscreen/autotests/CMakeLists.txt`
- **Purpose:** Defines the libkscreen autotest build/run matrix and conditional backend test coverage.
- **Important symbols/configuration:** `TEST_DATA` compile definition points tests to `autotests/configs/`; `KSCREEN_ADD_TEST` macro standardizes target creation, DBus fake backend interface generation, linking, and `ctest` registration via `dbus-launch`; optional Wayland sources/libs injected through `KSCREEN_WAYLAND_SRCS` and `KSCREEN_WAYLAND_LIBS`.
- **Dependencies:** Qt (`Core/Gui/Test/DBus`), `KF6::Screen`, optional `KF6::WaylandServer` + `KF6::WaylandClient`, generated `fakebackendinterface` from `org.kde.KScreen.FakeBackend.xml`.
- **Integration role:** Central switchboard for which backend-specific test files are compiled and executed, including conditional XRandR and Wayland suites.
- **Risks / study notes:** Wayland tests are hard-disabled when `KF6::WaylandServer` target is absent; behavior coverage differs by build environment. `dbus-launch` requirement can cause CI/runtime variability.

## `sources/desktop/libkscreen/autotests/testbackendloader.cpp`
- **Purpose:** Verifies backend plugin selection logic in `BackendManager`.
- **Important symbols/configuration:** `BackendManager::listBackends()`, `preferredBackend()`, `preferredBackend("Fake")`; env vars `KSCREEN_BACKEND`, `KSCREEN_BACKEND_INPROCESS`, `KSCREEN_LOGGING`.
- **Dependencies:** Qt Test data-driven API (`QTest::addColumn`, `QFETCH`), libkscreen private backend manager API.
- **Integration role:** Guards normalization of backend names from env var casing and fallback behavior on invalid backend names.
- **Risks / study notes:** Uses singleton backend manager with mutable process env; potential cross-test state coupling if teardown/setup order changes.

## `sources/desktop/libkscreen/autotests/testconfigmonitor.cpp`
- **Purpose:** Tests `ConfigMonitor` change notification behavior, especially in-process backend mode with Fake backend data.
- **Important symbols/configuration:** Forces `KSCREEN_BACKEND=Fake`, toggles `KSCREEN_BACKEND_INPROCESS`, sets backend arg `TEST_DATA=singleoutput.json`; checks `configurationChanged` and output `isEnabledChanged`.
- **Dependencies:** `GetConfigOperation`, `SetConfigOperation`, `ConfigMonitor`, backend manager, generated `fakebackendinterface.h`.
- **Integration role:** Validates end-to-end mutation flow from `SetConfigOperation` into monitor signals and updated config state.
- **Risks / study notes:** Signal-count expectations assume deterministic emission semantics; repeated setting to same value still expected to produce monitor notifications in this test.

## `sources/desktop/libkscreen/autotests/testconfigserializer.cpp`
- **Purpose:** Unit-tests JSON serialization helpers for core config model types.
- **Important symbols/configuration:** `ConfigSerializer::serializePoint/Size/List/Screen/Mode/Output`; validates JSON field names and value fidelity.
- **Dependencies:** libkscreen model classes (`Screen`, `Mode`, `Output`) and Qt JSON primitives.
- **Integration role:** Protects ABI-adjacent data contract used when configs are persisted/transferred as JSON.
- **Risks / study notes:** Assertions encode exact key spellings (`sizeMM`, `currentModeId`, etc.); schema changes will break tests and downstream readers/writers.

## `sources/desktop/libkscreen/autotests/testedid.cpp`
- **Purpose:** Validates EDID parsing on invalid input and multiple known real-world EDID payloads.
- **Important symbols/configuration:** `Edid` ctor/`clone`, fields (`deviceId`, `pnpId`, `vendor`, `serial`, `eisaId`, chromaticity quaternions, `gamma`, physical size, hash).
- **Dependencies:** `KScreen::Edid`, Qt test data tables with base64 payload fixtures.
- **Integration role:** Ensures display identity/metadata extraction used by output identification remains stable.
- **Risks / study notes:** Contains explicit FIXME comments (hard-coded `xrandr-*` deviceId behavior, vendor expectations partly disabled), indicating known technical debt and backend-coupled identity semantics.

## `sources/desktop/libkscreen/autotests/testinprocess.cpp`
- **Purpose:** Exercises in-process vs out-of-process backend execution paths, caching, apply, and monitor behavior.
- **Important symbols/configuration:** DBus service probe/start for `org.kde.KScreen`; env toggles `KSCREEN_BACKEND_INPROCESS`, `KSCREEN_BACKEND=Fake`; backend args to `multipleoutput.json`; `BackendManager::setMethod`.
- **Dependencies:** Qt DBus, timing (`QElapsedTimer`), `GetConfigOperation`, `SetConfigOperation`, `ConfigMonitor`.
- **Integration role:** Regression coverage for backend lifetime/caching and operational parity across execution modes.
- **Risks / study notes:** Timing-based assertions (`t_cold > t_warm`) can be flaky under noisy CI. There is unreachable debug code after `return` in `testBackendCaching`, suggesting stale instrumentation.

## `sources/desktop/libkscreen/autotests/testkwaylandbackend.cpp`
- **Purpose:** Integration tests for Wayland backend config read/write, output hotplug, EDID propagation, and capability flags.
- **Important symbols/configuration:** Forces `KSCREEN_BACKEND=kwayland`; sets `WAYLAND_DISPLAY` to test socket; uses `WaylandTestServer`; checks config/output/mode invariants and `Config::supportedFeatures`.
- **Dependencies:** KWayland server APIs (`Display`, `OutputDeviceInterface`), libkscreen ops/monitor/model classes, test server helper.
- **Integration role:** Validates real backend behavior against a controlled in-process Wayland compositor-like test server.
- **Risks / study notes:** Assumes stable output IDs/ordering in places (`output(3)`, last output for EDID), which can become brittle with backend enumeration changes.

## `sources/desktop/libkscreen/autotests/testkwaylandconfig.cpp`
- **Purpose:** Tests applying Wayland config mutations (enable/position/rotation/scale/mode) and pending-apply sequencing.
- **Important symbols/configuration:** `SetConfigOperation` with monitor/server spies; `WaylandTestServer::suspendChanges` to simulate queued apply behavior.
- **Dependencies:** Wayland test server helper and libkscreen operation/monitor/output APIs.
- **Integration role:** Confirms that user-driven config edits propagate to backend and back to observers, including multi-config contention scenarios.
- **Risks / study notes:** Multiple tests index outputs by position (`outputs()[1]`, `[2]`) with inline “is this id stable enough?” comments; this is an acknowledged fragility point.

## `sources/desktop/libkscreen/autotests/testlog.cpp`
- **Purpose:** Verifies logging enable/disable semantics, context handling, and file output behavior.
- **Important symbols/configuration:** `KSCREEN_LOGGING` env var parsing (case-insensitive true/false), `QStandardPaths::setTestModeEnabled`, `Log::instance()/log()/setContext`.
- **Dependencies:** libkscreen `Log`, Qt logging category and file/path APIs.
- **Integration role:** Guards diagnostics path so runtime logging can be toggled predictably without side effects.
- **Risks / study notes:** Singleton lifecycle is manually deleted in tests (including double delete path); this intentionally stresses cleanup idempotence but depends on `Log::instance()` semantics.

## `sources/desktop/libkscreen/autotests/testmodelistchange.cpp`
- **Purpose:** Validates `Output::setModes` change-detection and signal emission behavior.
- **Important symbols/configuration:** Fake backend with `singleoutput.json`; synthetic `ModeList` creation and mutation; spies on `modesChanged` and `outputChanged`.
- **Dependencies:** backend manager, config/config monitor, mode/output classes.
- **Integration role:** Ensures mode-list updates are emitted only on effective changes and stay internally consistent.
- **Risks / study notes:** Declares `compareModeList` but does not define/use it in shown code; likely dead declaration or leftover refactor artifact.

## `sources/desktop/libkscreen/autotests/testscreenconfig.cpp`
- **Purpose:** Broad functional suite for Fake backend config parsing, validation, features, cloning, and normalization behavior.
- **Important symbols/configuration:** Swaps multiple JSON fixtures (`singleoutput`, `multipleoutput`, `multipleclone`, `singleoutputBroken`, `tooManyOutputs`, etc.); uses `Config::canBeApplied`, `supportedFeatures`, `SetConfigOperation`.
- **Dependencies:** libkscreen core model/operation APIs and backend manager private API.
- **Integration role:** Core regression net for canonical config semantics independent of real hardware backends.
- **Risks / study notes:** Uses map-style output access by numeric key (`take(1)`, `outputs()[2]`), so fixture key assumptions are critical. Position normalization expectations encode specific algorithm outcomes.

## `sources/desktop/libkscreen/autotests/testxrandr.cpp`
- **Purpose:** Minimal runtime check for XRandR backend config retrieval on X11.
- **Important symbols/configuration:** `KSCREEN_BACKEND=XRandR`; skips entire test if config unavailable (`QSKIP`).
- **Dependencies:** libkscreen `GetConfigOperation`, XRandR-capable environment.
- **Integration role:** Legacy backend sanity check, gated separately by `ENABLE_XRANDR_TESTS`.
- **Risks / study notes:** Hard-coded expectations (`output name "default"`, mode count 15, mode id `338`) are environment-specific and likely brittle outside controlled setups.

