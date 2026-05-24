# Research: sources/desktop/qtbase/tests/squish/qlayout_testsetup/suite_qlayout/tst_HBoxLayout/test.js

Source group: `group-017433-d57b8f50f8b1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/squish/qlayout_testsetup/suite_qlayout/tst_HBoxLayout/test.js`

### Purpose
UI regression test for `QHBoxLayout` behavior in the `qlayout` test app: verifies that six widgets appear in strictly increasing horizontal (`x`) order, which is the expected left-to-right layout result.

### Important symbols / configuration
- `main()`: Squish entry point for the test case.
- `startApplication("qlayout")`: launches target AUT (`qlayout`).
- Imported object map: `import * as names from 'names.js';`
  - Uses symbolic object names such as `names.o123QLineEdit_2`, `names.qComboBox`, etc.
- `waitForObjectExists(...).geometry.x`: captures each widget’s x-coordinate.
- Assertions:
  - `test.compare((first < second), true)` ... through `fifth < sixth`.
  - Enforces strict monotonic increase across six controls.

### Dependencies
- Squish runtime APIs: `startApplication`, `waitForObjectExists`, `test.compare`.
- `names.js` object repository for widget locators.
- `qlayout` executable/test application with expected widget set.

### Integration role
Part of `suite_qlayout` (`tst_HBoxLayout`) in QtBase Squish UI tests. It validates visual/positional layout semantics rather than business logic, helping catch regressions in widget ordering, layout direction assumptions, or spacing/placement changes.

### Risks / fragility
- Hard dependency on object names in `names.js`; renames break test.
- Only checks ordering, not spacing/alignment/margins/overlap.
- Strict `<` can fail if two widgets share same `x` due to style/platform/layout changes.
- No explicit handling for RTL locales; expected ordering may differ if layout direction changes.

### Study notes
- Good minimal sentinel for horizontal ordering regressions.
- If extending coverage, consider asserting widths/gaps/non-overlap and layout direction preconditions.
- Review companion tests in `suite_qlayout` for vertical layout and edge cases (stretch factors, RTL, style differences).

