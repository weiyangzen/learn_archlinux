# Research: sources/desktop/qtbase/src/widgets/doc/snippets/qlistwidget-dnd/mainwindow.cpp

Source group: `group-014796-84255bb7f350`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/widgets/doc/snippets/qlistwidget-dnd/main.cpp`

- **Purpose**: Minimal Qt Widgets app entry point for the `qlistwidget-dnd` snippet example. It boots the event loop and shows `MainWindow`.
- **Important symbols/configuration**:
  - `QApplication app(argc, argv);` initializes GUI application state.
  - `MainWindow *window = new MainWindow;` creates top-level UI window.
  - `window->show();` displays the window.
  - `return app.exec();` starts the Qt event loop.
- **Dependencies**:
  - Qt GUI stack via `<QtGui>` and transitive widgets usage from `MainWindow`.
  - Local header `../include/mainwindow.h`.
- **Integration role**: Acts as launcher wiring for the snippet demo; all drag/drop behavior lives in `MainWindow`.
- **Risks / caveats**:
  - Heap allocation of `MainWindow` without explicit delete is acceptable in this app-lifetime pattern, but worth noting for non-demo code style consistency.
  - Uses broad module include (`<QtGui>`) rather than narrow includes; fine for snippets, less ideal for strict compile hygiene.
- **Study notes**:
  - This file is intentionally tiny; use it to understand lifecycle boundaries: construction, show, event loop.
  - Behavior-specific research should focus on `mainwindow.cpp`.

### `sources/desktop/qtbase/src/widgets/doc/snippets/qlistwidget-dnd/mainwindow.cpp`

- **Purpose**: Demonstrates in-place drag-and-drop reordering in `QListWidget` (`InternalMove`) and basic window/menu setup.
- **Important symbols/configuration**:
  - `QListWidget` setup:
    - `setSelectionMode(QAbstractItemView::SingleSelection)`
    - `setDragEnabled(true)`
    - `viewport()->setAcceptDrops(true)`
    - `setDropIndicatorShown(true)`
    - `setDragDropMode(QAbstractItemView::InternalMove)` (core DnD behavior)
  - Doc snippet anchors `//! [0]` and `//! [1]` mark extractable documentation regions.
  - `connect(quitAction, &QAction::triggered, this, &QWidget::close);` wires menu exit action.
  - `setupListItems()` seeds sample tree names as `QListWidgetItem`s.
- **Dependencies**:
  - Qt Widgets umbrella include `<QtWidgets>`.
  - `MainWindow` declaration from `../include/mainwindow.h` (not shown here; must provide `listWidget` member and `setupListItems()`).
  - Uses `QMainWindow` APIs (`menuBar()`, `setCentralWidget()`, `setWindowTitle()`), implying inheritance in header.
- **Integration role**:
  - This is the core example logic for the `qlistwidget-dnd` docs snippet in `qtbase`.
  - Provides a self-contained UX showing drag reorder within one list, not cross-widget transfer.
- **Risks / caveats**:
  - `SingleSelection` limits multi-item drag; intentional for simplicity, but may be misunderstood as DnD limitation.
  - `InternalMove` only supports reordering within same widget; no external MIME/data handling shown.
  - `QListWidgetItem *item;` is repeatedly reassigned and unused after assignment; harmless but stylistically noisy.
- **Study notes**:
  - Key learning is interplay between generic DnD flags and the decisive `InternalMove` mode.
  - Compare with examples using `QListView` + custom model to study scalable/model-driven DnD patterns beyond item-based convenience API.

