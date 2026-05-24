# Research: sources/desktop/qtbase/examples/dbus/pingpong/CMakeLists.txt

Source group: `group-013502-630f9ea17fe4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/examples/dbus/pingpong/CMakeLists.txt`
**Purpose**
- Builds the Qt6 D-Bus ping/pong example as two executables: `ping` (client) and `pong` (service).

**Important symbols/configuration**
- `find_package(Qt6 REQUIRED COMPONENTS Core DBus)`: hard dependency on Qt Core + DBus.
- `if (ANDROID) message(FATAL_ERROR ...)`: explicitly unsupported on Android.
- `qt_add_executable(ping ...)` / `qt_add_executable(pong ...)`.
- `target_link_libraries(... Qt6::Core Qt6::DBus)`.
- `qt_generate_deploy_app_script(...)` for each binary, then `install(SCRIPT ...)`.

**Dependencies**
- CMake >= 3.16.
- Qt6 build tooling/macros (`qt_standard_project_setup`, deploy script helpers).
- D-Bus runtime availability at execution time (not encoded here, but required by binaries).

**Integration role**
- Modern Qt6/CMake build entry for this example directory.
- Installs binaries and platform deployment script output.

**Risks**
- Reusing variable name `deploy_script` for both targets may be confusing when maintaining.
- Android hard-fail limits portability by design.

**Study notes**
- Compare with `.pro` files to understand Qt’s dual build-system support (qmake + CMake during transition periods).

---

## FILE: `sources/desktop/qtbase/examples/dbus/pingpong/ping-common.h`
**Purpose**
- Shared constant definition used by both client and service.

**Important symbols/configuration**
- `SERVICE_NAME "org.example.QtDBus.PingExample"`: D-Bus well-known service name.

**Dependencies**
- None beyond C/C++ preprocessor usage.

**Integration role**
- Ensures `ping` and `pong` agree on the same service identifier.

**Risks**
- Macro in global namespace; no include guard needed here but name collisions are possible in larger codebases.

**Study notes**
- This is the key coupling point between client/server discovery on D-Bus.

---

## FILE: `sources/desktop/qtbase/examples/dbus/pingpong/ping.cpp`
**Purpose**
- D-Bus client: connects to session bus, calls remote `ping` method, prints reply.

**Important symbols/configuration**
- `QDBusConnection::sessionBus()`: uses session bus, not system bus.
- `QDBusInterface iface(SERVICE_NAME, "/")`: targets root object path on named service.
- `iface.call("ping", argc > 1 ? argv[1] : "")`: sends optional CLI argument.
- `QDBusReply<QString>`: expects string return type.

**Dependencies**
- Qt Core (`QCoreApplication`) and Qt DBus (`QDBusConnection`, `QDBusInterface`, `QDBusReply`).
- Running D-Bus session daemon.

**Integration role**
- Consumer half of example RPC flow; exercises exported slot in `pong`.

**Risks**
- Fails if service not registered or bus unavailable.
- No retry/backoff; single synchronous call path.
- Blocking call is fine for example, but not ideal for UI apps.

**Study notes**
- Good minimal pattern for sync D-Bus call + typed reply/error handling.

---

## FILE: `sources/desktop/qtbase/examples/dbus/pingpong/ping.pro`
**Purpose**
- qmake project file for building `ping` executable.

**Important symbols/configuration**
- `QT -= gui`, `QT += dbus`: console/Core + DBus only.
- `HEADERS += ping-common.h`, `SOURCES += ping.cpp`.
- `target.path = $$[QT_INSTALL_EXAMPLES]/dbus/pingpong`, `INSTALLS += target`.

**Dependencies**
- qmake and Qt module metadata.

**Integration role**
- Legacy/alternate build definition parallel to CMake.

**Risks**
- Build-logic duplication with CMake can drift over time.

**Study notes**
- Useful for understanding how Qt examples remained buildable in both ecosystems.

---

## FILE: `sources/desktop/qtbase/examples/dbus/pingpong/pingpong.pro`
**Purpose**
- qmake subdirs aggregator for the ping/pong pair.

**Important symbols/configuration**
- `TEMPLATE = subdirs`.
- `SUBDIRS = ping.pro pong.pro`.
- `win32:CONFIG += console` ensures console behavior on Windows.

**Dependencies**
- qmake subdir project processing.

**Integration role**
- Top-level qmake entry for building both executables together.

**Risks**
- Minimal; mostly orchestration glue.

**Study notes**
- Demonstrates qmake multi-project composition pattern.

---

## FILE: `sources/desktop/qtbase/examples/dbus/pingpong/pong.cpp`
**Purpose**
- D-Bus service: registers `SERVICE_NAME`, exports object at `/`, handles `ping(QString)`.

**Important symbols/configuration**
- `class Pong : public QObject` with `Q_OBJECT`.
- Public slot `QString ping(const QString &arg);` exported via D-Bus.
- `registerService(SERVICE_NAME)` and `registerObject("/", &pong, QDBusConnection::ExportAllSlots)`.
- `Pong::ping` calls `QCoreApplication::quit()` via `QMetaObject::invokeMethod`, then returns message.
- `#include "pong.moc"` for single-file MOC build pattern.

**Dependencies**
- Qt Core event loop + QObject meta-object system.
- Qt DBus for service/object registration.
- Session bus daemon.

**Integration role**
- Provider half of example; receives one ping, replies, then exits.

**Risks**
- `ExportAllSlots` may expose more than intended in larger classes.
- Service is effectively one-shot (quits after first call), which is intentional for demo but not production-like.
- No check on `registerObject` return value.

**Study notes**
- Illustrates minimal DBus service publication and slot export mechanics.

---

## FILE: `sources/desktop/qtbase/examples/dbus/pingpong/pong.pro`
**Purpose**
- qmake project file for building `pong` executable.

**Important symbols/configuration**
- `QT -= gui`, `QT += dbus`.
- `HEADERS += ping-common.h`, `SOURCES += pong.cpp`.
- Example install target path via `QT_INSTALL_EXAMPLES`.

**Dependencies**
- qmake + Qt DBus module.

**Integration role**
- Legacy/alternate build definition for service binary.

**Risks**
- Same maintenance drift risk as `ping.pro` versus CMake.

**Study notes**
- Mirrors `ping.pro` structure; useful for comparing client/service build symmetry.

