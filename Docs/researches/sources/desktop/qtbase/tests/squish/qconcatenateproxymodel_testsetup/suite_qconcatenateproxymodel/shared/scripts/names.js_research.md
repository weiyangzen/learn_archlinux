# Research: sources/desktop/qtbase/tests/squish/qconcatenateproxymodel_testsetup/suite_qconcatenateproxymodel/shared/scripts/names.js

Source group: `group-017411-f529f84cc7e6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/squish/qconcatenateproxymodel_testsetup/suite_qconcatenateproxymodel/shared/scripts/names.js`

- **Purpose**
  - Central Squish object map for the `qconcatenateproxymodel` test setup.
  - Exports stable lookup objects (`export var ...`) for views, model indexes, and in-place editors used by GUI test scripts.

- **Important Symbols / Configuration**
  - View roots:
    - `firstModelInQTreeViewQTreeView`, `firstModelInQTableViewQTableView`
    - `concatProxyInQTreeViewQTreeView`, `concatProxyInQTableViewQTableView`
  - Cell/index objects:
    - `...QModelIndex` entries keyed by `row`/`column` (table) or `text`/`column` (tree), always scoped by `container`.
    - “First …” and “Second …” naming reflects source models merged in the concatenate proxy view.
  - Editor widgets:
    - `...QExpandingLineEdit` variants with `rowIndex`, `columnIndex`, `unnamed`, `visible` for edit-state targeting.
  - Matching strategy fields used throughout: `type`, `windowTitle`, `visible`, `unnamed`, `container`, `row`, `column`, `text`.

- **Dependencies**
  - Imports `RegularExpression` and `Wildcard` from `objectmaphelper.js`; in this snippet they are not referenced directly.
  - Depends on Squish/Qt object-property matching semantics for `QTreeView`, `QTableView`, `QModelIndex`, and `QExpandingLineEdit`.

- **Integration Role**
  - Shared locator layer for suite scripts under `suite_qconcatenateproxymodel`.
  - Decouples test steps from raw selector literals, enabling reuse across test cases for first-model vs concat-proxy verification in both tree and table presentations.

- **Risks**
  - High brittleness to UI text/title changes (`windowTitle`, `"First x,y"`, `"Second x,y"`).
  - Index hard-coding assumes fixed dataset shape (specific row/column counts).
  - `unnamed: 1` selectors can become ambiguous if widget composition changes.
  - Imported but apparently unused helpers may indicate stale generator output or partial migration.

- **Study Notes**
  - The file appears generated/maintained as an object-map artifact rather than handwritten logic.
  - Naming pattern encodes scenario + widget + coordinates, useful for tracing expected proxy ordering quickly.
  - Presence of both display index locators and editor locators suggests tests cover read and edit flows, not just rendering.

