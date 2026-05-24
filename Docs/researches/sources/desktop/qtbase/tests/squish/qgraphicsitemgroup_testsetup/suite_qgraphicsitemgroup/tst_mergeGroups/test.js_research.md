# Research: sources/desktop/qtbase/tests/squish/qgraphicsitemgroup_testsetup/suite_qgraphicsitemgroup/tst_mergeGroups/test.js

Source group: `group-017423-873a0a57a593`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/squish/qgraphicsitemgroup_testsetup/suite_qgraphicsitemgroup/tst_mergeGroups/test.js`

### Purpose
Automates a Squish GUI regression test for `qgraphicsitemgroup` focused on **Merge Groups** button enablement logic.  
It verifies that merge is disabled in invalid states and only enabled when two groups are selected and mergeable, then disabled again after merge.

### Important Symbols / Configuration
- `main()`: test entrypoint.
- `startApplication("qgraphicsitemgroup")`: launches AUT.
- `names.*` imports from `names.js`:
  - `groupBoxMergeQPushButton`
  - `groupBoxGroupQPushButton`
  - `widgetViewQGraphicsView`
- Squish/Qt actions and checks:
  - `waitForObjectExists`, `waitForObject`
  - `mouseDrag(...)` for selection rectangles in `QGraphicsView`
  - `clickButton(...)`
  - `test.compare(actual, expected)` assertions
- Hard-coded drag coordinates encode test scenario/state transitions.

### Dependencies
- Squish runtime APIs (`test`, object wait/find, input simulation).
- Qt bindings/constants (`Qt.LeftButton`).
- Object name map in `names.js`.
- Test app fixture `qgraphicsitemgroup` with expected scene layout.

### Integration Role
Part of the `suite_qgraphicsitemgroup` UI automation set in QtBase desktop tests.  
Covers behavior contract for group-merging UX and likely guards against regressions in selection/group-state handling in `QGraphicsItemGroup` demo/test app logic.

### Risks / Fragility
- Coordinate-based selection is brittle across DPI, platform theme, window geometry, and scene changes.
- Assumes deterministic initial object positions and no timing race beyond `waitForObject*`.
- Repeated immediate assertions after drag/click may flake if state propagation is delayed.

### Study Notes
- Behavior model inferred from assertions:
  1. Merge disabled initially.
  2. Single selections / partial operations keep merge disabled.
  3. After creating two groups and selecting both, merge enabled.
  4. After merge action, merge disabled again.
- To deepen analysis, inspect:
  - sibling tests in the same suite for complementary state coverage,
  - `names.js` object mapping stability,
  - AUT code that controls merge-button enablement.

