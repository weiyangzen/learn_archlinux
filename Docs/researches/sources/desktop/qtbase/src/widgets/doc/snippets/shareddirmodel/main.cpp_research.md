# Research: sources/desktop/qtbase/src/widgets/doc/snippets/shareddirmodel/main.cpp

Source group: `group-014811-3e519a9a0542`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/widgets/doc/snippets/shareddirmodel/main.cpp`

**Purpose**
- Demonstrates one `QFileSystemModel` displayed simultaneously in two views (`QTreeView` and `QListView`) with a **shared** `QItemSelectionModel` so selection stays synchronized.

**Important symbols / configuration**
- `QApplication app(argc, argv);`: required GUI app bootstrap.
- `QSplitter *splitter = new QSplitter;`: container hosting both views side by side.
- `QFileSystemModel *model = new QFileSystemModel;`
- `model->setRootPath(QDir::currentPath());`: initializes filesystem model at current working directory.
- `tree->setModel(model);` and `list->setModel(model);`: both views bind to same model.
- `setRootIndex(model->index(QDir::currentPath()));`: both views scoped to same directory root.
- `QItemSelectionModel *selection = new QItemSelectionModel(model);`
- `tree->setSelectionModel(selection);` / `list->setSelectionModel(selection);`: shared selection state across views.
- `//! [n]` markers: documentation snippet anchors for Qt docs extraction.

**Dependencies**
- Qt GUI/widgets stack via `#include <QtGui>` and `#include <QtWidgets>`.
- Classes used: `QApplication`, `QSplitter`, `QFileSystemModel`, `QTreeView`, `QListView`, `QItemSelectionModel`, `QDir`.

**Integration role**
- Serves as a documentation sample in QtBase (`doc/snippets`) to teach model/view + shared-selection patterns, not production app structure.

**Risks / caveats**
- Raw `new` usage without explicit cleanup is acceptable for short-lived sample code, but not ideal style for larger apps.
- `QItemSelectionModel(model)` sets model, not explicit QObject parent; lifetime management relies on process/app shutdown in this example.
- Rooting to `QDir::currentPath()` makes behavior environment-dependent (cwd permissions/content).

**Study notes**
- Core pattern: one model, many views, one shared selection model.
- `setRootPath()` + `setRootIndex()` is the key pair for filesystem scoping in `QFileSystemModel` views.
- Useful reference when implementing synchronized multi-pane file browsers.

