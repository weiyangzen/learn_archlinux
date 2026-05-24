# Research: sources/desktop/qtbase/tests/auto/dbus/qdbusthreading/tst_qdbusthreading.cpp

Source group: `group-016113-f13c97a16ffb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/dbus/qdbusthreading/.gitignore`

**Purpose**
- Ignores the built test binary `tst_qdbusthreading` in this test directory.

**Important Symbols / Configuration**
- Single ignore entry: `tst_qdbusthreading`.

**Dependencies**
- None at runtime; interacts with Git ignore behavior only.

**Integration Role**
- Keeps build artifacts out of version control for this Qt DBus threading test target.

**Risks**
- Minimal. If binary name changes, ignore rule may become stale.

**Study Notes**
- Confirms expected test executable name aligns with the CMake target.

---

### FILE: `sources/desktop/qtbase/tests/auto/dbus/qdbusthreading/CMakeLists.txt`

**Purpose**
- Defines and wires the `tst_qdbusthreading` Qt auto-test.

**Important Symbols / Configuration**
- Conditional standalone setup:
  - `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)`
  - sets `cmake_minimum_required(3.16)`, `project(...)`, `find_package(Qt6BuildInternals ... STANDALONE_TEST)`.
- Test target:
  - `qt_internal_add_test(tst_qdbusthreading ...)`
  - Source: `tst_qdbusthreading.cpp`
  - Link dependency: `Qt::DBus`.

**Dependencies**
- Qt test infra (`qt_internal_add_test`).
- Qt DBus module (`Qt::DBus`).
- Qt build internals when run standalone.

**Integration Role**
- Registers this source file into Qt’s automated test suite and ensures DBus linkage for thread-safety behavior coverage.

**Risks**
- Tight coupling to Qt internal build macros; portability outside Qt’s test ecosystem is limited.

**Study Notes**
- Build script is intentionally thin; all behavior complexity lives in the test source.

---

### FILE: `sources/desktop/qtbase/tests/auto/dbus/qdbusthreading/tst_qdbusthreading.cpp`

**Purpose**
- Stress-tests `QDBusConnection` behavior across thread lifetimes, cross-thread connection access, object/adaptor registration in non-main threads, and async callback delivery/thread affinity.

**Important Symbols / Configuration**
- `class Thread : public QThread`
  - Auto-named helper thread; `run()` dispatches to `<currentTestFunction>_thread` via `QMetaObject::invokeMethod`.
  - Emits start/finish hooks tracked by the test fixture.
- `class tst_QDBusThreading : public QObject`
  - Central fixture with synchronization primitives:
    - `QSemaphore sem1, sem2`
    - `QAtomicInt threadJoinCount`, `QSemaphore threadJoin`
    - shared probes: `functionSpy`, `threadSpy`, `signalSpy`, `loop`, `success`.
  - Cleanup ensures no leaked threads/connections between tests.
- DBus-facing test helpers:
  - `class Adaptor : QDBusAbstractAdaptor` (`local.Adaptor`)
  - `class Object : QObject` (`local.Object`)
  - Both expose `method()` and emit `signal()`, writing execution-thread info into fixture spies.
- Connection alias:
  - `static const char myConnectionName[] = "connection";`.

**Dependencies**
- Qt Test (`QTest`, `QTestEventLoop`, `QTRY_COMPARE`).
- Qt Core threading/sync (`QThread`, `QSemaphore`, `QEventLoop`, atomics).
- Qt DBus (`QDBusConnection`, `QDBusInterface`, `QDBusReply`, `QDBusAbstractAdaptor`).

**Integration Role**
- Acts as a regression/safety net for Qt DBus thread semantics, including:
  - connection creation/destruction from different threads,
  - concurrent connect/disconnect behavior,
  - using main/session/other named connections across threads,
  - DBus object/adaptor invocation thread affinity,
  - async callback loop behavior in main and auxiliary threads.

**Risks**
- Timing-sensitive tests (`qWait`, short event-loop timeouts) can be flaky under load/slow CI.
- Shared mutable fixture state (`loop`, spy fields) plus `volatile bool success` may be fragile; synchronization relies on semaphores and ordering assumptions.
- Uses real Session Bus; environment-dependent failures are possible if DBus session is unavailable/misconfigured.
- Thread coordination via dynamic method-name dispatch (`currentTestFunction + "_thread"`) can silently break if naming drifts.

**Study Notes**
- Naming convention is core design: each public test method has paired `_thread` worker entry.
- `cleanup()` is critical for isolation: joins started threads, drains semaphores, disconnects named bus, deletes loop.
- Good file for understanding expected Qt DBus cross-thread guarantees and historical edge cases around callback dispatch and connection ownership.

