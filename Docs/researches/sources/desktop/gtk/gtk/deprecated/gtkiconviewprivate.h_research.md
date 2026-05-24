# Research: sources/desktop/gtk/gtk/deprecated/gtkiconviewprivate.h

Source group: `group-010576-d68585354f86`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gtk/gtk/deprecated/gtkiconview.c`

- **Purpose:** Full implementation of deprecated `GtkIconView` (deprecated in GTK 4.10), a `GtkWidget` that renders first-level `GtkTreeModel` rows as an icon grid with selection, keyboard nav, editing, tooltips, scrolling, and DnD.
- **Important symbols/config:**  
  `G_DEFINE_TYPE_WITH_CODE(... GTK_TYPE_WIDGET ...)` with `GtkCellLayout`, `GtkBuildable`, `GtkScrollable` interfaces; property table `props[]` (`selection-mode`, `model`, `pixbuf/text/markup-column`, spacing/margin/padding, `reorderable`, tooltip, scroll adjustments/policies, `activate-on-single-click`); action/keybinding signals (`item-activated`, `selection-changed`, `move-cursor`, etc.).
- **Core behavior:**  
  Maintains internal `GtkIconViewItem` list mapped to model row indexes; computes row/column layout in `gtk_icon_view_layout()` via `GtkCellAreaContext`; snapshots cells/background/border and DnD/rubberband overlays; handles pointer/keyboard gestures and anchor/extend/modify selection semantics.
- **Dependencies:**  
  Heavy coupling to legacy GTK model/rendering stack (`GtkTreeModel`, `GtkCellArea`, `GtkCellRenderer*`), scrolling (`GtkAdjustment`, `GtkScrollable`), CSS internals (`GtkCssNode`, style snapshot helpers), and modern GTK4 event/DnD controllers (`GtkGestureClick`, `GtkEventController*`, `GtkDropTargetAsync`, `GdkDrag/Drop`).
- **Integration role:**  
  Compatibility widget bridging old `TreeModel + CellRenderer` APIs into GTK4 internals; exposes many public APIs still used by older apps, while internally adapting to GTK4 rendering/event controller architecture.
- **Risks/maintenance hotspots:**  
  O(N)/O(N²) paths in layout and hit testing (`find_item`, `gtk_icon_view_layout()` comment explicitly calls out complexity), full redraw via `gtk_widget_queue_draw()` on item changes, many state flags/paths to keep in sync under model mutations and DnD, and subtle event-state bugs are easy (example: rubberband motion stores `event_last_y = mouse_x`, which looks suspicious).
- **Study notes:**  
  Best read flow: class init (properties/signals/bindings) → model sync (`row_inserted/deleted/reordered`) → layout/measure/snapshot pipeline → input/selection state machine → DnD helpers. For modern GTK work, map features to `GtkGridView`/`GtkListItemFactory` concepts rather than extending this code.

## `sources/desktop/gtk/gtk/deprecated/gtkiconview.h`

- **Purpose:** Public API declaration for `GtkIconView`, including creation, model binding, layout tuning, selection/cursor APIs, tooltip helpers, and DnD/reorder APIs.
- **Important symbols/config:**  
  Type macros (`GTK_TYPE_ICON_VIEW`, `GTK_ICON_VIEW`, `GTK_IS_ICON_VIEW`), callback typedef `GtkIconViewForeachFunc`, enum `GtkIconViewDropPosition`, and broad function surface for behavior control/query.
- **Deprecation contract:**  
  Nearly all APIs are marked `GDK_DEPRECATED_IN_4_10_FOR(GtkGridView)`; some auxiliary types/enums note deprecation without replacement (`4.20` tags in comments).
- **Dependencies:**  
  Pulls in `GtkWidget`, `GtkTooltip`, deprecated `GtkTreeModel`, `GtkCellRenderer`, `GtkCellArea`; strongly tied to old model/renderer paradigm.
- **Integration role:**  
  ABI-facing compatibility header for applications still compiling against icon-view APIs; keeps migration path explicit by naming `GtkGridView` replacement.
- **Risks/study notes:**  
  Large API surface increases legacy maintenance burden; callers relying on this header are carrying deprecated architecture and should plan migration to factory-based list/grid widgets.

## `sources/desktop/gtk/gtk/deprecated/gtkiconviewprivate.h`

- **Purpose:** Private/internal declarations and structs backing `gtkiconview.c` implementation.
- **Important symbols/config:**  
  `GtkIconViewItem` (geometry/index/selection bits), `GtkIconViewClass` virtual methods (selection, activation, movement), `GtkIconViewPrivate` full runtime state (model/items, cell area contexts, adjustments, rubberband/DnD state, scroll targets, interaction flags).
- **Dependencies:**  
  Internal GTK headers (`gtkcssnodeprivate.h`) plus event/DnD controllers (`GtkEventControllerMotion`, `GtkDropTargetAsync`, `GtkGestureClick`, `GtkDragSource`), reflecting deep integration with GTK internals.
- **Integration role:**  
  Defines the state machine contract used by the C file; exported only for intra-GTK compilation, not app-facing API.
- **Risks/study notes:**  
  High state density and many bitfields make invariants fragile (selection, cursor, drag, rubberband, deferred scroll must stay coherent). Useful starting point for debugging because it enumerates all mutable state in one place.

