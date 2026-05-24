# Research: sources/desktop/gtk/gtk/deprecated/gtktreeviewcolumn.c

Source group: `group-010581-07048c1a0d8d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gtk/gtk/deprecated/gtktreestore.c`
- **Purpose**: Full implementation of deprecated `GtkTreeStore`, a mutable tree model backing `GtkTreeView`, with model, sorting, drag-and-drop, and GtkBuilder parsing support.
- **Important symbols/config**:
  - Private state: `stamp`, `root` (`GNode`), `n_columns`, `column_headers`, sort state (`sort_column_id`, `order`, `sort_list`, default sort func/data).
  - Validity/behavior macros: `VALID_ITER`, `GTK_TREE_STORE_IS_SORTED`.
  - Interfaces wired in type macro: `GtkTreeModel`, `GtkTreeDragSource`, `GtkTreeDragDest`, `GtkTreeSortable`, `GtkBuildable`.
  - Builder tags handled: `<columns>`, `<column type=...>`, `<data>`, `<row>`, `<col id=...>`.
- **Dependencies**:
  - GLib/GObject (`GNode`, `GValue`, varargs collection, signals).
  - Internal GTK helpers: `gtktreedatalistprivate` for per-row cell storage and sorting headers, builder private helpers, DnD row helpers.
- **Integration role**:
  - Emits core model signals (`row_inserted`, `row_deleted`, `row_changed`, `rows_reordered`, `row_has_child_toggled`) that drive view updates.
  - Sorting integrates via `GtkTreeSortable`; column headers in `GtkTreeViewColumn` can trigger sort-column changes.
  - DnD supports in-model row copy/move-style workflows via row drag data.
- **Risks / tricky areas**:
  - `gtk_tree_store_move()` is explicitly marked “incredibly fragile”.
  - Iterator validity relies on `stamp`; stale iters can silently invalidate.
  - Builder translation domain handling has a FIXME (not fully using UI-file domain in one path).
  - Reorder/move APIs only for unsorted models; misuse can break assumptions.
  - Performance: recursive copy/sort and `iter_is_valid` are costly on large trees.
- **Study notes**:
  - Hidden root node convention is central (`path "0"` is first visible child).
  - For behavior tracing, focus on insert/remove + emitted signal sequence and `gtk_tree_store_sort_iter_changed()` incremental reorder path.

---

### `sources/desktop/gtk/gtk/deprecated/gtktreestore.h`
- **Purpose**: Public API declaration for deprecated `GtkTreeStore`.
- **Important symbols/config**:
  - Type macros and `GtkTreeStore`/class structs.
  - Complete mutating/query API (`set`, `insert`, `remove`, `reorder`, `move_*`, `clear`, etc.).
  - All public APIs marked deprecated in 4.10 in favor of `GtkTreeListModel`.
- **Dependencies**:
  - Deprecated tree model/sortable headers, GDK types, varargs support.
- **Integration role**:
  - Contract consumed by `GtkTreeView`-era model/view code and language bindings.
- **Risks**:
  - Legacy API surface encourages continued use of deprecated model architecture.
- **Study notes**:
  - Good index for mapping external API names to implementations in `gtktreestore.c`.

---

### `sources/desktop/gtk/gtk/deprecated/gtktreeview.h`
- **Purpose**: Public API for deprecated `GtkTreeView` widget.
- **Important symbols/config**:
  - `GtkTreeViewDropPosition` enum and callback typedefs (`ColumnDropFunc`, `SearchEqualFunc`, `RowSeparatorFunc`, etc.).
  - Very broad API: model binding, columns, expansion/collapse, cursor, geometry queries, DnD setup, search, coordinate transforms, tooltips.
  - Most APIs deprecated in 4.10 for `GtkListView`; some callback types/enums deprecated in 4.20 with no replacement.
- **Dependencies**:
  - `GtkWidget`, deprecated tree model/column headers, entry/editable-related APIs, GDK geometry/drag types.
- **Integration role**:
  - Central legacy view contract coordinating model, column renderers, interaction, and accessibility/navigation behaviors.
- **Risks**:
  - Large surface and mixed deprecation timelines complicate migration planning.
- **Study notes**:
  - Separate concerns when reading: data plumbing, layout/hit-testing, DnD, and search are distinct subsystems.

---

### `sources/desktop/gtk/gtk/deprecated/gtktreeviewcolumn.c`
- **Purpose**: Implementation of deprecated `GtkTreeViewColumn`, including header widget behavior, renderer layout via `GtkCellArea`, sorting hookup, sizing, and editing integration.
- **Important symbols/config**:
  - Private state tracks header widgets (`button`, `arrow`, `frame`, custom child), sizing (`fixed/min/max/width`, `column_type`), sort metadata, reorderability, and `GtkCellArea` context/signals.
  - Key properties: `visible`, `resizable`, `spacing`, `sizing`, `fixed-width`, `min/max-width`, `title`, `clickable`, `reorderable`, `sort-*`, `cell-area`.
  - `clicked` signal drives sort toggling when sort column ID is set.
- **Dependencies**:
  - GTK widget internals/events (`GtkGestureDrag`, focus controller), cell layout APIs, tree private helpers, deprecated `GtkTreeView`.
- **Integration role**:
  - Acts as bridge between view/model and renderers:
    - maps model columns to renderer attributes,
    - computes/allocates column size,
    - reflects sortable model state into header arrow/UI,
    - forwards editable cell lifecycle to tree view internals.
- **Risks / tricky areas**:
  - Heavy reliance on private tree-view internals (`_gtk_tree_view_*`) means tight coupling.
  - Header realization/visibility/sort indicator updates are stateful; ordering bugs can cause stale UI.
  - Autosize mode can be expensive/choppy (also noted in related header docs).
- **Study notes**:
  - Follow flow: property set → `gtk_tree_view_column_update_button()` → resize/notify side effects.
  - Sort behavior is split between column click handler and model `sort-column-changed` callback sync.

---

### `sources/desktop/gtk/gtk/deprecated/gtktreeviewcolumn.h`
- **Purpose**: Public API declarations for deprecated `GtkTreeViewColumn`.
- **Important symbols/config**:
  - `GtkTreeViewColumnSizing` enum (`GROW_ONLY`, `AUTOSIZE`, `FIXED`).
  - `GtkTreeCellDataFunc` callback type for custom renderer binding.
  - Extensive column/renderer/header/sort APIs; deprecated in 4.10 for `GtkColumnView` + `GtkColumnViewColumn`.
- **Dependencies**:
  - Deprecated renderer/model/sortable/cell-area headers.
- **Integration role**:
  - Defines the extension points custom code used for rendering and per-cell transformation.
- **Risks**:
  - Publicly exposes patterns tied to deprecated cell-renderer architecture.
- **Study notes**:
  - Use as canonical map of which capabilities were public versus private helpers in `.c`.

---

### `sources/desktop/gtk/gtk/deprecated/gtkvolumebutton.c`
- **Purpose**: Deprecated `GtkVolumeButton` implementation as a `GtkScaleButton` specialization for audio volume UX.
- **Important symbols/config**:
  - Icon sets (`icons`, `icons_symbolic`) and property `use-symbolic`.
  - Tooltip logic based on current value and adjustment bounds, with translated strings (`Muted`, `Full Volume`, `%` text).
  - UI template bound from resource: `/org/gtk/libgtk/ui/gtkvolumebutton.ui`.
- **Dependencies**:
  - `GtkScaleButton`, `GtkAdjustment`, tooltip API, gettext/i18n helpers, template callbacks.
- **Integration role**:
  - Thin convenience widget layering icon/theme behavior + volume-specific tooltip semantics on generic scale button.
- **Risks**:
  - Deprecated and slated for removal in GTK 5; consumers should avoid new usage.
  - Symbolic icon fallback depends on installed theme assets.
- **Study notes**:
  - Useful example of legacy template-based widget subclassing and dynamic tooltip content updates on value changes.

---

### `sources/desktop/gtk/gtk/deprecated/gtkvolumebutton.h`
- **Purpose**: Public declaration for deprecated `GtkVolumeButton`.
- **Important symbols/config**:
  - Type macros, instance struct inheriting `GtkScaleButton`, `gtk_volume_button_new()`.
  - API deprecation marker since 4.10.
- **Dependencies**:
  - `gtkscalebutton.h` and standard GObject type system macros.
- **Integration role**:
  - Simple factory/type exposure for apps using legacy volume control widget.
- **Risks**:
  - Minimal API but dead-end migration path due upcoming removal.
- **Study notes**:
  - Keep only for compatibility layers; replace with custom `GtkScaleButton` composition in modern code.

