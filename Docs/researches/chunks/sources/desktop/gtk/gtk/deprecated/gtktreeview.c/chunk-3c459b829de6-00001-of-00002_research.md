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
