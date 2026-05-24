# Research: sources/desktop/gtk/gtk/deprecated/gtktreeview.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/desktop/gtk/gtk/deprecated/gtktreeview.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/desktop/gtk/gtk/deprecated/gtktreeview.c/chunk-3c459b829de6-00001-of-00002_research.md` |
| 2 | 262144-485871 | `Docs/researches/chunks/sources/desktop/gtk/gtk/deprecated/gtktreeview.c/chunk-3c459b829de6-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-3c459b829de6-00001-of-00002`

## `sources/desktop/gtk/gtk/deprecated/gtktreeview.c` (CHUNK `00001/00002`)

### Purpose
Implements most core mechanics of deprecated `GtkTreeView`: object/class setup, properties/signals, input handling (click/key/motion/gestures), row/column rendering via snapshot API, incremental row validation/layout, selection/rubber-band behavior, and row/column drag-and-drop scaffolding.

### Important symbols and configuration
- `GtkTreeViewPrivate`: central state container (model/tree cache, adjustments, columns, cursor/anchor, gestures/controllers, search popover, DnD state, rubber-band state, textures, many behavior flags).
- Internal invariants:
  - `TREE_VIEW_INTERNAL_ASSERT*` macros detect model/view divergence and log critical consistency errors.
  - `dy` + `top_row/top_row_dy` keep scroll position stable across reflow.
- Timing/priority constants:
  - `GTK_TREE_VIEW_PRIORITY_VALIDATE`, `GTK_TREE_VIEW_PRIORITY_SCROLL_SYNC`
  - `GTK_TREE_VIEW_TIME_MS_PER_IDLE` (incremental validation budget)
  - `AUTO_EXPAND_TIMEOUT`, search timeout, scroll edge constants.
- Object model:
  - `G_DEFINE_TYPE_WITH_CODE(... GTK_TYPE_BUILDABLE, GTK_TYPE_SCROLLABLE ...)`
  - Buildable hooks allow `<child>` columns and internal `"selection"` child.
- Properties exposed here include model, header visibility/clickability, reorder/search/fixed-height/rubber-band/grid/tree-lines/tooltip/single-click activation, and scrollable adjustment/policy overrides.
- Signals wired here include activation, expand/collapse lifecycle, cursor movement, selection actions, and interactive search action.
- Keybindings are extensive (navigation, select/unselect all, expand/collapse, parent selection, search).

### Dependencies
- GTK internals: tree rbtree (`gtktreerbtreeprivate.h`), column/cell APIs, selection internals, css/style internals, widget private APIs.
- Event stack: `GtkGestureClick/Drag`, `GtkEventControllerKey/Motion/Focus`.
- Rendering: `GtkSnapshot`, style context, `GdkTexture`, cairo surfaces for cached 1px line textures.
- DnD: `GtkDropTargetAsync`, `GdkDrop/GdkDrag`, `GtkTreeDragSource/Dest`, content formats/providers.
- Model contract: strongly coupled to `GtkTreeModel` iterator semantics and optional DnD interfaces.

### Integration role
- Acts as adapter between `GtkTreeModel` data and visual/interactive tree presentation.
- Bridges multiple subsystems:
  - Layout/reflow (`validate_row`, `validate_visible_area`, idle/tick handlers)
  - Input semantics (selection rules, expanders, column resize/reorder, hover modes)
  - Rendering pipeline (row/cell states, grid/tree lines, focus visuals, DnD indicators)
  - Data transfer (row drag source/destination logic)
- Provides backward-compatible behavior expected by legacy GTK apps while marked deprecated in favor of `GtkListView`/`GtkColumnView`.

### Risks and maintenance hotspots
- Very high state complexity in `GtkTreeViewPrivate`; many interdependent flags/timeouts.
- Model-view consistency is fragile; asserts indicate hard failure mode if model mutates without proper notification.
- Sentinel hack in column drop logic (`(GtkTreeViewColumn *)0x1`) is brittle and non-obvious.
- Incremental validation uses a recursion guard hack (`prevent_recursion_hack`), indicating delicate control-flow/perf tradeoffs.
- Heavy event-path branching (click vs drag vs edit vs hover) risks regressions.
- DnD and async value reads have subtle status-pending flow; easy to break action resolution.
- Deprecated codepath: fixes may have lower upstream priority; migration pressure to newer list widgets.

### Study notes
- Read this file in layers:
  1. Type/class/property/signal initialization (`class_init`, `init`).
  2. Event controllers + gesture handlers for selection/edit/reorder/rubber-band.
  3. Snapshot rendering (`gtk_tree_view_snapshot` + `gtk_tree_view_bin_snapshot`) for visual state mapping.
  4. Incremental reflow/validation (`do_validate_rows`, `validate_visible_area`) to understand performance model.
  5. DnD pipeline (`drag_motion`/`drag_drop`/`drag_data_received`) for source-target negotiation.
- This chunk ends mid-function (`gtk_tree_view_header_focus`), so focus traversal/header keyboard behavior is only partially visible here.

### Chunk 2: `chunk-3c459b829de6-00002-of-00002`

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
