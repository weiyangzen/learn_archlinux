# Research: sources/desktop/qtbase/src/widgets/doc/snippets/qlistview-dnd/mainwindow.cpp

Source group: `group-014795-2784cde1d487`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/widgets/doc/snippets/qlistview-dnd/main.cpp`
- **Purpose**: Minimal Qt app entrypoint for the drag-and-drop `QListView` snippet demo.
- **Important symbols/config**:
  - `QApplication app(argc, argv)` initializes GUI runtime/event loop.
  - `MainWindow *window = new MainWindow; window->show();` creates and displays the demo window.
  - `return app.exec();` starts Qt event processing.
- **Dependencies**:
  - `<QtWidgets>` umbrella include.
  - Local header `../include/mainwindow.h`.
- **Integration role**: Bootstraps the snippet application and hands control to `MainWindow` setup.
- **Risks**:
  - Uses heap allocation for `MainWindow` without explicit delete; acceptable in app-lifetime context but not ideal style for strict ownership clarity.
- **Study notes**:
  - This file is intentionally tiny; all DnD behavior is implemented in `mainwindow.cpp` + `model.cpp`.

### `sources/desktop/qtbase/src/widgets/doc/snippets/qlistview-dnd/mainwindow.cpp`
- **Purpose**: Builds the UI shell and wires `QListView` DnD behavior with a custom model.
- **Important symbols/config**:
  - Menu setup: `QMenu`, `QAction` with `Ctrl+Q`, connected to `QWidget::close`.
  - `QListView` DnD-related config:
    - `setSelectionMode(QAbstractItemView::ExtendedSelection)`
    - `setDragEnabled(true)`
    - `setAcceptDrops(true)`
    - `setDropIndicatorShown(true)`
  - `setupListItems()` seeds initial tree names into `DragDropListModel`.
- **Dependencies**:
  - `<QtWidgets>`, `../include/mainwindow.h`, `"model.h"`.
  - Assumes `MainWindow` exposes `listView` member and inherits a class with `menuBar()/setCentralWidget()` (likely `QMainWindow`).
- **Integration role**: Connects presentation (`QListView`) and data/model logic (`DragDropListModel`), making the snippet runnable and demonstrative.
- **Risks**:
  - DnD mode is not explicitly set (relies on defaults + model capabilities).
  - Raw pointer member assignment (`this->listView = listView`) depends on Qt parent ownership for lifecycle safety.
- **Study notes**:
  - Good reference for view-side enabling of DnD; model-side serialization/acceptance rules are in `model.cpp`.

### `sources/desktop/qtbase/src/widgets/doc/snippets/qlistview-dnd/model.cpp`
- **Purpose**: Implements a `QStringListModel` subclass with custom MIME-based drag/drop serialization and insertion logic.
- **Important symbols/config**:
  - MIME type contract: `"application/vnd.text.list"` used consistently in `canDropMimeData`, `mimeData`, and `mimeTypes`.
  - `canDropMimeData(...)`: accepts only custom MIME and `column <= 0`.
  - `dropMimeData(...)`:
    - Handles `Qt::IgnoreAction` as no-op success.
    - Computes insertion row from `row`, then `parent.row()`, else append (`rowCount()`).
    - Deserializes strings via `QDataStream` from `QByteArray`.
    - Inserts rows then sets text one-by-one.
  - `flags(...)`: enables drag+drop on valid indexes; drop-only on invalid/root area.
  - `supportedDropActions()`: `Qt::CopyAction | Qt::MoveAction`.
- **Dependencies**:
  - `<QtWidgets>`, `"model.h"`.
  - Qt model/view APIs: `QMimeData`, `QDataStream`, `QModelIndex`, `QStringListModel`.
- **Integration role**: Core behavior layer for inter-item or inter-view DnD using a custom transferable payload format.
- **Risks**:
  - No deduplication/filtering; dropped data is always inserted as-is.
  - Trusts MIME payload structure; malformed stream may yield partial imports.
  - Column restriction (`column > 0` reject) is fine for single-column list but hardcoded.
- **Study notes**:
  - Snippet markers (`//! [n]`) indicate documentation extraction points; logic is pedagogical and intentionally explicit.

### `sources/desktop/qtbase/src/widgets/doc/snippets/qlistview-dnd/model.h`
- **Purpose**: Declares `DragDropListModel` interface for custom DnD behavior atop `QStringListModel`.
- **Important symbols/config**:
  - `Q_OBJECT` for Qt meta-object features.
  - Overridden virtuals defining DnD contract:
    - `flags`
    - `canDropMimeData`
    - `dropMimeData`
    - `mimeData`
    - `mimeTypes`
    - `supportedDropActions`
- **Dependencies**:
  - `<QObject>`, `<QStringListModel>`.
  - Forward/indirect reliance on Qt types (`QMimeData`, `QModelIndexList`, `Qt::DropActions`).
- **Integration role**: Public API boundary consumed by `MainWindow` and required for Qt model/view polymorphism.
- **Risks**:
  - Header itself is straightforward; behavior correctness depends entirely on `.cpp` implementation consistency with MIME/type expectations.
- **Study notes**:
  - This is a compact example of the minimum override surface needed to customize list model DnD in Qt.

