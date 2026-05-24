# Research: sources/desktop/qtbase/tests/squish/qconcatenateproxymodel_testsetup/suite_qconcatenateproxymodel/tst_firstModel_QTableTree_concaTreeview/test.js

Source group: `group-017412-d2f6f4654d53`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/squish/qconcatenateproxymodel_testsetup/suite_qconcatenateproxymodel/tst_firstModel_QTableTree_concaTreeview/test.js`

### Purpose
UI-level Squish test that validates edit propagation from the **first source model table view** into a **concatenating proxy model table view** in the `qconcatenatetablesproxymodel` test app. It edits several cells, then asserts expected text in both source and proxy views.

### Important symbols / configuration
- `main()`: single test entrypoint.
- `startApplication("qconcatenatetablesproxymodel")`: launches target Qt test app.
- `import * as names from 'names.js'`: all object references are centralized in `names.js`.
- Key Squish APIs used:
  - `waitForObject`, `waitForObjectItem`, `waitForObjectExists`
  - `sendEvent("QResizeEvent", ...)`
  - `doubleClick(...)`, `type(...)`
  - `test.compare(...)`
- Edited rows in first model table (`0/0`, `1/0`, `2/0`, `3/0`) with inputs `aaa`, `bbb`, `ccc`, `ddd`.
- Assertions expect:
  - Source model rows 0–2 updated; row 3 remains `"First 3,0"`.
  - Proxy model mirrors same outcomes for rows 0–3.

### Dependencies
- Squish JavaScript runtime and Qt object map.
- `names.js` for symbolic object names.
- Runtime availability of the `qconcatenatetablesproxymodel` application and its widget/object hierarchy.

### Integration role
Part of `suite_qconcatenateproxymodel`; this case specifically checks behavior when interacting with the “first model” table/tree setup and verifies concatenated proxy display consistency after user edits.

### Risks / fragility
- Hardcoded click coordinates and resize geometry can be brittle across DPI/platform/theme differences.
- Strong dependence on object names and generated editor object variants (`QExpandingLineEdit`, `_2`, `_3`, `_4`).
- Test implicitly assumes row 3 edit does not persist (`"ddd"` typed but expected unchanged), which may fail if edit-commit behavior changes.

### Study notes
- This script exercises **interactive edit flow** rather than direct model API calls.
- The final assertions encode expected commit semantics; use them to infer where proxy/source synchronization is intended vs. blocked.
- If failures occur, inspect delegate/editor commit timing and focus handling between double-click edits.

