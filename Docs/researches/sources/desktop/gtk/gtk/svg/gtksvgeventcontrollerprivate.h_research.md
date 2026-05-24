# Research: sources/desktop/gtk/gtk/svg/gtksvgeventcontrollerprivate.h

Source group: `group-010612-8cabec5781b9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gtk/gtk/svg/gtksvgelement.c`
- **Purpose:** Core implementation of `SvgElement` lifecycle, style/value state (`specified/base/current`), tree operations, geometry/path caching, hit-testing, event propagation, and `<use>` shadow-tree cloning/reference remap.
- **Important symbols/config:** `CLONE_LIMIT` (15000), `SvgElement` caches (`path`, `measure`, `bounds`, `path_for.*`), GPA fields (`gpa.*`), `svg_element_get_current_*`, `svg_element_ensure_shadow_tree`.
- **Dependencies:** Heavy coupling to value system (`SvgValue` variants), element-type flags, filter/color-stop/animation modules, CSS node system, GSK path/transform/stroke APIs, Pango language handling.
- **Integration role:** Central runtime object used by parser/style resolver/renderer/input handling; this file is effectively SVG scene-graph behavior.
- **Risks:** Large ownership surface (mix of deep/shared refs), many `g_error`/`g_assert_not_reached` hard-fail paths, noted `/* FIXME: not quite right */` in stroke hit-testing, recursive clone complexity/cycle handling, subtle invalidation bugs possible in path/bounds caches.
- **Study notes:** Trace flows in this order: creation (`svg_element_new`) -> styling (`set_*_value`) -> geometry (`get_current_path/bounds`) -> interaction (`contains/propagate_event`) -> `<use>` cloning (`clone/build_shadow_tree/resolve_shadow_references`).

## `sources/desktop/gtk/gtk/svg/gtksvgelementinternal.h`
- **Purpose:** Internal struct/type definitions backing `SvgElement` and style/filter/text helper records.
- **Important symbols:** `StyleElt`, `TextNode`, `PropertyValue` (`important` flag), `SvgCssRuleset`, `LangString`, full `_SvgElement` layout including caches and GPA settings.
- **Dependencies:** Pulls in private CSS selector/media-query machinery plus public/private SVG element headers.
- **Integration role:** Shared memory contract for multiple SVG subsystems.
- **Risks:** Internal ABI is broad; any field-layout changes can ripple across many compilation units.

## `sources/desktop/gtk/gtk/svg/gtksvgelementprivate.h`
- **Purpose:** Private API surface for element operations (construction, style state, geometry, traversal, input, shadow-tree handling).
- **Important symbols:** `svg_element_get_current_bounds`, `svg_element_contains`, GPA setters/getters, traversal (`next/previous/first/last`), shadow-tree APIs.
- **Dependencies:** GTK CSS node internals, bitmask/private SVG property/type systems, GSK path APIs.
- **Integration role:** Main interface used by parser, style application, render and event subsystems.
- **Risks:** Very large API without ownership contracts in signatures; easy misuse across modules.

## `sources/desktop/gtk/gtk/svg/gtksvgelementtype.c`
- **Purpose:** Maps `SvgElementType` to tag names and semantic flags (container/path/text/gradient/filter/never-rendered).
- **Important symbols:** `element_types[]`, `svg_element_type_is_*`, `svg_element_type_lookup`, `svg_element_type_init`.
- **Dependencies:** GLib hash table for name->type lookup.
- **Integration role:** Used by parser validation, rendering decisions, and element initialization logic.
- **Risks:** Array-index assumptions require valid enum values; no explicit bounds checks.

## `sources/desktop/gtk/gtk/svg/gtksvgelementtypeprivate.h`
- **Purpose:** Declarations for element-type lookup/introspection helpers.
- **Integration role:** Common include for components needing SVG tag classification.
- **Risks:** Must stay synchronized with `gtksvgelementtype.c` and enum definitions.

## `sources/desktop/gtk/gtk/svg/gtksvgenum.c`
- **Purpose:** Implements enum-backed `SvgValue` objects, parsing, printing, interpolation/accumulation, and custom resolution for selected properties.
- **Important symbols/config:** Macro generators (`DEFINE_ENUM*`), `svg_enum_get`, permissive parsers (`display`, `visibility`), custom resolvers for `font-size`, `font-weight`, `color-interpolation`.
- **Dependencies:** SVG value core, number values, CSS parser token APIs, enums definitions.
- **Integration role:** Fundamental parser/compute-time conversion layer from CSS/SVG text to typed runtime values.
- **Risks:** Large macro-driven table set is sync-sensitive; permissive parsing intentionally normalizes unknown values (behavioral tradeoff).

## `sources/desktop/gtk/gtk/svg/gtksvgenumprivate.h`
- **Purpose:** Private constructor/parser API for all enum value types.
- **Integration role:** Central declaration hub for parser and property modules.
- **Risks:** High maintenance burden; declarations must match macro-generated definitions exactly.

## `sources/desktop/gtk/gtk/svg/gtksvgenumsprivate.h`
- **Purpose:** Canonical private enum definitions for SVG engine state and property domains.
- **Important symbols:** Rendering/control enums (`PaintKind`, `PointerEvents`, `FilterKind`, `ColorInterpolation`, GPA enums, etc.).
- **Integration role:** Shared type vocabulary across parser, style, render, animation, input.
- **Risks:** Any reorder/value change can silently alter serialized/interpreted behavior across modules.

## `sources/desktop/gtk/gtk/svg/gtksvgenumtypes.c.template`
- **Purpose:** Codegen template for GType registration of enums/flags.
- **Dependencies:** GLib type system (`g_once_init_enter`, `g_enum_register_static` / `g_flags_register_static`).
- **Integration role:** Build-time generated introspection glue.
- **Risks:** Template drift can break generated ABI/symbol naming.

## `sources/desktop/gtk/gtk/svg/gtksvgenumtypes.h.template`
- **Purpose:** Header template for generated enum GType declarations/macros.
- **Integration role:** Public API type exposure via generated `*_get_type`.
- **Risks:** Macro naming/version annotations must remain consistent with generated C and installed headers.

## `sources/desktop/gtk/gtk/svg/gtksvgerror.c`
- **Purpose:** Extended `GError` domain implementation (`GTK_SVG_ERROR`) with richer context (element/attribute/input/range).
- **Important symbols:** `GtkSvgErrorPrivate`, `G_DEFINE_EXTENDED_ERROR`, setter/getter helpers.
- **Dependencies:** GLib extended error framework, `GtkSvgLocation`.
- **Integration role:** Parser/render diagnostics pipeline.
- **Risks:** Setter functions replace fields with `g_strdup` but do not free prior value first; repeated setter use can leak unless called once per error object by design.

## `sources/desktop/gtk/gtk/svg/gtksvgerrorprivate.h`
- **Purpose:** Private declarations for populating extended SVG error context.
- **Integration role:** Used internally where parse/render failures are produced.
- **Risks:** Callers must ensure error domain correctness before invoking setters.

## `sources/desktop/gtk/gtk/svg/gtksvgeventcontroller.c`
- **Purpose:** SVG-specific `GtkEventController` forwarding normal and crossing events with coordinates.
- **Important symbols:** `GtkSvgEventController`, overrides `handle_event` and `handle_crossing`.
- **Dependencies:** GTK event controller internals, `gtksvgprivate.h` event handlers.
- **Integration role:** Widget input bridge into SVG hit-testing/activation logic.
- **Risks:** Stores raw `GtkSvg*` without explicit ref/weak handling here; lifecycle coupling must be guaranteed externally.

## `sources/desktop/gtk/gtk/svg/gtksvgeventcontrollerprivate.h`
- **Purpose:** Type declaration and constructor for SVG event controller.
- **Integration role:** Private instantiation point for SVG widget internals.

## `sources/desktop/gtk/gtk/svg/gtksvgfilter.c`
- **Purpose:** Runtime model for SVG filter primitives (`SvgFilter`): property storage, defaults, style/class metadata, cloning/equality, component-transfer conversion.
- **Important symbols/config:** Struct with packed flexible storage (`base[1]` + `current` pointer math), `svg_filter_ref_initial_value`, `svg_filter_get_component_transfer`, `filter_needs_backdrop`.
- **Dependencies:** Filter type/property maps, enum/number values, CSS node internals, GSK component transfer.
- **Integration role:** Primitive-level state used by filter application/render passes and style computation.
- **Risks:** Bitmask attrs are manual integer bit ops (careful with index width), assumptions about filter-type/property mapping correctness, shared refs in clone (`specified`, `inline_styles`) depend on immutability expectations.

## `sources/desktop/gtk/gtk/svg/gtksvgfilterfunctions.c`
- **Purpose:** Implements CSS `filter` function-list value (`none`, simple funcs, `url(...)`, `drop-shadow(...)`) including parse/print/resolve/interpolate/accumulate and matrix extraction.
- **Important symbols:** `FilterFunction`, `SvgFilterFunctions`, `filter_func_desc[]`, `svg_filter_functions_parse_css`, `color_matrix_type_get_color_matrix`.
- **Dependencies:** CSS parser internals, number/color/transform utilities, filter/element modules, graphene math.
- **Integration role:** Converts CSS filter shorthand into executable internal representation for rendering/animation.
- **Risks:** Interpolation fails (`NULL`) for mismatched function signatures; parser accepts broad forms but semantic edge cases depend on downstream handling; matrix math correctness is critical for visual fidelity.

## `sources/desktop/gtk/gtk/svg/gtksvgfilterfunctionsprivate.h`
- **Purpose:** Private API for filter-function value operations and matrix/dropshadow extraction.
- **Integration role:** Consumed by style resolution and rendering code paths.
- **Risks:** Must stay aligned with value-class behavior in `.c` file.

## `sources/desktop/gtk/gtk/svg/gtksvgfilterprivate.h`
- **Purpose:** Private API for `SvgFilter` objects (CRUD, property state, cloning, introspection).
- **Integration role:** Shared contract between parser/style/render for filter primitives.
- **Risks:** No explicit ownership annotations in signatures; callers must follow ref/unref conventions.

## `sources/desktop/gtk/gtk/svg/gtksvgfilterref.c`
- **Purpose:** Value type for filter primitive input references (`SourceGraphic`, `SourceAlpha`, named intermediate refs, etc.).
- **Important symbols:** `SvgFilterRefType`, static singleton values for predefined refs, `svg_filter_ref_parse`.
- **Dependencies:** CSS parser and `SvgValue` class system.
- **Integration role:** Supports resolving `in`/`in2` chains in filter primitive graphs.
- **Risks:** Non-additive accumulate returns `NULL` (expected for non-numeric types); parser accepts arbitrary identifiers as named refs.

## `sources/desktop/gtk/gtk/svg/gtksvgfilterrefprivate.h`
- **Purpose:** Private declarations for filter-ref creation/parsing/accessors.
- **Integration role:** Used by filter parsing and compute phases.

## `sources/desktop/gtk/gtk/svg/gtksvgfiltertype.c`
- **Purpose:** Defines SVG filter primitive schema: tag name <-> `SvgFilterType`, and per-type allowed property lists/indexing.
- **Important symbols:** `filter_types[]`, per-primitive attr arrays (`feGaussianBlur`, `feColorMatrix`, etc.), `svg_filter_type_get_index`.
- **Dependencies:** Property enum definitions and GLib hash-table lookup.
- **Integration role:** Authoritative property-addressing layer for filter storage and parsing.
- **Risks:** Linear lookup for property index/has-property is simple but schema-sync critical; wrong attr order breaks `SvgFilter` indexed storage semantics.

## `sources/desktop/gtk/gtk/svg/gtksvgfiltertypeprivate.h`
- **Purpose:** Declarations for filter-type schema lookup and property introspection.
- **Integration role:** Used by filter parser/state-management code to index/filter properties consistently.


