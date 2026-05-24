# Research: sources/desktop/qtbase/tests/manual/examples/widgets/richtext/calendar/mainwindow.cpp

Source group: `group-017135-76c1bd40ebe0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/manual/examples/widgets/richtext/calendar/CMakeLists.txt`
- **Purpose:** CMake build/install definition for the Qt Widgets rich-text calendar manual example.
- **Important symbols/configuration:**
  - `project(calendar LANGUAGES CXX)`
  - `find_package(Qt6 REQUIRED COMPONENTS Core Gui Widgets)`
  - `qt_add_executable(calendar ...)`
  - `WIN32_EXECUTABLE TRUE`, `MACOSX_BUNDLE TRUE` for platform packaging behavior.
  - Install path controlled by `INSTALL_EXAMPLESDIR` / `INSTALL_EXAMPLEDIR`.
- **Dependencies:** Qt6 `Core`, `Gui`, `Widgets`; CMake >= 3.16.
- **Integration role:** Modern Qt6/CMake entrypoint for building this example in the Qt tree and installing it under examples.
- **Risks:** Dual build-system maintenance drift vs `calendar.pro` (feature flags/install conventions can diverge).
- **Study notes:** Compare with `calendar.pro` when investigating build issues; this file reflects current Qt6-first workflow.

### `sources/desktop/qtbase/tests/manual/examples/widgets/richtext/calendar/calendar.pro`
- **Purpose:** qmake project file for the same example (legacy/compat build path).
- **Important symbols/configuration:**
  - `QT += widgets`
  - `requires(qtConfig(combobox))` gates build on combobox feature availability.
  - `HEADERS`/`SOURCES` lists.
  - Install target to `$$[QT_INSTALL_EXAMPLES]/widgets/richtext/calendar`.
- **Dependencies:** Qt Widgets module; qmake toolchain; combobox feature in Qt config.
- **Integration role:** Backward-compatible build metadata used where qmake is still in use.
- **Risks:** Feature gating present here but not mirrored explicitly in CMake; possible behavior mismatch across build systems.
- **Study notes:** Useful for understanding historical Qt example packaging conventions and feature requirements.

### `sources/desktop/qtbase/tests/manual/examples/widgets/richtext/calendar/main.cpp`
- **Purpose:** Application bootstrap for the calendar example.
- **Important symbols/configuration:**
  - `QApplication app(argc, argv);`
  - `MainWindow window;`
  - Initial size `640x256`, then `show()` and `app.exec()`.
- **Dependencies:** `QApplication`, local `MainWindow`.
- **Integration role:** Minimal entrypoint wiring GUI event loop to the example window.
- **Risks:** No CLI/options handling; fixed initial size may not suit all DPI environments (non-critical for example).
- **Study notes:** Standard Qt Widgets startup pattern.

### `sources/desktop/qtbase/tests/manual/examples/widgets/richtext/calendar/mainwindow.cpp`
- **Purpose:** Implements UI controls and rich-text calendar rendering logic.
- **Important symbols/configuration:**
  - State: `selectedDate`, `fontSize`, `editor`.
  - Controls: `QComboBox` for month, `QDateTimeEdit` for year (`yyyy`, range `1753..8000`), `QSpinBox` for font size (`1..64`).
  - Rendering core: `insertCalendar()` builds a `QTextTable` in `QTextBrowser` via `QTextCursor`.
  - Formatting: centered table, gray background, padding/spacing, 7 equal percentage columns.
  - Highlighting: current date with yellow background and bold.
  - Signal/slot wiring:
    - month combo `activated` -> `setMonth`
    - year edit `dateChanged` -> `setYear`
    - font size change -> `setFontSize`
  - Window title updates to localized `"Calendar for <month> <year>"`.
- **Dependencies:** Broad `QtWidgets` include; `QDate`, `QLocale`, `QText*` rich-text APIs.
- **Integration role:** Core demonstration of Qt rich-text table APIs combined with standard Widgets controls and localization.
- **Risks:**
  - `setMonth`/`setYear` rebuild `QDate` with existing day; invalid day/month combinations (e.g., 31 -> February) can normalize unexpectedly per `QDate` behavior.
  - Uses system locale for month/day names; output varies by environment (expected but affects deterministic screenshots/tests).
  - Re-renders full document on each change; fine for small example, not scalable pattern.
- **Study notes:** Good reference for `QTextCursor` edit blocks, `QTextTableFormat`, and mixing interactive widgets with generated rich text.

### `sources/desktop/qtbase/tests/manual/examples/widgets/richtext/calendar/mainwindow.h`
- **Purpose:** Declares `MainWindow` class API/state for the calendar example.
- **Important symbols/configuration:**
  - `class MainWindow : public QMainWindow`
  - `Q_OBJECT`
  - Public slots: `setFontSize(int)`, `setMonth(int)`, `setYear(QDate)`
  - Private method: `insertCalendar()`
  - Members: `int fontSize; QDate selectedDate; QTextBrowser *editor;`
- **Dependencies:** `QMainWindow`, `QDate`, forward declaration of `QTextBrowser`.
- **Integration role:** Contract between entrypoint/UI logic and rendering implementation.
- **Risks:** Raw pointer member relies on Qt parent ownership via widget hierarchy (safe in this pattern, but implicit).
- **Study notes:** Clear separation of user-triggered slots vs private regeneration routine; typical Qt example header design.

