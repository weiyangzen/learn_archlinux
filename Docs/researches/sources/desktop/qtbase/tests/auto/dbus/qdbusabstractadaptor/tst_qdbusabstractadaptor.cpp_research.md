# Research: sources/desktop/qtbase/tests/auto/dbus/qdbusabstractadaptor/tst_qdbusabstractadaptor.cpp

Source group: `group-016087-b347d27671fa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/auto/dbus/qdbusabstractadaptor/.gitignore`
- **Purpose**: Ignores the built test executable `tst_qdbusabstractadaptor`.
- **Important symbols/configuration**: Single entry `tst_qdbusabstractadaptor`.
- **Dependencies**: None at runtime; tied to build artifact naming from CMake.
- **Integration role**: Keeps repo clean during local/CI test builds.
- **Risks**: If target name changes, ignore rule can become stale and binaries may show up as untracked.
- **Study notes**: Confirm target name consistency with `qt_internal_add_test(...)` in `CMakeLists.txt`.

## `sources/desktop/qtbase/tests/auto/dbus/qdbusabstractadaptor/CMakeLists.txt`
- **Purpose**: Defines the `tst_qdbusabstractadaptor` DBus auto-test and includes peer server subproject.
- **Important symbols/configuration**:
  - Standalone guard for `QT_BUILD_STANDALONE_TESTS` / `QT_BUILDING_QT`.
  - `add_subdirectory(qmyserver)` builds peer server test helper.
  - `qt_internal_add_test(tst_qdbusabstractadaptor ...)` with sources `myobject.h`, `tst_qdbusabstractadaptor.cpp`.
  - Links `Qt::CorePrivate` and `Qt::DBus`.
  - `add_dependencies(... qmyserver)` enforces build order.
- **Dependencies**:
  - Qt internal test infra (`Qt6BuildInternals`, `qt_internal_add_test`).
  - Peer server target `qmyserver`.
- **Integration role**: Wires local-process and cross-peer DBus behavior tests into QtBase test suite.
- **Risks**:
  - Uses `Qt::CorePrivate` (private API coupling).
  - Build will fail if `qmyserver` subdir/target is missing or renamed.
- **Study notes**: Next file to inspect for full behavior is `qmyserver` implementation (not included here).

## `sources/desktop/qtbase/tests/auto/dbus/qdbusabstractadaptor/myobject.h`
- **Purpose**: Defines test-side DBus adaptors and object graph used to validate method/signal/property exporting semantics.
- **Important symbols/configuration**:
  - Global spies: `extern const char *slotSpy; extern QString valueSpy;`.
  - `QDBusSignalSpy`: captures message metadata (`interface`, `member`, `signature`, `path`, first arg).
  - Adaptors:
    - `Interface1` (`local.Interface1`): minimal interface.
    - `Interface2` (`local.Interface2`): scriptable method, writable `prop2`, non-DBus `QUrl` property.
    - `Interface3` (`local.Interface3`): typed methods/signals, out-arg and multi-return-value style coverage.
    - `Interface4` (`local.Interface4`): overloaded methods/signals with runtime dispatch by metatype.
  - `MyObject` (`local.MyObject`): owns 1..4 adaptors depending on ctor arg; emits scriptable/non-scriptable signals for export-flag tests.
  - `setAutoRelaySignals(true)` used in Interfaces 2/3/4 for signal forwarding behavior.
- **Dependencies**:
  - Qt Core + Qt DBus metaobject system (`Q_OBJECT`, `Q_CLASSINFO`, `Q_PROPERTY`, `Q_SCRIPTABLE`).
  - Metatype IDs (`QMetaType`) for overload dispatch.
- **Integration role**: Core fixture model for both local bus tests and peer-server mirrored tests.
- **Risks**:
  - Global mutable spy vars are shared state and order-sensitive.
  - `Interface4::emitSignal` silently ignores unsupported types (could hide unexpected input in tests).
  - `MyObject` uses fallthrough creation ordering; edits can accidentally alter interface coverage matrix.
- **Study notes**:
  - Scriptability/export behavior is intentionally encoded through `Q_SCRIPTABLE` and registration flags.
  - `nonDBusProperty` exists to ensure non-scriptable/non-DBus property exclusion paths are exercised.

## `sources/desktop/qtbase/tests/auto/dbus/qdbusabstractadaptor/tst_qdbusabstractadaptor.cpp`
- **Purpose**: End-to-end auto-test suite for `QDBusAbstractAdaptor` behavior across local session bus and a separate peer DBus process.
- **Important symbols/configuration**:
  - Constants: service `org.qtproject.autotests.qmyserver`, object path `/org/qtproject/qmyserver`.
  - Global spy definitions: `slotSpy`, `valueSpy`.
  - `QTest::toString(QDBusMessage::MessageType)` custom formatter for clearer assertions.
  - `TypesInterface`: exhaustive DBus type roundtrip fixture (primitives, variant/list/map, custom structs/maps from `../qdbusmarshall/common.h`).
  - Peer helpers:
    - `newMyObjectPeer`, `registerMyObjectPeer`, `emitSignalPeer`, `slotSpyPeer`, `valueSpyPeer`, `clearValueSpyPeer`.
    - `syncPeer()` uses request/response signal handshake to reduce race conditions.
  - Lifecycle:
    - `initTestCase()` starts `qmyserver` process, waits for service registration, connects peer bus.
    - `cleanupTestCase()` sends `quit` and closes process.
  - Test coverage clusters:
    - Method resolution and overload dispatch (`methodCalls*`, `methodCallScriptable*`).
    - Signal routing/filtering by interface/path/signature/export flags (`signalEmissions*`, `same*`, `scriptableSignalOrNot*`, `overloadedSignalEmission*`).
    - DBus `org.freedesktop.DBus.Properties` Get/GetAll/Set with valid/invalid/empty interface paths.
    - Type marshalling symmetry (`typeMatching`).
    - Multi-return and output-arg behavior (`methodStringString`, `methodVoidOutArg`).
  - Disabled introspection block (`#if 0`) indicates historical/unsupported test paths retained for reference.
- **Dependencies**:
  - Qt Test, Qt DBus, Qt Core event/process primitives.
  - `../qdbusmarshall/common.h` for custom marshalling types and compare helpers.
  - External helper binary `qmyserver/qmyserver`.
  - Working session DBus environment.
- **Integration role**: Regression net for adaptor export semantics, overload matching, signature selection, properties API behavior, and marshalling compatibility between in-process and peer-process setups.
- **Risks**:
  - Async/timing sensitivity (`waitForReadyRead`, `QTimer::singleShot(2000)`, `QTest::qWait(200)`) can cause flaky CI on slow/loaded hosts.
  - Several peer helper calls ignore reply validity/content beyond use, reducing diagnostics on failure.
  - Heavy reliance on shared global spies means strict test isolation/order expectations.
  - Requires DBus availability; environment issues can fail broad portions of suite.
- **Study notes**:
  - Local and `*Peer` tests are mostly mirrored; compare pairs to understand expected parity.
  - `methodVoidReturnOutputArg` checks metaobject return type mapping to `QVariantMap`, useful for recent behavior/contracts.
  - For deeper integration understanding, inspect `qmyserver` implementation and `qdbusmarshall/common.h` next.

