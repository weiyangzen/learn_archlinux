# Research: sources/desktop/qtbase/tests/squish/qgraphicsitemgroup_testsetup/suite_qgraphicsitemgroup/tst_ungroup/test.js

Source group: `group-017427-a6a9da5454bc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/squish/qgraphicsitemgroup_testsetup/suite_qgraphicsitemgroup/tst_ungroup/test.js`

**Purpose**
- End-to-end Squish GUI test validating `Ungroup` button enable/disable behavior in the `qgraphicsitemgroup` example app.
- Confirms state transitions across manual selection, grouping, ungrouping, and color-based selection changes.

**Important symbols / configuration**
- `main()`: single test flow entrypoint.
- `startApplication("qgraphicsitemgroup")`: launches target AUT.
- Imported object map: `import * as names from 'names.js';`
- Key UI targets:
  - `names.groupBox2UngroupQPushButton`
  - `names.groupBoxGroupQPushButton`
  - `names.widgetViewQGraphicsView`
  - Color radio buttons: `Blue`, `Red`, `Yellow`, `Green` identifiers under `groupBox2...`
- Assertions use `test.compare(<button>.enabled, <expected>)` repeatedly as oracle.

**Dependencies**
- Squish runtime APIs: `startApplication`, `waitForObjectExists`, `waitForObject`, `mouseDrag`, `clickButton`, `test.compare`, `Qt.LeftButton`.
- External selector definitions in `names.js`.
- Functional behavior of the `qgraphicsitemgroup` demo UI (selection/grouping logic).

**Integration role**
- Part of QtBase Squish suite (`suite_qgraphicsitemgroup`), specifically `tst_ungroup`.
- Serves as regression coverage for interactive grouping semantics reflected in UI control enablement.
- Validates user-facing command availability rather than internal model state directly.

**Risks / fragility**
- Hard-coded drag coordinates (`220,80 -> 357,315`) are resolution/layout sensitive and may cause flaky selection.
- Heavy reliance on `enabled` flag only; does not verify scene/item structure after ungroup.
- Sequential stateful test with no explicit reset in-function; failures early can cascade.
- Timing sensitivity partially mitigated by `waitForObject*`, but no explicit waits for scene updates between some actions.

**Study notes**
- Expected logic inferred from checks:
  - `Ungroup` disabled initially and when no valid grouped selection exists.
  - Enabled after grouping or selecting grouped items (via certain color selections).
  - Disabled again immediately after ungroup.
- Useful companion reading for deeper understanding: `names.js` object map and neighboring tests in same suite to compare expected selection semantics per color.

