# Research: sources/desktop/qtbase/tests/auto/widgets/widgets/qmdisubwindow/tst_qmdisubwindow.cpp

Source group: `group-016817-fc4e1ee44486`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/desktop/qtbase/tests/auto/widgets/widgets/qmdisubwindow/.gitignore](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/widgets/widgets/qmdisubwindow/.gitignore)
- **Purpose:** ignores the built test executable `tst_qmdisubwindow`.
- **Important symbols/config:** single ignore pattern matching the test target name from CMake.
- **Dependencies:** tied to local build output naming.
- **Integration role:** keeps generated test binary out of VCS diffs.
- **Risks:** if target/binary name changes, new artifacts may be unintentionally tracked.
- **Study notes:** minimal file; validate against actual output paths if build layout changes.

## [sources/desktop/qtbase/tests/auto/widgets/widgets/qmdisubwindow/BLACKLIST](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/widgets/widgets/qmdisubwindow/BLACKLIST)
- **Purpose:** disables known-failing `QMdiSubWindow` test cases on Android.
- **Important symbols/config:** sections like `[emittingOfSignals]`, `[showShaded]`, etc., each mapped to `android`; tagged with `QTBUG-87419`.
- **Dependencies:** Qt test blacklist mechanism and platform detection in test runner.
- **Integration role:** stabilizes CI by suppressing expected platform-specific failures.
- **Risks:** can hide real regressions if entries outlive the underlying bug fix.
- **Study notes:** useful triage map of Android-fragile behaviors (state transitions, resize/mouse/title/menu integration, fullscreen handling).

## [sources/desktop/qtbase/tests/auto/widgets/widgets/qmdisubwindow/CMakeLists.txt](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/widgets/widgets/qmdisubwindow/CMakeLists.txt)
- **Purpose:** defines and wires the `tst_qmdisubwindow` auto-test target.
- **Important symbols/config:** `qt_internal_add_test(tst_qmdisubwindow ...)`, source `tst_qmdisubwindow.cpp`, defines `QT_NO_CAST_FROM_ASCII` and `QT_NO_CAST_TO_ASCII`.
- **Dependencies:** `Qt::Gui`, `Qt::Widgets`, `Qt::WidgetsPrivate`; standalone bootstrap via `Qt6BuildInternals` when not building in-tree.
- **Integration role:** plugs this test into Qt’s internal/standalone test build flow.
- **Risks:** `Qt::WidgetsPrivate` creates coupling to internal APIs/behavior; stricter ASCII-cast defines can expose legacy string usage.
- **Study notes:** confirms this is an internal behavior/regression suite, not public API-only validation.

## [sources/desktop/qtbase/tests/auto/widgets/widgets/qmdisubwindow/tst_qmdisubwindow.cpp](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/widgets/widgets/qmdisubwindow/tst_qmdisubwindow.cpp)
- **Purpose:** broad behavioral/regression suite for `QMdiSubWindow` with `QMdiArea`/`QMainWindow` integration, state transitions, input handling, focus, menu/title behavior, and historical QTBUG coverage.
- **Important symbols/config:** helpers `triggerSignal`, synthetic mouse senders, `EventSpy`, `LayoutDirectionGuard`, `TestPushButton`, and many slot-based tests (`setWindowState`, `showShaded`, `setOpaqueResizeAndMove`, `setSystemMenu`, `restoreFocus*`, `resizeEvents`, `hideAndShow`, `fixedMinMaxSize`, `testRespectMinimumSize`, etc.).
- **Dependencies:** Qt Test (`QTest`, `QSignalSpy`), widgets stack, style metrics, platform gates, plus private headers (`qmdisubwindow_p.h`, `qapplication_p.h`) and private API (`qt_widget_private`).
- **Integration role:** protects subtle MDI UX contracts across platforms/styles, especially maximized-subwindow/menu-bar corner widget behavior and focus/state correctness.
- **Risks:** high flake surface from timing/event-loop reliance (`processEvents`, `qWait`, `QTRY_*`), platform/style branching (`Wayland` skip, macOS/Windows-style special cases), and private API dependency.
- **Study notes:** easiest way to understand coverage is by behavior families: geometry/state, focus/tabbing, system menu/titlebar, menu-bar embedding when maximized, and regression-tagged edge cases (`task_*`, `QTBUG-*`).

