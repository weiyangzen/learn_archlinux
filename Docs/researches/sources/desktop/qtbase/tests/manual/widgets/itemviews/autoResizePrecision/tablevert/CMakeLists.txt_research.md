# Research: sources/desktop/qtbase/tests/manual/widgets/itemviews/autoResizePrecision/tablevert/CMakeLists.txt

Source group: `group-017371-96ed82ecbc1d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/manual/widgets/itemviews/autoResizePrecision/tablevert/CMakeLists.txt`
- **Purpose**: Defines a Qt manual test executable `testtable2` for itemview auto-resize precision behavior.
- **Important symbols/configuration**:
  - `qt_internal_add_manual_test(testtable2 ...)`
  - Enables `GUI`.
  - Compiles `testtable2.cpp`.
  - Links `Qt::Gui`, `Qt::Widgets`.
- **Dependencies**: Qt internal CMake API plus Widgets/Gui modules.
- **Integration role**: CMake-side build entry for this manual test under `qtbase/tests/manual/...`; likely used in Qt’s internal/manual test workflows rather than automated CI assertions.
- **Risks/notes**:
  - Uses `qt_internal_*` API, so tied to Qt’s in-repo build infrastructure.
  - Manual test nature means behavior validation is human-observed, not programmatically checked.
- **Study notes**: Compare with the `.pro` file to understand dual build-system support (CMake + qmake legacy).

### `sources/desktop/qtbase/tests/manual/widgets/itemviews/autoResizePrecision/tablevert/testtable2.cpp`
- **Purpose**: Interactive repro harness to inspect `QHeaderView::resizeContentsPrecision` effects on **vertical row auto-sizing** with a very wide table (`1500` columns), varied fonts, and asymmetric data placement.
- **Important symbols/configuration**:
  - `const int columnCount = 1500;`
  - `TableDialog : QDialog` containing:
    - `QTableView`, `QSpinBox`, `QStandardItemModel model(2, columnCount)`.
  - Data/font setup loop:
    - Varying `QFont::pixelSize` (`10 + (u % 63)`).
    - Row 0 filled left-to-right, row 1 filled mirrored (`v = columnCount - u - 1`).
    - Font assigned via `Qt::FontRole`.
  - Special stress cell:
    - `(row 0, last column)` gets pixel size `96`, text `"qI"`, wider section (`140`).
  - Header behavior:
    - Both vertical sections set to `QHeaderView::ResizeToContents`.
    - Spinbox range `[-1, columnCount + 2]`.
    - Initial spin value from `verticalHeader()->resizeContentsPrecision()`.
    - Slot applies `setResizeContentsPrecision(newval)` then `resizeRowsToContents()`.
- **Dependencies**:
  - Qt Widgets umbrella include `#include <QtWidgets/QtWidgets>`.
  - MOC via `Q_OBJECT` and `#include "testtable2.moc"`.
- **Integration role**: Manual diagnostics tool for itemviews/header sizing precision performance/accuracy tradeoffs, especially with large column counts and heterogeneous font metrics.
- **Risks/notes**:
  - Potentially heavy UI work: `1500` columns + repeated `ResizeToContents` recalculation can be expensive.
  - Old-style `SIGNAL`/`SLOT` macros (string-based) reduce compile-time type safety.
  - `main()` calls `app.exec()` without `return`; fine in practice but stylistically unusual.
  - Precision range permits unusual values (`-1`, beyond column count), intentionally useful for edge-case probing.
- **Study notes**:
  - Focus on how precision influences row height correctness vs. runtime.
  - The mirrored content/font distribution is deliberate to force scanning effects across far columns.
  - Useful companion for profiling `QHeaderView` internals under worst-case-ish table geometry.

### `sources/desktop/qtbase/tests/manual/widgets/itemviews/autoResizePrecision/tablevert/testtable2.pro`
- **Purpose**: qmake project file for the same manual test.
- **Important symbols/configuration**:
  - `SOURCES = testtable2.cpp`
  - `QT += widgets`
- **Dependencies**: qmake + Qt Widgets module.
- **Integration role**: Legacy/alternative build path alongside CMake; supports environments still using qmake in Qt test development.
- **Risks/notes**:
  - Dual build definitions (`CMakeLists.txt` + `.pro`) can drift if one is updated and the other is not.
- **Study notes**: Check consistency of module linkage and source lists between qmake and CMake configs when modifying test sources.

