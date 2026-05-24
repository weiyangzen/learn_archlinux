# Research: sources/desktop/qtbase/tests/baseline/widgets/tst_baseline_widgets.cpp

Source group: `group-016869-b924a8037ed5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/baseline/widgets/CMakeLists.txt`

**Purpose**
- Declares and wires the `tst_baseline_widgets` baseline visual test target for Qt Widgets.

**Important symbols/configuration**
- Conditional standalone setup:
  - `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` then defines a minimal project and finds `Qt6BuildInternals` with `STANDALONE_TEST`.
- Test target:
  - `qt_internal_add_test(tst_baseline_widgets ...)`.
- Shared baseline infra sources included from `../shared`:
  - `baselineprotocol.*`, `qbaselinetest.*`, `qwidgetbaselinetest.*`, `lookup3.cpp`.
- Links required modules:
  - `Qt::Gui`, `Qt::Widgets`, `Qt::WidgetsPrivate`, `Qt::Network`.

**Dependencies**
- Qt internal test build macros (`qt_internal_add_test`).
- Shared baseline support code in sibling `../shared`.
- Private Widgets API via `Qt::WidgetsPrivate` (test-only/internal coupling).

**Integration role**
- Build-system entry point connecting this test file to Qt’s baseline snapshot test framework and module linkage.

**Risks**
- Reliance on `Qt::WidgetsPrivate` can break with internal API churn.
- Standalone-vs-in-tree branch can mask configuration issues if one mode is less exercised.

**Study notes**
- This file is purely orchestration; behavioral coverage is in `tst_baseline_widgets.cpp` plus shared baseline helpers.

---

## FILE: `sources/desktop/qtbase/tests/baseline/widgets/tst_baseline_widgets.cpp`

**Purpose**
- Implements a large visual regression/baseline suite for many `QtWidgets` controls, validating rendered states and interaction states via snapshots.

**Important symbols/configuration**
- Test class:
  - `class tst_Widgets : public QWidgetBaselineTest`.
- Entry macro:
  - `QBASELINETEST_MAIN(tst_Widgets)`.
- Core snapshot APIs:
  - `takeStandardSnapshots()`, `takeSnapshot()`, `takeScreenSnapshot(...)`.
  - Assertions: `QBASELINE_CHECK(...)`, `QBASELINE_CHECK_DEFERRED(...)`.
- Data-driven pattern:
  - For most widgets: `*_data()` defines columns/rows; `*()` fetches with `QFETCH`.
- Reusable helper for spinbox family:
  - `tst_SpinBox_data()` and `tst_SpinBox(QAbstractSpinBox*)`.
- Tree population helpers:
  - `tst_QTreeView_populateTree(...)`, `tst_QTreeView_populateItem(...)`.
- Constant:
  - `numberStandardIcons = 78` used to cycle style standard pixmaps.

**Dependencies**
- Qt Test framework (`QTest`, `QFETCH`, `QVERIFY`, input simulation).
- Qt Widgets, item models, styles, style options.
- Baseline infra headers:
  - `qbaselinetest.h`, `qwidgetbaselinetest.h`.
- Internal helper usage:
  - `qt_qscrollbarStyleOption(...)` (from private/widgets internals exposure).

**Integration role**
- High-surface-area golden-image coverage for widget painting and state transitions (pressed, checked, focused/selected, popup opened, tab close button interactions, etc.).
- Acts as regression guard for style/theme/rendering changes across Qt Widgets.

**Risks**
- Platform/style sensitivity is high; comments already note style-dependent look (for square push button on macOS).
- Potential snapshot flakiness from window exposure/timing and popup rendering (`QMenu`, `QComboBox` popup via key events).
- Some tests depend on geometry-derived click targets from style sub-controls; style metric changes can alter behavior.
- `tst_QTreeView_populateItem` uses static counters (`icon`, `itemCount`), so state persists across invocations within process lifetime, which can affect deterministic naming/icon sequence across test ordering.
- Several layouts/widgets are stack-allocated then assigned to `testWindow()`; correctness depends on immediate use/lifetime discipline inside each test body.

**Study notes**
- Coverage includes: `QSlider`, `QPushButton`, `QProgressBar`, spinbox family (`QSpinBox`, `QDoubleSpinBox`, `QDateTimeEdit`, `QTimeEdit`, `QDateEdit`), `QDial`, `QCheckBox`, `QRadioButton`, `QScrollBar`, `QTabBar`, `QTabWidget`, `QListView`, `QTableView`, `QTreeView`, `QLineEdit`, `QMenu`, `QComboBox`, `QCommandLinkButton`, `QLCDNumber`.
- Test design emphasizes both static states and user-interaction states (press/release/select/hide/expand), not logic correctness.

