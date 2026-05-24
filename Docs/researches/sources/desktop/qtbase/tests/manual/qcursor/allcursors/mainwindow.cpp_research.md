# Research: sources/desktop/qtbase/tests/manual/qcursor/allcursors/mainwindow.cpp

Source group: `group-017223-cc2f60b678c4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/manual/qcursor/allcursors/CMakeLists.txt`
- **Purpose:** Defines a Qt manual test executable `tst_allcursors` for cursor-shape visual verification.
- **Important symbols/config:** `qt_internal_add_manual_test`, `GUI`, `SOURCES` (`main.cpp`, `mainwindow.*`, `mainwindow.ui`), `LIBRARIES` (`Qt::Gui`, `Qt::Widgets`), `ENABLE_AUTOGEN_TOOLS uic`.
- **Dependencies:** Qt internal CMake macros, Widgets module, UI codegen (`uic`).
- **Integration role:** Build-system entry for Qt’s CMake-based test flow in `tests/manual`.
- **Risks:** Internal macro usage ties it to Qt’s in-tree build environment; not a standalone CMake project.
- **Study notes:** Compare with `.pro` to track parity during dual-build-system maintenance.

### `sources/desktop/qtbase/tests/manual/qcursor/allcursors/allcursors.pro`
- **Purpose:** qmake equivalent project file for the same manual test app.
- **Important symbols/config:** `TARGET=tst_allcursors`, `TEMPLATE=app`, `QT=core gui widgets`, file lists for sources/headers/forms.
- **Dependencies:** qmake toolchain and Qt modules listed in `QT`.
- **Integration role:** Legacy/parallel build support where qmake is still used.
- **Risks:** Drift risk versus CMake config (module/file list mismatches over time).
- **Study notes:** Useful for migration audits from qmake to CMake in Qt test directories.

### `sources/desktop/qtbase/tests/manual/qcursor/allcursors/main.cpp`
- **Purpose:** Minimal app bootstrap for manual interaction.
- **Important symbols/config:** `QApplication`, `MainWindow`, `showFullScreen()`, `a.exec()`.
- **Dependencies:** Qt event loop and Widgets runtime.
- **Integration role:** Starts full-screen UI so testers can move across many cursor samples.
- **Risks:** Full-screen behavior can be intrusive in some desktop/session configs.
- **Study notes:** Behavior is intentionally manual; no automation hooks/assertions.

### `sources/desktop/qtbase/tests/manual/qcursor/allcursors/mainwindow.cpp`
- **Purpose:** Implements window setup and keyboard-driven cursor movement/exit.
- **Important symbols/config:** `ui->setupUi(this)`, `keyPressEvent(QKeyEvent*)`, arrow keys adjust cursor by 4px, `Qt::Key_Q` quits via `qApp->quit()`, `QCursor::pos()/setPos()`.
- **Dependencies:** `Ui::MainWindow` generated from `.ui`, Qt input/cursor APIs.
- **Integration role:** Adds interaction logic on top of static cursor-shape labels from Designer UI.
- **Risks:**  
  - Global cursor repositioning may behave differently under Wayland/permission-restricted environments.  
  - Several includes (`QTimer`, `QBitmap`, `QImage`, `QPainter`) appear unused, increasing noise.  
  - `qApp` usage relies on transitive include availability (include hygiene fragility).
- **Study notes:** Key handling defaults to base-class processing for non-mapped keys, preserving standard behavior.

### `sources/desktop/qtbase/tests/manual/qcursor/allcursors/mainwindow.h`
- **Purpose:** Declares `MainWindow` wrapper around generated UI with custom key handling.
- **Important symbols/config:** `class MainWindow : public QMainWindow`, `Q_OBJECT`, ctor/dtor, private `keyPressEvent`.
- **Dependencies:** Qt meta-object system and `Ui::MainWindow` namespace/class.
- **Integration role:** Interface boundary between generated Designer UI and manual test logic.
- **Risks:** `keyPressEvent` lacks `override`, so signature mismatches would be less visible at compile time.
- **Study notes:** Ownership model is classic Qt Designer pattern (`Ui::MainWindow *ui` + delete in dtor).

### `sources/desktop/qtbase/tests/manual/qcursor/allcursors/mainwindow.ui`
- **Purpose:** Designer-defined grid of labels, each with a different `cursorShape` to manually inspect cursor rendering.
- **Important symbols/config:** `QGridLayout` with `QLabel` items using shapes like `UpArrowCursor`, `CrossCursor`, `WaitCursor`, `BlankCursor`, `BusyCursor`, `OpenHandCursor`, etc.
- **Dependencies:** Qt Widgets + `uic` code generation.
- **Integration role:** Primary test surface; cursor changes occur when hovering each label.
- **Risks:**  
  - Label text and cursor enum naming appear swapped for `SizeFDiagCursor`/`SizeBDiagCursor` entries, which can confuse validation.  
  - Static strings are plain English and not localized (acceptable for manual internal test, but notable).
- **Study notes:** Combined with keyboard cursor movement, this lets testers probe hotspot transitions and platform-specific cursor theme behavior.

