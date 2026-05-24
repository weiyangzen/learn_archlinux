# Research: sources/desktop/qtbase/tests/squish/qgraphicsitemgroup_testsetup/suite_qgraphicsitemgroup/tst_creatingGroups/test.js

Source group: `group-017421-bbb7b570471a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/squish/qgraphicsitemgroup_testsetup/suite_qgraphicsitemgroup/tst_creatingGroups/test.js`

### Purpose
Squish GUI regression test for the `qgraphicsitemgroup` demo/app: verifies when the **Group** button should be enabled/disabled as the user selects different item combinations in a `QGraphicsView`, and that creating a group disables the button again afterward.

### Important symbols / configuration
- `main()`: test entrypoint executed by Squish.
- `startApplication("qgraphicsitemgroup")`: launches AUT.
- `import * as names from 'names.js'`: object map indirection for stable UI object lookup.
- `names.widgetViewQGraphicsView`: target canvas for selection drags.
- `names.groupBoxGroupQPushButton`: Group action button under assertion.
- Squish/Qt APIs used:
  - `mouseDrag(...)` for marquee selection gestures.
  - `waitForObject(...)` / `waitForObjectExists(...)` for synchronization.
  - `clickButton(...)`.
  - `test.compare(actual, expected)` assertions.
  - `Qt.LeftButton` input spec.

### Dependencies
- Squish runtime and its JS API (`test`, `waitForObject*`, input helpers).
- Qt binding in Squish for `Qt.LeftButton`.
- External name map file `names.js`.
- The `qgraphicsitemgroup` executable and its expected widget hierarchy/state logic.

### Integration role
Part of `suite_qgraphicsitemgroup`, specifically scenario `tst_creatingGroups`; acts as behavioral coverage for selection-to-grouping UX/state transitions in Qt’s graphics item grouping example/test app.

### Risks / fragility
- Hard-coded drag coordinates are resolution/layout/content dependent; can be flaky across DPI/platform/theme changes.
- Assertions only check button enabled state, not structural correctness of created groups.
- No explicit verification of item count/selection model; false positives possible if UI state changes for unintended reasons.
- Repeated `waitForObjectExists(...).enabled` checks can still pass even if object exists but app logic is subtly wrong elsewhere.

### Study notes
- Test pattern implies expected rule: Group button enables only for valid multi-selection, and disables after grouping.
- Sequence includes both positive and negative drags to validate boundary cases (invalid selections keep button disabled).
- `names.js` is key to understanding object identity stability and should be reviewed alongside this file for maintainability assessment.

