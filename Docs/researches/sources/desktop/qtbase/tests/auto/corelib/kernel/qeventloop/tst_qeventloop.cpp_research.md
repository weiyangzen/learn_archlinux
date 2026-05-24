# Research: sources/desktop/qtbase/tests/auto/corelib/kernel/qeventloop/tst_qeventloop.cpp

Source group: `group-015274-d53920ed8d54`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/corelib/kernel/qeventloop/.gitignore`
- **Purpose**: Ignores the built test binary `tst_qeventloop` in this test directory.
- **Important symbols/config**: Single ignore entry: `tst_qeventloop`.
- **Dependencies**: Depends on local build output naming convention from Qt test build system.
- **Integration role**: Keeps generated artifacts out of version control for this specific test target.
- **Risks**: If binary naming changes, stale artifacts might appear as untracked files.
- **Study notes**: Very low complexity; mainly confirms test target name alignment with CMake.

---

### FILE: `sources/desktop/qtbase/tests/auto/corelib/kernel/qeventloop/BLACKLIST`
- **Purpose**: Declares known failing/disabled test coverage on specific platform(s).
- **Important symbols/config**:
  - Section: `[processEvents]`
  - Platform exclusion: `qnx # QTBUG-119359`
- **Dependencies**: Qt test blacklist mechanism; bug tracker reference `QTBUG-119359`.
- **Integration role**: Prevents known-broken `processEvents` case from failing CI on QNX.
- **Risks**: Blacklist can hide regressions if not revisited after bug fix.
- **Study notes**: Track bug status before trusting cross-platform pass/fail parity.

---

### FILE: `sources/desktop/qtbase/tests/auto/corelib/kernel/qeventloop/CMakeLists.txt`
- **Purpose**: Defines and configures the `tst_qeventloop` auto-test target.
- **Important symbols/config**:
  - `qt_internal_add_test(tst_qeventloop ...)`
  - Source: `tst_qeventloop.cpp`
  - Linked libs: `Qt::CorePrivate`, `Qt::Network`
  - Windows extension: links `user32`
  - GLib extension: adds `HAVE_GLIB` define when `QT_FEATURE_glib` is enabled
  - Standalone test bootstrap path via `Qt6BuildInternals` when not building full Qt tree
- **Dependencies**: Qt internal CMake functions/macros, Core private API, Network module, platform toolchains.
- **Integration role**: Bridges test source into Qt’s internal/standalone test infrastructure with platform-conditional behavior.
- **Risks**: Uses private/internal APIs (`CorePrivate`), so test is tightly coupled to Qt internals and dispatcher implementation details.
- **Study notes**: `HAVE_GLIB` affects Unix dispatcher behavior in test logic; `Qt::Network` is needed for socket notifier tests.

---

### FILE: `sources/desktop/qtbase/tests/auto/corelib/kernel/qeventloop/tst_qeventloop.cpp`
- **Purpose**: Comprehensive behavioral test suite for `QEventLoop` semantics across event processing, recursion, thread interaction, socket/timer exclusions, event ordering, and quit-lock behavior.
- **Important symbols/config**:
  - Helper classes:
    - `EventLoopExiter`: exits loop with codes 0/1/2.
    - `EventLoopThread`: runs a loop in a worker thread and exposes checkpoint signal.
    - `MultipleExecThread`: validates post-exit `exec()` behavior in thread context.
    - `EventLoopExecutor`: attempts recursive `exec()` on same loop (expects immediate failure `-1`).
    - `SocketEventsTester` / `SocketTestThread`: validates `ExcludeSocketNotifiers`.
    - `TimerReceiver`: validates `X11ExcludeTimers`.
    - `JobObject` + `QEventLoopLocker`: validates quit-lock reference behavior.
  - Key tests:
    - `processEvents`, `exec`, `reexec`, `execAfterExit`, `wakeUp`, `quit`, `nestedLoops`
    - Unix-specific: `processEventsExcludeSocket`
    - Timer exclusion: `processEventsExcludeTimers`
    - Concurrency/order: `deliverInDefinedOrder`
    - std::thread adoption: `canUseQThreadQuitToExitEventLoopInStdThread`
    - Internal refcount: `testQuitLock`
  - Internal/private usage:
    - Includes `qeventloop_p.h`, `qeventdispatcher_unix_p.h`, `qeventdispatcher_glib_p.h`
    - Reads `QEventLoopPrivate::quitLockRef` via `QObjectPrivate::get`
  - Constants/flags:
    - `EXEC_TIMEOUT 100`
    - `QEventLoop::WaitForMoreEvents`, `ExcludeSocketNotifiers`, `X11ExcludeTimers`
- **Dependencies**:
  - QtCore test/runtime primitives (`QEventLoop`, `QCoreApplication`, `QAbstractEventDispatcher`, `QThread`, `QTimer`, `QSignalSpy`)
  - QtNetwork (`QTcpServer`, `QTcpSocket`) for socket notifier behavior
  - Unix internals (`pollfd`, `qt_safe_poll`) under `Q_OS_UNIX`
  - Optional GLib dispatcher behavior under `HAVE_GLIB`
  - C++ stdlib atomics/threads in std-thread interop test
- **Integration role**:
  - Guards regression-sensitive event-loop contracts used across Qt runtime.
  - Exercises platform-dispatcher-specific behavior and documents known gaps using `QEXPECT_FAIL`.
  - Validates interaction between Qt event loops and adopted non-`QThread` native threads.
- **Risks**:
  - Timing-sensitive sections (`singleShot`, waits, `qWait`) can be flaky on slow/loaded CI.
  - Platform-specific behavior branches may diverge (Unix/GLib/MinGW/WASM/QNX conditions).
  - Private API assertions may break when internals refactor, even without public API regression.
  - `nestedLoops` intentionally relies on deadlock-regression behavior; fragile if event semantics shift.
- **Study notes**:
  - Read this as a contract suite for edge semantics, not just happy path.
  - Pay attention to expected return codes from `exec()` (`0`, custom exits, and `-1` on invalid recursion/state).
  - `QEXPECT_FAIL` blocks capture currently known dispatcher limitations and should be revisited with bug fixes.
  - `testQuitLock` is the main reference for `QEventLoopLocker` lifecycle effects on loop shutdown behavior.

