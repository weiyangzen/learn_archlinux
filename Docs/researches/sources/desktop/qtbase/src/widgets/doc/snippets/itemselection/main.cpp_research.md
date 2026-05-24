# Research: sources/desktop/qtbase/src/widgets/doc/snippets/itemselection/main.cpp

Source group: `group-014790-96afcbc2e3bc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/src/widgets/doc/snippets/itemselection/main.cpp`

**Purpose**
- Demonstrates direct programmatic selection on a Qt item model via `QItemSelectionModel`, using a `QTableView` as visual output.
- Serves as a documentation snippet for selection ranges and selection flags (`Select`, `Toggle`, `Rows`, `Columns`).

**Important symbols / configuration**
- `TableModel(8, 4, &app)`: sample model with 8 rows and 4 columns (from `../common-table-model/model.h`).
- `QTableView` + `setModel(model)`: binds view to model and creates the selection model.
- `QItemSelectionModel *selectionModel = table->selectionModel()`: central object for applying selections.
- Range creation:
  - `QModelIndex topLeft/bottomRight = model->index(row, col, QModelIndex())`
  - `QItemSelection selection(topLeft, bottomRight)` or `selection.select(topLeft, bottomRight)`
- Selection operations shown:
  - `Select` on rectangular block `(0,0) -> (5,2)`
  - `Toggle` on block `(2,1) -> (7,3)`
  - `Select | Columns` using `(0,1) -> (0,2)` to select full columns 1–2
  - `Select | Rows` using `(0,0) -> (1,0)` to select full rows 0–1

**Dependencies**
- Qt Widgets / Model-View classes:
  - `QApplication`, `QTableView`
  - `QItemSelection`, `QItemSelectionModel`
  - `QModelIndex` via model API
- Local example dependency: `../common-table-model/model.h` (`TableModel`).

**Integration role**
- Documentation/example code in QtBase snippets, intended for learning API behavior rather than production architecture.
- Illustrates how selection state is manipulated independently of user interaction and reflected in the view.

**Risks / caveats**
- Selection behavior is order-dependent: later `select()` calls modify existing state (`Toggle` can unset previously selected cells).
- `Rows`/`Columns` flags expand a small index range to full row/column selection, which can surprise readers expecting only a cell range.
- `QTableView *table = new QTableView(0)` has no explicit parent and is not manually deleted; acceptable for short-lived snippet, but not ideal lifecycle style for production examples.

**Study notes**
- Key concept: `QItemSelection` represents ranges; `QItemSelectionModel` applies them with semantic flags.
- Compare effects of `Select` vs `Toggle` by tracing overlapping regions between first and second blocks.
- For full-row/full-column selection, focus on the flag combination more than the apparent single-row/single-column index range used to define it.

