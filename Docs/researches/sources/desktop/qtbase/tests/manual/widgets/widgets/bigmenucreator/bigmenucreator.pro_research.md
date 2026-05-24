# Research: sources/desktop/qtbase/tests/manual/widgets/widgets/bigmenucreator/bigmenucreator.pro

Source group: `group-017385-c4d1282a3d17`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/manual/widgets/widgets/bigmenucreator/CMakeLists.txt`
- **Purpose**: Defines the `BigMenuCreator` manual test target in Qt’s CMake-based build.
- **Key configuration/symbols**:
  - `qt_internal_add_manual_test(BigMenuCreator ...)`
  - Sources: `main.cpp`, `mainwindow.cpp/.h`, `mainwindow.ui`
  - `DEFINES`: `QT_DEPRECATED_WARNINGS`
  - `LIBRARIES`: `Qt::Gui`, `Qt::Widgets`
  - `ENABLE_AUTOGEN_TOOLS uic` to generate UI header from `.ui`.
- **Dependencies**: Qt internal CMake functions + Widgets/Gui modules + UIC autogen.
- **Integration role**: Canonical build path for Qt 6 test infrastructure; keeps this tool in manual test suite, not production libs.
- **Risks**: Manual-test-only target can drift from runtime expectations if not actively exercised; deprecation warnings enabled but not hard-fail.
- **Study notes**: Compare with `.pro` for migration parity between qmake and CMake metadata.

## `sources/desktop/qtbase/tests/manual/widgets/widgets/bigmenucreator/bigmenucreator.pro`
- **Purpose**: Legacy qmake project definition for the same manual app.
- **Key configuration/symbols**:
  - `QT += core gui widgets`
  - `TARGET = BigMenuCreator`, `TEMPLATE = app`
  - `DEFINES += QT_DEPRECATED_WARNINGS`
  - Declares `SOURCES`, `HEADERS`, `FORMS`.
- **Dependencies**: qmake toolchain + Qt Core/Gui/Widgets.
- **Integration role**: Backward compatibility for older Qt build workflows; mirrors CMake target.
- **Risks**: Dual build definitions (`CMakeLists.txt` and `.pro`) can diverge over time.
- **Study notes**: Explicitly documents optional `QT_DISABLE_DEPRECATED_UP_TO`, useful for stricter API migration experiments.

## `sources/desktop/qtbase/tests/manual/widgets/widgets/bigmenucreator/main.cpp`
- **Purpose**: App entrypoint; parses flags controlling menubar construction mode and launches `MainWindow`.
- **Key symbols/configuration**:
  - `QApplication`, `QCommandLineParser`
  - Options: `--new-menubar`, `--no-parent`
  - Sets static flags: `MainWindow::newMenubar`, `MainWindow::parentlessMenubar`.
- **Dependencies**: Qt Widgets app lifecycle + command-line parser.
- **Integration role**: Test harness switchboard to reproduce different ownership/parenting scenarios for menu bars.
- **Risks**: `--no-parent` has semantic effect only when `--new-menubar` is set; parser does not enforce this dependency.
- **Study notes**: Behavior matrix is driven entirely by two static booleans before window construction.

## `sources/desktop/qtbase/tests/manual/widgets/widgets/bigmenucreator/mainwindow.cpp`
- **Purpose**: Implements recursive menu-tree generation across all permutations of three operations (A/P/S) to stress menu/action/submenu ordering and state.
- **Key symbols/configuration**:
  - Static flags: `newMenubar`, `parentlessMenubar`
  - Constructor chooses `ui->menuBar` vs `new QMenuBar(...)`, then `populateMenu(..., level=3)`.
  - `populateMenu(QWidget *menu, int level)` recursively applies six orderings:
    - `doAPS`, `doASP`, `doPAS`, `doSPA`, `doSAP`, `doPSA`
  - Leaf generation adds actions titled `Foo/Bar/Baz/Quux Item N`.
- **Dependencies**: `QMainWindow`, `QMenuBar`, `QMenu`, `QAction`, and generated `Ui::MainWindow`.
- **Integration role**: Core logic under test; creates many combinations of submenu wiring and insertion timing to catch UI behavior/enablement regressions.
- **Risks**:
  - Uses `QWidget *menu` while calling `addAction`; relies on API availability/inheritance behavior.
  - Several objects created without explicit parent at construction; ownership is expected to transfer via `addAction`/`setMenu`.
  - `static int itemCounter` is process-global for this function, so numbering is stateful across recursion and invocations.
- **Study notes**: The 6-operation permutations are a deliberate combinatorial stress pattern; this file is the main behavioral artifact to inspect when triaging menu bugs.

## `sources/desktop/qtbase/tests/manual/widgets/widgets/bigmenucreator/mainwindow.h`
- **Purpose**: Declares `MainWindow` API and permutation helpers used by the test.
- **Key symbols/configuration**:
  - `class MainWindow : public QMainWindow`
  - Methods: `populateMenu`, `doAPS/doASP/doPAS/doSPA/doSAP/doPSA`
  - Static runtime controls: `newMenubar`, `parentlessMenubar`
  - UI pointer: `Ui::MainWindow *ui`
- **Dependencies**: Qt meta-object system (`Q_OBJECT`) and generated UI class forward declaration.
- **Integration role**: Defines the callable surface used by `main.cpp` and implementation in `mainwindow.cpp`.
- **Risks**: Public helper methods are broader than needed (could be private), but acceptable for a manual test app.
- **Study notes**: Static flags are cross-instance globals, so they are effectively configuration, not per-window state.

## `sources/desktop/qtbase/tests/manual/widgets/widgets/bigmenucreator/mainwindow.ui`
- **Purpose**: Qt Designer UI template for the test window, including explanatory instructions visible in-app.
- **Key symbols/configuration**:
  - `QMainWindow` with `centralWidget`, `QMenuBar`, `QToolBar`, `QStatusBar`.
  - Large `QLabel` rich-text instructions describe A/P/S semantics, expected orderings, and rerun options.
  - `wordWrap=true` and larger font for readability.
- **Dependencies**: Processed by `uic` into `ui_mainwindow.h`; consumed in `MainWindow::setupUi`.
- **Integration role**: Provides baseline menubar (`menuBar`) and embedded test protocol guidance for human/manual verification.
- **Risks**: Instruction text can become stale relative to code behavior; UI geometry is fixed defaults and may vary visually by platform/font.
- **Study notes**: The `.ui` text doubles as acceptance criteria for manual execution (expected menu/item order + CLI option usage).

