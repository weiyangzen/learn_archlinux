# Research: sources/desktop/gtk/gtk/deprecated/gtktreemodelfilter.h

Source group: `group-010579-f59bbe17b782`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gtk/gtk/deprecated/gtktreemodel.h`
- **Purpose:** Defines the core deprecated `GtkTreeModel` interface contract, iterator/path/reference types, traversal/value APIs, and model change signal APIs for GTK tree/list data models.
- **Important symbols/configuration:** `GtkTreeModelIface` vfunc table; `GtkTreeIter` stamp + user_data slots; `GtkTreeModelFlags` (`ITERS_PERSIST`, `LIST_ONLY`); `GtkTreePath`/`GtkTreeRowReference` APIs; type/check macros; `GDK_DEPRECATED_IN_4_10_FOR(GListModel)` and newer `4.20` deprecations on callbacks.
- **Dependencies:** `glib-object.h` (GType/GObject/GValue), `gdk/gdk.h` (availability/deprecation macros), GLib varargs/list APIs.
- **Integration role:** Base ABI layer used by wrappers like tree filter/sort and by tree views/stores; provides conversion, traversal, node ref/unref, and signal emission entry points all implementations must obey.
- **Risks:** Easy iterator misuse (invalid `stamp`), varargs `gtk_tree_model_get()` type mismatches, stale path assumptions vs row references, and migration pressure since nearly all APIs are deprecated in GTK4.
- **Study notes:** Track the replacement path (`GListModel`/`GtkFilterListModel`/`GtkSortListModel`) and keep this header as legacy compatibility semantics reference.

## FILE: `sources/desktop/gtk/gtk/deprecated/gtktreemodelfilter.c`
- **Purpose:** Full implementation of deprecated `GtkTreeModelFilter`, wrapping a child `GtkTreeModel` to expose only visible rows and optionally modified column values, with optional virtual root anchoring.
- **Important symbols/configuration:** `FilterElt` and `FilterLevel` cache structures; dual `GSequence`s per level (`seq` all cached nodes, `visible_seq` visible subset); private state fields (`visible_func`/`visible_column`, `modify_func`, `zero_ref_count`, `stamp`, virtual-root flags); construct-only properties `child-model` and `virtual-root`; cache-child-iter macro gated by child flags.
- **Dependencies:** `gtktreemodelfilter.h`, `gtktreemodel.h`, `gtktreednd.h`, `gtkprivate.h`; `GObject` properties/signals; `GSequence`; child-model signals (`row-changed/inserted/deleted/reordered/has-child-toggled`).
- **Integration role:** Adapts child-model updates into filtered-model updates, maintains child<->filtered iter/path conversions, forwards drag-source behavior to child model, and enforces `GtkTreeModel` refcounting/signal rules through internal caching.
- **Risks:** High algorithmic complexity around visibility + cache coherence; subtle reference accounting (`ref_count` vs `ext_ref_count`) can leak or invalidate nodes; `stamp` increments invalidate unreffed iters; `refilter()` is explicitly slow (`foreach` over child); row-signal ordering and duplicated `row-has-child-toggled` are known edge behaviors; TODO/FIXME comments indicate delicate deletion/freeing logic.
- **Study notes:** Focus first on `build_level/free_level/prune_level`, then signal handlers (`row_changed/inserted/deleted/reordered`), then conversion helpers; those three areas explain most behavior and failure modes.

## FILE: `sources/desktop/gtk/gtk/deprecated/gtktreemodelfilter.h`
- **Purpose:** Public API/class definition for deprecated `GtkTreeModelFilter`.
- **Important symbols/configuration:** Class vfuncs `visible` and `modify`; callback typedefs `GtkTreeModelFilterVisibleFunc` and `GtkTreeModelFilterModifyFunc`; constructors/config APIs (`new`, visible func/column, modify func), conversion APIs (child<->filter iter/path), maintenance APIs (`refilter`, `clear_cache`); deprecation macros now pointing to `GtkFilterListModel` (and callbacks marked 4.20 with no direct replacement).
- **Dependencies:** Includes deprecated `gtktreemodel.h`; relies on GObject type system macros and `GDK_AVAILABLE/DEPRECATED` annotations.
- **Integration role:** Defines extension/customization surface and stable ABI expected by external users and by the `.c` implementation.
- **Risks:** One-time configuration constraints (visible method/modify func set-once behavior) can surprise callers; migration risk due heavy deprecation.
- **Study notes:** Read alongside `.c` to map API guarantees to implementation constraints, especially conversion and cache invalidation semantics.

## FILE: `sources/desktop/gtk/gtk/deprecated/gtktreemodelsort.c`
- **Purpose:** Implementation of deprecated `GtkTreeModelSort`, a proxy model adding sortable behavior over an arbitrary child `GtkTreeModel`.
- **Important symbols/configuration:** `SortElt`/`SortLevel` cache graph; `SortData` comparator context; private sort state (`sort_list`, `sort_column_id`, `order`, `default_sort_func`, `NO_SORT_FUNC` sentinel, `zero_ref_count`, `stamp`); interfaces implemented: `GtkTreeModel`, `GtkTreeSortable`, `GtkTreeDragSource`.
- **Dependencies:** `gtktreemodelsort.h`, `gtktreesortable.h`, `gtktreedatalistprivate.h`, `gtktreednd.h`, `gtkprivate.h`, GLib `GSequence`.
- **Integration role:** Keeps child data unchanged while exposing independently sorted views, forwards/refines child model signals, provides path/iter conversion APIs for caller round-tripping between sorted and child coordinates.
- **Risks:** Sort is documented as not guaranteed stable; cache + refcount logic is nontrivial and stamp changes invalidate unreffed iters; unsorted/default-sort sentinel behavior is easy to misuse; correctness depends on child model consistency (code warns if advertised child counts mismatch actual iteration).
- **Study notes:** Key flow is `set_sort_column_id` -> `sort()` -> `sort_level()`; then inspect signal handlers (`row_changed/inserted/deleted/reordered`) to understand live-update behavior under active sorting.

