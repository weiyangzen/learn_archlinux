# Research: sources/desktop/qtbase/tests/manual/cocoa/menus/CMakeLists.txt

Source group: `group-017064-c1d1964c7ea5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/manual/cocoa/menus/CMakeLists.txt`
- **Purpose**: Declares a Qt **manual test binary** named `menus` for Cocoa menu behavior testing.
- **Important config/symbols**:
  - `qt_internal_add_manual_test(menus ...)`
  - `SOURCES main.cpp`
  - `LIBRARIES Qt::Gui Qt::Widgets`
- **Dependencies**: Qt Widgets stack (`QApplication`, `QMainWindow`, `QMenuBar`, `QMenu`, `QAction`) via `Qt::Gui` + `Qt::Widgets`.
- **Integration role**: Hooks this test into QtBase’s internal/manual test infrastructure (not an automated unit test target).
- **Risks/notes**:
  - No platform guard here; Cocoa-specific placement is by directory/layout convention.
  - Behavior verification is manual, so regressions can slip without human run-through.

### `sources/desktop/qtbase/tests/manual/cocoa/menus/main.cpp`
- **Purpose**: Interactive/manual exerciser for macOS Cocoa menu integration, covering menu roles, shortcuts, submenu depth, dynamic population, visibility/enabled toggling, checkable actions, and multi-window menu bars.
- **Important symbols/configuration**:
  - `class Responder : public QObject` with `Q_OBJECT` and slots:
    - `toggleVisiblity()` (typo in name kept consistently)
    - `toggleEnabled()`
    - `toggleChecked(bool)` (currently no effect)
    - `showModalDialog()`
    - `doPreferences()`
    - `aboutToShowSubmenu()` (rebuilds submenu items on open)
  - `createWindow1()` builds rich menu tree:
    - Uses `QAction::PreferencesRole` and `QAction::AboutRole` (important for native macOS menu mapping).
    - Adds shortcuts (`Ctrl+Shift+A`, `Ctrl+W`, `Alt+3`), custom font on one item, deep submenu nesting.
    - Adds runtime toggles for visibility/enabled state of menus/submenus/actions.
  - `createWindow2()` creates second window/menu set to observe multi-window behavior.
  - `main()` sets app name `"Banana"`, creates both windows, enters event loop.
- **Dependencies**:
  - Qt Widgets/Gui classes (`QApplication`, `QMainWindow`, `QMenu`, `QMenuBar`, `QAction`, `QMessageBox`, `QDebug`).
  - MOC include: `#include "main.moc"` for QObject meta-object code in single-file build.
- **Integration role**:
  - Core executable logic for the manual Cocoa test target defined in CMake/qmake files.
  - Intended for human validation of native menu behavior and edge interactions.
- **Risks**:
  - `toggleChecked(bool)` ignores parameter and sender result; currently a no-op test path.
  - Raw pointer members in `Responder` assume objects remain alive; safe in current parented setup but fragile if refactored.
  - C-style cast in `aboutToShowSubmenu()` (`(QMenu*) sender()`) is unsafe compared to `qobject_cast`.
  - Legacy `SIGNAL`/`SLOT` string-based connects reduce compile-time checking.
  - Manual test only; no assertions/automation.
- **Study notes**:
  - Good reference for testing macOS-specific `QAction::MenuRole` effects and dynamic submenu refresh via `aboutToShow`.
  - Useful for investigating runtime menu visibility/enabled propagation across menu/action hierarchy.

### `sources/desktop/qtbase/tests/manual/cocoa/menus/menus.pro`
- **Purpose**: Legacy qmake project definition for the same `menus` manual app.
- **Important config/symbols**:
  - `TEMPLATE = app`
  - `SOURCES += main.cpp`
  - `QT += gui widgets`
  - `CONFIG -= app_bundle`
- **Dependencies**: qmake build system + Qt `gui/widgets` modules.
- **Integration role**: Parallel/legacy build path alongside CMake, useful in environments still using qmake.
- **Risks/notes**:
  - `CONFIG -= app_bundle` is notable on macOS (non-bundle app layout), which may affect launch/menu behavior expectations during manual testing.
  - Dual build metadata (CMake + qmake) can drift if one side is updated without the other.

