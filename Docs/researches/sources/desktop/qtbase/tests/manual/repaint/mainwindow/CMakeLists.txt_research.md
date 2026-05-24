# Research: sources/desktop/qtbase/tests/manual/repaint/mainwindow/CMakeLists.txt

Source group: `group-017272-f2c8fb1887c2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/manual/repaint/mainwindow/CMakeLists.txt`

### Purpose
Defines a Qt manual test executable `tst_manual_mainwindow` for repaint behavior scenarios in a `QMainWindow` composition.

### Important symbols/configuration
- `qt_internal_add_manual_test(tst_manual_mainwindow ...)`
  - Marks this as a **manual** test target (not an automated unit test).
- `GUI` flag indicates GUI app build semantics.
- `SOURCES`
  - `main.cpp`
  - `../shared/shared.h` (shared helper widget declarations used across repaint manual tests).
- `LIBRARIES`
  - `Qt::Gui`
  - `Qt::Widgets`

### Dependencies
- Qt internal CMake test macros (`qt_internal_add_manual_test`).
- Widgets stack (`Qt::Widgets`) and GUI base (`Qt::Gui`).
- Shared local header from sibling `shared` test directory.

### Integration role
Part of QtBase manual repaint test suite; provides CMake-side target wiring for this specific `mainwindow` scenario.

### Risks
- Build relies on internal Qt CMake API; portability outside Qt’s own build system is limited.
- Shared header path is relative; directory layout changes could break target setup.

### Study notes
Compare with `.pro` file to understand dual-build-system maintenance (CMake + qmake legacy).

---

## FILE: `sources/desktop/qtbase/tests/manual/repaint/mainwindow/main.cpp`

### Purpose
Creates a minimal `QMainWindow` with central widget, dock widget, toolbar widget, status bar, and spin box to manually observe repaint/update behavior across common container regions.

### Important symbols/configuration
- `QApplication app(argc, argv);` initializes GUI event loop.
- `QMainWindow mainWindow;` root window under test.
- `mainWindow.setCentralWidget(new StaticWidget());`
- `mainWindow.setStatusBar(new QStatusBar());`
- `QDockWidget` added in `Qt::LeftDockWidgetArea` with another `StaticWidget`.
- `QToolBar` with:
  - `StaticWidget` via `addWidget(...)->setVisible(true)`
  - `QSpinBox` via `addWidget(...)->setVisible(true)`
- `mainWindow.resize(600, 400); mainWindow.show();`
- `return app.exec();`

`StaticWidget` is sourced from `../shared/shared.h`, likely a deterministic paint widget used to make repaint artifacts visible.

### Dependencies
- Qt Widgets classes: `QMainWindow`, `QToolBar`, `QDockWidget`, `QStatusBar`, `QSpinBox`, `QAction` (included, though not directly used in this file).
- Shared repaint test helper (`StaticWidget`).

### Integration role
Executable test body for manual repaint verification in a realistic `QMainWindow` layout mixing multiple widget-hosting regions.

### Risks
- Manual-only validation: no assertions, no automated pass/fail.
- Ownership is mostly parent-based via Qt object trees; safe in normal flow, but raw `new` usage assumes parent adoption remains correct.
- `QAction` include appears unused; minor maintenance noise.
- Behavior can vary by platform style/window manager/compositor, which is relevant for repaint tests but reduces determinism.

### Study notes
Useful as a compact reproduction harness for repaint bugs involving:
- dock area invalidation,
- toolbar embedded widgets,
- central/dock/status interactions.
Try resizing, docking changes, obscuring/uncovering window, and spinbox interaction when investigating repaint regressions.

---

## FILE: `sources/desktop/qtbase/tests/manual/repaint/mainwindow/mainwindow.pro`

### Purpose
Legacy qmake project definition for the same manual test target (`tst_manual_mainwindow`).

### Important symbols/configuration
- `TARGET = tst_manual_mainwindow`
- `QT += widgets`
- `HEADERS += ../shared/shared.h`
- `SOURCES += main.cpp`

### Dependencies
- qmake toolchain.
- Qt Widgets module.
- Same shared header and source as CMake config.

### Integration role
Maintains compatibility with qmake-based builds/tests alongside CMake, reflecting Qt’s transitional multi-build-system support.

### Risks
- Parallel build definitions (`CMakeLists.txt` + `.pro`) can drift over time if updated inconsistently.
- Relative shared-header path has same layout fragility as CMake variant.

### Study notes
When modifying this test, verify parity between `.pro` and `CMakeLists.txt` to avoid build divergence across environments.

