# Research: sources/desktop/gtk/gtk/deprecated/gtkcellareaboxcontextprivate.h

Source group: `group-010572-1ccc97ad8ec0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/gtk/gtk/deprecated/gtkcellareaboxcontext.c`
- Purpose: Implements `GtkCellAreaBoxContext`, the `GtkCellAreaContext` subclass that caches per-group min/natural sizes and computes aligned/expanded allocations for `GtkCellAreaBox`.
- Important symbols/configuration: `CachedSize`; private caches `base_widths/base_heights` plus `widths/heights` hash tables keyed by `for_size`; group flags `expand[]`/`align[]`; key routines `_gtk_cell_area_box_context_sum()`, `_gtk_cell_area_box_context_get_requests()`, `allocate_for_orientation()`.
- Dependencies: `GtkCellAreaContext` base API, `GtkCellAreaBox` internals (`_gtk_cell_area_box_group_visible()`), `GtkOrientable`, `gtk_distribute_natural_allocation()`, GLib containers (`GArray`, `GHashTable`).
- Integration role: Central geometry accumulator between row measurement and final group allocation in deprecated cell-area box layouts; exposes private push/get APIs consumed by `GtkCellAreaBox`.
- Risks: Array-size consistency is assumed across all group arrays/flags; visibility/alignment/spacings are subtle and easy to regress; hash cache growth can be large for many distinct `for_size` values.
- Study notes: Trace flow as `init_groups -> push_group_* -> sum/push_preferred_* -> get_orientation_allocs`; pay attention to handling of invisible groups and “last visible aligned group” logic.

### FILE: `sources/desktop/gtk/gtk/deprecated/gtkcellareaboxcontextprivate.h`
- Purpose: Private header declaring `GtkCellAreaBoxContext` type and its internal APIs.
- Important symbols/configuration: type macros for `_gtk_cell_area_box_context_get_type()`, group init/push/get functions, `GtkCellAreaBoxAllocation` struct, `_gtk_cell_area_box_context_get_orientation_allocs()`.
- Dependencies: deprecated `GtkCellAreaContext`, `GtkCellAreaBox`, `GtkCellRenderer`, `GtkRequestedSize`.
- Integration role: Contract used internally by area/box code to mutate and query cached group geometry.
- Risks: Private API surface is broad; callers must obey group index and lifecycle rules (reset/init groups before use).
- Study notes: Map function pairs (`push_*`/`get_*`) and note that “for-width/for-height” variants use separate hash-backed caches.

### FILE: `sources/desktop/gtk/gtk/deprecated/gtkcellareaboxprivate.h`
- Purpose: Tiny private bridge for `GtkCellAreaBox` visibility state.
- Important symbols/configuration: `_gtk_cell_area_box_group_visible(GtkCellAreaBox*, int)`.
- Dependencies: `gtkcellareabox.h`.
- Integration role: Allows box-context allocation code to skip/align groups based on runtime visibility.
- Risks: If visibility semantics change, box-context allocation behavior changes indirectly.
- Study notes: This single helper is a key branch condition in summation/allocation loops.

### FILE: `sources/desktop/gtk/gtk/deprecated/gtkcellareacontext.c`
- Purpose: Implements base `GtkCellAreaContext` object: stores area pointer, aggregate min/natural sizes, and allocated width/height.
- Important symbols/configuration: properties `area`, `minimum-width`, `natural-width`, `minimum-height`, `natural-height`; virtuals `reset`, `allocate`; push APIs `gtk_cell_area_context_push_preferred_width/height`.
- Dependencies: GObject property/signal machinery; used by `GtkCellArea` implementations.
- Integration role: Shared context state and API contract for all deprecated cell-area measurement workflows.
- Risks: Documentation says allocation may be `-1` after reset, but reset code sets allocation to `0`; consumers relying on docs vs implementation can diverge.
- Study notes: Understand notify behavior (`freeze/thaw`) to avoid notification storms in repeated measurement updates.

### FILE: `sources/desktop/gtk/gtk/deprecated/gtkcellareacontext.h`
- Purpose: Public deprecated header for `GtkCellAreaContext` type and virtual interface.
- Important symbols/configuration: `GtkCellAreaContextClass` vfuncs (`allocate`, `reset`, `get_preferred_*_for_*`), public getters/pushers, deprecation markers (`GDK_DEPRECATED_IN_4_10`).
- Dependencies: deprecated `gtkcellarea.h`.
- Integration role: API boundary between cell-area clients (views/layout) and cell-area implementations.
- Risks: Deprecated and scheduled for GTK5 removal; new code should avoid coupling here.
- Study notes: Differentiate client-side query APIs vs implementation-side “push preferred” APIs.

### FILE: `sources/desktop/gtk/gtk/deprecated/gtkcellareaprivate.h`
- Purpose: Private helper declaration for setting cell-data funcs with proxy object indirection.
- Important symbols/configuration: `_gtk_cell_area_set_cell_data_func_with_proxy(...)`.
- Dependencies: `gtkcellarea.h`, `GtkCellRenderer`, `GFunc`.
- Integration role: Used by `GtkCellLayout` default implementation to preserve correct callback “owner” object semantics.
- Risks: Type-erased callback bridge (`GFunc`, `gpointer`) is flexible but easier to misuse.
- Study notes: This exists specifically to avoid circular header dependencies while keeping API stability.

### FILE: `sources/desktop/gtk/gtk/deprecated/gtkcelleditable.c`
- Purpose: Implements `GtkCellEditable` interface setup and convenience signal emitters.
- Important symbols/configuration: interface property `editing-canceled`; signals `editing-done`, `remove-widget`; wrappers `gtk_cell_editable_start_editing/editing_done/remove_widget`.
- Dependencies: `GtkWidget` interface target, GObject interface property/signal APIs.
- Integration role: Standard editing lifecycle contract between `GtkCellRenderer` edit mode and transient editing widgets.
- Risks: `start_editing` wrapper directly calls interface vfunc; implementers must provide it.
- Study notes: Signal order expectation matters: `editing-done` should precede `remove-widget`.

### FILE: `sources/desktop/gtk/gtk/deprecated/gtkcelleditable.h`
- Purpose: Public deprecated interface declaration for editable cell widgets.
- Important symbols/configuration: `GtkCellEditableIface` signals + `start_editing` vfunc; deprecated helper APIs.
- Dependencies: `gtkwidget.h`, `GdkEvent`.
- Integration role: Required interface for editor widgets returned by `GtkCellRenderer::start_editing`.
- Risks: Deprecated path; modern GTK list widgets use direct widget composition instead.
- Study notes: Keep in mind this is an interface over `GtkWidget`, not a standalone object hierarchy.

### FILE: `sources/desktop/gtk/gtk/deprecated/gtkcelllayout.c`
- Purpose: Implements `GtkCellLayout` interface defaults, forwarding to underlying `GtkCellArea`, plus `GtkBuildable` custom tag parsing (`attributes`, `cell-packing`).
- Important symbols/configuration: default iface methods `pack_*`, `add_attribute`, `set_cell_data_func`, `reorder`, `get_cells`; buildable parsers and `_gtk_cell_layout_buildable_*` helpers.
- Dependencies: `gtkcellareaprivate.h`, builder internals (`gtkbuilderprivate.h`), GLib markup parsing.
- Integration role: Shared adapter layer so many widgets expose tree-column-like cell packing/config API.
- Risks: If `get_area()` returns `NULL`, operations log critical warnings and no-op; builder parsing paths can silently fail on malformed XML/property types.
- Study notes: The subclassing note in docs is important: calling layout methods in `init()` can force default cell area creation and ignore construct-time custom areas.

### FILE: `sources/desktop/gtk/gtk/deprecated/gtkcelllayout.h`
- Purpose: Public deprecated interface declaration for cell packing/attributes/data funcs.
- Important symbols/configuration: `GtkCellLayoutIface` vtable, `GtkCellLayoutDataFunc`, layout mutation APIs, `get_area`.
- Dependencies: deprecated cell renderer/area headers, buildable/builder headers.
- Integration role: Common API used by widgets like combo/tree column/cell view for model-to-renderer binding.
- Risks: Mostly deprecated in GTK 4.10+, with some pieces marked 4.20 no replacement.
- Study notes: `set_attributes(...)` varargs is convenient but type/arity mistakes are runtime-only.

### FILE: `sources/desktop/gtk/gtk/deprecated/gtkcelllayoutprivate.h`
- Purpose: Private declarations for `GtkBuildable` integration hooks of `GtkCellLayout`.
- Important symbols/configuration: `_gtk_cell_layout_buildable_custom_tag_start/end`, `_gtk_cell_layout_buildable_add_child`.
- Dependencies: public `gtkcelllayout.h`, builder types.
- Integration role: Lets `GtkBuilder` feed `<attributes>` and `<cell-packing>` sections into layout implementations.
- Risks: Private hook ABI must stay in sync with buildable callers.
- Study notes: Read together with parser bodies in `gtkcelllayout.c`.

### FILE: `sources/desktop/gtk/gtk/deprecated/gtkcellrenderer.c`
- Purpose: Core deprecated `GtkCellRenderer` base class: properties, measurement API, snapshot path, activation/editing lifecycle, and state translation.
- Important symbols/configuration: private fields (`mode`, `visible`, `sensitive`, align/padding/fixed size, edit state, bg color); signals `editing-canceled`, `editing-started`; vfunc defaults for request mode and size getters.
- Dependencies: GObject, `GtkSnapshot`, `GtkStyleContext`, state flags/types, `GtkCellEditable`.
- Integration role: Base behavior inherited by text/pixbuf/combo/accel renderers and used by tree/list legacy rendering paths.
- Risks: Potential logic bug in default `gtk_cell_renderer_real_get_aligned_area()` width-for-height branch (`aligned_area->height` is clamped using `aligned_area->width`); subclasses must call `gtk_cell_renderer_stop_editing()` correctly or `editing` state can stick.
- Study notes: Understand three layers: property state, size negotiation wrappers (respecting fixed size), then rendering/editing dispatch to subclass vfuncs.

### FILE: `sources/desktop/gtk/gtk/deprecated/gtkcellrenderer.h`
- Purpose: Public deprecated declaration of `GtkCellRenderer` API, enums, and class vfunc/signal contract.
- Important symbols/configuration: `GtkCellRendererState`, `GtkCellRendererMode`, class vfunc table (`snapshot`, `activate`, `start_editing`, size APIs), property helper APIs.
- Dependencies: `gtkcelleditable.h`, GTK geometry/state types.
- Integration role: Extension contract for renderer subclasses and consumption API for view/layout code.
- Risks: Deprecated for GTK4 list-widget architecture; many APIs have no direct replacement.
- Study notes: Separate “activation” vs “editing” modes carefully; mode gates behavior in base implementation.

### FILE: `sources/desktop/gtk/gtk/deprecated/gtkcellrendereraccel.c`
- Purpose: Implements `GtkCellRendererAccel` (text renderer subtype) for displaying/editing keyboard shortcuts.
- Important symbols/configuration: props `accel-key`, `accel-mods`, `keycode`, `accel-mode`; signals `accel-edited`, `accel-cleared`; internal `GtkCellEditableWidget` capturing key events and emitting edit completion.
- Dependencies: accelerator helpers (`gtk_accelerator_*`), key event controller, label/widget internals, `GtkCellEditable` interface.
- Integration role: Specialized renderer for editable accelerator columns in tree-like UIs.
- Risks: Key handling/grab lifecycle is delicate; invalid accelerator filtering differs by `accel-mode`; editing cancellation and clear/edit outcomes rely on key-path edge cases.
- Study notes: Follow path: renderer `start_editing` -> custom editable widget grabs keys -> emits renderer-level accel signals after `editing-done/remove-widget`.

### FILE: `sources/desktop/gtk/gtk/deprecated/gtkcellrendereraccel.h`
- Purpose: Public deprecated declaration of accelerator cell renderer type.
- Important symbols/configuration: `GtkCellRendererAccelMode` enum, `gtk_cell_renderer_accel_new()`.
- Dependencies: `gtkcellrenderertext.h`.
- Integration role: Small constructor/type surface for the accel renderer implementation.
- Risks: Deprecated and no replacement guidance beyond “app-specific implementation”.
- Study notes: `accel-mode` semantics are implemented in `.c` via validation/rendering paths.

### FILE: `sources/desktop/gtk/gtk/deprecated/gtkcellrenderercombo.c`
- Purpose: Implements `GtkCellRendererCombo` (text renderer subtype) that edits with a `GtkComboBox`.
- Important symbols/configuration: props `model`, `text-column`, `has-entry`; signal `changed`; editing flow handlers `gtk_cell_renderer_combo_start_editing()`, `_editing_done()`, `_changed()`, focus-out handling.
- Dependencies: combo box, entry/editable APIs, `GtkCellLayout` for non-entry combo renderer packing, `GtkTreeModel` iteration.
- Integration role: Legacy inline combo editing in tree/list cells with model-backed option lists.
- Risks: Requires valid `text-column`; focus loss auto-commits via editing-done path; model changes during editing can terminate edit flow (explicitly documented).
- Study notes: Two edit modes matter: free-text (`has-entry`) vs strict list selection (searches current text in model and sets active iter).

### FILE: `sources/desktop/gtk/gtk/deprecated/gtkcellrenderercombo.h`
- Purpose: Public deprecated header for combo cell renderer type/constructor.
- Important symbols/configuration: type macros and `gtk_cell_renderer_combo_new()`.
- Dependencies: deprecated tree model and text cell renderer headers.
- Integration role: Minimal API layer over combo renderer implementation.
- Risks: Deprecated in favor of widget-based list editing (`GtkDropDown` direction in docs).
- Study notes: Behavior is mostly property-driven and implemented in `.c`.

### FILE: `sources/desktop/gtk/gtk/deprecated/gtkcellrendererpixbuf.c`
- Purpose: Implements `GtkCellRendererPixbuf` for rendering icons/images (pixbuf/texture/icon-name/gicon), including expander open/closed variants.
- Important symbols/configuration: private `GtkImageDefinition *image_def`, `icon_size`, expander pixbuf/texture fields; overridden request-mode/size/snapshot methods; helper `take_image_definition()`.
- Dependencies: icon helper internals (`gtkiconhelperprivate.h`), style context classes, paintable snapshotting, GdkPixbuf/GdkTexture conversion.
- Integration role: Standard image renderer used in legacy tree/list cells and expander visuals.
- Risks: Likely bug in `PROP_PIXBUF_EXPANDER_CLOSED` setter: `texture_expander_closed` is created from `pixbuf_expander_open` instead of `pixbuf_expander_closed`; also mixed old/new image storage types increases state complexity.
- Study notes: Rendering path composes style-classed icon helper plus cell alignment/padding math; expander flags from base renderer choose alternate textures.

### FILE: `sources/desktop/gtk/gtk/deprecated/gtkcellrendererpixbuf.h`
- Purpose: Public deprecated declaration for pixbuf cell renderer type.
- Important symbols/configuration: type macros and `gtk_cell_renderer_pixbuf_new()`.
- Dependencies: deprecated `gtkcellrenderer.h`.
- Integration role: Constructor/type entry point for pixbuf renderer usage in cell layouts.
- Risks: Deprecated path for list rendering in GTK4+.
- Study notes: Most functional complexity is in the `.c` implementation; header is intentionally minimal.

