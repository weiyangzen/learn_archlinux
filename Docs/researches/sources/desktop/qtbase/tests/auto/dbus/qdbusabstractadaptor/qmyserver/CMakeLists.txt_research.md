# Research: sources/desktop/qtbase/tests/auto/dbus/qdbusabstractadaptor/qmyserver/CMakeLists.txt

Source group: `group-016088-b6de3b2833a0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/dbus/qdbusabstractadaptor/qmyserver/CMakeLists.txt`

**Purpose**
- Defines a test-only executable target `qmyserver` for the DBus auto-test area.

**Important symbols/config**
- `qt_internal_add_executable(qmyserver ...)`
- `OUTPUT_DIRECTORY "${CMAKE_CURRENT_BINARY_DIR}/"` keeps binary in build-tree local dir.
- `NO_INSTALL` confirms this is not a distributable artifact.
- `SOURCES`: `qmyserver.cpp`, shared header `../myobject.h`.
- `LIBRARIES`: links `Qt::DBus`.

**Dependencies**
- Qt internal CMake API (`qt_internal_add_executable`).
- Qt DBus module.

**Integration role**
- Build glue for a test helper process used by `qdbusabstractadaptor` tests.

**Risks**
- Minimal; main coupling risk is relative include path (`../myobject.h`) if layout changes.

**Study notes**
- This file is pure target wiring; behavior is fully in `qmyserver.cpp` and `myobject.h`.


### `sources/desktop/qtbase/tests/auto/dbus/qdbusabstractadaptor/qmyserver/qmyserver.cpp`

**Purpose**
- Implements a DBus test server process that:
  - registers service `org.qtproject.autotests.qmyserver`,
  - exposes control slots on `/org/qtproject/qmyserver`,
  - accepts incoming DBus peer connections,
  - creates/registers a `MyObject` with configurable adaptor interfaces for test scenarios.

**Important symbols/configuration**
- Constants:
  - `serviceName = "org.qtproject.autotests.qmyserver"`
  - `objectPath = "/org/qtproject/qmyserver"`
- Globals:
  - `slotSpy` (`const char *`), `valueSpy` (`QString`) used as probe state surfaced via slots.
- `Q_DECLARE_METATYPE(QDBusConnection::RegisterOptions)` allows meta-type use through Qt DBus/meta-object.
- `class MyServer : public QDBusServer, protected QDBusContext`
  - `Q_CLASSINFO("D-Bus Interface", "org.qtproject.autotests.qmyserver")`
  - Connects `newConnection(QDBusConnection)` to `handleConnection(...)`.
- Exposed slots:
  - `address()`, `waitForConnected()`, `requestSync(...)` (`Q_NOREPLY`), `emitSignal(...)`, `emitSignal2(...)`,
    `newMyObject(...)`, `registerMyObject(...)`, spy getters/clearers, `quit()`.
- Signal:
  - `syncReceived(const QString&)` (scriptable).
- Main flow:
  - requires session bus connection,
  - registers service,
  - registers `MyServer` object with `ExportAllSlots`,
  - prints `ready.` then enters event loop.

**Dependencies**
- QtCore: `QCoreApplication`, `qApp`.
- QtDBus: `QDBusServer`, `QDBusContext`, `QDBusConnection`, `QDBusVariant`, `QDBusMessage`, `QDBusError`.
- Local: `../myobject.h` (`MyObject` and interface helpers `if2/if3/if4`).

**Integration role**
- Acts as an out-of-process DBus endpoint for auto-tests; enables tests to drive object creation/registration and emit DBus signals across multiple adaptor interfaces.

**Risks / sharp edges**
- `obj` null-safety: `emitSignal*`/`registerMyObject` assume `newMyObject()` already called.
- `registerMyObject(..., int options)` uses unchecked cast to `RegisterOptions`.
- `waitForConnected()` allows only one pending delayed reply (`callPendingReply` single slot).
- Uses shared globals (`slotSpy`, `valueSpy`), which are test-oriented and non-thread-safe by design.
- `deleteLater()` in destructor depends on event-loop timing; acceptable for test helper but worth noting.

**Study notes**
- Key test behavior is in sequencing:
  1. test calls `waitForConnected()`,
  2. server stores delayed reply,
  3. `handleConnection()` fires on peer connect and completes pending reply.
- Interface suffix routing (`endsWith('2'/'3'/'4')`) selects which adaptor emits signals, useful for adaptor-dispatch coverage.

