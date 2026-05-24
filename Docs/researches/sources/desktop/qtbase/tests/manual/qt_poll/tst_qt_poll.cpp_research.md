# Research: sources/desktop/qtbase/tests/manual/qt_poll/tst_qt_poll.cpp

Source group: `group-017257-dcbc291be020`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/manual/qt_poll/CMakeLists.txt`

**Purpose**
- Declares the `tst_qt_poll` manual test target in CMake-based Qt builds.

**Important symbols / configuration**
- `qt_internal_add_test(tst_qt_poll ...)`
- Compiles both:
  - `tst_qt_poll.cpp` (test code)
  - `../../../src/corelib/kernel/qpoll.cpp` (implementation under test, built directly into test)
- `INCLUDE_DIRECTORIES`: points to `corelib/kernel` private headers.
- Links:
  - `Qt::CorePrivate`
  - `Qt::Network`

**Dependencies**
- Internal Qt test infrastructure macro (`qt_internal_add_test`)
- Qt private Core internals + Qt Network module.

**Integration role**
- Ensures the manual `qt_poll` test is buildable in CMake flow and can access private/internal poll implementation details.

**Risks**
- Pulling `qpoll.cpp` directly can drift from normal library-link behavior and may hide integration issues that only appear in standard linkage.
- Private include usage makes this target sensitive to internal refactors.

**Study notes**
- Compare with `qt_poll.pro`: both intentionally compile `qpoll.cpp` directly, indicating white-box testing of internal poll behavior.

---

### FILE: `sources/desktop/qtbase/tests/manual/qt_poll/qt_poll.pro`

**Purpose**
- qmake equivalent build definition for the same `tst_qt_poll` manual test.

**Important symbols / configuration**
- `CONFIG += testcase`
- `TARGET = tst_qt_poll`
- `QT = core-private network testlib`
- `INCLUDEPATH += ../../../src/corelib/kernel`
- `SOURCES += tst_qt_poll.cpp ../../../src/corelib/kernel/qpoll.cpp`

**Dependencies**
- qmake test setup (`testcase`)
- Qt modules: `core-private`, `network`, `testlib`.

**Integration role**
- Keeps parity with legacy qmake build pipeline while CMake version exists; supports mixed/transition build environments.

**Risks**
- Dual build-system definitions can diverge over time (flags, sources, includes).
- Same private/internal coupling risk as CMake file.

**Study notes**
- Confirms test intent is internal/implementation-level validation, not pure public API test.

---

### FILE: `sources/desktop/qtbase/tests/manual/qt_poll/tst_qt_poll.cpp`

**Purpose**
- Manual QtTest suite validating `qt_poll(...)` behavior for key event classes: writable/readable descriptors, invalid fd, urgent data, and hangup.

**Important symbols / configuration**
- Preprocessor:
  - `#ifndef QT_NO_NATIVE_POLL` + `#define QT_NO_NATIVE_POLL` forces non-native poll path when possible (testing fallback path behavior).
- Forward declaration:
  - `int qt_poll(struct pollfd *fds, nfds_t nfds, const struct timespec *timeout_ts);` from `qpoll.cpp`.
- Test cases:
  - `pollout()`: expects `POLLOUT` on pipe write end.
  - `pollin()`: writes 1 byte to pipe, expects `POLLIN` on read end.
  - `pollnval()`: invalid fd path, expects `POLLNVAL` even with `events = 0`.
  - `pollprihup()`: TCP OOB (`MSG_OOB`) checks `POLLPRI | POLLIN`, then after peer close expects `POLLHUP`.
- Uses Unix/private helpers:
  - `qt_safe_write`, `qt_safe_close` from `<private/qcore_unix_p.h>`.
- Harness:
  - `QTEST_APPLESS_MAIN(tst_qt_poll)`.

**Dependencies**
- QtTest (`QTest`, QCOMPARE/QVERIFY macros)
- QtNetwork (`QTcpServer`, `QTcpSocket`)
- POSIX APIs: `pipe`, `pollfd`, `send`, `recv`, poll flags (`POLLIN`, `POLLOUT`, `POLLPRI`, `POLLHUP`, `POLLNVAL`).

**Integration role**
- Regression-focused low-level validation of Qt’s poll abstraction in realistic descriptor scenarios (pipes + sockets), including urgent-data semantics tied to Qt socket engine defaults.

**Risks**
- Platform sensitivity:
  - Assumes Unix-like behavior and poll flag semantics.
  - `pollnval()` uses fd `42`; could be valid in rare environments, making test nondeterministic.
- Network timing/flakiness potential in `pollprihup()` (connection timing, OOB behavior differences across stacks).
- Manual-test location suggests it may not run in all CI paths by default.

**Study notes**
- Good reference for expected `qt_poll` contract details:
  - Invalid descriptors should surface via `POLLNVAL` with ready count `1`.
  - OOB data path expects inline read behavior (`SO_OOBINLINE` comment).
- Cross-check this with `qpoll.cpp` implementation branches guarded by `QT_NO_NATIVE_POLL` for exact code path coverage.

