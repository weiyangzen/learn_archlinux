# Research: sources/desktop/qtbase/tests/manual/wasm/cursors/CMakeLists.txt

Source group: `group-017342-260e79799ffb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/manual/wasm/cursors/CMakeLists.txt`
- **Purpose:** Defines a Qt manual test target named `cursors` for the WASM test area.
- **Important symbols/configuration:** `qt_internal_add_manual_test(cursors ...)`, module flag `GUI`, source list (`MainWindow.*`, `main.cpp`), linked Qt libs (`Qt::Core`, `Qt::Gui`, `Qt::Widgets`), and `ENABLE_AUTOGEN_TOOLS uic` for `.ui` codegen.
- **Dependencies:** Qt internal CMake API and Widgets stack; generated UI header from `MainWindow.ui`.
- **Integration role:** Primary modern build-system entry; ties this directory into Qt’s internal test build graph.
- **Risks:** Uses internal macro (`qt_internal_add_manual_test`), so portability outside Qt’s own build environment is limited.
- **Study notes:** Compare with `cursors.pro` for dual build-system maintenance drift.

### `sources/desktop/qtbase/tests/manual/wasm/cursors/MainWindow.cpp`
- **Purpose:** Implements the manual cursor-shape exerciser UI logic.
- **Important symbols/configuration:** `MainWindow::MainWindow`, loop `for (int i = 0; i <= Qt::LastCursor; i++)`, `Qt::CursorShape`, dynamic `QPushButton` creation, lambda slot calling `ui->cursorWidget->setCursor(shape)`.
- **Dependencies:** `ui_MainWindow.h` (uic output), `QPushButton`, `QVariant`, `QMainWindow`/Widgets runtime.
- **Integration role:** Core behavior file; binds generated UI layout to runtime cursor switching.
- **Risks:** Assumes all enum values from `0..Qt::LastCursor` are valid/meaningful cursor shapes on target platform; some shapes may be unsupported or render inconsistently in WASM/browser environments.
- **Study notes:** Good minimal pattern for enum-driven manual test UIs; check how `QVariant::fromValue(shape).toString()` formats labels (may be numeric or non-friendly names).

### `sources/desktop/qtbase/tests/manual/wasm/cursors/MainWindow.h`
- **Purpose:** Declares the `MainWindow` test window class.
- **Important symbols/configuration:** `class MainWindow : public QMainWindow`, `Q_OBJECT`, ctor/dtor, forward-declared `Ui::MainWindow *ui`.
- **Dependencies:** Qt Widgets base class and moc (`Q_OBJECT`).
- **Integration role:** Interface boundary between app bootstrap (`main.cpp`) and UI implementation (`MainWindow.cpp`).
- **Risks:** Raw pointer ownership for `ui` requires correct lifecycle handling (handled in dtor here).
- **Study notes:** Standard Qt Widgets pattern for Designer-based windows.

### `sources/desktop/qtbase/tests/manual/wasm/cursors/MainWindow.ui`
- **Purpose:** Designer XML defining the visual structure of the manual test window.
- **Important symbols/configuration:**  
  - Horizontal split: left `buttons` pane (`max width 200`) with `buttonsLayout` (`QVBoxLayout`) for runtime button injection.  
  - Right `cursorWidget` area hosting instructional `QLabel`, target area where cursor is set.
- **Dependencies:** Qt Widgets Designer/uic pipeline.
- **Integration role:** Supplies named widgets/layouts (`buttonsLayout`, `cursorWidget`) consumed directly by `MainWindow.cpp`.
- **Risks:** Instruction label text contains a typo (“move mouse th this area”), and UX depends on fullscreen/pointer behavior in browser.
- **Study notes:** Layout intentionally leaves right pane as cursor test surface; confirms manual, human-observed verification style.

### `sources/desktop/qtbase/tests/manual/wasm/cursors/cursors.pro`
- **Purpose:** qmake project definition for the same manual test (legacy/alternate build path).
- **Important symbols/configuration:** `QT += core gui widgets`, source/header/forms lists, `LIBS += -lidbfs.js`.
- **Dependencies:** qmake toolchain plus Qt Widgets modules; Emscripten/Qt WASM JS library linkage via `idbfs.js`.
- **Integration role:** Backward-compatible build metadata alongside CMake for environments still using qmake.
- **Risks:** Dual build files can diverge; `-lidbfs.js` linkage is WASM-specific and may be fragile if toolchain/library naming changes.
- **Study notes:** Presence of both `.pro` and `CMakeLists.txt` is a migration-era pattern in Qt test directories.

### `sources/desktop/qtbase/tests/manual/wasm/cursors/main.cpp`
- **Purpose:** Application entry point for the manual cursor test.
- **Important symbols/configuration:** `QApplication a(argc, argv);`, instantiate `MainWindow`, `w.showFullScreen();`, `return a.exec();`.
- **Dependencies:** Qt event loop and Widgets application runtime.
- **Integration role:** Boots the UI and forces fullscreen presentation, likely to maximize cursor-testing surface in browser.
- **Risks:** Fullscreen behavior can vary by browser/user gesture policies in WASM deployments.
- **Study notes:** Minimal harness; all test semantics live in `MainWindow`.

