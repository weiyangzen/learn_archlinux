# Research: sources/desktop/qtbase/tests/auto/widgets/kernel/qboxlayout/tst_qboxlayout.cpp

Source group: `group-016759-30327493935a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/widgets/kernel/qboxlayout/.gitignore`
- **Purpose**: Ignores the built test executable `tst_qboxlayout`.
- **Important symbols/config**: Single entry `tst_qboxlayout`.
- **Dependencies**: None (git ignore metadata only).
- **Integration role**: Keeps build artifacts out of source control for this test directory.
- **Risks**: If build output name changes, stale binaries may stop being ignored.
- **Study notes**: Confirms expected test target name matches CMake target.

### `sources/desktop/qtbase/tests/auto/widgets/kernel/qboxlayout/CMakeLists.txt`
- **Purpose**: Declares and builds the Qt autotest target for `QBoxLayout`.
- **Important symbols/config**:
  - Standalone guard: `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` with `find_package(Qt6BuildInternals ... STANDALONE_TEST)`.
  - Test target: `qt_internal_add_test(tst_qboxlayout ...)`.
  - Source: `tst_qboxlayout.cpp`.
  - Linked libs: `Qt::Gui`, `Qt::Widgets`, `Qt::TestPrivate`.
- **Dependencies**: Qt internal test infrastructure plus Widgets/Gui modules.
- **Integration role**: Registers this test into QtBase’s autotest system and enables standalone test builds.
- **Risks**: Uses `Qt::TestPrivate`, so internal API changes can break test build/runtime.
- **Study notes**: Minimal build logic; most behavior and coverage are entirely in `tst_qboxlayout.cpp`.

### `sources/desktop/qtbase/tests/auto/widgets/kernel/qboxlayout/tst_qboxlayout.cpp`
- **Purpose**: Regression and behavior test suite for `QBoxLayout` geometry, spacing, ownership, edge-case insertion, and index/replace semantics.
- **Important symbols/config**:
  - Test class: `tst_QBoxLayout` with slots for each scenario (`insertSpacerItem`, `sizeHint`, `testLayoutEngine`, bug regressions, etc.).
  - Custom styles:
    - `CustomLayoutStyle` overrides `pixelMetric` for margins/spacing to validate style-driven spacing updates.
    - `MarginEatingStyle` overrides `subElementRect(SE_GroupBoxLayoutItem)` to simulate style-consumed margins (QTBUG-67608 path).
  - Layout engine harness:
    - `Descr`, `LayoutItem`, `DescrList`, `PosList`, `SizeList`.
    - `testLayoutEngine_data()` defines parameterized cases for min/sizeHint/max/stretch/expanding/empty interactions.
    - `testLayoutEngine()` verifies resulting item positions and sizes.
  - Regression tests by bug ID:
    - `QTBUG-7103` fixed-width wrapped label height stability on parent resize.
    - `QTBUG-27420` `takeAt()` unparents nested layout.
    - `QTBUG-40609` rejects null/self widget/layout additions with warnings.
    - `QTBUG-33104` covered via data row in engine tests.
  - Test-private helper usage: `setFrameless(&toplevel)` from `qtesthelpers_p.h`.
  - Entry point: `QTEST_MAIN(tst_QBoxLayout)`.
- **Dependencies**:
  - Qt Test framework (`<QtTest/qtest.h>`, QTRY/QCOMPARE/QVERIFY utilities).
  - Qt Widgets classes (`QBoxLayout`, `QGroupBox`, `QDial`, `QLineEdit`, etc.).
  - Private Qt test helper API (`QtTest/private/qtesthelpers_p.h`).
- **Integration role**: Guards core `QBoxLayout` behavior against regressions in layout calculation, style propagation, and object ownership/lifetime semantics.
- **Risks**:
  - Some checks are timing/event-loop sensitive (`qWait`, `processEvents`, `qWaitForWindowExposed`, `QTRY_COMPARE`) and can be flaky on slow/headless environments.
  - Assertions depend on exact warning strings via `QTest::ignoreMessage`; message wording changes can fail tests without functional regressions.
  - Platform/style variance may affect geometry/margins despite use of `windows` proxy style baseline.
  - Uses private test API, increasing maintenance sensitivity.
- **Study notes**:
  - This file mixes black-box widget tests and white-box-ish layout engine scenario modeling.
  - Parameterized engine cases are the densest source for understanding Qt’s horizontal space distribution rules (stretch vs expanding vs maximumSize vs spacing vs empty items).
  - Ownership/lifetime tests (`takeAt`, `replaceWidget`, self-add guards) are key for preventing subtle crashes/leaks in client code.

