# Research: sources/desktop/qtbase/tests/auto/widgets/graphicsview/qgraphicsgridlayout/tst_qgraphicsgridlayout.cpp

Source group: `group-016719-9611641aeb5c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/auto/widgets/graphicsview/qgraphicsgridlayout/.gitignore`
- **Purpose**: Keeps the built test executable `tst_qgraphicsgridlayout` out of version control.
- **Important config**: Single ignore entry: `tst_qgraphicsgridlayout`.
- **Integration role**: Standard hygiene for local/in-tree test builds.
- **Risks**: If build output naming changes, stale artifacts may no longer be ignored.

## `sources/desktop/qtbase/tests/auto/widgets/graphicsview/qgraphicsgridlayout/CMakeLists.txt`
- **Purpose**: Defines how the `tst_qgraphicsgridlayout` auto-test is built.
- **Important symbols/configuration**:
  - Standalone guard:
    - `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` then initializes a minimal project and finds `Qt6BuildInternals` with `STANDALONE_TEST`.
  - `qt_internal_add_test(tst_qgraphicsgridlayout ...)`
  - Sources: `tst_qgraphicsgridlayout.cpp`
  - Link deps: `Qt::Gui`, `Qt::Widgets`
- **Dependencies**: Qt internal test infra + Widgets/Gui modules.
- **Integration role**: Hooks this test into QtBase’s auto-test suite (both in-tree and standalone modes).
- **Risks**: Relies on Qt internal CMake API (`qt_internal_add_test`), so external reuse is limited.

## `sources/desktop/qtbase/tests/auto/widgets/graphicsview/qgraphicsgridlayout/tst_qgraphicsgridlayout.cpp`
- **Purpose**: Comprehensive regression/behavior test suite for `QGraphicsGridLayout` sizing, spacing, alignment, spanning, and constraint handling.
- **Important symbols/configuration**:
  - Test class: `tst_QGraphicsGridLayout` with many `_data()` + test slot pairs (QtTest data-driven pattern).
  - Helper widget: `RectWidget` overrides `sizeHint()` and supports injected dynamic constraint functions.
  - Scenario DSL: `ItemDesc` (fluent builder for spans, size policy, hints, alignment, dynamic constraints) + `apply(...)`.
  - Helper builders: `populateLayout(...)`, `populateLayoutWithSpansAndHoles(...)`.
  - Dynamic constraint funcs: `hfw`, `wfh`, `hfw1/hfw2/hfw3`, `wfh1/wfh2` for `heightForWidth` / `widthForHeight` paths.
  - Metatypes: `ItemList`, `SizeList`, `RectList`, `Qt::Alignment` for parameterized rows.
- **Dependencies**:
  - Qt Test + Graphics View stack: `QTest`, `QGraphicsGridLayout`, `QGraphicsWidget`, `QGraphicsScene`, `QGraphicsView`.
  - Event-loop/layout activation behaviors (`processEvents`, `sendPostedEvents`, `activate`, window show/resize).
- **Integration role**:
  - Serves as a high-value contract/regression suite for grid layout behavior in `Qt::Widgets`.
  - Covers API defaults, invalid input warnings, precedence rules (item alignment vs row/column alignment), span/hole geometry, hidden-item collapse behavior, and historical bug cases (`task236367_maxSizeHint`, recursion guard, style-leak smoke check).
- **Risks / fragility**:
  - Many exact-geometry assertions with hard-coded pixel values; sensitive to style/platform/layout engine changes.
  - Platform divergence already acknowledged (`Q_OS_MACOS` skips due to known behavior mismatch).
  - Event timing sensitivity (`processEvents`/`sendPostedEvents`) can cause flaky behavior in unusual CI environments.
  - Some tests are style-dependent and gated on spacing not being `-1`, reducing deterministic coverage across styles.
  - `rowSpacing()` appears to exercise column spacing calls (possible copy/paste coverage gap for actual row-spacing API path).
- **Study notes**:
  - Useful file for understanding effective precedence rules:
    - Per-item alignment overrides row/column alignment.
    - Hidden rows/columns collapse only when all items in that axis segment are hidden unless `retainSizeWhenHidden` is set.
  - Good reference for complex span + size-hint interactions, especially mixed min/pref/max and dynamic constraints.
  - `ItemDesc` pattern is reusable for writing dense, readable layout test matrices.

