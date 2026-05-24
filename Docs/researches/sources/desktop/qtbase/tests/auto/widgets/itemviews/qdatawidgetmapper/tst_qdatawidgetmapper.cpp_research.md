# Research: sources/desktop/qtbase/tests/auto/widgets/itemviews/qdatawidgetmapper/tst_qdatawidgetmapper.cpp

Source group: `group-016738-31dfdd5270aa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/widgets/itemviews/qdatawidgetmapper/.gitignore`
- **Purpose**: Ignores the built test binary `tst_qdatawidgetmapper` in this test directory.
- **Important symbols/config**: Single ignore entry: `tst_qdatawidgetmapper`.
- **Dependencies**: None (Git metadata behavior only).
- **Integration role**: Keeps build artifacts from polluting source control during local/in-tree test builds.
- **Risks**: If build output name changes, new artifacts may appear as untracked files until `.gitignore` is updated.
- **Study notes**: Confirms classic Qt test naming convention (`tst_*`) and expected local binary name.

### `sources/desktop/qtbase/tests/auto/widgets/itemviews/qdatawidgetmapper/CMakeLists.txt`
- **Purpose**: Defines build logic for the `tst_qdatawidgetmapper` auto test.
- **Important symbols/config**:
  - Standalone guard:
    - `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` then bootstrap with `cmake_minimum_required`, `project(...)`, and `find_package(Qt6BuildInternals ... STANDALONE_TEST)`.
  - Test target:
    - `qt_internal_add_test(tst_qdatawidgetmapper ...)`
    - Source: `tst_qdatawidgetmapper.cpp`
    - Linked libs: `Qt::Gui`, `Qt::Widgets`, `Qt::WidgetsPrivate`
- **Dependencies**: Qt test infra (`Qt6BuildInternals`), widgets stack, and private widgets API.
- **Integration role**: Registers this test into QtBase’s internal test suite, supporting both in-tree and standalone runs.
- **Risks**:
  - `Qt::WidgetsPrivate` ties test behavior to private API internals, which are less stable.
  - Standalone/in-tree conditionals can break if global Qt test build flags change.
- **Study notes**: Good example of Qt’s dual-mode test CMake pattern for internal auto tests.

### `sources/desktop/qtbase/tests/auto/widgets/itemviews/qdatawidgetmapper/tst_qdatawidgetmapper.cpp`
- **Purpose**: Verifies `QDataWidgetMapper` behavior across mapping setup, navigation, data synchronization, signal emission, widget lifetime, and focus/tab interaction regression.
- **Important symbols/config**:
  - Test class: `tst_QDataWidgetMapper` with slots:
    - `setModel`, `navigate`, `addMapping`, `currentIndexChanged`, `changingValues`, `setData`, `mappedWidgetAt`, `comboBox`, `textEditDoesntChangeFocusOnTab_qtbug3305`
  - Helper: `static QStandardItemModel *testModel(QObject *parent)` creates a predictable 10x10 string grid (`"item <row> <col>"`).
  - Meta-type registration: `qRegisterMetaType<QAbstractItemDelegate::EndEditHint>()` for signal payload handling.
  - Test harness macros: `QTEST_MAIN(...)`, `QCOMPARE`, `QVERIFY`, `QTRY_COMPARE`, `QTRY_VERIFY`, `QSKIP`.
- **Dependencies**:
  - Core Qt widgets/model classes: `QDataWidgetMapper`, `QStandardItemModel`, `QLineEdit`, `QTextEdit`, `QComboBox`.
  - Test utilities: `QSignalSpy`, `QTest`.
  - Private include: `<QtWidgets/private/qapplication_p.h>`.
- **Integration role**:
  - Acts as regression and contract test coverage for itemview/widget mapping behavior in Qt Widgets.
  - Confirms expected handling of orientation changes, invalid index bounds, submit semantics, and editor/focus interactions.
- **Risks / edge cases highlighted by tests**:
  - Platform instability: Wayland skip in `textEditDoesntChangeFocusOnTab_qtbug3305` indicates known backend-specific fragility.
  - Private API dependency (`qapplication_p.h`) can increase brittleness across internal refactors.
  - Focus/event timing uses async checks (`QTRY_*`), potentially flaky under slow CI or differing window manager behavior.
  - `comboBox` mapping behavior depends on property name (`currentIndex` vs `currentText`) and editability, easy area for regressions.
- **Study notes**:
  - `addMapping` replacement semantics are explicitly tested (remapping same widget to new section).
  - `mappedWidgetAt` coverage includes remap and destroyed-widget cleanup (`nullptr` expected after out-of-scope widget).
  - Navigation tests validate both horizontal (rows) and vertical (columns) orientation contracts.
  - Signal correctness is explicitly asserted only for valid index transitions (`currentIndexChanged` should not fire on invalid set).

