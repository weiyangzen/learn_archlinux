# Research: sources/desktop/gtk/gtk/gtkcsstransformvalueprivate.h

Source group: `group-010520-0a3b37f94cd8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gtk/gtk/gtkcssstylepropertyimpl.c`
- **Purpose:** Central registration and parsing implementation for GTK CSS longhand properties; wires property name/id/flags/affects metadata to parse functions and initial values.
- **Important symbols/configuration:** `gtk_css_style_property_register()`, `GtkStylePropertyFlags` (`INHERIT`, `ANIMATED`), many `*_parse` functions, `_gtk_css_style_property_init_properties()`, ordering asserts (`G_STATIC_ASSERT`) and explicit registration ordering comments.
- **Dependencies:** Heavy use of internal CSS value/parser modules (`gtkcssnumbervalue`, `gtkcsscolorvalue`, `gtkcssarrayvalue`, `gtkcsstransformvalue`, etc.), `GtkCssParser`, `GtkCssValue`, enums from `gtkcsstypesprivate.h`, plus Pango/GSK-related value constructors.
- **Integration role:** Defines the canonical property table used by style computation, inheritance, animation support, and invalidation behavior (`GtkCssAffects` flags).
- **Risks:** Property registration order is semantically significant (e.g., `color`, `dpi`, `font-size` first; border-style before border-width). ID mismatch or wrong affects/inherit flags can silently break computation/invalidation/animation behavior.
- **Study notes:** Treat this as the CSS property “schema + parser dispatch” layer; cross-read with `gtkcsstypesprivate.h` property enum and `gtkcssvaluesprivate.h` property groups.

### `sources/desktop/gtk/gtk/gtkcssstylepropertyprivate.h`
- **Purpose:** Private type/API definition for `GtkCssStyleProperty`.
- **Important symbols/configuration:** `GtkCssStyleProperty` fields (`initial_value`, `id`, `affects`, `inherit`, `animated`, `parse_value`, `query_value`), lookup/introspection APIs (`_lookup_by_id`, `_get_id`, `_is_inherit`, `_get_initial_value`).
- **Dependencies:** Extends `GtkStyleProperty`; depends on parser/value types and `GtkCssAffects`.
- **Integration role:** Contract between property registration, parsing, computation, and code that queries property metadata.
- **Risks:** Bitfield flags and IDs must stay consistent with registration code and enum ordering.
- **Study notes:** `gtk_css_font_family_value_parse` / `gtk_css_font_size_value_parse` are exposed here as shared helpers.

### `sources/desktop/gtk/gtk/gtkcsstransformvalue.c`
- **Purpose:** Implements CSS `transform` value type lifecycle: parse, compute, compare, transition, print, and conversion to `GskTransform`.
- **Important symbols/configuration:** `GtkCssTransformType`, union `GtkCssTransform`, `_gtk_css_transform_value_parse()`, `gtk_css_transform_apply()`, `gtk_css_value_transform_transition()`, singleton `transform_none_singleton`.
- **Dependencies:** `gtkcssnumbervalueprivate.h`, parser API, Graphene matrices/vectors, `GskTransform`.
- **Integration role:** Backend for `transform` and icon-transform properties; supports animation interpolation and rendering transform construction.
- **Risks:** Mixed transform lists fall back to matrix interpolation; precision/compatibility issues can appear. Manual cleanup on parse failure is extensive and error-prone if extended.
- **Study notes:** Understand three paths: parsing function syntax, computing/normalizing units, and transition compatibility logic (type-by-type vs matrix fallback).

### `sources/desktop/gtk/gtk/gtkcsstransformvalueprivate.h`
- **Purpose:** Private declarations for transform CSS value APIs.
- **Important symbols/configuration:** `_gtk_css_transform_value_new_none()`, `_gtk_css_transform_value_parse()`, `gtk_css_transform_value_get_transform()`.
- **Dependencies:** Parser/tokenizer and base `GtkCssValue` internals.
- **Integration role:** Header bridge consumed by property parsers and style/render code.
- **Risks:** Private API stability only within GTK internals.
- **Study notes:** Minimal surface; implementation behavior lives entirely in `gtkcsstransformvalue.c`.

### `sources/desktop/gtk/gtk/gtkcsstransientnode.c`
- **Purpose:** CSS node subtype for transient styling contexts that suppress animation progression.
- **Important symbols/configuration:** `gtk_css_transient_node_update_style()` forces timestamp `0`; `gtk_css_transient_node_new()` clones parent declaration and sets invisible.
- **Dependencies:** `GtkCssNode` base class internals.
- **Integration role:** Used where style snapshotting/temporary nodes should not run normal time-based animations.
- **Risks:** Depends on base-class `update_style` semantics with timestamp handling.
- **Study notes:** Key behavior is tiny but important: “no animations” via timestamp override.

### `sources/desktop/gtk/gtk/gtkcsstransientnodeprivate.h`
- **Purpose:** Private type declaration for `GtkCssTransientNode`.
- **Important symbols/configuration:** GObject type macros, constructor `gtk_css_transient_node_new()`.
- **Dependencies:** `gtkcssnodeprivate.h`.
- **Integration role:** Enables internal instantiation/use of transient CSS nodes.
- **Risks:** None beyond standard private type coupling.
- **Study notes:** Struct adds no fields beyond base node.

### `sources/desktop/gtk/gtk/gtkcsstransition.c`
- **Purpose:** Implements one CSS transition animation object (`GtkStyleAnimation` subclass-like struct).
- **Important symbols/configuration:** `_gtk_css_transition_new()`, `gtk_css_transition_apply_values()`, `gtk_css_transition_advance()`, progress via `GtkProgressTracker`, easing via `_gtk_css_ease_value_transform`.
- **Dependencies:** `gtkcsseasevalueprivate.h`, `gtkprogresstrackerprivate.h`, animated style APIs.
- **Integration role:** Drives per-property animated values during style updates.
- **Risks:** Transition returns `NULL` if value classes mismatch (handled by fallback to end value in apply path). Correct timestamps/duration units are critical.
- **Study notes:** `finished` mirrors tracker state; object is advanced by cloning + progressing tracker.

### `sources/desktop/gtk/gtk/gtkcsstransitionprivate.h`
- **Purpose:** Private declarations for transition creation/introspection.
- **Important symbols/configuration:** `_gtk_css_transition_new()`, `_gtk_css_transition_get_property()`, `_gtk_css_transition_is_transition()`.
- **Dependencies:** `GtkStyleAnimation` and progress tracker internals.
- **Integration role:** Used by animation orchestration code in style subsystem.
- **Risks:** Internal API only; strong coupling to animation engine.
- **Study notes:** No extra class data beyond parent.

### `sources/desktop/gtk/gtk/gtkcsstypes.c`
- **Purpose:** Utility implementations for CSS change/unit/state enums.
- **Important symbols/configuration:** `gtk_css_change_print()`, `gtk_css_change_to_string()`, `gtk_css_unit_get_dimension()`, `gtk_css_pseudoclass_name()`.
- **Dependencies:** `gtkcsstypesprivate.h`, number value internals.
- **Integration role:** Debug/logging, parser validation helpers, and pseudoclass naming.
- **Risks:** Mapping tables must stay synchronized with enum definitions/bit layout.
- **Study notes:** Good reference for semantic grouping of `GtkCssChange` flags.

### `sources/desktop/gtk/gtk/gtkcsstypesprivate.h`
- **Purpose:** Core internal CSS type definitions: property IDs, change masks, affects flags, units, enums, helpers.
- **Important symbols/configuration:** `GtkCssChange` bitmask layout/shifts, `GtkCssAffects`, `GTK_CSS_PROPERTY_*` enum, shorthand enum, many CSS semantic enums, hash helpers, inline remap helpers (`_gtk_css_change_for_sibling/child`).
- **Dependencies:** GLib/GSK/GTK enums.
- **Integration role:** Foundational contract shared across parser, style matching, invalidation, and rendering layers.
- **Risks:** Any enum reordering or bit changes are high-impact; many static maps/asserts elsewhere rely on exact indices.
- **Study notes:** Treat as the CSS engine ABI (internal) for IDs and invalidation semantics.

### `sources/desktop/gtk/gtk/gtkcssunsetvalue.c`
- **Purpose:** Implements CSS `unset` keyword value behavior.
- **Important symbols/configuration:** `_gtk_css_unset_value_new()`, `gtk_css_value_unset_compute()` chooses inherit vs initial based on property metadata.
- **Dependencies:** inherit/initial value singletons and style property lookup APIs.
- **Integration role:** Resolves `unset` during computation stage into concrete value path.
- **Risks:** Correctness depends on accurate `_gtk_css_style_property_is_inherit()` metadata.
- **Study notes:** `transition` intentionally returns `NULL`; printing is literal `"unset"`.

### `sources/desktop/gtk/gtk/gtkcssunsetvalueprivate.h`
- **Purpose:** Private declaration of unset value constructor.
- **Important symbols/configuration:** `_gtk_css_unset_value_new()`.
- **Dependencies:** base `GtkCssValue` internals.
- **Integration role:** Tiny glue header.
- **Risks:** None notable.
- **Study notes:** All behavior is in `.c`.

### `sources/desktop/gtk/gtk/gtkcssvalue.c`
- **Purpose:** Base infrastructure for immutable refcounted `GtkCssValue` polymorphic objects.
- **Important symbols/configuration:** `gtk_css_value_alloc/ref/unref`, `gtk_css_value_compute`, `resolve`, `equal`, `transition`, `print`, dynamic-value APIs, optional `CSS_VALUE_ACCOUNTING`.
- **Dependencies:** `gtkcssvalueprivate.h`, style/provider internals, GLib boxed type system.
- **Integration role:** Common runtime for every CSS value subtype.
- **Risks:** Contract expects subtype vtables to be correct; misuse of flags (`is_computed`, `contains_current_color`) can produce wrong fast-path behavior.
- **Study notes:** Critical to understand ownership rules and class equality requirement in transitions.

### `sources/desktop/gtk/gtk/gtkcssvalueprivate.h`
- **Purpose:** Private interface/type class for CSS value subtypes.
- **Important symbols/configuration:** `GTK_CSS_VALUE_BASE` layout, `GtkCssValueClass` vfuncs (`compute`, `resolve`, `equal`, `transition`, etc.), `GtkCssComputeContext`, inline ref/unref/flag accessors.
- **Dependencies:** CSS types, variable set, style provider.
- **Integration role:** Defines subtype implementation contract and compute context data passed through style resolution.
- **Risks:** Macro/base layout must remain binary-consistent for all subtype structs.
- **Study notes:** Inline ref/unref is optimized fast path; falls back to out-of-line unref for final release.

### `sources/desktop/gtk/gtk/gtkcssvaluesprivate.h`
- **Purpose:** Internal property grouping tables and mapping for “used” properties.
- **Important symbols/configuration:** arrays like `core_props`, `background_props`, `font_props`, `animation_props`; `used_props` and `used_props_map`; static assert on map size.
- **Dependencies:** Property enum IDs from `gtkcsstypesprivate.h`.
- **Integration role:** Drives grouped operations over property subsets (style storage/processing optimizations).
- **Risks:** Extremely sensitive to enum/index drift; map correctness is mandatory.
- **Study notes:** Useful index for where GTK distinguishes computed vs “used” color/image-like properties.

### `sources/desktop/gtk/gtk/gtkcssvariableset.c`
- **Purpose:** Implements CSS custom property variable set with inheritance, lookup, copy, equality, ID listing, and cycle resolution.
- **Important symbols/configuration:** `GtkCssVariableSet` refcount + hash table; `gtk_css_variable_set_resolve_cycles()` DFS using `stack` and `unvisited_variables`; parent chaining.
- **Dependencies:** `gtkcsscustompropertypoolprivate.h`, `GtkCssVariableValue` internals, GLib hash/array utilities.
- **Integration role:** Storage and resolution scaffold for CSS variables in style computation.
- **Risks:** Cycle handling removes offending variables; behavior depends on correct reference graph in `GtkCssVariableValue`. Parent pointer identity is part of equality.
- **Study notes:** IDs are pooled/refcounted; lookup can return source set for scoping/debug.

### `sources/desktop/gtk/gtk/gtkcssvariablesetprivate.h`
- **Purpose:** Private struct/API for variable sets.
- **Important symbols/configuration:** `GtkCssVariableSet` fields (`ref_count`, `variables`, `parent`) and full management API.
- **Dependencies:** variable value private header.
- **Integration role:** Shared internal contract for parser/computation code using CSS variables.
- **Risks:** Manual refcounted non-GObject type; callers must balance refs.
- **Study notes:** Supports explicit parent chaining, not implicit copy-on-write.

### `sources/desktop/gtk/gtk/gtkcsswidgetnode.c`
- **Purpose:** CSS node binding to a live `GtkWidget`; handles style provider/frame clock access and style change notification to widget.
- **Important symbols/configuration:** class hooks `validate`, `queue_validate`, `dequeue_validate`, `get_style_provider`, `get_frame_clock`; tick callback invalidation; `last_updated_style` tracking.
- **Dependencies:** widget/root/settings/style-context internals, animated style helpers.
- **Integration role:** Bridge between CSS node graph and widget lifecycle/restyle pipeline.
- **Risks:** Correct callback management (`validate_cb_id`) and widget destruction handling are crucial to avoid stale pointers/callback leaks.
- **Study notes:** Animation frame clock is disabled when settings disable animations.

### `sources/desktop/gtk/gtk/gtkcsswidgetnodeprivate.h`
- **Purpose:** Private type declaration for widget-backed CSS node.
- **Important symbols/configuration:** struct fields (`widget`, `validate_cb_id`, `last_updated_style`), constructor/accessors.
- **Dependencies:** `gtkcssnodeprivate.h`, `GtkWidget`.
- **Integration role:** Internal API for widget/CSS integration points.
- **Risks:** `widget` may be nulled by `gtk_css_widget_node_widget_destroyed()`.
- **Study notes:** Consumers must tolerate undefined contents after widget destruction.

### `sources/desktop/gtk/gtk/gtkcustomfilter.c`
- **Purpose:** Public `GtkFilter` implementation that delegates matching to user callback.
- **Important symbols/configuration:** `gtk_custom_filter_new()`, `gtk_custom_filter_set_filter_func()`, vfuncs `match`/`get_strictness`, `dispose` user destroy handling.
- **Dependencies:** `GtkFilter` base class and GLib callback conventions.
- **Integration role:** Convenience filter primitive for list models/views.
- **Risks:** User data lifecycle correctness depends on `user_destroy`; changing function always triggers `GTK_FILTER_CHANGE_DIFFERENT`.
- **Study notes:** `NULL` callback means “match all”.

### `sources/desktop/gtk/gtk/gtkcustomfilter.h`
- **Purpose:** Public API for `GtkCustomFilter`.
- **Important symbols/configuration:** `GtkCustomFilterFunc`, `gtk_custom_filter_new`, `gtk_custom_filter_set_filter_func`.
- **Dependencies:** public `gtkfilter.h`.
- **Integration role:** Exposes callback-based filtering to applications.
- **Risks:** Header enforces inclusion via `<gtk/gtk.h>`.
- **Study notes:** Contract explicitly requires caller to signal changes when callback behavior changes.

### `sources/desktop/gtk/gtk/gtkcustomlayout.c`
- **Purpose:** Public `GtkLayoutManager` implementation using callback functions, intended as migration aid from old widget size vfuncs.
- **Important symbols/configuration:** `gtk_custom_layout_new()`, overrides `get_request_mode`, `measure`, `allocate`; stores three function pointers.
- **Dependencies:** `GtkLayoutManager` APIs.
- **Integration role:** Adapter layer for custom layout logic without subclassing full layout manager behavior.
- **Risks:** `measure` and `allocate` must be non-NULL; no guard inside vfunc calls beyond constructor checks.
- **Study notes:** Request mode callback is optional; default fallback uses parent class behavior.

### `sources/desktop/gtk/gtk/gtkcustomlayout.h`
- **Purpose:** Public declarations/types for callback-driven layout manager.
- **Important symbols/configuration:** `GtkCustomRequestModeFunc`, `GtkCustomMeasureFunc`, `GtkCustomAllocateFunc`, `gtk_custom_layout_new`.
- **Dependencies:** public `gtklayoutmanager.h`.
- **Integration role:** API surface for apps porting legacy container logic.
- **Risks:** Function contracts for outputs/baselines must be honored by callers.
- **Study notes:** Designed as transition convenience, not a fully opinionated layout system.

### `sources/desktop/gtk/gtk/gtkcustomsorter.c`
- **Purpose:** Public `GtkSorter` implementation that delegates comparison to user callback.
- **Important symbols/configuration:** `gtk_custom_sorter_new()`, `gtk_custom_sorter_set_sort_func()`, vfuncs `compare`/`get_order`, dispose cleanup.
- **Dependencies:** `GtkSorter`, `gtk_ordering_from_cmpfunc`.
- **Integration role:** Convenience sorting primitive for list models.
- **Risks:** `NULL` callback yields all-equal and `GTK_SORTER_ORDER_NONE`; callers must emit changed notifications when comparator semantics change.
- **Study notes:** Setter triggers `GTK_SORTER_CHANGE_DIFFERENT` unconditionally.

### `sources/desktop/gtk/gtk/gtkcustomsorter.h`
- **Purpose:** Public API for `GtkCustomSorter`.
- **Important symbols/configuration:** type declaration + constructor/setter.
- **Dependencies:** `gtkexpression.h`, `gtksorter.h`.
- **Integration role:** Exposes callback-based sorting to applications.
- **Risks:** Inclusion guard requires `<gtk/gtk.h>`.
- **Study notes:** `GCompareDataFunc` signature semantics apply.

### `sources/desktop/gtk/gtk/gtkdbusinterfaces.xml`
- **Purpose:** D-Bus interface spec for `org.Gtk.MountOperationHandler`.
- **Important symbols/configuration:** Methods `AskPassword`, `AskQuestion`, `ShowProcesses`, `Close`; typed args and response detail dictionaries (`a{sv}`) with documented keys.
- **Dependencies:** GLib/GIO D-Bus code generation/consumption (outside this snippet).
- **Integration role:** IPC contract for mount-operation dialogs and user responses.
- **Risks:** Interface is stringly-typed via dict keys; clients/servers must keep exact key names/types aligned.
- **Study notes:** Comments document repeated-call semantics for same `id` (update existing dialog).

### `sources/desktop/gtk/gtk/gtkdebug.h`
- **Purpose:** Public debug flag definitions and accessors.
- **Important symbols/configuration:** `GtkDebugFlags` bitmask, `GTK_DEBUG_CHECK(type)` macro, `gtk_get_debug_flags()` / `gtk_set_debug_flags()`.
- **Dependencies:** GLib/GDK types; compile-time availability annotations.
- **Integration role:** Runtime diagnostics and inspector/debug feature toggles.
- **Risks:** Some flags are meaningful only in debug-enabled GTK builds.
- **Study notes:** Header includes historical and versioned flag docs (`Since:` notes).

### `sources/desktop/gtk/gtk/gtkdialogerror.c`
- **Purpose:** Defines quark getter for GTK dialog async error domain.
- **Important symbols/configuration:** `gtk_dialog_error_quark()` returns static-string quark `"gtk-dialog-error-quark"`.
- **Dependencies:** GLib quark system.
- **Integration role:** Error-domain anchor for async dialog APIs.
- **Risks:** None; minimal stable utility.
- **Study notes:** Pairs with enum in header.

### `sources/desktop/gtk/gtk/gtkdialogerror.h`
- **Purpose:** Public error domain and enum for async dialog operations.
- **Important symbols/configuration:** `GTK_DIALOG_ERROR` macro, `GtkDialogError` (`FAILED`, `CANCELLED`, `DISMISSED`), `gtk_dialog_error_quark()`.
- **Dependencies:** GDK/GLib types and availability macros.
- **Integration role:** Standardized error reporting contract for dialog async APIs.
- **Risks:** Callers must distinguish user dismissal vs cancellation vs generic failure correctly.
- **Study notes:** Marked `Since: 4.10`; include guard enforces `<gtk/gtk.h>` usage.

