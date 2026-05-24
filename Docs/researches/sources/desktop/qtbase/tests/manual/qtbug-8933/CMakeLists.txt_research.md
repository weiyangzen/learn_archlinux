# Research: sources/desktop/qtbase/tests/manual/qtbug-8933/CMakeLists.txt

Source group: `group-017264-7b888564cd79`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/manual/qtbug-8933/CMakeLists.txt`
- **Purpose:** Declares the manual test target `qtbug-8933` in Qt’s CMake-based test build.
- **Important symbols/config:** `qt_internal_add_manual_test`, module tags `GUI`, sources (`main.cpp`, `widget.cpp/.h/.ui`), `LIBRARIES` = `Qt::Gui`, `Qt::Widgets`, `ENABLE_AUTOGEN_TOOLS uic`.
- **Dependencies:** Qt internal CMake API plus Widgets/UI code generation (`uic`).
- **Integration role:** Hooks this folder into QtBase manual-test infrastructure (non-automated regression reproduction).
- **Risks/study notes:** Uses internal macro (`qt_internal_*`), so behavior depends on Qt’s in-tree build system conventions.

## `sources/desktop/qtbase/tests/manual/qtbug-8933/README`
- **Purpose:** Defines the manual verification scenario for macOS fullscreen menubar behavior.
- **Important flow:** Timed sequence at ~5s intervals: enter fullscreen → add menubar → remove menubar → return normal.
- **Dependencies:** Human observer interaction (hover at menubar area), macOS fullscreen behavior.
- **Integration role:** Test oracle/spec for expected runtime behavior of the sample app.
- **Risks/study notes:** Manual, timing-sensitive, platform-specific; not suitable as deterministic CI coverage.

## `sources/desktop/qtbase/tests/manual/qtbug-8933/main.cpp`
- **Purpose:** Minimal Qt Widgets app entry point for launching the test widget.
- **Important symbols:** `QApplication`, `Widget w;`, `w.show();`, `a.exec()`.
- **Dependencies:** Qt event loop and `Widget` class.
- **Integration role:** Bootstraps the timed fullscreen/menubar scenario implemented in `Widget`.
- **Risks/study notes:** No CLI/runtime guards for platform; behavior relies entirely on downstream widget logic.

## `sources/desktop/qtbase/tests/manual/qtbug-8933/qtbug-8933.pro`
- **Purpose:** qmake project file for the same manual test (legacy/alternate build system).
- **Important symbols/config:** `TARGET`, `TEMPLATE = app`, `QT += widgets`, `SOURCES/HEADERS/FORMS`.
- **Dependencies:** qmake toolchain plus Qt Widgets module.
- **Integration role:** Maintains compatibility for qmake-based builds while CMake file exists.
- **Risks/study notes:** Dual build-system metadata can drift if one file changes and the other is not updated.

## `sources/desktop/qtbase/tests/manual/qtbug-8933/widget.cpp`
- **Purpose:** Implements timed state transitions to exercise fullscreen menubar behavior.
- **Important symbols/config:** `QTimer::singleShot` at 5000/10000/15000/20000 ms; slots `switchToFullScreen`, `addMenuBar`, `removeMenuBar`, `switchToNormalScreen`; `changeEvent` handles `LanguageChange`; status text via `ui->label`.
- **Dependencies:** Generated UI (`ui_widget.h`), Qt Widgets (`QWidget`, `QMenuBar`), event loop timing.
- **Integration role:** Core behavioral script matching README’s manual test sequence.
- **Risks/study notes:** `menuBar` pointer lifecycle is manual; deletion is unconditional in `removeMenuBar()`. Ordering is safe under current timer setup but fragile if sequence changes. Test validity depends on real-time delays and user observation.

## `sources/desktop/qtbase/tests/manual/qtbug-8933/widget.h`
- **Purpose:** Declares `Widget` test harness class and slots for timed transitions.
- **Important symbols:** `Q_OBJECT`, four public slots, `changeEvent(QEvent*)`, members `Ui::Widget *ui`, `QMenuBar *menuBar`.
- **Dependencies:** Qt meta-object system (slots), Widgets classes, generated `Ui::Widget`.
- **Integration role:** Interface contract between UI form, implementation, and Qt signal/slot runtime.
- **Risks/study notes:** `menuBar` is declared but no in-class initialization shown; correctness depends on constructor behavior and slot call order.

## `sources/desktop/qtbase/tests/manual/qtbug-8933/widget.ui`
- **Purpose:** Designer form defining the test window and a status `QLabel`.
- **Important symbols/config:** Root `QWidget` (`600x400`, title `Widget`), child `QLabel` (`label`) with initial text `TextLabel`.
- **Dependencies:** Qt Designer `.ui` pipeline and `uic` code generation.
- **Integration role:** Provides visual feedback surface updated by slot methods during the timed scenario.
- **Risks/study notes:** Absolute geometry (no layout-managed widget tree) is acceptable for manual test simplicity but brittle for scaling/localization.

