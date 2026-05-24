# Research: sources/desktop/qtbase/tests/auto/corelib/kernel/qeventdispatcher/tst_qeventdispatcher.cpp

Source group: `group-015273-21c96ab6d4a6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/auto/corelib/kernel/qeventdispatcher/CMakeLists.txt`

- Purpose: Defines how `tst_qeventdispatcher` test binaries are built, including a variant that disables GLib integration on Unix.
- Important symbols/config:
  - `QT_BUILD_STANDALONE_TESTS`, `QT_BUILDING_QT`: gate standalone test project bootstrap.
  - `test_names`: always includes `tst_qeventdispatcher`; conditionally appends `tst_qeventdispatcher_no_glib` when `QT_FEATURE_glib AND UNIX`.
  - `qt_internal_add_test(... NO_BATCH ...)`: registers each test target with `QTEST_THROW_ON_FAIL` and `QTEST_THROW_ON_SKIP`.
  - `qt_internal_extend_target(tst_qeventdispatcher_no_glib ...)`: adds `DISABLE_GLIB` and renames test class symbol via `tst_QEventDispatcher=tst_QEventDispatcher_no_glib`.
- Dependencies: Qt internal CMake API (`qt_internal_add_test`, `qt_internal_extend_target`), `Qt6BuildInternals` for standalone mode.
- Integration role: Build-system harness that ensures the same source file is exercised under both normal dispatcher setup and forced non-GLib dispatcher path.
- Risks:
  - Conditional target behavior can hide regressions if GLib feature flags differ across CI/platforms.
  - Macro-based class renaming is fragile if test class names change.
- Study notes: The dual-target pattern is intentional for backend-specific event dispatcher coverage without duplicating test source.

## `sources/desktop/qtbase/tests/auto/corelib/kernel/qeventdispatcher/tst_qeventdispatcher.cpp`

- Purpose: End-to-end behavioral tests for `QAbstractEventDispatcher` around timer registration/rounding, posted-event delivery semantics, nested loops, thread-posted events, and interrupt handling.
- Important symbols/config:
  - `DISABLE_GLIB` block sets env `QT_NO_GLIB=1` early (static init) for the no-GLib test target.
  - `fudgeInterval(...)`: injects sub-ms offsets to verify timer rounding/storage behavior by timer type.
  - `tst_QEventDispatcher`: main test object; overrides `event()` to capture timer/user events.
  - `TimerManager`: RAII helper for registering/unregistering timers and validating `TimerInfoV2` metadata (`interval`, `timerType`, IDs).
  - Test cases:
    - `registerTimer()`: validates timer bookkeeping and firing order assumptions.
    - `sendPostedEvents*`, `processEventsOnlySendsQueuedEvents()`: checks queued-event processing boundaries.
    - `postEventFromThread()`, `postEventFromEventHandler()`: stress posted events during multithreaded and re-entrant scenarios.
    - `postedEventsPingPong()`, `eventLoopExit()`: regressions for nested-loop / exit semantics (`QTBUG-85981`, `QTBUG-79477`).
    - `interruptTrampling()`: regression for interrupt loss (`QTBUG-91539`).
  - `QTEST_THROW_ON_FAIL` required at compile time (`#error` guard).
- Dependencies: Qt Core event stack (`QCoreApplication`, `QEventLoop`, `QAbstractEventDispatcher`, `QTimer`, `QThreadPool`, `QThread`), optional GUI dependency (`QGuiApplication`) for refresh-rate-based timeout adjustment.
- Integration role: Dispatcher conformance and regression net across platform-specific backends (Win32/WindowsGui/Cocoa/Unix/GLib variants).
- Risks:
  - Flakiness under scheduler jitter/VMs (explicitly mitigated/skipped on macOS in timer tests).
  - Platform-specific known failure path (`QEXPECT_FAIL` for Win32/WindowsGui in `postEventFromEventHandler`).
  - Timing-heavy assertions may still be sensitive to overloaded CI hosts.
- Study notes:
  - Distinguishes “currently queued” vs “newly posted during processing” semantics; this is central to `processEvents()` correctness.
  - Uses wakeups/timeouts defensively to avoid hangs in concurrency tests.
  - Windows precision caveat is encoded (`Q_OS_WIN` precise interval check fallback).

