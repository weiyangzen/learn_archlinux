# Research: sources/desktop/qtbase/tests/auto/widgets/itemviews/qitemview/tst_qitemview.cpp

Source group: `group-016743-a3f9345b3de6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/widgets/itemviews/qitemview/.gitignore`

- **Purpose:** Ignores the built test executable `tst_qitemview` in this test directory.
- **Important symbols/config:** Single ignore entry: `tst_qitemview`.
- **Dependencies:** Tied to local build artifact naming from Qt test build rules.
- **Integration role:** Keeps repo clean during local/in-tree test builds for this specific auto test.
- **Risks:** If target name changes (or platform adds suffix/path differences), stale binaries may stop being ignored.
- **Study notes:** Minimal file; useful mainly to confirm expected test target name matches CMake target.

---

### FILE: `sources/desktop/qtbase/tests/auto/widgets/itemviews/qitemview/CMakeLists.txt`

- **Purpose:** Defines build configuration for Qt auto test `tst_qitemview`.
- **Important symbols/config:**
  - Standalone guard: `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)`.
  - Standalone bootstrap: `find_package(Qt6BuildInternals ... STANDALONE_TEST)`.
  - Test target: `qt_internal_add_test(tst_qitemview ...)`.
  - Source: `tst_qitemview.cpp`.
  - Link deps: `Qt::Gui`, `Qt::Widgets`.
- **Dependencies:** Qt internal CMake API (`qt_internal_add_test`), Qt Build Internals for standalone mode.
- **Integration role:** Registers this test into Qt’s test harness with the expected module links for item view/widget behavior.
- **Risks:** Uses Qt-internal macros; portability outside Qt’s build ecosystem is limited.
- **Study notes:** Confirms this is a widget-level test (not core-only), and executable name aligns with `.gitignore`.

---

### FILE: `sources/desktop/qtbase/tests/auto/widgets/itemviews/qitemview/tst_qitemview.cpp`

- **Purpose:** Stress and behavior validation suite for `QAbstractItemView`-derived widgets across multiple view types and scroll modes.
- **Important symbols/config:**
  - Test class: `tst_QItemView` with slots `nonDestructiveBasicTest`, `spider`, `visualRect`, `indexAt`, `scrollTo`, `moveCursor` (plus `_data` providers).
  - Data setup helper: `setupWithNoTestData()` adds columns `viewType`, `displays`, `vscroll`, `hscroll`, and rows for both scroll modes.
  - Model under test: `CheckerModel : QStandardItemModel` overrides API (`data`, `flags`, `parent`, `headerData`, `setData`, `sort`, `match`, `setHeaderData`) to warn on invalid usage and disable selected rows/columns.
  - Model population: `populate()` builds deep/wide tree-like structure (ARM uses smaller `baseInsert=4`, else `26`).
  - Stress helper: `touch()` random mouse/key sequences.
  - Geometry/index consistency helpers: `walkScreen`, `walkIndex`, `checkChildren`.
  - Harness entry: `QTEST_MAIN(tst_QItemView)`.
- **Dependencies:** `QTest`, `QStandardItemModel`, `QAbstractItemView` family, `QRandomGenerator`, and local include `viewstotest.cpp`.
- **Integration role:** Acts as cross-view regression net for common item-view contracts: safe API behavior, `indexAt`/`visualRect` coherence, scroll stability, and cursor navigation around hidden/disabled items.
- **Risks:**
  - `moveCursor()` currently builds event expectations but does not visibly execute/verify them in shown code, suggesting incomplete/legacy coverage.
  - `resize()` is fully skipped (`QSKIP`), reducing protection against layout-loop regressions.
  - Randomized `spider` input can be flaky and hard to reproduce without deterministic seed control.
  - `checkChildren` recursion depth is capped at 2, so deeper hierarchy edge cases may be missed.
- **Study notes:** This file is mainly a contract validator for view/model interaction correctness and crash resistance, not pixel-perfect UI testing.

---

### FILE: `sources/desktop/qtbase/tests/auto/widgets/itemviews/qitemview/viewstotest.cpp`

- **Purpose:** Defines the catalog of view variants exercised by `tst_qitemview` and factory/hiding helpers used by tests.
- **Important symbols/config:**
  - Class `ViewsToTest` with:
    - `tests` list of `(viewType, Display)` pairs.
    - `enum Display { DisplayNone, DisplayRoot }`.
    - Factory: `createView(const QString &viewType)`.
    - Setup mutator: `hideIndexes(QAbstractItemView *view)`.
  - Registered variants:
    - `QTreeView` per-item/per-pixel.
    - `QListView` per-item/per-pixel.
    - `QHeaderView` horizontal/vertical.
    - `QTableView` per-item/per-pixel and `QTableViewNoGrid`.
- **Dependencies:** `QHeaderView`, `QListView`, `QTableView`, `QTreeView`, and runtime casts (`qobject_cast`) in hide logic.
- **Integration role:** Central test matrix and object factory so all test cases run consistently across multiple concrete view implementations.
- **Risks:**
  - String-based dispatch in `createView` is brittle; typos silently return `nullptr` (caught later by `QVERIFY(view)`).
  - `hideIndexes` assumes model is set and has enough rows; relies on caller sequencing.
  - Including `.cpp` directly (`#include "viewstotest.cpp"`) is unconventional and can complicate compile-unit boundaries.
- **Study notes:** This file is the extension point for onboarding additional item views into the shared test suite.

