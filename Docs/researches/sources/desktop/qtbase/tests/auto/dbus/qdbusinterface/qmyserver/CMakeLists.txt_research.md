# Research: sources/desktop/qtbase/tests/auto/dbus/qdbusinterface/qmyserver/CMakeLists.txt

Source group: `group-016101-531b9f0b8432`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/dbus/qdbusinterface/qmyserver/CMakeLists.txt`

**Purpose**
- Defines the `qmyserver_qdbusinterface` test helper executable used by the Qt DBus auto-test suite.

**Important symbols / configuration**
- `qt_internal_add_executable(qmyserver_qdbusinterface ...)`
- `OUTPUT_DIRECTORY "${CMAKE_CURRENT_BINARY_DIR}/"` keeps binary in the test build dir.
- `NO_INSTALL` marks it as test-only, not shipped.
- `SOURCES`: `qmyserver.cpp` plus shared header `../myobject.h`.
- `LIBRARIES`: links `Qt::DBus`.

**Dependencies**
- Qt internal CMake API (`qt_internal_add_executable`).
- Qt DBus module at link time.

**Integration role**
- Produces the server process that other `qdbusinterface` tests can launch/connect to for behavior verification.

**Risks**
- Uses Qt-internal CMake macro: portability outside Qt’s own build system is limited.
- Relative source include (`../myobject.h`) is fragile if directory layout changes.

**Study notes**
- This is intentionally minimal: binary shape and linkage are the key test contract.


### `sources/desktop/qtbase/tests/auto/dbus/qdbusinterface/qmyserver/qmyserver.cpp`

**Purpose**
- Implements a small DBus server app for automated tests, exposing control/test methods and forwarding calls to a `MyObject` instance.

**Important symbols / configuration**
- Service/object identifiers:
  - `serviceName = "org.qtproject.autotests.dbusinterface.qmyserver"`
  - `objectPath = "/org/qtproject/dbusinterface/qmyserver"`
- Global test state setup:
  - `int MyObject::callCount = 0;`
  - `QVariantList MyObject::callArgs;`
- `MyServer : QDBusServer, QDBusContext`:
  - `Q_CLASSINFO("D-Bus Interface", "...qmyserver")`
  - Connects `newConnection(...)` to `handleConnection(...)`.
- Exposed slots include:
  - connection/status flow: `address()`, `waitForConnected()`
  - signaling: `emitSignal(interface, name, arg)`
  - state control/introspection: `reset()`, `callCount()`, `callArgs()`
  - property passthroughs to `MyObject`: `setProp1/prop1`, `setComplexProp/complexProp`
  - auth behavior probe: `interactiveAuthorization()`
  - lifecycle: `quit()`
- Delayed reply mechanism:
  - `waitForConnected()` stores `message()` in `callPendingReply` with `setDelayedReply(true)`.
  - `handleConnection()` sends reply later if pending.

**Dependencies**
- Qt Core (`QCoreApplication`, `qApp`).
- Qt DBus (`QDBusServer`, `QDBusConnection`, `QDBusMessage`, `QDBusContext`, `QDBusError`).
- Local `../myobject.h` (object under test and static counters).
- MOC-generated code via `#include "qmyserver.moc"`.

**Integration role**
- Registers DBus service on session bus in `main`.
- Exposes `MyServer` at `objectPath` with exported slots.
- On first peer connection, registers internal `MyObject` at `/` with exported properties/slots/invokables, enabling downstream test calls/signals.

**Risks**
- `waitForConnected()` supports only one pending delayed reply; concurrent callers receive `NotSupported`.
- `address()` sends DBus error on failure path but still returns `QDBusServer::address()` (callers must interpret properly).
- `handleConnection()` replies through `QDBusConnection::sessionBus()` rather than `m_conn`; likely fine in this test context but is a coupling assumption.
- Test state (`MyObject::callCount/callArgs`) is static/global and mutable; cross-test isolation relies on explicit `reset()` and process lifecycle.

**Study notes**
- This file is a purpose-built test fixture: explicit control points exist to validate DBus invocation, property export, delayed replies, signal emission, and interactive auth behavior.
- Exit codes in `main` (`1` no session bus, `2` service registration failure) are useful for diagnosing harness startup failures quickly.

