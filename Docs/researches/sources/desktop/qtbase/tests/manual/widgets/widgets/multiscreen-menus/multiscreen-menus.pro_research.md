# Research: sources/desktop/qtbase/tests/manual/widgets/widgets/multiscreen-menus/multiscreen-menus.pro

Source group: `group-017387-d40b1be60e2a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/manual/widgets/widgets/multiscreen-menus/CMakeLists.txt`
- **Purpose**: Declares a Qt manual test executable `multiscreen-menus` under qtbase manual widget tests.
- **Important symbols/config**:
  - `qt_internal_add_manual_test(multiscreen-menus ...)`
  - `GUI` app type.
  - Sources: `main.cpp`, `mainwindow.cpp/.h/.ui`.
  - Links `Qt::Gui`, `Qt::Widgets`.
  - `ENABLE_AUTOGEN_TOOLS uic` ensures `.ui` code generation.
- **Dependencies**: Qt internal CMake API + Widgets/Gui modules + UIC.
- **Integration role**: Build entry for Qt’s CMake-based test tree; ties UI form and C++ sources into runnable manual test.
- **Risks**: Uses internal macro (`qt_internal_*`), so portability outside qtbase build system is limited.
- **Study notes**: Compare with `.pro` file for dual-build compatibility during transition/legacy support.

## `sources/desktop/qtbase/tests/manual/widgets/widgets/multiscreen-menus/main.cpp`
- **Purpose**: Application bootstrap for the manual multiscreen menu behavior test.
- **Important symbols/config**:
  - `QApplication a(argc, argv);`
  - `a.setAttribute(Qt::AA_DontUseNativeMenuBar);` forces Qt-drawn menubar behavior.
  - Creates/shows `MainWindow`; enters event loop via `a.exec()`.
- **Dependencies**: `QApplication`, `MainWindow`.
- **Integration role**: Ensures test runs with non-native menubar semantics, important for consistent cross-platform menu behavior checks.
- **Risks**: Native menubar paths are intentionally bypassed, so this does not validate native menu integration issues.
- **Study notes**: The attribute choice is central to reproducing predictable menu sizing/placement logic in Qt Widgets.

## `sources/desktop/qtbase/tests/manual/widgets/widgets/multiscreen-menus/mainwindow.cpp`
- **Purpose**: Implements manual test UI logic for menu behavior across screens and menu invocation paths.
- **Important symbols/config**:
  - `ui->setupUi(this);`
  - `setStyleSheet("QMenu { menu-scrollable: 0 }");` disables menu scrolling style hint.
  - Replaces menubar with `new QMenuBar(this)` and attaches one tear-off-enabled menu (`setTearOffEnabled(true)`).
  - Populates menu with 80 actions (`Menu Item #i`) to stress size/overflow behavior.
  - `ui->menuButton->setMenu(m);` reuses same menu from a button.
  - `contextMenuEvent(...)` pops the same menu at right-click position.
- **Dependencies**: Generated `ui_mainwindow.h`, Qt Widgets menu classes, context menu events.
- **Integration role**: Exercises the *same* `QMenu` via menubar, push-button menu, context popup, and tear-off window to compare multiscreen adaptation consistency.
- **Risks**:
  - `mb->actions().first()` assumes at least one menu action exists; fragile if setup changes.
  - Manual popup positioning may expose coordinate mapping edge cases on mixed-DPI/multi-monitor setups.
- **Study notes**: Reusing a single `QMenu` object is deliberate to isolate invocation-path differences from content differences.

## `sources/desktop/qtbase/tests/manual/widgets/widgets/multiscreen-menus/mainwindow.h`
- **Purpose**: Declares `MainWindow` test harness class.
- **Important symbols/config**:
  - Inherits `QMainWindow`, includes `Q_OBJECT`.
  - Declares override `void contextMenuEvent(QContextMenuEvent *e)`.
  - Holds `Ui::MainWindow *ui`.
- **Dependencies**: Qt meta-object system and generated UI namespace/class.
- **Integration role**: Provides extension point (`contextMenuEvent`) for explicit context-menu path testing.
- **Risks**: Raw `ui` pointer lifecycle is manual (deleted in destructor), standard but less robust than smart-pointer patterns.
- **Study notes**: Minimal header; most test behavior is intentionally in constructor/event override.

## `sources/desktop/qtbase/tests/manual/widgets/widgets/multiscreen-menus/mainwindow.ui`
- **Purpose**: Defines visual layout/instructions for manual multiscreen verification.
- **Important symbols/config**:
  - Instructional label describes expected behavior on secondary screens and torn-off menus.
  - `QPushButton` named `menuButton` used for menu-button invocation path.
  - Secondary label prompts right-click usage for context menu path.
  - Includes a designer `QMenuBar`, though runtime code replaces/sets menubar explicitly.
- **Dependencies**: Consumed by Qt UIC into `ui_mainwindow.h`.
- **Integration role**: Provides operator guidance + controls needed to trigger all menu display modes in one window.
- **Risks**: Potential confusion from UI-defined menubar vs runtime-created menubar if future edits expect designer menubar behavior.
- **Study notes**: The text encodes the test procedure; this file is part of test spec, not just layout.

## `sources/desktop/qtbase/tests/manual/widgets/widgets/multiscreen-menus/multiscreen-menus.pro`
- **Purpose**: qmake project definition for the same manual test app.
- **Important symbols/config**:
  - `TEMPLATE = app`
  - `QT += core gui widgets`
  - Lists `SOURCES`, `HEADERS`, `FORMS`.
- **Dependencies**: qmake toolchain and Qt modules.
- **Integration role**: Legacy/alternate build-system entry mirroring the CMake target.
- **Risks**: Duplicate build metadata with CMake can drift if not maintained in sync.
- **Study notes**: Useful for historical Qt build setups; compare source lists against CMake when investigating build mismatches.

