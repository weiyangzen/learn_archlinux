# Research: sources/desktop/qtbase/tests/auto/widgets/itemviews/qlistview/tst_qlistview.cpp

Source group: `group-016744-2062d74099e0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/auto/widgets/itemviews/qlistview/.gitignore`

- **Purpose**: Excludes the built test binary `tst_qlistview` from version control.
- **Important symbols/config**: Single ignore entry: `tst_qlistview`.
- **Dependencies**: Indirectly tied to local Qt test build outputs.
- **Integration role**: Keeps the test directory clean during repeated local/CI builds.
- **Risks**: Minimal; if binary naming changes, stale artifacts may start appearing in git status.
- **Study notes**: Typical Qt autotest pattern; compare sibling test dirs for naming consistency.

## `sources/desktop/qtbase/tests/auto/widgets/itemviews/qlistview/BLACKLIST`

- **Purpose**: Marks known failing/unsupported test case(s) by environment.
- **Important symbols/config**:
  - Section: `[styleOptionViewItem]`
  - Platform entry: `wayland`
- **Dependencies**: Qt test blacklisting mechanism (platform/runtime-dependent skips).
- **Integration role**: Stabilizes CI by suppressing known Wayland issue for `styleOptionViewItem`.
- **Risks**: Can hide regressions if blacklist outlives the original bug; needs periodic revalidation.
- **Study notes**: Correlates with explicit Wayland skip patterns inside the C++ test file.

## `sources/desktop/qtbase/tests/auto/widgets/itemviews/qlistview/CMakeLists.txt`

- **Purpose**: Defines and links the `tst_qlistview` Qt autotest target.
- **Important symbols/config**:
  - `qt_internal_add_test(tst_qlistview ...)`
  - Sources: `tst_qlistview.cpp`
  - Libraries: `Qt::CorePrivate`, `Qt::Gui`, `Qt::GuiPrivate`, `Qt::TestPrivate`, `Qt::Widgets`, `Qt::WidgetsPrivate`
  - Windows extension: links `user32` when `WIN32`.
  - Standalone test bootstrap when not building inside full Qt tree.
- **Dependencies**: Qt internal test infrastructure and private Qt modules.
- **Integration role**: Hooks this test into QtBase auto/widgets/itemviews test suite and platform-specific linking.
- **Risks**: Private module linkage means internal API churn can break build; Win32-only link requirements must match test code paths.
- **Study notes**: Confirms this test intentionally exercises private internals (`QListViewPrivate`, test helpers).

## `sources/desktop/qtbase/tests/auto/widgets/itemviews/qlistview/tst_qlistview.cpp`

- **Purpose**: Comprehensive regression and behavior test suite for `QListView` across selection, navigation, layout, scrolling, hidden rows, wrapping, drag/drop, and historical QTBUG fixes.
- **Important symbols/config**:
  - Test class: `tst_QListView` with many `private slots` as test cases.
  - Helper classes:
    - `PublicListView`: exposes protected APIs (`moveCursor`, `contentsSize`, etc.) and captures move-event validity.
    - `QtTestModel`: custom `QAbstractListModel` with controllable rows/cols and invalid-index detection (`wrongIndex`).
    - `ScrollPerItemListView`: forces per-item scroll mode.
    - `TestDelegate`, `Delegate12308`, plus local delegate classes for paint assertions.
    - `TempStyleSetter`: temporarily forces non-transient scrollbars for deterministic checks.
    - `TstMoveItem` / `TstMoveModel`: custom tree-ish model for move-row crash regression (QTBUG_95463).
  - Platform guards:
    - `#if defined(Q_OS_WIN)`: native handle path and Windows-specific crash regression test (`setCurrentIndexAfterAppendRowCrash`).
    - Runtime skip for non-`xcb` in drag/drop test.
    - Wayland-sensitive behavior appears both via runtime skip and external blacklist.
  - QTest data-driven patterns: extensive `_data()` + test pairs for matrix coverage.
- **Dependencies**:
  - Qt Widgets/Model-View stack: `QListView`, `QStandardItemModel`, `QStringListModel`, delegates, scrollbars.
  - Qt Test framework: `QTest`, `QSignalSpy`, `QTRY_*`, data tables.
  - Private headers: `qlistview_p.h`, `qapplication_p.h`, `qtesthelpers_p.h`.
  - OS/system deps: Win32 (`qt_windows.h`, `user32`, native interface).
- **Integration role**:
  - Acts as a regression safety net for core item-view behavior in Qt Widgets.
  - Encodes fixes for many historical bugs (`QTBUG_*` and legacy task IDs), preventing reintroduction.
  - Validates cross-mode behavior (`ListMode`/`IconMode`, `TopToBottom`/`LeftToRight`, per-item/per-pixel scroll).
- **Risks**:
  - **Flakiness potential**: relies on GUI timing/event-loop sequencing (`qWait`, `QTRY_*`, window activation/exposure).
  - **Platform variance**: X11-specific DnD assumptions, Wayland instability, style-dependent scrollbar behavior.
  - **Private API coupling**: direct use of `QListViewPrivate` and private Qt headers increases maintenance sensitivity.
  - **Test complexity**: very large monolithic file makes intent discovery and targeted updates harder.
- **Study notes**:
  - Best read by clusters: navigation (`moveCursor*`), selection (`selection*`, shift tests), scrolling/scrollbars (`scrollTo`, `scrollBar*`, `taskQTBUG_39902_*`), hidden rows (`taskQTBUG_2233_*`, `taskQTBUG_21804_*`), drag/drop (`internalDragDropMove*`), layout/word-wrap/spacing (`wordWrap*`, `spacing*`).
  - The suite is history-rich; test names map directly to bug IDs, useful for tracing behavioral contracts before refactors.


