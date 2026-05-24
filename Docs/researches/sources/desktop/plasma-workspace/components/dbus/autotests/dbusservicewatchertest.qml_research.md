# Research: sources/desktop/plasma-workspace/components/dbus/autotests/dbusservicewatchertest.qml

Source group: `group-012498-d94a3d295643`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/components/dbus/autotests/CMakeLists.txt`
- Purpose: Defines DBus component autotests, mixing one C++ Qt test (`dbusservicewatchertest.cpp`) and three QML tests executed through a Python wrapper.
- Important symbols/configuration: `ecm_add_test(...)`; Linux gate `if(NOT CMAKE_SYSTEM_NAME MATCHES "Linux") return()`; three `add_test(...)` entries for signal/method/properties; `execute_process(gcc -print-file-name=libasan.so)` and `set_tests_properties(... ENVIRONMENT ...)`.
- Dependencies: CMake/ECM, `Qt::Test`, `Qt::Qml`, `Qt::Quick`, `python3`, `gcc`, qmltestrunner target via `${QT_CMAKE_EXPORT_NAMESPACE}::qmltestrunner`.
- Integration role: Test harness glue that injects `LD_PRELOAD`, `CMAKE_BINARY_DIR`, and `QMLTEST_PATH` so wrapper-launched QML tests can import built modules and run with sanitizer preload.
- Risks: Hard Linux-only path; assumes `gcc` and `libasan.so` lookup work; environment variable composition errors can silently break QML test startup.
- Study notes: This file is the entrypoint for how all other test files are orchestrated in CI/local test runs.

### `sources/desktop/plasma-workspace/components/dbus/autotests/dbusmethodcalltest.qml`
- Purpose: Validates DBus method-call behavior and type marshalling for the QML DBus API.
- Important symbols/configuration: `DBus.SessionBus.asyncCall`, `DBus.DBusPendingReply`, typed wrappers (`DBus.int16`, `DBus.signature`, `DBus.variant`, etc.), tests for signature deduction, list types, promise-style callback form, and invalid/wrong signature errors.
- Dependencies: `QtQuick`, `QtTest`, `org.kde.plasma.workspace.dbus`; runtime service expected at `org.kde.KSplash` `/KSplash`.
- Integration role: Consumer-side contract test for method invocation and reply decoding against the Python fake service.
- Risks: Large integer handling in JS/QML (`uint64`/`int64`) can be precision-sensitive; async timing reliance (`tryVerify`) can flake under slow environments.
- Study notes: Compare expected values with `dbusservice.py`’s `testAllTypes`/`testListTypes` signatures to understand exact conversion policy.

### `sources/desktop/plasma-workspace/components/dbus/autotests/dbuspropertiestest.qml`
- Purpose: Tests DBus property read/set/update flows and signal-driven refresh behavior.
- Important symbols/configuration: `DBus.Properties` object with `busType/service/path/iface`; derived `readWriteProp`; spies for `refreshed`, `propertiesChanged`, and `readWritePropChanged`; explicit `update("readWriteProp")` and `updateAll()`.
- Dependencies: `QtQuick`, `QtTest`, QML DBus module, backend service methods (`updatePropertySilently`) and DBus properties.
- Integration role: Verifies property cache behavior, manual refresh APIs, and response to endpoint changes (`service/path/iface`).
- Risks: Some checks depend on ordering/count of emitted signals; silent property update path assumes service increments deterministically.
- Study notes: This file is the best map for expected semantics of `DBus.Properties` local cache vs remote state synchronization.

### `sources/desktop/plasma-workspace/components/dbus/autotests/dbusservice.py`
- Purpose: Implements a local fake `org.kde.KSplash` DBus service used by autotests.
- Important symbols/configuration: `OrgKdeKSplash` with `BUS_NAME`/`OBJECT_PATH`; introspection XML defining properties, methods, and `pong` signal; `default_variant` payload for comprehensive type coverage; handlers `handle_method_call`, `handle_get_property`, `handle_set_property`.
- Dependencies: Python `gi.repository` (`Gio`, `GLib`), session bus availability, GLib main loop.
- Integration role: Ground-truth test backend for method calls, signal emission, property get/set, and DBus error paths.
- Risks: If process lifecycle is not managed, bus name leaks or stale ownership can affect subsequent tests; strict signature/type checks may fail on subtle marshalling differences.
- Study notes: Introspection XML here defines the authoritative API shape consumed by all QML/C++ tests in this folder.

### `sources/desktop/plasma-workspace/components/dbus/autotests/dbusservicewatchertest.cpp`
- Purpose: C++ Qt test validating `DBusServiceWatcher` behavior in a QML scene.
- Important symbols/configuration: `QQuickView` loading `dbusservicewatchertest.qml`; `QProcess` launching `dbusservice.py`; signal sync with `QSignalSpy` on `registeredChanged`; tests for `busType` and `watchedService` transitions.
- Dependencies: Qt Test/QML/Quick classes, Python runtime and service script.
- Integration role: Cross-language integration check that watcher registration state tracks DBus service availability and watcher config changes.
- Risks: Process startup/termination timing can cause intermittent failures; relies on active GUI window (`qWaitForWindowActive`), which may be sensitive in headless/misconfigured environments.
- Study notes: Good reference for expected `registered` state machine and practical test synchronization style used in this repo.

### `sources/desktop/plasma-workspace/components/dbus/autotests/dbusservicewatchertest.qml`
- Purpose: Minimal QML fixture exposing a `DBus.DBusServiceWatcher` for C++ test control.
- Important symbols/configuration: `property alias watcher`; watcher defaults `busType: Session`, `watchedService: "org.kde.KSplash"`.
- Dependencies: `QtQuick`, `org.kde.plasma.workspace.dbus`.
- Integration role: Provides a stable object graph for `dbusservicewatchertest.cpp` property mutation and assertion.
- Risks: Very thin fixture, so most failures will surface from watcher implementation or external service state rather than this file itself.
- Study notes: Acts as test UI scaffold, not behavior logic.

### `sources/desktop/plasma-workspace/components/dbus/autotests/dbussignalwatchertest.qml`
- Purpose: Verifies DBus signal subscription and argument decoding using `DBus.SignalWatcher`.
- Important symbols/configuration: `DBus.SignalWatcher` with handler `dbuspong(...)`; local mirror properties for each argument type; `ping()` helper using `SessionBus.asyncCall`; service/path/iface/enabled mutation scenarios.
- Dependencies: `QtQuick`, `QtTest`, DBus QML module, `dbusservice.py` `ping`/`pong`.
- Integration role: Confirms signal-to-QML callback wiring and type conversion across all tested DBus scalar/container types.
- Risks: Disabled/invalid configuration test logic resets immediately, so it mostly proves recovery path rather than persistent failure-state behavior.
- Study notes: Useful for understanding expected naming convention (`dbus` + signal name) and argument normalization (`Number`, `String`, wrapped types).

### `sources/desktop/plasma-workspace/components/dbus/autotests/dbustestwrapper.py`
- Purpose: Wrapper that launches fake DBus service, runs qmltestrunner on a target QML file, and handles timeout/cleanup.
- Important symbols/configuration: env reads `CMAKE_BINARY_DIR`, `QMLTEST_PATH`; runner args `-input <qml>` and optional `-import <CMAKE_BINARY_DIR>`; 60s timeout; `terminate()` in `finally`.
- Dependencies: Python stdlib (`subprocess`, `os`, `sys`), qmltestrunner path from CMake, local `dbusservice.py`.
- Integration role: Operational bridge for CTest to execute QML DBus tests against a controlled service lifecycle.
- Risks: Uses `terminate()` (not forced kill) so hung children may persist in edge cases; `assert`-based prechecks can hard-fail without descriptive recovery.
- Study notes: This script explains why CMake injects environment variables and why Linux-only test gating matters.

