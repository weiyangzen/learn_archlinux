# Research: sources/desktop/gtk/gtk/svg/gtksvgrendererprivate.h

Source group: `group-010615-6a49997b1b7d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gtk/gtk/svg/gtksvgproperty.c`

**Purpose**
- Central registry and parser layer for SVG properties in GTK’s SVG engine.
- Defines per-property metadata (inheritance/discrete/css/presentation flags, applicable element masks, parsers, validators, initial values).
- Resolves attribute names to internal `SvgProperty` enums for elements, CSS, stop nodes, and filter primitives.

**Important symbols / configuration**
- `SvgPropertyInfo shape_attrs[]`: core property table.
- `SvgPropertyLookup shape_attr_lookups[]` + `shape_attr_lookup_table`: name-to-property lookup with shape/filter constraints.
- Element bitmask macros like `ELEMENT_ANY`, `ELEMENT_SHAPES`, `ELEMENT_VIEWPORTS`, and filter masks `FILTER_ANY`, `FILTER_FUNCS`.
- Parsers for nuanced grammar: `parse_transform_origin`, `parse_font_family`, `parse_points`, `parse_language_list`, `marker_ref_parse`.
- Validation hooks: `is_valid` callbacks (e.g., positive-only numeric checks).
- Initialization: `shape_attrs_init_default_values()`, `shape_attrs_init_lookup()`, entrypoint `svg_properties_init()`.

**Dependencies**
- GTK CSS parser internals (`GtkCssParser`, tokens, parse errors).
- GLib data structures (`GHashTable`, `GPtrArray`, `GStrvBuilder`, `GError`).
- Pango (`PangoLanguage`) for `lang`/language-list parsing.
- Many SVG value modules (`gtksvg*private.h`) for typed values and specialized parsers.

**Integration role**
- Used by parser/style layers to map raw SVG attributes/CSS declarations into typed `SvgValue` objects.
- Supplies defaults and applicability logic consumed later by current-value computation and renderer.
- Handles SVG-specific edge behavior like deprecated aliases (`xlink:href`, `xml:lang`) and element-dependent initial values.

**Risks**
- High coupling: adding/changing a property requires synchronized updates in multiple tables and defaults.
- Lookup behavior relies on non-trivial hash equality (name + overlapping masks); table mistakes can silently misroute attributes.
- Initial values are required “immortal” for thread-safety; violating this invariant can cause hard-to-debug lifetime issues.
- `svg_property_get_name()` assumes ordering relationship between enum values and lookup array scan start.

**Study notes**
- Read in this order: `shape_attrs[]` → `shape_attrs_init_default_values()` → lookup functions → parse entrypoints.
- Focus on how `SVG_PROPERTY_NO_CSS` and `SVG_PROPERTY_NO_PRESENTATION` gate allowed parse paths.
- Track special initial-value overrides in `svg_property_ref_initial_value()`; these explain renderer defaults that differ by element type.

---

## `sources/desktop/gtk/gtk/svg/gtksvgpropertyprivate.h`

**Purpose**
- Private API contract for property subsystem: initialization, lookup, applicability, parsing, and default-value access.

**Important symbols / configuration**
- Parsing API: `svg_property_parse`, `svg_property_parse_and_validate`, `svg_property_parse_css`, `svg_property_parse_values`.
- Lookup API variants: generic, CSS-specific, stop-specific, filter-specific.
- Property classification helpers: inherited/discrete/css/presentation and category helpers (`for_element`, `for_color_stop`, `for_filter`).
- `svg_attr_is_deprecated()` exposed for parser diagnostics/policy.

**Dependencies**
- Internal GTK SVG types/enums and GTK CSS parser private headers.

**Integration role**
- Bridge used by parser, style computation, and renderer-facing components to access normalized property behavior without exposing table internals.

**Risks**
- As a private header, signature drift with implementation can break large internal call chains quickly.
- Minimal type-level constraints mean misuse (wrong `SvgElementType`/`SvgFilterType`) is largely runtime-validated.

**Study notes**
- Use this as the index of expected property operations; implementation details live in `gtksvgproperty.c`.

---

## `sources/desktop/gtk/gtk/svg/gtksvgrenderer.c`

**Purpose**
- Main SVG rendering engine that converts computed SVG element state into GSK render nodes via `GtkSnapshot`.
- Handles full scene traversal, grouping/compositing, filters, paint servers (gradients/patterns), text layout/rendering, markers, masking/clipping, image rendering, picking/hit-testing, and node caching.

**Important symbols / configuration**
- `PaintContext`: rendering state machine (viewport/transform/op/context stacks, picking state, recursion guards).
- Render op modes: `CLIPPING`, `MASKING`, `RENDERING`, `MARKERS`.
- Group lifecycle: `push_group()` / `paint_shape()` / `pop_group()`.
- Filter pipeline: `apply_filter_tree()` + per-primitive handling (`BLUR`, `FLOOD`, `MERGE`, `COMPOSITE`, `DISPLACEMENT`, etc.).
- Paint server handling: template resolution (`href`), gradient stops, `paint_linear_gradient`, `paint_radial_gradient`, `paint_pattern`.
- Text subsystem: `text_create_layout`, `generate_layouts`, `fill_text`, `stroke_text`, `pick_text`.
- Cache control: `can_reuse_node()`.
- Public entrypoints: `gtk_svg_snapshot_full`, `gtk_svg_pick_element`, `gtk_svg_apply_filter`.

**Dependencies**
- GTK snapshot internals and many private GSK node APIs.
- Graphene geometry/math, Pango text shaping/layout, GDK color/texture internals.
- Internal SVG modules for values, elements, filters, parser-produced structures, and current-value computation.

**Integration role**
- Final execution stage after parse + style/current-value computation.
- Consumes `SvgElement` trees and `SvgValue` properties to emit render nodes and support interaction (picking).
- Applies animation-time updates and style/view changes before rendering, with reuse cache for performance.

**Risks**
- Complex stack discipline: mismatched push/pop (snapshot, transforms, viewports, ops) would corrupt rendering state.
- Recursive template/filter/use resolution guarded by `NESTING_LIMIT` and `DRAWING_LIMIT`; cycles or deep graphs can degrade or abort rendering.
- Several spec gaps or approximations are explicit (unsupported/partial filter features, baseline approximations, vertical writing compromises).
- Frequent coordinate-space transforms and inversions; singular transforms and NaN/Inf bounds are handled but remain fragile hotspots.
- Cache correctness depends on many invalidation conditions (`style_changed`, `view_changed`, time/state/colors/weight).

**Study notes**
- Best reading path: `gtk_svg_snapshot_full()` → `render_shape()` → `push_group/pop_group()` → `paint_shape()`.
- Then isolate subsystems: filters (`apply_filter_tree`), paint servers, text.
- Pay attention to `context->op` transitions; many branches are mode-sensitive and intentionally different in clipping/masking/picking.

---

## `sources/desktop/gtk/gtk/svg/gtksvgrendererprivate.h`

**Purpose**
- Private renderer interface exposing the three high-level operations: snapshot render, element picking, and filter application to an existing node.

**Important symbols / configuration**
- `gtk_svg_snapshot_full(...)`
- `gtk_svg_pick_element(...)`
- `gtk_svg_apply_filter(...)`

**Dependencies**
- `GtkSvg`, snapshot types, Graphene geometry, GSK render node types.

**Integration role**
- Entrypoint header for internal callers needing rendering functionality without exposing renderer implementation internals.

**Risks**
- API is narrow but high-impact; signature/semantic changes ripple into animation, widget paint, and effect code paths.

**Study notes**
- Treat this header as the renderer contract; all behavioral depth is in `gtksvgrenderer.c`.

