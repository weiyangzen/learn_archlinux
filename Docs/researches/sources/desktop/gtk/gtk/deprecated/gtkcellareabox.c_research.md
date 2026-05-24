# Research: sources/desktop/gtk/gtk/deprecated/gtkcellareabox.c

Source group: `group-010571-33d8c68dff65`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/gtk/gtk/deprecated/gtkcellarea.c`

- **Purpose:** Core deprecated abstract implementation of `GtkCellArea`; manages renderer collections, model-to-renderer attribute binding, geometry request flow, event/activation/editing lifecycle, focus navigation state, and cell-property infrastructure.
- **Important symbols/configuration:**  
  - Type and interfaces: `G_DEFINE_ABSTRACT_TYPE_WITH_CODE(... GTK_TYPE_CELL_LAYOUT, GTK_TYPE_BUILDABLE ...)`.  
  - Private state: `cell_info` hash (renderer metadata), `focus_siblings`, `current_path`, `focus_cell`, `edited_cell`, `edit_widget`.  
  - Signals: `apply-attributes`, `add-editable`, `remove-editable`, `focus-changed`.  
  - Object properties: `focus-cell` (RW), `edited-cell` (RO), `edit-widget` (RO).  
  - Class vfunc defaults: many `g_warning()` stubs (`add/remove/foreach/geometry/focus`) plus base behavior for `event`, `snapshot`, attribute application, activation, cell-property dispatch.
- **Dependencies:** GObject/GParamSpec pools, `GtkCellRenderer`, `GtkCellLayout`, `GtkTreeModel`, `GtkCellAreaContext`, `GtkStyleContext`, `GtkNative` coordinate transforms, GTK internal marshalers/buildable helpers.
- **Integration role:** Base contract used by concrete areas (e.g., `GtkCellAreaBox`) and legacy layouting widgets (`TreeView`, `IconView`-style codepaths). It enforces the “same context for request/render/event” model and provides shared behavior so subclasses mainly implement layout/size/focus strategy.
- **Risks/quirks:**  
  - Entire subsystem is deprecated (`4.10`) and tied to legacy renderer pipeline.  
  - Many methods silently rely on caller sequencing (`apply_attributes` before activation/editing so `current_path` is valid).  
  - Heavy runtime-warning behavior if subclass vfuncs are missing.  
  - Subtle coordinate/bounds conventions (`<=` checks at API boundary, `<` checks in hit test helper).  
  - Global `cell_property_pool` lifecycle and class-property ID discipline are fragile if misused by subclasses.
- **Study notes:**  
  - Good file to understand old GTK MVC-like cell rendering architecture.  
  - Focus/editing flow is especially important: `event` → hit test → focus resolution (including siblings) → `activate_cell` → editable widget handoff via signals.  
  - Geometry API is context-centric; aggregated metrics live in `GtkCellAreaContext`, not in per-call return values alone.

---

### FILE: `sources/desktop/gtk/gtk/deprecated/gtkcellarea.h`

- **Purpose:** Public deprecated API contract for `GtkCellArea` and `GtkCellAreaClass` vtable.
- **Important symbols/configuration:**  
  - Core type macros and forward declarations (`GtkCellArea`, `GtkCellAreaClass`, `GtkCellAreaContext`).  
  - Callback typedefs: `GtkCellCallback`, `GtkCellAllocCallback`.  
  - Full class vfunc surface: add/remove/foreach/event/snapshot, geometry requests, cell property get/set, focus and activation.  
  - Large deprecated function surface grouped by concerns: basic ops, geometry, attributes, cell properties, focus, focus siblings, editing, renderer-request helpers.
- **Dependencies:** includes `gtkwidget.h`, deprecated `gtkcellrenderer.h`, deprecated `gtktreemodel.h`; uses GDK deprecation/version macros and GObject types.
- **Integration role:** Defines ABI and subclassing contract consumed by `gtkcellarea.c` and concrete implementations like `GtkCellAreaBox`; also used by external legacy consumers building custom cell-area subclasses.
- **Risks/quirks:**  
  - Publicly exposed but deprecated API increases maintenance burden and migration pressure.  
  - Deprecation annotations vary (`4.10` broadly; some callback docs mention `4.20`) indicating phased retirement and potential confusion for downstreams.
- **Study notes:**  
  - Read this alongside `gtkcellarea.c` to map API to default/base behavior.  
  - Class docs clearly explain intended geometry/focus semantics; they are the best high-level reference for subclass implementers.

---

### FILE: `sources/desktop/gtk/gtk/deprecated/gtkcellareabox.c`

- **Purpose:** Concrete deprecated `GtkCellArea` that lays out renderers linearly (row/column) with pack/start-end semantics, grouping/alignment, spacing, expansion, and focus traversal.
- **Important symbols/configuration:**  
  - Type setup: `GtkCellAreaBox` derives `GtkCellArea`, implements `GtkCellLayout` + `GtkOrientable`.  
  - Private model: `cells` (`CellInfo` list), `groups` (`CellGroup` array), tracked `contexts`, `orientation`, `spacing`, RTL state, remembered `last_focus_cell`.  
  - Cell child properties installed on class: `"expand"`, `"align"`, `"fixed-size"`, `"pack-type"`.  
  - Core algorithms:  
    - `cell_groups_rebuild()` constructs logical groups from packing/alignment/fixed flags.  
    - `compute_size()` and `compute_size_for_opposing_orientation()` drive request aggregation and context updates.  
    - `get_allocated_cells()` allocates per-renderer positions/sizes, with fallback `allocate_cells_manually()`.
- **Dependencies:** `GtkCellAreaBoxContext` private API (`_gtk_cell_area_box_*` helpers), `GtkCellArea` base helpers, `gtk_distribute_natural_allocation`, `GtkOrientable`, renderer visibility/sizing APIs.
- **Integration role:** Primary legacy concrete layout engine for multi-renderer rows in old model/view widgets; bridges abstract cell-area contract to real packing/allocation behavior.
- **Risks/quirks:**  
  - Group metadata uses narrow bitfields (`n_cells`, `expand_cells` as 8-bit), so extreme renderer counts could overflow logically.  
  - Allocation/focus logic is complex (orientation + RTL + group alignment + visibility), making regressions easy.  
  - Context cache invalidation is manual (`reset_contexts`, weak refs); stale sizing bugs are possible if rebuild/reset paths are missed.  
  - Deprecated path: not aligned with modern GTK list/item-widget architecture.
- **Study notes:**  
  - Key to understanding performance tradeoff: grouped context caches enable row alignment reuse; fallback manual allocation handles non-aligned or missing context allocation data.  
  - Focus behavior intentionally remembers last focused renderer for cross-row navigation in opposite orientation scenarios.

---

### FILE: `sources/desktop/gtk/gtk/deprecated/gtkcellareabox.h`

- **Purpose:** Public deprecated header for `GtkCellAreaBox` construction and basic configuration.
- **Important symbols/configuration:**  
  - Type macros and `GtkCellAreaBox` forward declaration.  
  - API: `gtk_cell_area_box_new`, `pack_start`, `pack_end`, `get_spacing`, `set_spacing`.
- **Dependencies:** includes deprecated `gtkcellarea.h`; relies on `GtkCellRenderer`, `gboolean`, `GType`.
- **Integration role:** Minimal public entry point to instantiate/configure the box layout used by legacy cell-layout widgets.
- **Risks/quirks:**  
  - Very small API surface hides substantial internal complexity in `.c`; misuse of pack flags can produce non-obvious grouping/alignment outcomes.
- **Study notes:**  
  - Treat this as façade API; real behavior is determined by internal grouping plus base `GtkCellArea` attribute/focus/editing machinery.

