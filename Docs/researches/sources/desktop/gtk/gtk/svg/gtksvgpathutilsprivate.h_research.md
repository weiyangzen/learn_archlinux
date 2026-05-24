# Research: sources/desktop/gtk/gtk/svg/gtksvgpathutilsprivate.h

Source group: `group-010614-65067ce74134`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gtk/gtk/svg/gtksvgparser.c`
- **Purpose:** Main SVG ingestion pipeline for `GtkSvg`: XML streaming parse, shape/animation tree construction, CSS parsing/application, reference resolution, dependency ordering, and intrinsic size computation.
- **Important symbols/configuration:**
  - `ParserData`: parse state (`current_shape`, animation context, hash tables for IDs, skip/text collectors, element count, language, etc.).
  - Entry points: `gtk_svg_init_from_bytes()`, `gtk_svg_init_from_resource()`.
  - Parse stages: `start_element_cb`/`end_element_cb`/`text_cb` + `error_cb`; then `load_user_styles`, `load_author_styles`, `load_inline_styles`, `apply_styles_to_shape`, `resolve_refs_in_shapes`, `resolve_animation_refs`, `compute_update_order`, `determine_size`.
  - Animation parsers: `parse_base_animation_attrs`, `parse_value_animation_attrs`, `parse_motion_animation_attrs`.
  - GPA extensions: `parse_svg_gpa_attrs`, `parse_shape_gpa_attrs`.
  - Safety/limits enforced via `LOADING_LIMIT` and skip/error emission helpers.
- **Dependencies:** GLib markup (`GMarkupParseContext`), GTK CSS parser internals, GSK path/path builder, Pango language/font handling, many `gtksvg*private` value/property/filter/animation modules, timeline and media query handling.
- **Integration role:** Central coordinator tying XML, CSS cascade, animation timeline, and rendering metadata into a coherent `GtkSvg` runtime model.
- **Risks/edge cases:**
  - High complexity and many feature flags (`GTK_SVG_ANIMATIONS`, `GTK_SVG_EXTENSIONS`, external resources) create combinational behavior paths.
  - Several explicit `FIXME`s around `href` target shape inference for animations.
  - Strict numeric checks (e.g., keyTimes first/last equality) may reject near-boundary floating values.
  - External resource loading (`@import`, images/fonts) and recursion prevention are security-sensitive.
  - Dependency sorting handles cycles by warning and forcing progress; ordering in cyclic cases may be non-intuitive.
- **Study notes:** Best reading order is: entrypoint -> element callbacks -> style loaders/cascade -> ref resolvers -> update-order topological pass. This file effectively defines GTK’s SVG execution model.

## FILE: `sources/desktop/gtk/gtk/svg/gtksvgparserprivate.h`
- **Purpose:** Private parser-facing API surface.
- **Important symbols/configuration:** Declares `gtk_svg_init_from_bytes`, `gtk_svg_init_from_resource`, `apply_styles_to_shape`, `determine_size`.
- **Dependencies:** `glib.h`, `gtksvgprivate.h`.
- **Integration role:** Connects parser/style/size routines to other internal SVG modules without exporting them publicly.
- **Risks/edge cases:** Minimal; mostly contract drift risk if declarations and implementations diverge.
- **Study notes:** Use this as the map of parser-owned lifecycle hooks.

## FILE: `sources/desktop/gtk/gtk/svg/gtksvgpath.c`
- **Purpose:** Implements `SvgPath` as a `SvgValue` subtype, including parse/print/equality/interpolation behavior.
- **Important symbols/configuration:**
  - `SvgPath` struct: stores both `SvgPathData*` and cached `GskPath*`.
  - Class vtable `SVG_PATH_CLASS` hooks (`free`, `equal`, `interpolate`, `accumulate`, `print`).
  - Constructors: `svg_path_new_none`, `svg_path_new_from_data`, `svg_path_new`.
  - Parsing: `svg_path_parse` accepts `none` or `path("...")`.
- **Dependencies:** CSS parser internals, `gtksvgpathdata*`, `gskpathprivate`.
- **Integration role:** Bridge between SVG/CSS path values and GSK-renderable path objects.
- **Risks/edge cases:**
  - `svg_path_accumulate` returns `NULL` (no additive path accumulation support).
  - Interpolation falls back to step-like behavior when one side is `none` or incompatible.
  - Parse failures surface CSS parser errors; caller must handle `NULL`.
- **Study notes:** Pair with `gtksvgpathdata.c` to understand why interpolation depends on compatible op streams.

## FILE: `sources/desktop/gtk/gtk/svg/gtksvgpathdata.c`
- **Purpose:** Own SVG path-data representation and conversions, preserving SVG arc semantics for interpolation and serialization.
- **Important symbols/configuration:**
  - `SvgPathOp` with standard ops plus custom `SVG_PATH_ARC`.
  - Parsers/converters: `svg_path_data_parse_full`, `svg_path_data_from_gsk`, `svg_path_data_to_gsk`.
  - Interpolation: `svg_path_data_interpolate` requires equal op count/op kinds.
  - String output: `svg_path_data_print`.
- **Dependencies:** `gsk_path_parse_full`, `gsk_path_foreach`, path builder APIs, SVG math/string utilities.
- **Integration role:** Canonical intermediate for path value comparison/printing/interpolation; avoids losing arc primitives.
- **Risks/edge cases:**
  - Conics are rejected during parse-to-data (`path_data_add_op` returns `FALSE` for `GSK_PATH_CONIC`).
  - `parse_full` still allocates `SvgPathData` even when parse return is false; callers must check the boolean.
  - Interpolation fails hard (`NULL`) when topology differs.
- **Study notes:** This is the core reason `animate` on path data can work for arc-containing paths, unlike raw GSK-only storage.

## FILE: `sources/desktop/gtk/gtk/svg/gtksvgpathdataprivate.h`
- **Purpose:** Private interface for path-data parse/convert/interpolate/print utilities.
- **Important symbols/configuration:** Declares `svg_path_data_parse_full`, `svg_path_data_to_gsk`, `svg_path_data_interpolate`, etc.
- **Dependencies:** CSS parser private headers, svg value/enums private types.
- **Integration role:** Shared contract between `gtksvgpath.c` and other internals consuming path-data operations.
- **Risks/edge cases:** Low; primary risk is misuse of ownership/lifetime for returned `SvgPathData*`.
- **Study notes:** Read this first when tracing path-data call graph.

## FILE: `sources/desktop/gtk/gtk/svg/gtksvgpathprivate.h`
- **Purpose:** Private API for `SvgPath` value operations.
- **Important symbols/configuration:** Constructors, parser, and `svg_path_get_gsk`.
- **Dependencies:** CSS parser private types, SVG type/enums, `gskpath.h`.
- **Integration role:** Entry point used by property parsing and animation code when dealing with path-valued attributes.
- **Risks/edge cases:** `svg_path_new_none()` returns a static singleton-like value; ref/lifetime handling relies on base value conventions.
- **Study notes:** Thin header; behavior details are entirely in `gtksvgpath.c`.

## FILE: `sources/desktop/gtk/gtk/svg/gtksvgpathutils.c`
- **Purpose:** Path utility layer for geometry construction, transforms, path-shape classification, and optimized snapshot clipping/filling.
- **Important symbols/configuration:**
  - Geometry helpers: `path_builder_add_ellipse`, `svg_transform_path`.
  - Classification: `svg_path_classify` returning `PATH_EMPTY/RECT/ROUNDED_RECT/CIRCLE/GENERAL`.
  - Optimization hook: `svg_snapshot_push_fill` chooses cheap clip primitives where possible.
  - Heuristic detectors: `path_is_rect`, `path_is_circle*`, `path_is_rounded_rect*`, `path_is_pill*`.
- **Dependencies:** GSK path/contour/rounded-rect internals, GTK snapshot API, graphene geometry.
- **Integration role:** Performance fast-path between arbitrary SVG path data and render-time clip/fill primitives.
- **Risks/edge cases:**
  - Heuristic recognition depends on exact/approx geometric patterns; unusual but equivalent paths may miss optimization.
  - Some checks rely on direct float equality; transformed/quantized data can fail recognition.
  - Uses private GSK APIs, so internal API shifts could break behavior.
- **Study notes:** If debugging rendering perf regressions, inspect classifier hit rate and fallback frequency to `PATH_GENERAL`.

## FILE: `sources/desktop/gtk/gtk/svg/gtksvgpathutilsprivate.h`
- **Purpose:** Private declarations for path utility operations and classification enum.
- **Important symbols/configuration:** `svg_transform_path`, `svg_path_classify`, `svg_snapshot_push_fill`, `path_builder_add_ellipse`, `SvgPathClassification`.
- **Dependencies:** GSK path/transform/rounded rect and GTK snapshot enums/types.
- **Integration role:** Shared utility contract for renderer-facing SVG internals.
- **Risks/edge cases:** Low; mostly API drift or misuse of classification outputs.
- **Study notes:** Useful as an index of the rendering-oriented path helper surface.

## FILE: `sources/desktop/gtk/gtk/svg/gtksvgprivate.h`
- **Purpose:** Core private model/API for `GtkSvg` runtime state, limits, feature flags, style stores, animation clocking, focus/event state, resource caches.
- **Important symbols/configuration:**
  - Limits/macros: `DEFAULT_FONT_SIZE`, `NESTING_LIMIT`, `LOADING_LIMIT`, `DRAWING_LIMIT`.
  - `struct _GtkSvg`: complete mutable state (tree root, timeline, stylesheets, media blocks, symbols used, fonts/images caches, interaction state, render node cache keys).
  - Internal operations: state/time advancement, focus/event handling, error emission, resource loading, value computation.
- **Dependencies:** GTK core internals (`GtkCssNode`, bitmask, events), SVG private type/property/filter enums, Pango/GDK types.
- **Integration role:** Single shared internal contract across parser, styling, animation, and renderer subsystems.
- **Risks/edge cases:**
  - Large mutable struct increases coupling; field invariant violations can propagate widely.
  - Security/stability rely heavily on limit constants and cycle detection paths.
  - Private headers expose many cross-module entry points, making refactors high-risk.
- **Study notes:** Treat this as the authoritative “state schema” before reading subsystem-specific `.c` files.

