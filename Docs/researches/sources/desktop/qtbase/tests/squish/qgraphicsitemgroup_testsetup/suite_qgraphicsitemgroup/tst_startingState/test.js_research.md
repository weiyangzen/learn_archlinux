# Research: sources/desktop/qtbase/tests/squish/qgraphicsitemgroup_testsetup/suite_qgraphicsitemgroup/tst_startingState/test.js

Source group: `group-017426-fe2139f0e911`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/squish/qgraphicsitemgroup_testsetup/suite_qgraphicsitemgroup/tst_startingState/test.js`

### Purpose
UI regression test for the `qgraphicsitemgroup` sample/app startup behavior, specifically validating when the **Group** button is enabled based on selection state in a `QGraphicsView`.

### Important symbols and configuration
- `main()`: Squish entrypoint for the test case.
- `startApplication("qgraphicsitemgroup")`: launches target app under test.
- `import * as names from 'names.js'`: object map dependency for stable widget/item selectors.
- `waitForObject(...)` / `waitForObjectExists(...)`: synchronization before interaction/assertion.
- `mouseClick(...)` and `mouseDrag(...)`: scripted user input.
- `test.compare(...enabled, <bool>)`: assertion mechanism.
- Hard-coded coordinates in drag/click calls define exact selection gestures and are the core test “configuration”.

### Dependencies
- Squish JavaScript API/runtime (`startApplication`, `mouseDrag`, `mouseClick`, `waitForObject*`, `test.compare`, `Qt.*` enums).
- `names.js` mapping file (not shown here) for symbolic object names:
  - `widgetViewQGraphicsView`
  - `groupBoxGroupQPushButton`
  - `viewQGraphicsRectItem`, `_2`, `_3`

### Integration role
- Belongs to suite `suite_qgraphicsitemgroup`, test `tst_startingState`.
- Acts as a startup-state/selection-behavior guard:
  - Initial drag: expects Group button disabled.
  - Single-item clicks: still disabled.
  - Multi-item region selections via several drags: expects enabled.
- Helps catch regressions in selection logic or UI enablement wiring between scene selection and button state.

### Risks / fragility
- Coordinate-heavy interactions are sensitive to:
  - window size/DPI/scaling/theme differences,
  - scene layout shifts,
  - platform-specific input timing.
- Repeated `waitForObjectExists(...).enabled` checks can still be timing-sensitive if enablement updates asynchronously.
- No explicit reset between gestures; failures can cascade if earlier selection state diverges.

### Study notes
- Test intent implies business rule: Group action should enable only when grouping is possible (likely multiple eligible items selected).
- To debug failures, inspect `names.js` object bindings first, then verify scene geometry and selection rectangles.
- If stabilizing, consider higher-level selection helpers or explicit state-clearing between drags.

