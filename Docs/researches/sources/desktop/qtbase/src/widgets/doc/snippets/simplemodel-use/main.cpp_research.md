# Research: sources/desktop/qtbase/src/widgets/doc/snippets/simplemodel-use/main.cpp

Source group: `group-014813-9a909b82907f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/widgets/doc/snippets/simplemodel-use/main.cpp`

### Purpose
Demonstrates Qt’s index-based model access using `QFileSystemModel`: load the current directory, iterate child rows, extract display text, and render each item name as a `QLabel` in a simple widget layout.

### Important symbols / configuration
- `QApplication app(argc, argv);`: GUI app bootstrap.
- `QFileSystemModel *model`: filesystem-backed item model.
- `QObject::connect(model, &QFileSystemModel::directoryLoaded, onDirectoryLoaded);`: async hook; waits for model population.
- `model->setRootPath(QDir::currentPath());`: triggers loading of current working directory.
- Lambda `onDirectoryLoaded`:
  - `parentIndex = model->index(directory)`
  - `numRows = model->rowCount(parentIndex)`
  - Per row: `model->index(row, 0, parentIndex)` + `model->data(index, Qt::DisplayRole).toString()`
  - Creates UI labels dynamically and adds to `QVBoxLayout`.

### Dependencies
- Qt Widgets: `QWidget`, `QLabel`, `QVBoxLayout`, `QApplication`.
- Qt Model/View core: `QFileSystemModel`, `QModelIndex`, `Qt::DisplayRole`.
- Qt Core utilities: `QDir`, `QString`.
- Signal/slot + lambda capture semantics.

### Integration role
This is a documentation snippet, not production app logic. It teaches how to consume an existing model (filesystem model) without a view (`QTreeView`/`QListView`), by manually pulling data from indexes and projecting it into custom widgets.

### Risks / limitations
- No parent ownership for `model` (`new QFileSystemModel` without parent) can leak in strict lifecycle terms; acceptable for short-lived snippet.
- UI growth is unbounded for large directories (one `QLabel` per entry).
- No filtering/sorting or error-state handling.
- Uses only column `0` and `DisplayRole`; other metadata ignored.
- Async load timing handled via signal, but no duplicate-load guard if root path changes.

### Study notes
- Key model pattern: `index(...) -> data(index, role)`.
- `directoryLoaded` is essential for `QFileSystemModel` readiness.
- Good minimal example of model usage decoupled from Qt item views.
- Useful contrast exercise: replace labels with a proper `QListView` bound directly to the same model.

