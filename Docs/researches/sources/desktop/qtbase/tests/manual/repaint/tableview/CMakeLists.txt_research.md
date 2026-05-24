# Research: sources/desktop/qtbase/tests/manual/repaint/tableview/CMakeLists.txt

Source group: `group-017275-bc29df83674e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/manual/repaint/tableview/CMakeLists.txt`

**Purpose**
- Declares a Qt manual test binary named `tableview` under repaint-related manual tests.

**Important symbols / configuration**
- `qt_internal_add_manual_test(tableview ...)`: Qt-internal test target macro.
- `GUI`: marks this as a GUI/manual test.
- `SOURCES`: `main.cpp` plus `../shared/shared.h`.
- `LIBRARIES`: links `Qt::Gui` and `Qt::Widgets`.

**Dependencies**
- Qt build system internals (`qt_internal_add_manual_test`).
- Widgets stack (`Qt::Widgets`) and base GUI module (`Qt::Gui`).

**Integration role**
- CMake path for building/running this manual repaint testcase in QtBase test infrastructure.

**Risks / caveats**
- Uses Qt-internal macro; portability outside Qt’s own superbuild is limited.
- `shared.h` is included as a source/header dependency even if functionally minimal here.

**Study notes**
- Compare with qmake file (`tableview.pro`) to track dual build-system maintenance.

---

### FILE: `sources/desktop/qtbase/tests/manual/repaint/tableview/main.cpp`

**Purpose**
- Manual visual test for repaint behavior in `QTableWidget` cells using embedded custom widgets.

**Important symbols / configuration**
- `class CellWidget : public QWidget` with custom `paintEvent(QPaintEvent *event)`.
- `static int value` inside `paintEvent`: cycles brightness (`QColor::fromHsv(100, 255, value)`) per repaint.
- `QPainter::fillRect(event->rect(), ...)`: paints only invalidated region.
- `tableWidget.viewport()->setAttribute(Qt::WA_StaticContents);` enabled.
- Commented alternative: `tableWidget.setAttribute(Qt::WA_StaticContents);` (off).
- 15x4 grid, each cell gets `new CellWidget()` via `setCellWidget`.

**Dependencies**
- Qt Widgets APIs: `QApplication`, `QTableWidget`, `QWidget`, painting/event system.
- Includes `../shared/shared.h` (not visibly used in this snippet).

**Integration role**
- Serves as an interactive/manual repaint probe in `tests/manual/repaint`.
- Designed to expose repaint/update behavior differences with `WA_StaticContents` on viewport vs table widget.

**Risks / caveats**
- `static int value` is shared across all `CellWidget` instances, so color changes are globally coupled, not per-cell.
- Manual test only; no assertions/automation.
- Behavior interpretation depends on user observation and platform paint backend nuances.

**Study notes**
- Key experiment axis is attribute placement (`tableWidget` vs `viewport`).
- Useful for investigating repaint invalidation patterns and potential overdraw/flicker with cell widgets.

---

### FILE: `sources/desktop/qtbase/tests/manual/repaint/tableview/tableview.pro`

**Purpose**
- qmake project definition for the same manual test.

**Important symbols / configuration**
- `QT += widgets`: links widgets module.
- `HEADERS += ../shared/shared.h`
- `SOURCES += main.cpp`

**Dependencies**
- qmake toolchain and Qt Widgets module.

**Integration role**
- Legacy/parallel build entry (non-CMake) for this repaint manual testcase.

**Risks / caveats**
- Dual build metadata (`CMakeLists.txt` + `.pro`) can drift if not kept synchronized.
- No explicit QtGui line because `widgets` transitively covers it in qmake usage patterns.

**Study notes**
- Confirms this test is lightweight and centered on one source file plus shared header.

