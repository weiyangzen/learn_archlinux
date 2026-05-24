# Research: sources/desktop/qtbase/tests/manual/widgetgrab/widgetgrab.pro

Source group: `group-017367-9d3aa5cf3d6c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/manual/widgetgrab/CMakeLists.txt`

**Purpose**
- Defines the `widgetgrab` manual test target in Qt’s CMake-based test tree.

**Important symbols/configuration**
- `qt_internal_add_manual_test(widgetgrab ...)`: registers a manual (not automated CI assertion-style) test app.
- `GUI`: marks it as GUI-capable.
- `SOURCES main.cpp`: single translation unit.
- `LIBRARIES Qt::Gui Qt::Widgets`: links required Qt modules for widget/event/grab behavior.

**Dependencies**
- Qt internal CMake API (`qt_internal_add_manual_test`).
- Qt GUI + Widgets modules.

**Integration role**
- CMake build-system entry point for this manual test under `qtbase/tests/manual`.
- Coexists with qmake `.pro` file for dual build-system support/migration.

**Risks**
- Uses internal Qt CMake macro; portability outside Qt’s own superbuild is limited.
- If Qt internal test macros change, this file may break earlier than app code.

**Study notes**
- Compare with sibling manual tests to understand standard Qt internal manual-test wiring.
- Useful reference for minimum CMake recipe for a widgets-only manual test.

---

## `sources/desktop/qtbase/tests/manual/widgetgrab/main.cpp`

**Purpose**
- Interactive manual harness to validate mouse/keyboard grab behavior, popup/menu/modal interactions, enter/leave routing, and event delivery edge cases.

**Important symbols/configuration**
- `MainWindow : QMainWindow`: central test UI and event logger.
- Global event interception via `qApp->installEventFilter(this)` and `MainWindow::eventFilter`.
- Grab toggles:
- `toggleMouseWidgetGrab(QWidget*, bool)` using `grabMouse()/releaseMouse()`.
- `toggleKeyboardWidgetGrab(QWidget*, bool)` using `grabKeyboard()/releaseKeyboard()`.
- Delayed scenarios:
- `QTimer::singleShot(..., SLOT(animateClick()))` to trigger grab after 2s for race/pop-up interaction tests.
- Native widget forcing:
- `forceNativeWidgets()` calls `winId()` on a button to force native handle creation.
- Logging state:
- `m_mouseEventCount`, `m_enterLeaveEventCount`, `m_lastMouseMoveEvent` (deduplicates repetitive mouse-move logs).
- `ClickableLabel`: emits `pressed()` on `mousePressEvent` for modal-on-press test path.
- `testCasesC`: embedded manual test checklist/instructions shown in UI.

**Dependencies**
- Qt Widgets stack: `QApplication`, `QMainWindow`, controls/layouts/menus/dialogs.
- Qt event types/classes: `QEvent`, `QMouseEvent`, `QKeyEvent`, `QEnterEvent`.
- Qt signal/slot system (`Q_OBJECT`, old-style `SIGNAL`/`SLOT` macros).
- MOC include: `#include "main.moc"`.

**Integration role**
- Core executable logic for the `widgetgrab` manual test target (both CMake and qmake definitions point here).
- Acts as a diagnostic UI to reproduce and observe cross-widget/event-dispatch behavior manually.

**Risks**
- Manual-only validation; no assertions, so regressions depend on tester diligence.
- Event filter is app-wide; high-volume logging can affect timing/perceived behavior.
- Uses old signal/slot syntax (string-based), weaker compile-time checking.
- `QEnterEvent` API use can vary across Qt versions; comment claims Qt 4.8/5 compatibility, but exact event-class behavior is version-sensitive.
- Forced native widget creation may alter platform-specific behavior, so results can differ by backend/window system.

**Study notes**
- Good source to study practical grab semantics (`QWidget::mouseGrabber()/keyboardGrabber()`).
- The delayed-grab + popup sequence is a focused repro pattern for event-routing race conditions.
- Object names are intentionally set for readable log traces; useful pattern for manual diagnostics.

---

## `sources/desktop/qtbase/tests/manual/widgetgrab/widgetgrab.pro`

**Purpose**
- qmake project definition for the same `widgetgrab` manual test app.

**Important symbols/configuration**
- `QT += core gui widgets`: required modules.
- `TARGET = widgetgrab`, `TEMPLATE = app`: builds executable app.
- `SOURCES += main.cpp`: single source file.

**Dependencies**
- qmake toolchain and Qt modules (`core`, `gui`, `widgets`).

**Integration role**
- Legacy/alternate build entry for environments still using qmake alongside CMake-based test setup.

**Risks**
- Dual build definitions (`CMakeLists.txt` + `.pro`) can drift if not updated together.
- Module list includes `core` explicitly here; CMake side links only `Gui/Widgets` (Core is usually transitive), so subtle divergence is possible.

**Study notes**
- Useful for understanding Qt’s transitional period where tests support both qmake and CMake.
- Keep parity checks between `.pro` and CMake when modifying sources/deps.

