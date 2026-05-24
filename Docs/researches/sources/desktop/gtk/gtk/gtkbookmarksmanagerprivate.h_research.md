# Research: sources/desktop/gtk/gtk/gtkbookmarksmanagerprivate.h

Source group: `group-010509-8d1a16f0ba64`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gtk/gtk/gtkbitset.c`
- **Purpose:** Implements `GtkBitset` (unsigned-int set) and `GtkBitsetIter` using embedded roaring bitmap storage for fast set ops and iteration.
- **Important symbols/config:** `_GtkBitset { ref_count; roaring_bitmap_t roaring; }`; boxed types via `G_DEFINE_BOXED_TYPE`; full API for add/remove/range/rectangle/set algebra/shift/splice; iterator bridge casts `GtkBitsetIter` to `roaring_uint32_iterator_t` with `G_STATIC_ASSERT` size check.
- **Dependencies:** GLib object/memory/assert macros; roaring bitmap C implementation (`roaring/roaring.c`) and low-level `ra_*` init/clear helpers.
- **Integration role:** Core utility for selection/index tracking in GTK (notably `GtkSelectionModel` workflows), with iterator API for efficient traversal.
- **Risks:** Inclusive/exclusive range semantics are mixed and easy to misuse; APIs returning `0` for “not found” can be ambiguous with valid value `0`; manual refcounting (not `GObject`) requires strict ownership discipline; shift/splice can be costly on very large sets.
- **Study notes:** Read `splice` carefully (remove + partition + shift + union); note overflow guards in range ops; equality/union/intersect/subtract all delegate to roaring in-place ops.

## `sources/desktop/gtk/gtk/gtkbitset.h`
- **Purpose:** Public API contract for `GtkBitset` and opaque stack `GtkBitsetIter`.
- **Important symbols/config:** `GTK_TYPE_BITSET`; creation/query/mutation/set-algebra/shift/splice declarations; `GtkBitsetIter` opaque storage (`gpointer private_data[10]`); availability tags (`GDK_AVAILABLE_IN_ALL`, iterator type in `4.6`).
- **Dependencies:** `<gtk/gtktypes.h>`, GLib type system, compile guards requiring inclusion via `<gtk/gtk.h>`.
- **Integration role:** Stable ABI surface used by higher-level GTK models and selection/filtering code.
- **Risks:** ABI relies on private iterator storage size matching backend iterator requirements; consumers must honor iterator init-before-use rules.

## `sources/desktop/gtk/gtk/gtkbookmarklist.c`
- **Purpose:** `GtkBookmarkList` `GObject` implementing `GListModel` of `GFileInfo` from bookmark (`.xbel`) data, loaded asynchronously and monitored for file changes.
- **Important symbols/config:** Properties `filename`, `attributes`, `io-priority`, `loading`, `n-items`, `item-type`; state fields `GCancellable`, `GFileMonitor`, `GBookmarkFile`, `GSequence *items`; async callback `got_file_info`.
- **Dependencies:** Gio async file APIs, `GBookmarkFile`, `GSequence`, `GListModel` interface.
- **Integration role:** Feeds UI components with recent/bookmarked file info, enriching `GFileInfo` with `standard::file`, `recent::private`, `recent::applications`.
- **Risks:** Item order is completion-order (explicitly undefined), so UI relying on stable ordering may break; monitor can trigger frequent reloads; loading counter/cancellation logic must stay consistent to keep `loading` property accurate.
- **Study notes:** Reload flow is `stop_loading` -> clear model -> parse URIs -> spawn `g_file_query_info_async` per URI -> decrement `loading` on callback completion.

## `sources/desktop/gtk/gtk/gtkbookmarklist.h`
- **Purpose:** Public type and API for bookmark-backed async list model.
- **Important symbols/config:** `G_DECLARE_FINAL_TYPE(GtkBookmarkList, ..., GObject)`; constructor `gtk_bookmark_list_new(filename, attributes)`; attribute/IO-priority setters/getters; `is_loading`.
- **Dependencies:** Gio and GDK headers; compile guard for umbrella include.
- **Integration role:** Consumer-facing entry point for recent/bookmark listing in GTK apps/widgets.
- **Risks:** API implies async incremental population; callers must handle dynamic `n-items` changes and loading transitions.

## `sources/desktop/gtk/gtk/gtkbookmarksmanager.c`
- **Purpose:** Internal manager for GTK bookmarks file lifecycle: load/parse/monitor/list/insert/remove/reorder/label/builtin detection.
- **Important symbols/config:** Bookmark file paths: current `~/.config/gtk-3.0/bookmarks`, legacy `~/.gtk-bookmarks`; parsing format `URI [label]`; change callback mechanism (`GtkBookmarksChangedFunc`); persistent save via `g_file_replace_contents`.
- **Dependencies:** Gio file/monitor/cancellable APIs, GSList utilities, i18n (`_()`), deprecated file chooser error domain/types.
- **Integration role:** Backend service for file chooser/bookmark UIs, including migration from legacy bookmark file.
- **Risks:** Plain-text parser is simple (space-separated label, no escaping model); asynchronous monitor reload can race with writes conceptually (though file replace is atomic-ish at FS layer); error reporting tied to deprecated chooser error enums.
- **Study notes:** `find_bookmark_link_for_file` is central to all CRUD ops; “builtin” classification depends on XDG user dirs and excludes desktop/templates/public-share.

## `sources/desktop/gtk/gtk/gtkbookmarksmanagerprivate.h`
- **Purpose:** Private declarations for bookmark manager structs and internal functions.
- **Important symbols/config:** `GtkBookmarksManager` fields (`bookmarks`, monitor, callback, cancellable); `GtkBookmark { GFile *file; char *label; }`; full internal API signatures.
- **Dependencies:** Gio types (`GFile`, `GFileMonitor`, `GUserDirectory`, `GCancellable`).
- **Integration role:** Internal contract shared by file chooser and bookmark-management implementation units.
- **Risks:** Raw struct exposure means no encapsulation barriers inside GTK internals; ownership expectations must be respected manually.

## `sources/desktop/gtk/gtk/gtkboolfilter.c`
- **Purpose:** Implements `GtkBoolFilter`, a `GtkFilter` subclass evaluating a boolean `GtkExpression` per item.
- **Important symbols/config:** Fields `invert`, `expression`; properties `expression` and `invert`; overrides `match` and `get_strictness`; change notifications via `gtk_filter_changed(...)`.
- **Dependencies:** GtkFilter framework, GtkExpression evaluation, GLib `GValue`.
- **Integration role:** Plug-in filter component for list/filter models where predicate logic is expressed declaratively.
- **Risks:** If expression is `NULL` or evaluation fails, all items fail match; expression type is runtime-checked to `G_TYPE_BOOLEAN`; rewatch semantics (`DIFFERENT_REWATCH`) matter for model observers.
- **Study notes:** `invert` flips final predicate only; strictness is `NONE` without expression, `SOME` otherwise.

## `sources/desktop/gtk/gtk/gtkboolfilter.h`
- **Purpose:** Public API for `GtkBoolFilter`.
- **Important symbols/config:** constructor `gtk_bool_filter_new()`, expression getter/setter, invert getter/setter, final type declaration.
- **Dependencies:** `gtkexpression.h`, `gtkfilter.h`.
- **Integration role:** Public filter primitive for GTK model pipelines.
- **Risks:** Callers must pass boolean-valued expressions; otherwise setter precondition fails.

## `sources/desktop/gtk/gtk/gtkborder.c`
- **Purpose:** Minimal boxed-type utility implementation for `GtkBorder` allocation/copy/free.
- **Important symbols/config:** `gtk_border_new`, `gtk_border_copy` (memcpy), `gtk_border_free`, boxed type registration.
- **Dependencies:** GLib allocation and boxed type macros.
- **Integration role:** Common geometry helper used across style/layout APIs.
- **Risks:** POD copy semantics are fine here but assume struct remains trivially copyable.

## `sources/desktop/gtk/gtk/gtkborder.h`
- **Purpose:** Defines `GtkBorder` struct and public boxed API.
- **Important symbols/config:** Struct fields `gint16 left/right/top/bottom`; `GTK_TYPE_BORDER`; autoptr cleanup.
- **Dependencies:** GLib object types, GDK availability macros.
- **Integration role:** Shared ABI type for border/padding-like geometry values.
- **Risks:** `gint16` range limits side widths; consumers must avoid overflow when converting from larger units.

## `sources/desktop/gtk/gtk/gtkbox.c`
- **Purpose:** `GtkBox` widget API and behavior wrapper around `GtkBoxLayout`, plus buildable child-adding integration.
- **Important symbols/config:** Properties: `orientation`, `spacing`, `homogeneous`, `baseline-child`, `baseline-position`; child API (`append/prepend/insert/remove/reorder`); request/expand behavior in widget class overrides.
- **Dependencies:** `GtkWidget`, `GtkBoxLayout`, `GtkOrientable`, `GtkBuildable` interfaces, widget private helpers.
- **Integration role:** High-level container widget exposed to applications; delegates actual geometry logic to layout manager.
- **Risks:** Child-parent preconditions enforced strongly; misuse triggers runtime warnings; baseline settings only meaningful for specific orientations/alignments.
- **Study notes:** Property getters/setters proxy directly into layout manager; buildable `add_child` accepts only widgets locally, otherwise defers to parent buildable iface.

## `sources/desktop/gtk/gtk/gtkbox.h`
- **Purpose:** Public `GtkBox` type and method declarations.
- **Important symbols/config:** Legacy-style type macros plus struct declarations; public mutators/accessors for spacing/homogeneous/baseline and child management; baseline-child APIs marked `GDK_AVAILABLE_IN_4_12`.
- **Dependencies:** `gtkwidget.h`, GTK type system.
- **Integration role:** Application-facing container API.
- **Risks:** Mixed legacy macro style + modern APIs; users must follow parentage constraints before append/reorder/remove.

## `sources/desktop/gtk/gtk/gtkboxlayout.c`
- **Purpose:** Core allocation/measurement algorithm for single-axis layout with spacing, homogeneity, expand distribution, and baseline handling.
- **Important symbols/config:** `GtkBoxLayout` fields (`homogeneous`, `spacing`, `orientation`, `baseline_position`, `baseline_child`); overrides `measure` and `allocate`; helper algorithms `distribute_remaining_size`, `compute_*` functions; CSS `border-spacing` contribution merged with explicit spacing.
- **Dependencies:** `GtkLayoutManager`, orientable interface, widget measure/allocate APIs, CSS node/style internals, size request utilities.
- **Integration role:** Layout engine used by `GtkBox` (and potentially other containers) to compute preferred sizes and final child allocations.
- **Risks:** Algorithmic complexity is non-trivial (binary-search loops, special cases for inconstant request modes), so regressions can hide in edge cases; baseline math differs between horizontal/vertical modes; reliance on private CSS internals ties behavior to style engine details.
- **Study notes:** Key mental model: compute visible/expand counts, reserve spacing, assign minimum/natural, distribute remainder (natural then expand), then allocate positions respecting RTL for horizontal orientation.

## `sources/desktop/gtk/gtk/gtkboxlayout.h`
- **Purpose:** Public API for `GtkBoxLayout`.
- **Important symbols/config:** constructor by orientation; homogeneous/spacing/baseline property accessors; baseline-child APIs introduced in 4.12.
- **Dependencies:** `gtkenums.h`, `gtklayoutmanager.h`.
- **Integration role:** Lets apps/custom widgets use box layout manager directly without `GtkBox`.
- **Risks:** Public surface hides many behavioral nuances from `.c`; consumers should test baseline + expand + request-mode combinations.

## `sources/desktop/gtk/gtk/gtkbuildable.c`
- **Purpose:** Implements `GtkBuildable` interface plumbing and internal dispatch helpers used by `GtkBuilder`.
- **Important symbols/config:** Interface registration `G_DEFINE_INTERFACE`; dispatch functions for set/get ID, add child, parser finished, construct child, custom tag start/end/finished, internal child retrieval.
- **Dependencies:** GObject interface system, GtkBuilder, private header exposing internal helper entry points.
- **Integration role:** Central runtime bridge between XML builder parser and object-specific construction hooks.
- **Risks:** Many operations require iface vfunc presence (some enforced with `g_return_*`), so implementors must provide expected hooks; fallback ID storage uses object data key string.
- **Study notes:** Public API mainly exposes `get_buildable_id`; most other helpers are private glue used during builder parsing.

## `sources/desktop/gtk/gtk/gtkbuildable.h`
- **Purpose:** Public interface/type definitions for buildable objects and builder sub-parser protocol.
- **Important symbols/config:** `GtkBuildableIface` vtable contract; `GtkBuildableParser` callbacks (`start_element`, `end_element`, `text`, `error`); parse-context helper APIs.
- **Dependencies:** `gtkbuilder.h`, GType interface macros.
- **Integration role:** Extension mechanism allowing widgets/objects to customize UI XML deserialization.
- **Risks:** Incorrect custom parser implementations can corrupt parse state or leak user data; vfunc expectations are subtle and order-dependent.

## `sources/desktop/gtk/gtk/gtkbuildableprivate.h`
- **Purpose:** Private declarations for internal buildable dispatch functions.
- **Important symbols/config:** Prototypes for internal wrappers used by parser/builder internals.
- **Dependencies:** `gtkbuildable.h`.
- **Integration role:** Internal include point for GTK source files (e.g., builder parsers) needing direct dispatch helpers.
- **Risks:** Private API, not stable for external consumers.

## `sources/desktop/gtk/gtk/gtkbuilder-menus.c`
- **Purpose:** Implements GTK Builder subparser for `<menu>` XML into `GMenu`/`GMenuItem` object graphs.
- **Important symbols/config:** Stack-like `frame` chain; `GtkBuilderMenuState` holding parse context, current attribute parsing state, translation flags/context; entry points `_gtk_builder_menu_start/_end`; subparser callbacks for start/end/text/error.
- **Dependencies:** GTK builder private APIs, `GtkBuildableParseContext`, Gio menu model APIs, GVariant parsing, gettext translation helpers.
- **Integration role:** Enables declarative menu construction in UI files, including sections/submenus/links/typed attributes and translatable strings.
- **Risks:** XML structure constraints are strict; invalid type strings or unexpected text yield parse errors; state machine correctness depends on push/pop pairing; attribute text parsing uses `GVariant` semantics when `type` is specified.
- **Study notes:** Parser is frame-driven: entering `<item>/<submenu>/<section>/<link>/<attribute>` pushes context; end element pops and optionally commits attribute value to current `GMenuItem`.

