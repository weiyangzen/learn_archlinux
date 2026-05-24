# Research: sources/desktop/qtbase/tests/manual/widgets/itemviews/qtreewidget/qtreewidget.pro

Source group: `group-017376-4a92e0ca4c0d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/manual/widgets/itemviews/qtreewidget/CMakeLists.txt`

**Purpose**
- Defines a Qt **manual test binary** named `qtreewidget` for widget/itemview behavior exploration (not an automated unit test).

**Important symbols/configuration**
- `qt_internal_add_manual_test(qtreewidget ...)`
- `SOURCES main.cpp`
- Links `Qt::CorePrivate`, `Qt::Gui`, `Qt::Widgets`.

**Dependencies**
- Build-system dependency on Qt internal CMake API (`qt_internal_add_manual_test`).
- Runtime/UI dependencies come from Widgets/Gui modules; `CorePrivate` indicates private Qt API usage allowance in this test target.

**Integration role**
- Registers this test app into QtBase’s manual test suite under itemviews/qtreewidget.
- Serves as CMake-side counterpart of the `.pro` file for qmake-era compatibility.

**Risks**
- Reliance on internal/private APIs (`CorePrivate`) can be fragile across refactors.
- Manual test only; regressions are discoverable only through human execution.

**Study notes**
- Useful as a minimal pattern for adding manual widget tests in QtBase with modern CMake.

---

### `sources/desktop/qtbase/tests/manual/widgets/itemviews/qtreewidget/main.cpp`

**Purpose**
- Implements a dialog-based manual test for `QTreeWidget` focusing on:
  - column reordering via header swaps,
  - drag/drop internal move behavior,
  - tree position/header interactions.

**Important symbols/configuration**
- `class ExampleDlg : public QDialog` with `Q_OBJECT`.
- Core widgets: `QTreeWidget`, `QHeaderView`, `QRadioButton` controls.
- Data setup via nested `QTreeWidgetItem` hierarchy and additional generated children.
- Drag/drop config:
  - `setDragEnabled(true)`
  - `viewport()->setAcceptDrops(true)`
  - `setDragDropMode(QAbstractItemView::InternalMove)`
- Header/column behavior:
  - `setTreePosition(-1)` (tree expander column handling edge case)
  - initial `header()->swapSections(0, 1)`
  - slot `fixDataInTree(bool)` swaps section 0 with selected logical column’s visual index.
- Signal/slot syntax uses Qt4-style `SIGNAL/SLOT` macros.
- Includes `#include "main.moc"` to satisfy MOC for single-file `Q_OBJECT`.

**Dependencies**
- Qt Widgets stack (`QApplication`, layout, item views, header view).
- MOC generation required because of `Q_OBJECT` and slot declaration.

**Integration role**
- Interactive harness to reproduce/inspect UI behavior around section swaps and internal moves in `QTreeWidget`.
- Likely used by Qt developers for manual regression checking of itemview/header quirks.

**Risks**
- No assertions/automation; behavior verification is subjective/manual.
- Legacy connect syntax is string-based (less compile-time safety than function-pointer syntax).
- Potential typo in sample data (`"Contributer"`) is harmless but indicates demo-only quality.
- `main()` does not return `app.exec()` explicitly; valid in practice but non-idiomatic.

**Study notes**
- Good reference for testing `visualIndex()` + `swapSections()` interactions.
- `setTreePosition(-1)` combined with section swapping is a likely target scenario for historical itemview bugs.

---

### `sources/desktop/qtbase/tests/manual/widgets/itemviews/qtreewidget/qtreewidget.pro`

**Purpose**
- qmake project definition for the same manual test app.

**Important symbols/configuration**
- `TEMPLATE = app`
- `SOURCES = main.cpp`
- `QT += widgets core-private`

**Dependencies**
- Qt Widgets module plus private Core module via `core-private`.

**Integration role**
- Legacy/parallel build entry for environments still using qmake.
- Mirrors CMake target intent and module requirements.

**Risks**
- Dual build metadata (`CMakeLists.txt` + `.pro`) can drift if only one is updated.
- Private module dependency carries forward maintenance fragility.

**Study notes**
- Minimal `.pro` confirms this target is intentionally lightweight and manual-test oriented.

