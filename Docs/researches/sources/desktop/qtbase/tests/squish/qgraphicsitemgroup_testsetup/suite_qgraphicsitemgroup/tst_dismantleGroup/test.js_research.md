# Research: sources/desktop/qtbase/tests/squish/qgraphicsitemgroup_testsetup/suite_qgraphicsitemgroup/tst_dismantleGroup/test.js

Source group: `group-017422-38804ed40f53`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/squish/qgraphicsitemgroup_testsetup/suite_qgraphicsitemgroup/tst_dismantleGroup/test.js`

### Purpose
Automated Squish GUI test validating when the **Dismantle** button should be enabled/disabled in the `qgraphicsitemgroup` demo app, based on selection/grouping state transitions in a `QGraphicsView`.

### Important symbols / configuration
- `main()`: single test flow entrypoint.
- `startApplication("qgraphicsitemgroup")`: launches target app under test.
- `import * as names from 'names.js'`: object map dependency for UI selectors.
- UI object references used repeatedly:
  - `names.groupBoxDismantleQPushButton`
  - `names.groupBoxGroupQPushButton`
  - `names.widgetViewQGraphicsView`
- Core Squish actions/assertions:
  - `mouseDrag(...)` for marquee/selection changes.
  - `clickButton(...)` to trigger grouping/dismantling.
  - `test.compare(..., true|false)` for button enabled-state assertions.
  - `waitForObject` / `waitForObjectExists` for synchronization.

### Dependencies
- Squish runtime APIs (`startApplication`, `waitForObject*`, `mouseDrag`, `clickButton`, `test.compare`, `Qt.LeftButton`).
- `names.js` symbolic-name mapping file (not shown), likely generated/maintained alongside test suite.
- The `qgraphicsitemgroup` sample/test app behavior and geometry.

### Integration role
Part of QtBase Squish regression coverage for `QGraphicsItemGroup` behavior. This test specifically exercises UI-driven grouping/dismantling semantics via multiple selection patterns, ensuring command availability reflects current selection/group context.

### Risks / fragility
- Heavy use of hard-coded drag coordinates makes it sensitive to:
  - window size/DPI/platform rendering differences,
  - scene layout changes,
  - timing/focus differences in CI.
- Assertions verify only button enabled state, not deeper model/scene correctness after operations.
- Linear monolithic script: failures mid-sequence may obscure root cause for later scenarios.

### Study notes
- This is effectively a state-machine test: selection changes -> `Group` action -> `Dismantle` availability toggles.
- Repeated pattern suggests candidates for helper abstractions (e.g., `assertDismantleEnabled(bool)` and named drag scenarios) to improve readability/maintenance.
- To understand expected semantics fully, pair this file with:
  - `names.js` (selector mapping),
  - sibling tests in `suite_qgraphicsitemgroup`,
  - application code handling group selection and dismantle enablement logic.

