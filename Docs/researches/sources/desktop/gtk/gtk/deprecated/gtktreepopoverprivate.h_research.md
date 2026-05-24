# Research: sources/desktop/gtk/gtk/deprecated/gtktreepopoverprivate.h

Source group: `group-010580-54e6627bb091`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gtk/gtk/deprecated/gtktreemodelsort.h`
- **Purpose:** Public deprecated API surface for `GtkTreeModelSort`, a wrapper `GtkTreeModel` that presents sorted/reordered view over a child model.
- **Important symbols/configuration:** GObject type macros (`GTK_TYPE_TREE_MODEL_SORT`, casts/checks), constructor `gtk_tree_model_sort_new_with_model()`, child/sorted path+iter conversion helpers, cache/sort reset helpers, iter validity check, `GDK_DEPRECATED_IN_4_10_FOR(GtkFilterListModel)` markers.
- **Dependencies:** `gdk/gdk.h`, deprecated `gtktreemodel.h`, `gtktreesortable.h`; standard GObject type system.
- **Integration role:** Bridge between older `GtkTreeView`-era tree models and sorting semantics; used where view/model code needs stable conversion between child and sorted coordinates.
- **Risks:** Migration pressure is high; deprecation target (`GtkFilterListModel`) suggests semantic mismatch if ported naively. Path/iter conversion misuse can cause subtle wrong-row behavior.
- **Study notes:** Track all callsites using `convert_*` APIs first; those are hardest to replace because they encode mapping assumptions.

## `sources/desktop/gtk/gtk/deprecated/gtktreepopover.c`
- **Purpose:** Internal deprecated popover widget (`GtkTreePopover`) that renders hierarchical `GtkTreeModel` data as stacked submenu-like menu UI.
- **Important symbols/configuration:**  
  `GtkTreePopover` struct stores model, `GtkCellArea`, `GtkCellAreaContext`, row-signal handler IDs, row separator callback, active item.  
  Properties: `model` (rw), `cell-area` (construct-only).  
  Signal: `"menu-activate"` with selected path string.  
  Core functions: `rebuild_menu()`, `populate()`, row signal callbacks, `gtk_tree_popover_create_item()`, `activate_item()`, active-item state management.
- **Dependencies:** `GtkPopover`, `GtkStack`, `GtkScrolledWindow`, `GtkViewport`, `GtkCellView/CellArea`, internal widgets (`GtkGizmo`, builtin icon), tree model signals (`row-inserted/deleted/changed/reordered`).
- **Integration role:** Adapts tree data to interactive popover menus with submenu navigation (`gtk_tree_popover_open_submenu`), separator support, keyboard activation shortcuts.
- **Risks:**  
  Path-to-widget lookup walks all stack children and depends on stored row references; stale/missing path refs can desync UI.  
  Rebuild-on-reorder is coarse and can be expensive on large trees.  
  Uses deprecated tree stack and private internals, increasing maintenance fragility.
- **Study notes:** Focus on lifecycle correctness (`set_model`, signal disconnects, context reset) and on item identity strategy (`gtk-tree-path` row reference vs cell-view displayed row).

## `sources/desktop/gtk/gtk/deprecated/gtktreepopoverprivate.h`
- **Purpose:** Private header declaring final type `GtkTreePopover` and internal control API.
- **Important symbols/configuration:** `G_DECLARE_FINAL_TYPE`, mutators `set_model`, `set_row_separator_func`, `set_active`, `open_submenu`.
- **Dependencies:** Includes full `<gtk/gtk.h>`; not a stable public API.
- **Integration role:** Contract between `gtktreepopover.c` and internal consumers building popover-based tree menus.
- **Risks:** Private ABI only; external use would be brittle.
- **Study notes:** Treat as internal-only shim; migration likely to modern menu/list models instead of expanding this API.

## `sources/desktop/gtk/gtk/deprecated/gtktreeprivate.h`
- **Purpose:** Internal declarations for deprecated `GtkTreeView`/`GtkTreeSelection`/`GtkTreeViewColumn` machinery.
- **Important symbols/configuration:**  
  `GtkTreeSelectMode` bitflags (`TOGGLE`, `EXTEND`).  
  Internal selection entrypoints (`_gtk_tree_selection_internal_select_node`, `_gtk_tree_selection_emit_changed`).  
  Node/path mapping helpers (`_gtk_tree_view_find_node`, `_gtk_tree_path_new_from_rbtree`, anchor/focus getters/setters).  
  Column internals for sizing, editing, drag, hit-testing, snapshotting.
- **Dependencies:** Deprecated treeview/selection headers and RB-tree private header.
- **Integration role:** Central “friend API” used across treeview, selection, and RB-tree implementation files; encodes cross-module invariants.
- **Risks:** Tight coupling and many non-exported helpers make refactoring risky; correctness depends on honoring internal call ordering.
- **Study notes:** For behavior analysis, start with `_gtk_tree_selection_internal_select_node` + `_gtk_tree_view_find_node` + RB-tree traversal APIs.

## `sources/desktop/gtk/gtk/deprecated/gtktreerbtree.c`
- **Purpose:** Specialized red-black tree backing structure for `GtkTreeView`, including hierarchical child trees, row height offsets, validity flags, and index/offset lookup.
- **Important symbols/configuration:**  
  Static `nil` sentinel node; node rotate/fixup for RB invariants.  
  Aggregates: `count`, `total_count`, `offset`; validity flags propagated via `fixup_validation`.  
  Core ops: insert before/after, remove node/tree, reorder (`new_order`), find by count/index/offset, prev/next including hierarchical traversal (`*_full`).  
  Debug/test helpers gated by `GTK_DEBUG_CHECK(TREE)` and asserts.
- **Dependencies:** `gtktreerbtreeprivate.h`, GLib allocators/containers, GTK debug macros.
- **Integration role:** Performance-critical internal index from visual row position to model row, including expanded subtree accounting.
- **Risks:**  
  Complex invariant maintenance across parent/child trees; small bugs can corrupt offsets/selection mapping.  
  Reorder logic uses cycle swapping with temporary node copy; hard to reason about under future changes.  
  Heavy reliance on assertions/debug checks may hide production-only edge cases when assertions disabled.
- **Study notes:** Validate mental model of `offset` and `total_count` first; many selection and rendering behaviors depend on these aggregates more than RB color balancing itself.

## `sources/desktop/gtk/gtk/deprecated/gtktreerbtreeprivate.h`
- **Purpose:** Private type/macro/API definition for the specialized GTK tree RB-tree.
- **Important symbols/configuration:**  
  `GtkTreeRBNodeColor` bitflags include color + UI/state/invalidity bits.  
  `GtkTreeRBTree` (root, parent_tree, parent_node) and `GtkTreeRBNode` fields (`flags`, `count`, `total_count`, `offset`, `children`).  
  Macros for color, height derivation, flag manipulation.  
  Full internal function surface for mutation, traversal, lookup, invalidation.
- **Dependencies:** GLib only in this header; implemented in `gtktreerbtree.c`.
- **Integration role:** Shared private contract used by tree view + selection internals.
- **Risks:** Macro-heavy API can obscure side effects; bitfield width (`flags : 14`) constrains future flag growth.
- **Study notes:** Keep a cheat-sheet for semantics of `count` vs `total_count` vs `offset`; they represent different dimensions (node cardinality vs expanded descendants vs pixel/height accumulation).

## `sources/desktop/gtk/gtk/deprecated/gtktreeselection.c`
- **Purpose:** Deprecated `GtkTreeSelection` implementation managing selection state for `GtkTreeView`.
- **Important symbols/configuration:**  
  Object fields: bound `tree_view`, mode (`GtkSelectionMode`), optional selection filter callback (`GtkTreeSelectionFunc`) with user data/destroy.  
  Property: `mode`; signal: `changed`.  
  Internal selection engine: `_gtk_tree_selection_internal_select_node()` plus `gtk_tree_selection_real_select_node()`.  
  Range/select-all/foreach logic traverses internal RB-tree and updates anchor path.
- **Dependencies:** `gtktreeprivate.h`, `gtktreerbtreeprivate.h`, tree model/view APIs, gtk marshalers/private headers.
- **Integration role:** Converts user selection actions into RB-node flag mutations (`GTK_TREE_RBNODE_IS_SELECTED`) and emits selection-changed notifications to view/app code.
- **Risks:**  
  Heavily depends on treeview internals and anchor-path consistency.  
  `selected_foreach` forbids model mutation during iteration; violations are runtime warnings and can cause partial traversal.  
  Multiple selection-mode branches are subtle; regressions likely in toggle/extend/browse edge cases.
- **Study notes:** Reconstruct behavior by mode (`NONE`, `SINGLE`, `BROWSE`, `MULTIPLE`) and by modifier intent (`TOGGLE`, `EXTEND`) rather than API entrypoint; this maps to the actual core logic.

## `sources/desktop/gtk/gtk/deprecated/gtktreeselection.h`
- **Purpose:** Public deprecated header for `GtkTreeSelection` API and callback typedefs.
- **Important symbols/configuration:** Type macros, `GtkTreeSelectionFunc`, `GtkTreeSelectionForeachFunc`, full select/unselect/query API, deprecation annotations (`GDK_DEPRECATED_IN_4_10`; some callbacks noted `4.20` no replacement), autoptr cleanup.
- **Dependencies:** Deprecated `gtktreeview.h`.
- **Integration role:** Legacy consumer-facing contract for selection behavior in tree views.
- **Risks:** Deprecation mismatch (4.10 vs 4.20 notes) may confuse migration planning; no direct replacement for some callback patterns.
- **Study notes:** When migrating, distinguish API replacements (`GtkListView`/`GtkColumnView`) from concepts with no 1:1 replacement (custom row-select filters/foreach callbacks).

## `sources/desktop/gtk/gtk/deprecated/gtktreesortable.c`
- **Purpose:** `GtkTreeSortable` interface type registration and thin dispatch wrappers to iface vfuncs/signals.
- **Important symbols/configuration:**  
  `gtk_tree_sortable_get_type()` registers interface with prerequisite `GTK_TYPE_TREE_MODEL`.  
  Base init installs `"sort-column-changed"` signal once.  
  Wrapper APIs forward to iface methods: get/set sort column, set per-column/default compare funcs, query default-sort existence.
- **Dependencies:** `gtktreesortable.h`, marshalers, GTK private utilities for type/signal naming.
- **Integration role:** Common abstraction allowing models to expose sortable behavior to `GtkTreeView` ecosystem.
- **Risks:** Wrapper layer assumes iface methods are present; missing implementations trip runtime guards.
- **Study notes:** This file contains little business logic; real behavior resides in concrete model implementations.

## `sources/desktop/gtk/gtk/deprecated/gtktreesortable.h`
- **Purpose:** Public deprecated interface declaration for sortable tree models.
- **Important symbols/configuration:**  
  Constants: `GTK_TREE_SORTABLE_DEFAULT_SORT_COLUMN_ID` (`-1`), `GTK_TREE_SORTABLE_UNSORTED_SORT_COLUMN_ID` (`-2`).  
  Compare callback typedef `GtkTreeIterCompareFunc`.  
  `GtkTreeSortableIface` vtable: sort-column getters/setters and sort-function hooks.  
  Exported API wrappers and autoptr cleanup.
- **Dependencies:** `gtkenums.h`, deprecated `gtktreemodel.h`, GType interface macros.
- **Integration role:** Defines contract that old tree models implement to support view-driven sorting.
- **Risks:** Contract requires comparator partial-order correctness; invalid comparators can yield unstable/undefined ordering.
- **Study notes:** Migration work should identify whether behavior relies on per-column custom comparators or default-sort fallback, since those map differently to newer list-model sorters.

