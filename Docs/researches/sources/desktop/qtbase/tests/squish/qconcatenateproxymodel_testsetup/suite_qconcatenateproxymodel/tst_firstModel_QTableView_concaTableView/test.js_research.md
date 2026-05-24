# Research: sources/desktop/qtbase/tests/squish/qconcatenateproxymodel_testsetup/suite_qconcatenateproxymodel/tst_firstModel_QTableView_concaTableView/test.js

Source group: `group-017413-b3b44a437842`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/squish/qconcatenateproxymodel_testsetup/suite_qconcatenateproxymodel/tst_firstModel_QTableView_concaTableView/test.js`

**Purpose**
- Squish GUI test validating edit propagation from the first source model’s `QTableView` into a concatenated proxy table view (likely `QConcatenateTablesProxyModel` behavior in the sample app).

**Important symbols / configuration**
- `main()` is the full test flow entrypoint.
- `startApplication("qconcatenatetablesproxymodel")` hard-codes the AUT name.
- `import * as names from 'names.js'` centralizes object map identifiers (`waitForObject`, `waitForObjectItem`, model-index objects).
- Interaction pattern:
  - Opens editors via `doubleClick(...)` on rows `0/0`, `1/0`, `2/0`, `3/0`.
  - Types `"x"`, `"y"`, `"z"`, `"zz"` into expanding line edits.
- Assertions:
  - Source view checks rows `(0,0)`, `(1,0)`, `(2,0)` changed.
  - Row `(3,0)` expected unchanged as `"First 3,0"` despite typing `"zz"`.
  - Proxy view checks first three rows reflect `"x"`, `"y"`, `"z"`.

**Dependencies**
- Squish runtime APIs: `startApplication`, `sendEvent`, `waitForObject*`, `doubleClick`, `type`, `test.compare`.
- Qt object names and index objects defined externally in `names.js`.
- Test application binary/project target: `qconcatenatetablesproxymodel`.

**Integration role**
- Acts as an end-to-end UI-level regression check for source-to-proxy synchronization and editability boundaries in concatenated table models.
- Complements lower-level unit tests by validating actual widget/editor interactions.

**Risks / fragility**
- Heavy reliance on recorded coordinates and specific object aliases can break with UI layout/theme/platform changes.
- Assumes deterministic initial table contents (e.g., `"First 3,0"`).
- No explicit waits for model update beyond object existence; potential flakiness on slow CI.
- The row-3 edit attempt implicitly tests non-editability/failed commit, but intent is not documented in-code.

**Study notes**
- Inspect `names.js` to map each symbolic object to actual widget hierarchy and model index paths.
- Compare with sibling tests for second/other source models to confirm expected concatenation row mapping.
- If failures occur intermittently, prioritize replacing coordinate-sensitive actions with more semantic item targeting and stronger synchronization points.

