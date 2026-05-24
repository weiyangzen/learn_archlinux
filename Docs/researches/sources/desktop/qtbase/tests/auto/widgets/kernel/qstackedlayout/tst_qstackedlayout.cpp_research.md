# Research: sources/desktop/qtbase/tests/auto/widgets/kernel/qstackedlayout/tst_qstackedlayout.cpp

Source group: `group-016767-1008341b4435`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/widgets/kernel/qstackedlayout/.gitignore`
- **Purpose**: Ignores the local test binary `tst_qstackedlayout` produced by builds in this directory.
- **Important symbols/configuration**: Single ignore entry `tst_qstackedlayout`.
- **Dependencies**: Depends on local build behavior that emits an executable with this exact name.
- **Integration role**: Keeps generated test artifacts out of version control for this specific Qt widget test.
- **Risks**: If build output name changes (toolchain/platform suffixes), unignored artifacts may appear.
- **Study notes**: Minimal, standard per-test `.gitignore` pattern in Qt test folders.

### `sources/desktop/qtbase/tests/auto/widgets/kernel/qstackedlayout/CMakeLists.txt`
- **Purpose**: Defines build setup for the `tst_qstackedlayout` auto test.
- **Important symbols/configuration**:
  - Conditional standalone setup when not building inside full Qt tree:
    - `cmake_minimum_required(VERSION 3.16)`
    - `project(tst_qstackedlayout LANGUAGES CXX)`
    - `find_package(Qt6BuildInternals REQUIRED COMPONENTS STANDALONE_TEST)`
  - Test target: `qt_internal_add_test(tst_qstackedlayout ...)`
  - Source: `tst_qstackedlayout.cpp`
  - Linked libs: `Qt::Gui`, `Qt::Widgets`, `Qt::WidgetsPrivate`
- **Dependencies**: Qt 6 build internals and widget/gui modules, including private widgets API.
- **Integration role**: Registers this test into Qt’s internal test framework and enables standalone execution.
- **Risks**: Use of `Qt::WidgetsPrivate` ties test to private API internals, increasing breakage risk across refactors.
- **Study notes**: Useful example of dual-mode test setup (in-tree vs standalone).

### `sources/desktop/qtbase/tests/auto/widgets/kernel/qstackedlayout/tst_qstackedlayout.cpp`
- **Purpose**: Verifies `QStackedLayout` behavior across indexing, current widget transitions, focus handling, replace/remove semantics, height-for-width behavior, and signal emission.
- **Important symbols/configuration**:
  - Test class: `tst_QStackedLayout` with slots:
    - `getSetCheck`, `testCase`, `deleteCurrent`, `removeWidget`, `keepFocusAfterSetCurrent`, `heigthForWidth`, `replaceWidget`, `widgetAdded`
  - Fixture lifecycle: `init()` creates/shows `testWidget`, activates window, positions cursor for focus-follow-mouse scenarios; `cleanup()` deletes it.
  - Custom helper widget: `LineEdit` overrides focus events and computes `hasFakeEditFocus` via focus-chain scan (`isSingleFocusWidget()`).
  - Signal checks: `QSignalSpy` for `currentChanged(int)` and `widgetAdded(int)`.
  - Entry point: `QTEST_MAIN(tst_QStackedLayout)`.
- **Dependencies**:
  - Qt Test framework (`QTest`, `QTRY_*`, `QCOMPARE`, `QVERIFY`)
  - Widgets/GUI (`QStackedLayout`, `QWidget`, `QPushButton`, `QLabel`, `QLineEdit`)
  - `QtWidgets/private/qapplication_p.h` (private header included but not directly used in visible code).
- **Integration role**: Acts as regression coverage for widget-kernel behavior in QtBase; validates both public API behavior and practical UI/focus interactions.
- **Risks**:
  - Focus tests can be environment-sensitive (window activation, platform focus policy, CI headless behavior).
  - Typo in test name `heigthForWidth` may reduce discoverability when filtering tests.
  - Reliance on private header/module can increase maintenance burden.
  - Some ownership patterns (`delete stackLayout->replaceWidget(...)`) assume specific replace semantics; regressions could become subtle.
- **Study notes**:
  - `testCase()` is the core behavioral matrix for index/current transitions when inserting/removing widgets.
  - `keepFocusAfterSetCurrent()` captures nuanced UX/focus correctness when current page switches.
  - `widgetAdded()` specifically validates index values emitted by insertion at in-range and out-of-range positions.

