# Research: sources/desktop/qtbase/tests/auto/widgets/itemviews/qtreeview/tst_qtreeview.cpp

Source group: `group-016748-91870ab97e4d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/widgets/itemviews/qtreeview/.gitignore`
- **Purpose:** Keeps local/build artifacts out of source control for this test directory.
- **Key entry:** `tst_qtreeview` (the built test executable).
- **Integration role:** Prevents noisy diffs when building `qtbase` tests in-tree.
- **Risk:** If binary naming changes (toolchain/platform suffixes), new artifacts may start showing up unignored.
- **Study note:** This file implies the directory is expected to produce a standalone test binary named after the target.

### `sources/desktop/qtbase/tests/auto/widgets/itemviews/qtreeview/BLACKLIST`
- **Purpose:** Declares known failing/skipped test cases per platform/environment.
- **Key symbols/config:**
  - `[styleOptionViewItem]` skipped on `wayland ubuntu-24.04` (linked to `QTBUG-127920`).
  - `[taskQTBUG_8376]` skipped on `vxworks` (under `QTBUG-130743` comment block).
- **Integration role:** Stabilizes CI by suppressing known intermittent/platform-specific failures while bugs remain open.
- **Risk:** Blacklist drift can hide fixed issues or mask regressions if entries are not periodically revalidated.
- **Study note:** Track bug IDs and re-test when platform/toolkit versions change.

### `sources/desktop/qtbase/tests/auto/widgets/itemviews/qtreeview/CMakeLists.txt`
- **Purpose:** Defines build logic for the `tst_qtreeview` auto-test.
- **Important configuration:**
  - Standalone path bootstraps with `Qt6BuildInternals` when not building inside full Qt.
  - Uses `qt_internal_add_test(tst_qtreeview ...)`.
  - Sources: `tst_qtreeview.cpp` and shared helper `../../../../shared/fakedirmodel.h`.
- **Dependencies (link):**
  - Public/private modules: `Qt::Gui`, `Qt::Widgets`, `Qt::CorePrivate`, `Qt::GuiPrivate`, `Qt::WidgetsPrivate`, `Qt::TestPrivate`.
- **Integration role:** Wires this test into Qt’s internal test framework with private API access enabled.
- **Risk:** Private module deps increase break risk on internal refactors; this is intentional for deep widget behavior coverage.

### `sources/desktop/qtbase/tests/auto/widgets/itemviews/qtreeview/tst_qtreeview.cpp`
- **Purpose:** Comprehensive regression and behavior suite for `QTreeView`/item-view interactions, including many historical QTBUG reproductions.
- **Core structure/symbols:**
  - `tst_QTreeView` test class with a very large set of slot-based test cases (`QTEST_MAIN` at end).
  - Helper/view subclasses: `TreeView`, `RepaintTreeView`, `TreeViewQTBUG_9216`, `task174627_TreeView`.
  - Helper models: `QtTestModel`, `EvilModel`, `FetchMoreModel`, `RemoveColumnOne`, `Model_11466`, plus local task-specific model classes.
  - Utilities: `initStandardTreeModel`, `checkExpandState`, `populateModel`, `fillModeltaskQTBUG_8376`.
- **Key behavior areas covered:**
  - Property defaults/get-set (`indentation`, sorting, selection, expandability, animation).
  - Navigation/selection semantics (`moveCursor`, `indexAbove/Below`, keyboard search, select-all/hidden rows).
  - Expand/collapse state correctness (including recursive/depth behavior and animation races).
  - Model mutation resilience (row/column insert-remove, layout changes, proxy filtering/sorting, model replacement/deletion).
  - Painting/geometry correctness (`styleOptionViewItem`, `renderToPixmap`, intersected-rect checks).
  - Long tail of regression tests (`task...`, `taskQTBUG_...`) targeting prior crashes/assertions.
- **Dependencies:**
  - Heavy Qt Widgets/Test stack (`QTreeView`, `QStandardItemModel`, `QSignalSpy`, `QSortFilterProxyModel`, etc.).
  - Private headers: `qtreeview_p.h`, `qtesthelpers_p.h`, `qapplication_p.h`.
  - Compile-time feature guards: `QT_CONFIG(draganddrop)`, `QT_CONFIG(animation)`, `QT_BUILD_INTERNAL`.
- **Integration role:** Acts as a high-sensitivity safety net for internal `QTreeView` behavior across rendering, input, model/view contracts, and platform styles.
- **Risks:**
  - Timing/UI-event sensitivity (`qWait`, window expose/active waits) can cause flaky behavior on slower/CI environments.
  - Private API usage makes tests brittle to internal implementation changes.
  - Some tests assert “no crash” behavior with limited semantic checks, so subtle regressions may pass.
- **Study notes:**
  - Start by grouping tests: properties, navigation, model mutation, regressions.
  - Pay special attention to `EvilModel` and proxy/model-switching tests; they target persistent-index and layout-change edge cases.
  - Cross-reference blacklist entries with matching test functions (`styleOptionViewItem`, `taskQTBUG_8376`).

