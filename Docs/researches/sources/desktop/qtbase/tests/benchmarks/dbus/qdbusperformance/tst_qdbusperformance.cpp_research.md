# Research: sources/desktop/qtbase/tests/benchmarks/dbus/qdbusperformance/tst_qdbusperformance.cpp

Source group: `group-016948-3ef477b300d9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/benchmarks/dbus/qdbusperformance/.gitignore`
- **Purpose:** Excludes benchmark artifacts from version control.
- **Important entries:** `tst_qdbusperformance` (test binary), `server/server` (server helper binary).
- **Dependencies/config:** Assumes out-of-source or in-tree builds that emit these exact paths.
- **Integration role:** Keeps benchmark subtree clean when building/running DBus performance tests locally or in CI.
- **Risks:** If build output names/paths change, stale binaries may no longer be ignored.
- **Study notes:** Confirms this benchmark has two executables: test driver and standalone server.

### `sources/desktop/qtbase/tests/benchmarks/dbus/qdbusperformance/CMakeLists.txt`
- **Purpose:** Top-level build wiring for this benchmark module.
- **Important symbols/configuration:** `add_subdirectory(server)`, `add_subdirectory(test)`.
- **Dependencies:** Requires `server/` and `test/` CMake subprojects to exist and define targets.
- **Integration role:** Delegates all compilation/link/test registration to child CMake files.
- **Risks:** Build breaks if either subdirectory is missing/misconfigured; this file itself has no guards.
- **Study notes:** Clear split between service process and benchmark client test harness.

### `sources/desktop/qtbase/tests/benchmarks/dbus/qdbusperformance/serverobject.h`
- **Purpose:** Defines DBus-exposed QObject used by benchmark server and loopback local object.
- **Important symbols/configuration:**
  - `Q_CLASSINFO("D-Bus Interface", "org.qtproject.autotests.Performance")`
  - Constructor registers object path with `QDBusConnection::ExportAllSlots`.
  - Slots grouped by behavior:
    - `noReply(...)` overloads with `Q_NOREPLY` (one-way sink).
    - `size(...)` overloads returning payload size.
    - `echo(...)` overloads returning payload unchanged.
    - `nothing()` minimal call overhead baseline.
  - Variant handling branches on `QMetaType` for `QByteArray`, `QStringList`, `QString`.
- **Dependencies:** Qt Core (`QObject`, `QVariant`, `QMetaType`) and Qt DBus (`QDBusConnection`, `QDBusVariant`).
- **Integration role:** Shared callable interface for both external server process and in-process loopback path in tests.
- **Risks:** `QDBusConnection` passed by value in ctor (intentional but easy to misread); `size(QDBusVariant)` defaults unknown types to `toString().size()` which may skew semantic “size” vs bytes.
- **Study notes:** Overloads let benchmarks compare typed args vs wrapped `QDBusVariant` cost.

### `sources/desktop/qtbase/tests/benchmarks/dbus/qdbusperformance/tst_qdbusperformance.cpp`
- **Purpose:** Benchmark test driver measuring DBus call throughput and transfer rates across local loopback vs external service.
- **Important symbols/configuration:**
  - `serviceName = "org.qtproject.autotests.performance"`.
  - `runTime = 500` ms per benchmark loop.
  - `initTestCase_data()` defines global `loopback` dimension (`normal`, `loopback`).
  - `initTestCase()`:
    - Connects to session bus.
    - Starts server executable via `QFINDTESTDATA("../server/server" EXE)`.
    - Waits for service registration.
    - Creates `remote` DBus interface to external service.
    - Registers local `ServerObject` and creates `local` interface to `con.baseService()`.
  - `init()` selects `target` (`remote` or `local`) from global row.
  - Bench methods:
    - `callSpeed()` repeatedly calls `nothing`.
    - `executeTest()` generic timed loop for `size`/`echo`; tracks bytes and MB/s.
    - Data generators build `QByteArray`/`QString` payloads doubling from 256 up to <8193.
    - Variant and non-variant one-way/round-trip variants reuse same datasets.
- **Dependencies:** Qt Test (`QTest`, `QTestEventLoop`), Qt DBus (`QDBusInterface`, `QDBusServiceWatcher`, `QDBusConnectionInterface`, `QDBusMessage`, `QDBusReply`), Qt Core (`QProcess`, `QElapsedTimer`), and local `serverobject.h`.
- **Integration role:** Core benchmark entrypoint (`QTEST_MAIN`) for DBus performance suite; validates both functional reply type and performance metrics logging.
- **Risks:**
  - Time-based loops (`runTime=500`) can produce noisy results on loaded/slow CI.
  - Requires live session bus and ability to spawn helper process; environment-sensitive failures likely.
  - Uses `waitForReadyRead()` from server as readiness signal plus service watcher; if server logging behavior changes, startup sync assumptions may weaken.
- **Study notes:** Design isolates serialization/transport overhead dimensions:
  - one-way semantic via `size(...)` call,
  - round-trip via `echo(...)`,
  - typed payload vs `QDBusVariant` wrapping,
  - in-process loopback vs true IPC service path.

