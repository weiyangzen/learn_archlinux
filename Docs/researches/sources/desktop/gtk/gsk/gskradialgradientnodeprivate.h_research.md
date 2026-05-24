# Research: sources/desktop/gtk/gsk/gskradialgradientnodeprivate.h

Source group: `group-010495-748c45a46e60`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gtk/gsk/gskpathintersect.c`
- **Purpose:** Implements `gsk_path_foreach_intersection()`, including self-intersections, pairwise contour intersections, and overlap segment markers (`START`/`END`).
- **Key symbols/config:** `PathIntersectData`, `Intersection`, `gsk_path_point_near()`, `default_contour_collect_intersections()`, `circle_contour_collect_intersections()`, epsilon `0.001` heuristics.
- **Dependencies:** `gskcurveprivate` (curve/curve intersection + self-intersection), `gskcontourprivate` (foreach, bounds, closest-point, circle extraction), `gskpathpoint` compare/equal utilities, GLib `GArray`.
- **Integration role:** Geometry core feeding higher-level boolean/path ops via callback-based iteration in contour/path order.
- **Risks:** Heavy floating-point tolerance heuristics; duplicate-collapse logic is subtle; likely bug in `contour_foreach_intersection()` using `gsk_contour_get_bounds (contour1, &b2)` instead of `contour2`, which can break bbox culling.
- **Study notes:** Trace two-phase filtering: raw intersections -> collapse near-duplicates -> segment-start/end merge -> callback emit.

### `sources/desktop/gtk/gsk/gskpathmeasure.c`
- **Purpose:** Opaque `GskPathMeasure` object for cached path length and distance↔point conversion.
- **Key symbols/config:** `GskPathMeasure`, per-contour `GskContourMeasure`, `gsk_path_measure_new_with_tolerance()`, `gsk_path_measure_get_point()`, `gsk_path_point_get_distance()`.
- **Dependencies:** `gsk_contour_init_measure()/get_point()/get_distance()/free_measure()`, `gsk_path_get_contour()`, `GSK_PATH_TOLERANCE_DEFAULT`.
- **Integration role:** Runtime utility for animation/path-following APIs and geometry queries without recomputing arc-length each call.
- **Risks:** Refcount is plain `guint` (not atomic); assumes single-thread ownership or external synchronization.
- **Study notes:** Distance is clamped (`NaN` -> `0`, bounds clamp), then resolved contour-by-contour.

### `sources/desktop/gtk/gsk/gskpathmeasure.h`
- **Purpose:** Public API for path measurement.
- **Key symbols/config:** constructors with/without tolerance, ref/unref, getters for path/tolerance/length, `get_point()`.
- **Dependencies:** public `gskpath.h`, `gskpathpoint.h`; version gates `GDK_AVAILABLE_IN_4_14`.
- **Integration role:** ABI surface hiding contour-measure internals.
- **Risks:** Callers must ensure path lifetime semantics through measure object usage expectations.
- **Study notes:** `G_DEFINE_AUTOPTR_CLEANUP_FUNC` enables RAII-style cleanup in GLib C.

### `sources/desktop/gtk/gsk/gskpathopprivate.h`
- **Purpose:** Internal packed representation for path operations (`gskpathop`) using pointer tagging.
- **Key symbols/config:** low 3 bits store `GskPathOperation`; `GskAlignedPoint` enforces 8-byte alignment; inline decode/encode and builder replay helpers.
- **Dependencies:** GLib pointer/int macros, `gskpathbuilder` emitters, `graphene_point_t`.
- **Integration role:** Memory-compact op storage used by contours/path internals and iteration helpers.
- **Risks:** Alignment assumptions are critical; undefined behavior risk if non-aligned arrays bypass `GskAlignedPoint`.
- **Study notes:** Conic weight is encoded in `pts[2].x`, endpoint in `pts[3]` by convention.

### `sources/desktop/gtk/gsk/gskpathparser.c`
- **Purpose:** Parses path strings (SVG-like + GTK `O` conic extension) into builder callbacks.
- **Key symbols/config:** `gsk_path_parse()`, `gsk_path_parse_full()`, parser helpers (`parse_number`, `parse_flag`, etc.), optimized recognizers for rect/circle/rounded-rect.
- **Dependencies:** `gskpathprivate` parser callback struct, `gskpathbuilder`, `graphene`, `g_ascii_strtod`.
- **Integration role:** Deserialization path for `GskPath` textual form and copy/paste-like workflows.
- **Risks:** Grammar edge-cases around repeated commands/comma handling; many floating exact/near comparisons; macro-based op emission can hide assumptions.
- **Study notes:** Supports both absolute and relative commands and smooth commands (`S`,`T`) via reflected control points.

### `sources/desktop/gtk/gsk/gskpathpoint.c`
- **Purpose:** Implements boxed `GskPathPoint` behavior and geometric queries at a path parameter location.
- **Key symbols/config:** `gsk_path_point_equal/compare`, `get_position`, `get_tangent`, `get_rotation`, `get_curvature`.
- **Dependencies:** `gskpathpointprivate.h` validator, `gskcontourprivate` query functions, `graphene_vec2`, `atan2f`.
- **Integration role:** Shared abstraction passed across measure/intersection/path APIs.
- **Risks:** Equality is parametric/path-index based, not pure geometric equality across closed contour wrap unless modeled explicitly.
- **Study notes:** Rotation is derived tangent angle in degrees; direction parameter resolves cusp ambiguity.

### `sources/desktop/gtk/gsk/gskpathpoint.h`
- **Purpose:** Public type/API for point-on-path queries.
- **Key symbols/config:** opaque-ish struct layout with padded union/alignment, geometric query API, distance helper via `GskPathMeasure`.
- **Dependencies:** `gsktypes.h`; availability from 4.14.
- **Integration role:** Stable ABI for path sampling and analysis.
- **Risks:** Struct is public for stack allocation but semantically private; callers should not treat fields as stable contract.
- **Study notes:** Autoptr cleanup is defined for copied heap instances.

### `sources/desktop/gtk/gsk/gskpathpointprivate.h`
- **Purpose:** Internal validator and init macro for `GskPathPoint`.
- **Key symbols/config:** `GSK_PATH_POINT_INIT`, `gsk_path_point_valid()`.
- **Dependencies:** contour op counts from `gskcontourprivate`.
- **Integration role:** Guards public APIs against invalid indices/t values.
- **Risks:** Validation rules depend on contour op-count conventions (special-case `n_ops == 1`).
- **Study notes:** `path == NULL` is treated as “structure-only validation”.

### `sources/desktop/gtk/gsk/gskpathprivate.h`
- **Purpose:** Internal path core API declarations and parser callback contract.
- **Key symbols/config:** `GskPathFlags`, `GSK_PATH_TOLERANCE_DEFAULT`, contour accessors, foreach with tolerance, builder internal appenders, parser callback struct.
- **Dependencies:** `gskpathopprivate.h`, cairo fill/stroke integration.
- **Integration role:** Central private boundary shared by parser, measure, intersection, and rendering paths.
- **Risks:** Private API coupling is high; changes ripple broadly.
- **Study notes:** Parser callbacks allow optimized shape reconstruction (`rect/circle/rounded-rect`) when available.

### `sources/desktop/gtk/gsk/gskprivate.c`
- **Purpose:** Misc private utilities: resource registration and font reloading/extents helpers.
- **Key symbols/config:** `gsk_ensure_resources()`, `gsk_reload_font()`, `gsk_get_glyph_string_extents()`, `gsk_font_get_hint_style()`.
- **Dependencies:** Cairo/Pango integration, static cached font options/context, `_gsk_register_resource()`.
- **Integration role:** Shared infra for text rendering correctness and startup resource bootstrapping.
- **Risks:** Static caches are not explicitly synchronized; correctness assumes call patterns/thread model are acceptable.
- **Study notes:** `gsk_reload_font()` caches “last request” tuple to reduce repeated font-map reloads.

### `sources/desktop/gtk/gsk/gskprivate.h`
- **Purpose:** Private declarations for resource/font helpers.
- **Key symbols/config:** function declarations mirroring `gskprivate.c`.
- **Dependencies:** GLib, Pango, Cairo.
- **Integration role:** Internal utility header consumed across GSK modules.
- **Risks:** Exposes low-level font knobs; misuse can diverge from expected renderer settings.
- **Study notes:** Minimal, intentionally non-public surface.

### `sources/desktop/gtk/gsk/gskradialgradientnode.c`
- **Purpose:** Implements radial and repeating radial gradient render nodes, drawing/diffing/accessors.
- **Key symbols/config:** `GskRadialGradientNode`, `gsk_radial_gradient_node_new/new2`, repeating variant, `gsk_radial_gradient_node_draw()`, `gsk_radial_gradient_fills_plane()`.
- **Dependencies:** render-node framework, `GskGradient`, Cairo pattern APIs, color-state conversion/interpolation helpers.
- **Integration role:** One concrete `GskRenderNode` type used in scene graphs and renderer backends.
- **Risks:** Floating-point equality checks for geometric degenerate cases; zero-length gradient behavior has special hacks (PAD case adds epsilon radius).
- **Study notes:** `node->fully_opaque` is inferred via gradient opacity + full-plane coverage test for optimization.

### `sources/desktop/gtk/gsk/gskradialgradientnode.h`
- **Purpose:** Public API for creating/querying radial gradient nodes.
- **Key symbols/config:** constructors for normal/repeating gradients, getters for stops/center/radii/start/end.
- **Dependencies:** `gskrendernode.h`, `gsktypes.h`.
- **Integration role:** Scene graph authoring interface.
- **Risks:** Input constraints are runtime-checked only (`g_return_val_if_fail`).
- **Study notes:** Availability is `GDK_AVAILABLE_IN_ALL` (core long-lived API).

### `sources/desktop/gtk/gsk/gskradialgradientnodeprivate.h`
- **Purpose:** Private extensions for advanced radial gradient geometry access/new2 constructor.
- **Key symbols/config:** `new2`, start/end center/radius getters, aspect ratio getter, fill-plane predicate, zero-length predicate.
- **Dependencies:** `gskgradientprivate.h`, `gdkcolorprivate.h`.
- **Integration role:** Backend/internal codepath support (serialization, rendering optimizations).
- **Risks:** Internal geometry contract must stay aligned with draw/diff implementations.
- **Study notes:** Separates public simple API from full two-circle model.

### `sources/desktop/gtk/gsk/gskrectprivate.h`
- **Purpose:** Inline rectangle math utilities used broadly for rendering, clipping, opacity, and transforms.
- **Key symbols/config:** intersection/contains/coverage/subtract, grid snapping, integral checks, cairo conversion, normalization, scaling, dihedral transform.
- **Dependencies:** Graphene, Cairo, `gdkdihedralprivate`.
- **Integration role:** Foundational geometry helper layer for many render nodes and diff logic.
- **Risks:** Many routines assume normalized rectangles; callers must maintain invariant.
- **Study notes:** `gsk_rect_coverage()` and `gsk_rect_subtract()` are optimization-oriented (best rectangle heuristics, not exact polygon ops).

### `sources/desktop/gtk/gsk/gskrenderer.c`
- **Purpose:** Core abstract renderer lifecycle and renderer selection/fallback orchestration.
- **Key symbols/config:** realize/unrealize/render/render_texture flow, `gsk_renderer_new_for_surface_full()`, env override `GSK_RENDERER`, backend probing (GL/Vulkan/Broadway/Cairo), diff-driven invalidation with `prev_node`.
- **Dependencies:** GObject class vfuncs, GDK display/surface/context APIs, render-node diffing, offload subsystem.
- **Integration role:** Central runtime bridge from scene graph to backend renderer instance.
- **Risks:** Backend probe logic is platform/driver sensitive; cached env renderer type is process-global; lifecycle requires explicit unrealize before dispose (asserted).
- **Study notes:** Rendering computes clip by union/diff, then stores current root as `prev_node` for next incremental frame.

### `sources/desktop/gtk/gsk/gskrenderer.h`
- **Purpose:** Public `GskRenderer` API declarations.
- **Key symbols/config:** construction for surface, realize APIs, render APIs, surface/realized state getters.
- **Dependencies:** `gskrendernode.h`, GDK surface/display/texture types.
- **Integration role:** Entry point for applications/toolkits to render node trees.
- **Risks:** API requires strict lifecycle ordering (realize -> render -> unrealize).
- **Study notes:** `realize_for_display` added in 4.14 for no-surface workflows.

### `sources/desktop/gtk/gsk/gskrendererprivate.h`
- **Purpose:** Internal class struct/vfunc definitions and debug flag helpers.
- **Key symbols/config:** `GskRendererClass` with `supports_offload`, vfunc signatures, internal constructor `new_for_surface_full`.
- **Dependencies:** `gskdebugprivate`, `gskoffloadprivate`.
- **Integration role:** Contract implemented by concrete renderers (cairo/gl/vulkan/broadway).
- **Risks:** ABI-private; subclass implementations must honor attach/display semantics.
- **Study notes:** Keeps public header lean while exposing backend hooks internally.

### `sources/desktop/gtk/gsk/gskrendernode.c`
- **Purpose:** Fundamental render-node type implementation: type registration, refcounting, drawing, diffing, opacity queries, value-type integration, serialization helpers.
- **Key symbols/config:** custom fundamental `GSK_TYPE_RENDER_NODE`, `gsk_render_node_diff()`, `gsk_render_node_draw[_with_color_state|_fallback]`, `gsk_render_node_get_opaque_rect()`, `gsk_value_*_render_node`.
- **Dependencies:** Cairo drawing path, color-state conversion, renderer/debug/private helpers, container-node diff specialization.
- **Integration role:** Core scene-graph object model shared by all node subclasses and render backends.
- **Risks:** Diff correctness/performance tradeoff is critical; fallback drawing for unsupported nodes may mask backend gaps.
- **Study notes:** `fully_opaque`, `preferred_depth`, HDR flags are per-node optimization metadata consumed by renderers.

### `sources/desktop/gtk/gsk/gskrendernode.h`
- **Purpose:** Public API/type declarations for render nodes.
- **Key symbols/config:** `GskColorStop`, parse error callback/location structs, serialize/deserialize APIs, draw APIs, value helpers.
- **Dependencies:** GDK/GTK CSS types, Graphene/Cairo via downstream declarations.
- **Integration role:** Stable scene-graph API boundary for apps/toolkit internals.
- **Risks:** Serialization format compatibility impacts tooling/copy-paste/debug workflows.
- **Study notes:** Includes recently added `gsk_render_node_get_children()` (4.22).

### `sources/desktop/gtk/gsk/gskrendernodeimpl.c`
- **Purpose:** Render-node content serialization/deserialization integration with `GdkContentSerializer/Deserializer`; registers MIME serializers (render-node text/plain, png, svg when enabled).
- **Key symbols/config:** `gsk_render_node_init_types()`, async stream splice handlers, PNG path via temporary renderer (`gl` then `cairo` fallback).
- **Dependencies:** GDK content APIs, Cairo SVG (optional), renderer constructors, node serialize/deserialize.
- **Integration role:** Enables clipboard/drag-and-drop/export import paths for render nodes.
- **Risks:** PNG serialization depends on renderer realization in headless conditions; deserializer currently ignores parse errors intentionally.
- **Study notes:** Registration is one-time via `g_once_init_enter/leave`; format `"application/x-gtk-render-node"` is canonical internal MIME.

