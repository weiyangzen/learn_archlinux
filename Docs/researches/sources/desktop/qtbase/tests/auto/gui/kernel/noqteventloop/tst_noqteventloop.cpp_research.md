# Research: sources/desktop/qtbase/tests/auto/gui/kernel/noqteventloop/tst_noqteventloop.cpp

Source group: `group-016181-a77af29c906e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/gui/kernel/noqteventloop/CMakeLists.txt`
- **Purpose**: Defines the `tst_noqteventloop` Qt auto test target, focused on GUI/kernel behavior when using a native (non-Qt) event loop.
- **Important config/symbols**:
  - Standalone guard: if not building inside full Qt (`QT_BUILD_STANDALONE_TESTS` / `QT_BUILDING_QT`), it bootstraps a minimal test project and requires `Qt6BuildInternals` with `STANDALONE_TEST`.
  - `qt_internal_add_test(tst_noqteventloop)` with source `tst_noqteventloop.cpp`.
  - Links private and public modules: `Qt::CorePrivate`, `Qt::Gui`, `Qt::GuiPrivate`, `Qt::Network`.
  - Conditional extension on `QT_FEATURE_dynamicgl AND WIN32` adds `user32`.
- **Dependencies**: Qt internal test macros + private Qt libs; Windows system library when needed.
- **Integration role**: Registers this test in QtBase’s test suite and ensures it gets the internal/private APIs needed to validate Windows message-loop interop.
- **Risks**:
  - Private Qt libs (`CorePrivate`, `GuiPrivate`) increase fragility across internal refactors.
  - Platform-specific linkage branch can hide breakages when CI coverage is uneven across feature combinations.
- **Study notes**: This file mainly encodes build/test wiring; runtime semantics are in the `.cpp` test body.

## FILE: `sources/desktop/qtbase/tests/auto/gui/kernel/noqteventloop/tst_noqteventloop.cpp`
- **Purpose**: Verifies that Qt GUI/network/event-notifier behavior still works when the app pumps a native Windows message loop (`GetMessage`/`PeekMessage`) instead of relying on `QEventLoop::exec()` as the main loop.
- **Important symbols/configuration**:
  - Test class: `tst_NoQtEventLoop` with slots:
    - `consumeMouseEvents`, `consumeSocketEvents`, `consumeLocalSocketEvents`, `consumeWinEvents(_data)`, `deliverEventsInLivelock`, `postingWithNoYieldFlag`.
  - Helper window class: `Window : QRasterWindow`, counts received `QEvent::Type` in `m_received`.
  - Native callback/state: `wndProc`, global `g_exit` used to stop native loop on window hide.
  - Worker thread: `TestThread` injects real mouse input via WinAPI `SendInput`, validates child Qt window event delivery.
  - Data-driven matrix in `consumeWinEvents_data()` toggles:
    - `peeking` (`PeekMessage` vs `GetMessage`)
    - `nestedLoops`
    - `nativeMainLoop` (native loop vs Qt loop)
  - `QTEST_APPLESS_MAIN(tst_NoQtEventLoop)`: app-less harness, but each test creates its own `QGuiApplication`.
  - Explicit env tweak in mouse test: `QT_ENABLE_HIGHDPI_SCALING=0` to keep coordinate assumptions stable.
- **Dependencies**:
  - Qt: `QGuiApplication`, `QRasterWindow`, `QTimer`, `QEventLoop`, `QWinEventNotifier`, `QTcpServer/QTcpSocket`, optional `QLocalServer/QLocalSocket`, `QSignalSpy`, `QElapsedTimer`.
  - Windows APIs: window class/creation, message pump, events, input injection, screen metrics.
- **Integration role**: Acts as regression coverage for Qt-on-Windows dispatcher integration, especially delivery of Qt signals/events during custom/native loops and edge modes (`PM_NOYIELD`, nested loops, livelock-prone timers).
- **Risks**:
  - Timing-sensitive/flaky behavior (`Sleep`, 200ms/3s timeouts, real input injection).
  - Environment dependence: requires interactive desktop semantics; may fail in headless/locked CI sessions.
  - Global mutable `g_exit` and native resources/events can cause cross-test coupling if sequencing changes.
  - OS-specific assumptions (coordinates, activation/focus, message ordering).
- **Study notes**:
  - Core mechanism: native message dispatch still triggers Qt dispatcher hooks; tests validate outcomes via spies/flags.
  - Good file to study Qt’s Windows event-loop interop boundaries, especially notifier activation and queued invocation under `PM_NOYIELD`.

