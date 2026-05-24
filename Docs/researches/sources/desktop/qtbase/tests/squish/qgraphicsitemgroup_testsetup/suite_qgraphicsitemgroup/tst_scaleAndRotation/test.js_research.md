# Research: sources/desktop/qtbase/tests/squish/qgraphicsitemgroup_testsetup/suite_qgraphicsitemgroup/tst_scaleAndRotation/test.js

Source group: `group-017425-95a7dbfe7513`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/squish/qgraphicsitemgroup_testsetup/suite_qgraphicsitemgroup/tst_scaleAndRotation/test.js`

**Purpose**
- Defines a Squish GUI test flow for the `qgraphicsitemgroup` sample/app, focused on item selection, grouping, transform interaction (scale/rotation controls), regrouping, and dismantling.

**Important symbols / configuration**
- `main()`: single test entrypoint executed by Squish.
- `import * as names from 'names.js';`: object map indirection for UI selectors.
- `startApplication("qgraphicsitemgroup")`: hardcoded AUT name; test assumes this executable is available in test environment.
- Repeated `scrollTo(waitForObject(names.groupBox2ScaleItemQSlider), 30)`: drives slider state to a specific value before color-item clicks.
- `clickButton(...)` calls on `Red`, `Green`, `Yellow` radio buttons: likely selecting/creating distinct items to later group.
- `mouseDrag(..., Qt.LeftButton)` on `widgetViewQGraphicsView`: coordinate-based scene interaction for selection/manipulation.
- Group lifecycle controls:
  - `groupBoxGroupQPushButton` clicked twice (group action before and after rotation/drag phase).
  - `groupBoxDismantleQPushButton` clicked at end (cleanup/un-group).

**Dependencies**
- Squish runtime API: `startApplication`, `waitForObject`, `clickButton`, `scrollTo`, `mouseDrag`, `Qt.LeftButton`.
- Local selector catalog: `names.js` must expose all referenced object names.
- Qt test target UI structure must match expected object names and widget behavior.

**Integration role**
- Part of QtBase Squish suite `suite_qgraphicsitemgroup`, likely validating interactive graphics-item-group behavior in a real UI path.
- Acts as an end-to-end regression guard for grouping and transform-related interactions in the demo/test app, complementing lower-level unit tests.

**Risks / fragility**
- Heavy reliance on absolute drag coordinates (`577,4 -> -302,226`, etc.) can break with DPI scaling, window size, platform theme differences, or rendering timing.
- No explicit verification/assertion of postconditions; test currently performs actions but does not visibly check resulting state in this file.
- Repeated fixed slider value (`30`) may mask edge-case behavior and assumes slider range semantics remain stable.
- Timing sensitivity: only `waitForObject` is used; no waits for scene updates/animations after drags or grouping operations.

**Study notes**
- Cross-check `names.js` to confirm selector robustness (object names vs. dynamic properties).
- Inspect sibling tests in the same suite to see expected validation pattern (image compare, property checks, or object-count checks).
- If maintaining this test, consider replacing raw coordinates with object/scene-item targeted interactions and adding explicit assertions for group existence, rotation angle, and dismantle result.

