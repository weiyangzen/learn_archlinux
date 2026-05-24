# Research: sources/desktop/qtbase/tests/auto/widgets/graphicsview/qgraphicslinearlayout/tst_qgraphicslinearlayout.cpp

Source group: `group-016724-583fb81d76a5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/widgets/graphicsview/qgraphicslinearlayout/.gitignore`
- **Purpose**: Ignores the generated test binary `tst_qgraphicslinearlayout`.
- **Important config**: Single entry, matching the target name from CMake.
- **Integration role**: Keeps local/build artifacts out of source control for this test directory.
- **Risks**: If build output naming changes, ignore rule may become stale and binaries could appear as untracked files.
- **Study notes**: Verify binary naming consistency with platform/toolchain variants if artifacts leak.

### `sources/desktop/qtbase/tests/auto/widgets/graphicsview/qgraphicslinearlayout/CMakeLists.txt`
- **Purpose**: Defines and wires the Qt autotest target for `QGraphicsLinearLayout`.
- **Important symbols/configuration**:
  - Standalone guard:
    - `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` then bootstrap test project and `find_package(Qt6BuildInternals ... STANDALONE_TEST)`.
  - Test target:
    - `qt_internal_add_test(tst_qgraphicslinearlayout ...)`
    - Source: `tst_qgraphicslinearlayout.cpp`
    - Link libs: `Qt::Gui`, `Qt::Widgets`
- **Dependencies**: Qt build internals plus GUI/Widgets modules.
- **Integration role**: Registers this test into Qt’s internal test infrastructure, usable both in-tree and standalone test mode.
- **Risks**: Build portability depends on Qt internal CMake macros and correct standalone toggles.
- **Study notes**: Compare with sibling widget autotests for uniform standalone handling and library linkage patterns.

### `sources/desktop/qtbase/tests/auto/widgets/graphicsview/qgraphicslinearlayout/tst_qgraphicslinearlayout.cpp`
- **Purpose**: Exhaustive regression/behavior test suite for `QGraphicsLinearLayout` API and layout engine behavior.
- **Important symbols/configuration**:
  - `tst_QGraphicsLinearLayout` test class with broad slot coverage: alignment, geometry, spacing, orientation, stretch, size hints, invalidation/event compression, hidden items, layout direction (LTR/RTL), and known bug regressions.
  - `SubQGraphicsLinearLayout`: test subclass that instruments protected `widgetEvent()` to count:
    - `graphicsSceneResize`
    - `layoutRequest`
    - `layoutDirectionChange`
  - `RectWidget`: helper `QGraphicsWidget` with custom paint + overrideable per-hint `sizeHint`.
  - `initTestCase()` forces `QApplication::setStyle("windows")` for cross-platform determinism.
  - `LayoutStyle` (`QProxyStyle` subclass) overrides spacing pixel metrics to test style-driven spacing behavior.
  - `Q_DECLARE_METATYPE(...)` for data-driven test columns (`Qt::Orientation`, `Qt::AlignmentFlag`, `Qt::SizeHint`).
  - `QTEST_MAIN(...)` entrypoint.
- **Dependencies**:
  - Qt Test (`QTest`)
  - Graphics View stack (`QGraphicsScene`, `QGraphicsView`, `QGraphicsWidget`, `QGraphicsLinearLayout`)
  - Style system (`QStyle`, `QProxyStyle`)
  - Core helpers (`QVarLengthArray`, `QList`, `QSizePolicy`, etc.)
- **Integration role**:
  - Guards `QGraphicsLinearLayout` semantics in Qt Widgets against regressions.
  - Encodes expected geometry math for spacing/alignment/stretches and style/layout-direction interactions.
  - Includes task-specific crash/regression coverage (`task218400_insertStretchCrash`, recursion guard on self-insert, off-by-one/alignment edge cases).
- **Risks / fragility**:
  - Heavy dependence on event delivery and shown windows (`show()`, `processEvents()`, `qWaitForWindowExposed`) can be timing-sensitive in CI/headless environments.
  - Geometry expectations use exact floating-point values in places (e.g., `0.5` offsets), which can be brittle if layout rounding behavior changes.
  - Some tests assume style semantics; forcing `"windows"` reduces but does not eliminate platform/plugin differences.
  - Negative-spacing data row label/value mismatch (`"-4.3"` row provides `4.3`) may hide intended negative-input behavior coverage.
- **Study notes**:
  - Good reference file for `QGraphicsLinearLayout` contract details not obvious from API docs.
  - Focus review on:
    - stretch-factor behavior (non-linear effective distribution by min/pref/max constraints),
    - invalidation/event compression semantics,
    - hidden-item + `retainSizeWhenHidden` behavior,
    - RTL geometry inversion logic.
  - If extending tests, keep deterministic style setup and minimize exposure/timing dependencies where possible.

