# Research: sources/desktop/qtbase/tests/squish/qconcatenateproxymodel_testsetup/suite_qconcatenateproxymodel/suite.conf

Source group: `group-017410-d243f1db6eca`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/squish/qconcatenateproxymodel_testsetup/suite_qconcatenateproxymodel/suite.conf`

### Purpose
Defines Squish suite-level metadata for the `qconcatenateproxymodel` UI test suite: target app, scripting language, object map style, wrapper, and which test cases are executed.

### Important symbols / configuration
- `AUT=qconcatenatetablesproxymodel`: Application-under-test binary/name this suite launches.
- `LANGUAGE=JavaScript`: Test scripts are authored/executed in JavaScript.
- `OBJECTMAPSTYLE=script`: Object map is maintained in script style rather than alternate map formats.
- `TEST_CASES=...`: Ordered list of test cases:
  - `tst_startingState`
  - `tst_firstModel_QTreeView_concaTableView`
  - `tst_firstmodel_QTreeView_concaTreeView`
  - `tst_firstModel_QTableView_concaTableView`
  - `tst_firstModel_QTableTree_concaTreeview`
- `VERSION=3`: Suite config format/version marker for Squish.
- `WRAPPERS=Qt`: Uses Squish Qt wrapper APIs for object interaction.

### Dependencies
- Squish runtime with Qt wrapper support.
- A runnable AUT named `qconcatenatetablesproxymodel`.
- Corresponding testcase directories/scripts matching all `TEST_CASES` entries.
- JavaScript-capable Squish test environment.

### Integration role
Acts as the suite entry-point config that drives discovery and execution of this proxy-model test scenario set in CI/local Squish runs. It binds test scripts to the Qt AUT and execution engine.

### Risks / sharp edges
- `AUT` and suite path include different naming (`qconcatenateproxymodel` vs `qconcatenatetablesproxymodel`), which may be intentional but is easy to misconfigure.
- Case/style inconsistencies in testcase names (`firstModel` vs `firstmodel`, `Treeview` vs `TreeView`) can break discovery on case-sensitive filesystems.
- Any missing/renamed testcase script listed in `TEST_CASES` will cause suite failures.

### Study notes
- Validate each listed testcase exists exactly with matching case.
- Confirm whether the AUT name mismatch is historical or accidental.
- If failures occur early, check Squish object map script compatibility and Qt wrapper availability first.

