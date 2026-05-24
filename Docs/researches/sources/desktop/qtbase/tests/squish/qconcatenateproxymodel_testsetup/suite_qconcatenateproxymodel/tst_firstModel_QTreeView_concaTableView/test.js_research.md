# Research: sources/desktop/qtbase/tests/squish/qconcatenateproxymodel_testsetup/suite_qconcatenateproxymodel/tst_firstModel_QTreeView_concaTableView/test.js

Source group: `group-017414-5e60151d08ef`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/squish/qconcatenateproxymodel_testsetup/suite_qconcatenateproxymodel/tst_firstModel_QTreeView_concaTableView/test.js`

**Purpose**
- End-to-end Squish UI test validating that edits made in the first source model (`QTreeView`) are reflected in a concatenated proxy view (`QTableView`).
- Specifically checks propagation of edited values through `qconcatenatetablesproxymodel` into proxy table indices.

**Important symbols / configuration**
- `main()`: single test flow entrypoint.
- `startApplication("qconcatenatetablesproxymodel")`: launches target demo/test app.
- `names.*` object map (from `names.js`): central repository of object names/selectors for widgets and model indices.
- Repeated edit pattern:
  - `doubleClick(waitForObjectItem(..., "First N,0"), ...)`
  - `type(waitForObject(names.firstModelInQTreeViewQExpandingLineEdit[_k]), "<value>")`
- Assertions:
  - `test.compare(waitForObjectExists(names.concatProxyInQTableView00QModelIndex).displayText, "1")`
  - `...10... == "2"`
  - `...20... == "3"`

**Dependencies**
- Squish runtime APIs: `startApplication`, `waitForObjectItem`, `waitForObject`, `waitForObjectExists`, `doubleClick`, `type`, `test.compare`.
- Qt object namespace constants: `Qt.NoModifier`, `Qt.LeftButton`.
- Local selector module: `names.js`.
- External app behavior: editable tree cells and proxy-table synchronization logic in `qconcatenatetablesproxymodel`.

**Integration role**
- Functional/UI-level regression test in QtBase Squish suite for concatenate proxy model behavior.
- Verifies model/view wiring between an editable source model in tree form and flattened/concatenated table projection.

**Risks / fragility**
- Coordinate-based clicks (`x,y`) are brittle against UI/layout/style changes.
- Hard-coded item labels (`"First 0,0"`, etc.) couple test to data seeding and localization.
- Uses multiple distinct line-edit object names (`...LineEdit`, `...LineEdit_2`, etc.), which can break if object naming changes.
- Asserts only first three proxy rows after editing four source rows; partial coverage may miss edge mapping issues.

**Study notes**
- Good specimen for understanding Squish object-map-driven tests in Qt.
- Demonstrates implicit commit-by-focus-change editing sequence (double-click + type, then next cell).
- Useful to compare with sibling tests for other source models/views to infer expected concatenate proxy row ordering and coverage strategy.

