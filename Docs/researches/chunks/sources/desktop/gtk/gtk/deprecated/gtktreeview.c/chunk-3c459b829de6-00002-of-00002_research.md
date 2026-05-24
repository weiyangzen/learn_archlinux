## `sources/desktop/gtk/gtk/deprecated/gtktreeview.c` (chunk `262144-485871`)

### Purpose in this chunk
Implements most of `GtkTreeView` runtime behavior: keyboard focus/cursor navigation, model-change synchronization, expand/collapse, scrolling/coordinate transforms, row/column DnD, interactive search UI, inline editing hooks, and tooltip helpers.  
This is the core “controller” layer between `GtkTreeModel` data and rendered tree UI state.

### Important symbols and configuration
- Internal state: `GtkTreeViewPrivate *priv` fields such as `columns`, `focus_column`, `cursor_tree/node`, `tree`, `hadjustment/vadjustment`, `headers_visible`, `show_expanders`, `search_*`, `reorderable`, `rubber_banding_enable`.
- Internal tree structure: `GtkTreeRBTree` / `GtkTreeRBNode` and flags:
  - `GTK_TREE_RBNODE_IS_PARENT`
  - `GTK_TREE_RBNODE_IS_SELECTED`
  - `GTK_TREE_RBNODE_INVALID`
  - `GTK_TREE_RBNODE_DESCENDANTS_INVALID`
- Cursor/selection paths:
  - `_gtk_tree_view_find_node()`
  - `_gtk_tree_path_new_from_rbtree()`
  - `gtk_tree_view_real_set_cursor()`
- Model callbacks:
  - `gtk_tree_view_row_changed/inserted/deleted/rows_reordered/row_has_child_toggled`
- Search config:
  - `enable-search`, `search-column`, `search_equal_func`, custom search entry vs popover entry.
- DnD config:
  - `reorderable`, `gtk_tree_view_enable_model_drag_source/dest`, drag-dest row APIs.
- Many public APIs here are marked deprecated in GTK 4.10 (favor `GtkListView`/`GtkColumnView`).

### Dependencies
- GTK/GDK primitives: `GtkWidget`, `GtkTreeModel`, `GtkTreeSelection`, `GtkTreeViewColumn`, `GtkCellArea`, `GtkCellRenderer`, `GtkAdjustment`, `GtkPopover`, `GtkEventController`, `GtkGesture`, `GtkDropTargetAsync`, `GtkSnapshot`.
- GLib/GObject: signals, `GList`, `GValue`, `g_return_*`, reference counting, timeout sources.
- Internal helpers from other parts of file/module: editing lifecycle, prelight updates, size validation, scroll-sync/presize handlers, separator checks.

### Integration role
- Converts model signals into incremental view updates (node height invalidation, autosize dirty marking, cursor relocation after deletes).
- Maintains consistency between keyboard focus, header button focus, cell focus, selection, and cursor path.
- Bridges tree coordinates, bin-window coords, and widget coords for hit-testing, scrolling, tooltip targeting, and DnD drop placement.
- Handles expansion state as RB-subtrees (`node->children`) and emits expansion/collapse signals.

### Risks and tricky behavior
- Reentrancy/state invalidation: selection/model callbacks can invalidate cursor node pointers; code frequently re-finds nodes after callbacks.
- `_gtk_tree_view_find_node()` return contract is non-obvious (`TRUE` means “ran out of tree before full path”).
- Editing teardown is explicitly marked fragile (“very evil” comment): `gtk_tree_view_stop_editing()` must avoid recursive stop paths.
- Search traversal is full-tree iterative walk; potentially expensive on large models.
- Many paths depend on realized/mapped state and deferred handlers (`install_presize_handler`, delayed scroll-to-path), so ordering bugs are possible.
- RTL branches affect header/cell navigation and expander geometry; easy area for regressions.
- Deprecated codepath still broad and complex, making maintenance high-risk.

### Study notes
- Track lifecycle pivots first: `set_model` -> RB tree build -> model callbacks -> cursor/selection sync.
- Understand node/path conversions (`_gtk_tree_view_find_node`, `_gtk_tree_path_new_from_rbtree`) before touching navigation or scrolling.
- For bug hunts, prioritize:
  1. cursor/selection changes after row delete/reorder,
  2. editing start/stop and callback reentrancy,
  3. search popover/custom entry signal wiring,
  4. DnD/reorderable mode interactions.
