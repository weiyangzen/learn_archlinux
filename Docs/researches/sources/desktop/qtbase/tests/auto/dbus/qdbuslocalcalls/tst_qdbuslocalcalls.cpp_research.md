# Research: sources/desktop/qtbase/tests/auto/dbus/qdbuslocalcalls/tst_qdbuslocalcalls.cpp

Source group: `group-016102-50d6283565e6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/dbus/qdbuslocalcalls/.gitignore`
- **Purpose**: Ignores the built test binary `tst_qdbuslocalcalls` in this test directory.
- **Important symbols/config**: Single entry `tst_qdbuslocalcalls`.
- **Dependencies**: Depends on local build output naming convention matching target name.
- **Integration role**: Keeps generated test executable out of version control during local/CI builds.
- **Risks**: If target name changes, stale/extra binaries may become visible to git.
- **Study notes**: Very standard per-test ignore pattern in Qt test subdirectories.

### `sources/desktop/qtbase/tests/auto/dbus/qdbuslocalcalls/CMakeLists.txt`
- **Purpose**: Defines and wires the `tst_qdbuslocalcalls` autotest.
- **Important symbols/config**:
  - Standalone guard: `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` then sets `cmake_minimum_required`, `project(...)`, and `find_package(Qt6BuildInternals ... STANDALONE_TEST)`.
  - Test target: `qt_internal_add_test(tst_qdbuslocalcalls ...)`.
  - Source: `tst_qdbuslocalcalls.cpp`.
  - Link dep: `Qt::DBus`.
- **Dependencies**: Qt test infrastructure macros (`qt_internal_add_test`), Qt DBus module.
- **Integration role**: Registers this test into QtBase’s test suite and supports both in-tree and standalone test builds.
- **Risks**: Build break if Qt internal test macros or standalone-test packaging expectations change.
- **Study notes**: Minimal CMake, all behavior is in source; this file mainly controls build context and linkage.

### `sources/desktop/qtbase/tests/auto/dbus/qdbuslocalcalls/tst_qdbuslocalcalls.cpp`
- **Purpose**: Verifies local D-Bus method-call behavior on a self-registered object for sync and async call paths.
- **Important symbols/config**:
  - Test class `tst_QDBusLocalCalls : QObject` with `Q_CLASSINFO("D-Bus Interface", "local.tst_QDBusLocalCalls")`.
  - Connection: `QDBusConnection conn = QDBusConnection::sessionBus()`.
  - Exported scriptable slots under `/`: overloaded `echo(...)`, `echo2(...)`, `delayed(...)`.
  - Shared call helper `doCall(...)` switches between `conn.call` and `conn.asyncCall(...).waitForFinished()` via global data column `useAsync`.
  - Test cases cover:
    - Invalid interface/object calls (`UnknownMethod`, `UnknownObject`).
    - Basic value round-trips (`int`, `QString`).
    - `QDBusVariant` preservation.
    - Multi-return/out-arg behavior (`echo2`).
    - Complex type marshaling (`QList<int>` via `qDBusRegisterMetaType` and `qdbus_cast`).
    - Delayed local call behavior expecting warning + `InternalError`.
    - Async watcher signal path (`QDBusPendingCallWatcher` + `QTestEventLoop`).
- **Dependencies**:
  - Qt Test (`QTest`, `QTestEventLoop`, `QTEST_MAIN`).
  - Qt DBus (`QDBusConnection`, `QDBusMessage`, `QDBusError`, `QDBusVariant`, `QDBusPendingCallWatcher`, `QDBusMetaType`).
  - Qt meta-object system (`moc` include).
- **Integration role**: Regression/behavioral coverage for Qt DBus local-loop invocation semantics, including type marshalling and async completion signaling.
- **Risks**:
  - Async timing sensitivity: `asyncReplySignal` may skip if local async completes too fast.
  - Warning-string coupling: `ignoreMessage` matches exact warning text and can break on message wording changes.
  - Session bus reliance: fails if no usable session bus in environment.
  - `echo2` assumes list has at least two elements (safe in test input, unsafe generally).
- **Study notes**:
  - Good example of QtTest data-driven testing (`makeCalls_data`, global `useAsync`).
  - Shows DBus out-parameter mapping (`QString &out` becomes extra reply arg).
  - Demonstrates how local DBus differs from remote expectations (delayed reply unsupported in blocking local call path).

