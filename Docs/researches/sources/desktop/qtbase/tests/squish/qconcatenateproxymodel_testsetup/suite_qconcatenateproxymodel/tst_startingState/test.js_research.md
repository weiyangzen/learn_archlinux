# Research: sources/desktop/qtbase/tests/squish/qconcatenateproxymodel_testsetup/suite_qconcatenateproxymodel/tst_startingState/test.js

Source group: `group-017416-067e34d6dc66`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/squish/qconcatenateproxymodel_testsetup/suite_qconcatenateproxymodel/tst_startingState/test.js`

**Purpose**
- Squish GUI regression test that verifies the **initial visible data state** of a Qt test app (`qconcatenatetablesproxymodel`).
- Confirms that concatenated proxy output and source-model views show expected cell text immediately after startup.

**Important symbols / configuration**
- `main()`: single test entrypoint.
- `startApplication("qconcatenatetablesproxymodel")`: launches target app under test.
- `import * as names from 'names.js';`: central object-map dependency for widget/model-index selectors.
- Repeated `test.compare(waitForObjectExists(<symbol>).text, "<expected>")` assertions:
  - `concatProxyInQTableView*` and `concatProxyInQTreeView*`: validate concatenated proxy rows (first model rows followed by second model rows).
  - `firstModelInQTableView*` and `firstModelInQTreeView*`: validate baseline source model content.

**Dependencies**
- Squish runtime APIs: `startApplication`, `waitForObjectExists`, `test.compare`.
- `names.js` must export all referenced symbolic object names.
- Test fixture app must present deterministic strings like `"First r,c"` / `"Second r,c"`.

**Integration role**
- Acts as a **baseline-state guard** in the `suite_qconcatenateproxymodel` suite.
- Likely intended to fail fast if model wiring, proxy concatenation order, or view population changes.

**Risks / fragility**
- Highly brittle to UI text, localization, object-name, or row-order changes.
- Large manual assertion block is maintenance-heavy and error-prone.
- Focuses only on startup snapshot; does not validate dynamic updates, insert/remove propagation, or edge cases.

**Study notes**
- The expected data pattern reveals intended concatenation semantics: all `First` rows precede `Second` rows in proxy views.
- Table/tree checks imply parity requirements across multiple view types.
- Refactor opportunity: drive assertions via loops/data tables for readability and lower maintenance cost.

