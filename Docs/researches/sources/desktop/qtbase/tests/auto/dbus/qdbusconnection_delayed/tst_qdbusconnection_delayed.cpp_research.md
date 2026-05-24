# Research: sources/desktop/qtbase/tests/auto/dbus/qdbusconnection_delayed/tst_qdbusconnection_delayed.cpp

Source group: `group-016093-e1761be94555`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/dbus/qdbusconnection_delayed/CMakeLists.txt`

**Purpose**
- Declares and wires the `tst_qdbusconnection_delayed` auto-test target in QtBase’s DBus test suite.

**Important symbols / configuration**
- Conditional standalone setup:
  - `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` bootstrap path for running this test outside a full Qt superbuild.
  - `find_package(Qt6BuildInternals REQUIRED COMPONENTS STANDALONE_TEST)`.
- Test target:
  - `qt_internal_add_test(tst_qdbusconnection_delayed ...)`
  - Source: `tst_qdbusconnection_delayed.cpp`
  - Link dependency: `Qt::DBus`

**Dependencies**
- Build-time: CMake >= 3.16 (standalone branch), Qt build internals macros.
- Link-time: Qt DBus module.

**Integration role**
- Integrates this test into Qt’s internal test harness with the standard `qt_internal_add_test` mechanism, ensuring DBus-specific test compilation and execution.

**Risks / caveats**
- Depends on Qt internal CMake API (`qt_internal_add_test`), so it is not a generic external CMake pattern.
- Runtime prerequisites (session bus availability) are not declared here; failures may appear only at test runtime.

**Study notes**
- This file is minimal by design; almost all behavioral meaning is in the C++ test body.
- The standalone branch clarifies portability of the test between in-tree and standalone test execution modes.

---

### FILE: `sources/desktop/qtbase/tests/auto/dbus/qdbusconnection_delayed/tst_qdbusconnection_delayed.cpp`

**Purpose**
- Verifies DBus message delivery timing behavior: an async method call to an unregistered object should remain pending until event processing and object registration allow delivery.

**Important symbols / configuration**
- Test class: `tst_QDBusConnection_Delayed` with slot `delayedMessages()`.
- Service object:
  - `class Foo` with DBus interface metadata via `Q_CLASSINFO`.
  - Slot `int bar() { return 42; }` is exported over DBus.
- Single-run guard:
  - `static bool executedOnce` + `QSKIP` to prevent multiple executions in one process.
- Bus usage:
  - `QDBusConnection::sessionBus()` and secondary named connection `connectToBus(..., "other")`.
- Async verification:
  - `QDBusPendingCallWatcher pending(other.asyncCall(...))`
  - `QTest::qSleep(1000)` to ensure no event-loop delivery.
  - `QTestEventLoop::instance().enterLoop(2)` waits for completion after object registration.
- Assertions validate:
  - bus connectivity, service registration visibility across connections,
  - pending call not finished before delivery,
  - successful reply argument equals `42`.

**Dependencies**
- Qt modules/classes: `QTest`, `QTestEventLoop`, `QDBusConnection`, `QDBusConnectionInterface`, `QDBusPendingCallWatcher`, `QDBusMessage`.
- OS-specific PID retrieval (`getpid`/`_getpid`) for unique service naming.
- Runtime DBus session bus.

**Integration role**
- Acts as a regression/behavioral test in Qt DBus auto-tests, covering delayed message delivery semantics and cross-connection visibility on the same session bus.

**Risks / caveats**
- Timing sensitivity:
  - Uses fixed sleep (`1000 ms`) and event-loop timeout (`2 s`); can be flaky on overloaded/slow CI.
- Environment sensitivity:
  - Requires working session bus; headless/minimal environments may fail.
- Singleton behavior:
  - `executedOnce` suggests potential side effects or non-reentrancy in test setup; limits reuse in repeated in-process invocation.
- Manual `QCoreApplication` creation inside test slot is unusual; could interact with harness expectations if execution model changes.

**Study notes**
- Key behavior under test is not “method existence” alone, but deferred delivery when receiver object is not yet registered and event loop is not running.
- Two separate `QDBusConnection` handles (`session` and `other`) are central to validating bus-global effects (service registration and method invocation).


