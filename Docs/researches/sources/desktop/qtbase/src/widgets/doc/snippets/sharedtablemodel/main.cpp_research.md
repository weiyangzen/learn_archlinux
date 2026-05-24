# Research: sources/desktop/qtbase/src/widgets/doc/snippets/sharedtablemodel/main.cpp

Source group: `group-014812-b16fdd6b1db8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/widgets/doc/snippets/sharedtablemodel/main.cpp`

**Purpose**
- Demonstrates Qt’s model/view sharing pattern: one `QAbstractItemModel` instance (`TableModel`) bound to multiple `QTableView`s.
- Also demonstrates shared selection state across views via one `QItemSelectionModel`.

**Important symbols / configuration**
- `QApplication app(argc, argv);`: GUI event-loop root.
- `TableModel *model = new TableModel(4, 2, &app);`: 4x2 model, parented to `app` for lifetime management.
- `firstTableView->setModel(model);` / `secondTableView->setModel(model);`: core shared-model setup.
- `firstTableView->horizontalHeader()->setModel(model);`: header model explicitly set from same model.
- Nested `for` loops + `model->setData(...)`: initializes each cell text as `"(row, column)"`.
- `secondTableView->setSelectionModel(firstTableView->selectionModel());`: both views share one selection model, so selection stays synchronized.
- `app.exec()`: starts UI loop.

**Dependencies**
- Qt Widgets classes: `QApplication`, `QTableView`, `QHeaderView`, `QItemSelectionModel`.
- Local snippet dependency: `../common-table-model/model.h` (custom `TableModel` implementation not shown here).
- Implicit reliance on Qt’s model/view signaling (`dataChanged`, selection updates).

**Integration role**
- Documentation snippet in `qtbase` widgets docs; serves as a minimal teaching example rather than production architecture.
- Pairs with `common-table-model` snippet code to show reusable model behavior across multiple views.

**Risks / caveats**
- Views are heap-allocated without explicit parent; acceptable for short-lived demo, but non-ideal in production (ownership ambiguity/leak risk if app lifecycle differs).
- Shared selection model ties selection lifetime/behavior to the first view’s selection model; deleting/replacing it can impact the second view unexpectedly.
- Hardcoded dimensions (`4`, `2`) and inline data population are demo-only patterns.

**Study notes**
- Key concept: data model sharing and selection model sharing are separate choices; you can share one without the other.
- Good follow-up: compare behavior when each table keeps its own selection model, and inspect how edits in one view propagate to the other through model signals.

