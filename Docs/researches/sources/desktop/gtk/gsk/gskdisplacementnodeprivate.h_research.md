# Research: sources/desktop/gtk/gsk/gskdisplacementnodeprivate.h

Source group: `group-010493-17f505043088`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gtk/gsk/gskcurve.c`
- **Purpose:** Core Bézier/conic geometry engine for `GskCurve` (evaluation, tangents, bounds, splitting, decomposition, crossing, length, closest-point).
- **Important symbols/config:** `GskCurveClass` vtable dispatch per `GskPathOperation`; `MIN_PROGRESS`; Gauss quadrature via `gskcurve-ct-values.c`; per-type class singletons (`GSK_*_CURVE_CLASS`).
- **Dependencies:** `gskcurveprivate.h`, `gskboundingboxprivate.h`, Graphene math types, GLib assertions/macros.
- **Integration role:** Foundational path math used by path traversal, fill/stroke logic, intersection code, and hit-testing.
- **Risks:** Heavy recursion/heuristic tolerances (`0.001`, `MIN_PROGRESS`) can affect precision/perf; `gsk_quad_curve_print()` appears to read `curve->cubic.points[*].y` (likely typo); `gsk_conic_curve_decompose_or_add()` uses static recursion counter (`level`) so not reentrant/thread-safe.
- **Study notes:** Trace flow from `gsk_curve_*` API to per-op methods; compare “bounds” vs “tight bounds”; inspect conic split/decomposition and arc-length inversion (`get_t_by_bisection`).

## `sources/desktop/gtk/gsk/gskcurveintersect.c`
- **Purpose:** Curve/curve, curve/self intersection and cubic curvature/cusp utility computations.
- **Important symbols/config:** `line_*_intersect`, `cubic_intersect_recurse`, `general_intersect_recurse`, `MAX_LEVEL`, `TOLERANCE`, `gsk_curve_intersect`, `gsk_curve_self_intersect`.
- **Dependencies:** `gskcurveprivate.h`, bounding-box helpers, Graphene vectors, math functions.
- **Integration role:** Supplies geometric intersection primitives for path operations and topology analysis.
- **Risks:** Mixed hardcoded epsilons (`0.01`, `0.1`, `0.001`) may miss near-degenerate cases or merge close intersections; recursive subdivision depth-limited; coincidence detection uses coarse thresholds.
- **Study notes:** Read special-case path (line/quad/cubic) first, then fallback recursive bounding-box method; check returned `kind` semantics (`START/END/NORMAL`).

## `sources/desktop/gtk/gsk/gskcurveprivate.h`
- **Purpose:** Private data model and API for internal curve operations.
- **Important symbols/config:** `GskCurve` union layout; per-curve structs (`line/quad/cubic/conic`); callback typedefs for decomposition; intersection/length/curvature APIs.
- **Dependencies:** `gskpathopprivate.h`, `gskpath.h`, `gskboundingboxprivate.h`, Graphene/GLib.
- **Integration role:** Contract shared by curve math, intersection logic, and path-processing internals.
- **Risks:** Union aliasing and encoded conic weight (`points[2].x`) are compact but error-prone for maintenance.
- **Study notes:** Treat as the canonical private ABI for curve code; map each declared API to implementation in `gskcurve.c`/`gskcurveintersect.c`.

## `sources/desktop/gtk/gsk/gskdebug.c`
- **Purpose:** Parses/stores global `GSK_DEBUG` runtime flags.
- **Important symbols/config:** `gsk_debug_keys[]`, `gsk_debug_flags`, `init_debug_flags()`, `gsk_check_debug_flags()`.
- **Dependencies:** `gskdebugprivate.h`, `gdk_parse_debug_var`.
- **Integration role:** Central toggle point for debug logging/behavior in GSK.
- **Risks:** Process-global mutable state; `gsk_set_debug_flags()` overrides parsed env flags at runtime.
- **Study notes:** Check callsites of `GSK_DEBUG(...)`/renderer-specific debug macros to see actual behavior impacts.

## `sources/desktop/gtk/gsk/gskdebugnode.c`
- **Purpose:** Render node wrapper carrying debug message/profile while delegating rendering to a child.
- **Important symbols/config:** `GskDebugNode`, `gsk_debug_node_new_profile()`, replay/diff/occlusion forwarding.
- **Dependencies:** Render-node internals, replay pipeline, GPU occlusion internals.
- **Integration role:** Non-visual instrumentation node in scene graph and profiling paths.
- **Risks:** Message ownership is transfer-full (`char *`); misuse by callers can leak or double-free.
- **Study notes:** Validate lifecycle: child refs, `profile` deep copy, replay path preserving metadata.

## `sources/desktop/gtk/gsk/gskdebugnode.h`
- **Purpose:** Public API for debug render node creation/access.
- **Important symbols/config:** `GSK_TYPE_DEBUG_NODE`, `gsk_debug_node_new/get_child/get_message`.
- **Dependencies:** `gsktypes.h`, versioning macros.
- **Integration role:** Exposes debug node to consumers through stable header.
- **Risks:** API expects owned message string; easy to misuse without reading transfer annotation.
- **Study notes:** Pair with private header for profile support not exposed publicly.

## `sources/desktop/gtk/gsk/gskdebugnodeprivate.h`
- **Purpose:** Private extensions for debug node profiling data.
- **Important symbols/config:** `GskDebugProfile` struct (`total`/`self` metrics), `gsk_debug_node_new_profile`, `gsk_debug_node_get_profile`.
- **Dependencies:** `gskdebugnode.h`.
- **Integration role:** Internal profiling transport through render tree.
- **Risks:** Struct shape is private ABI; callers must not persist assumptions outside same build.
- **Study notes:** Metrics fields indicate intended frame and per-node accounting model.

## `sources/desktop/gtk/gsk/gskdebugprivate.h`
- **Purpose:** Internal debug flag enum and logging macros.
- **Important symbols/config:** `GskDebugFlags`, `GSK_DEBUG_ANY`, `GSK_DEBUG(...)`, `GSK_RENDERER_DEBUG(...)`.
- **Dependencies:** GLib, `gdkdebugprivate.h`.
- **Integration role:** Lightweight conditional logging shim used throughout GSK internals.
- **Risks:** Behavior-affecting flags (`GEOMETRY`, `FULL_REDRAW`, `STAGING`, `PROFILE`) can change runtime semantics, not just logs.
- **Study notes:** Distinguish global `GSK_DEBUG_CHECK` from per-renderer checks.

## `sources/desktop/gtk/gsk/gskdiff.c`
- **Purpose:** Generic Myers-style O(ND) diff engine with callbacks for keep/delete/insert events.
- **Important symbols/config:** `GskDiffSettings`, `split()`, `compare()`, heuristic constants (`MAXCOST`, `XDL_*`).
- **Dependencies:** `gskdiffprivate.h`, GLib alloc/types.
- **Integration role:** Reusable diff utility for render/data comparison workflows.
- **Risks:** Heuristic cutoff can return suboptimal splits; deep recursion for large inputs; optional abort behavior changes guarantees.
- **Study notes:** Understand callback contract first; then inspect `split()` odd/even forward/backward diagonal crossing logic.

## `sources/desktop/gtk/gsk/gskdiffprivate.h`
- **Purpose:** Private API/type declarations for diff engine.
- **Important symbols/config:** `GskDiffResult`, callback typedefs, settings constructor/setter/free, `gsk_diff()`.
- **Dependencies:** GLib.
- **Integration role:** Defines pluggable diff interface for internal callers.
- **Risks:** Callbacks must be side-effect-safe under recursive traversal order.
- **Study notes:** Document expected callback idempotence and abort handling in callers.

## `sources/desktop/gtk/gsk/gskdisplacementnode.c`
- **Purpose:** Implements displacement-map render node (SVG `feDisplacementMap`-like) in Cairo path.
- **Important symbols/config:** `GskDisplacementNode`, `apply_displacement()`, channel extraction/unpremultiply, `max/scale/offset`, diff growth by displacement radius.
- **Dependencies:** Render-node internals, Cairo image mapping, GDK cairo helpers, container-node for replay fallback.
- **Integration role:** Scene-graph effect node (`GSK_DISPLACEMENT_NODE`) combining child + displacement inputs.
- **Risks:** CPU-heavy per-pixel remap; nearest-neighbor sampling (`round`) may alias; matrix/surface-space handling is subtle; opaque/diff approximations can over/under-invalidate.
- **Study notes:** Follow coordinate transforms (`pattern matrix` + `device matrix`) carefully; inspect replay behavior when filtered children disappear.

## `sources/desktop/gtk/gsk/gskdisplacementnodeprivate.h`
- **Purpose:** Private API for displacement node creation and property access.
- **Important symbols/config:** ctor with `channels[2]`, `max`, `scale`, `offset`; getters for child/displacement and parameters.
- **Dependencies:** `gsktypes.h`, `GdkColorChannel`.
- **Integration role:** Internal constructor/accessor surface for parsers/builders/render backends.
- **Risks:** Parameter validation is runtime-only; callers can still choose extreme scales causing expensive invalidation.
- **Study notes:** Check how parser/frontend maps user-facing filter params into these fields.

## `sources/desktop/gtk/gsk/gskenums.h`
- **Purpose:** Central public enum definitions for render node types, path ops, blending/compositing, stroke/fill, transforms, etc.
- **Important symbols/config:** `GskRenderNodeType`, `GskPathOperation`, `GskFillRule`, `GskBlendMode`, `GskPorterDuff`, `GskIsolation`, `GskGLUniformType` (deprecated), etc.
- **Dependencies:** GLib/GDK version macros.
- **Integration role:** Shared semantic vocabulary across API, serialization, node implementations, and codegen.
- **Risks:** Enum evolution must preserve ABI and documentation “Since” tags; downstream switch statements may miss new values.
- **Study notes:** Use as taxonomy map; correlate enum introduction versions with node implementation files.

## `sources/desktop/gtk/gsk/gskenumtypes.c.template`
- **Purpose:** Template for generated GType registration code for enums/flags.
- **Important symbols/config:** `g_once_init_enter/leave`, `g_@type@_register_static`, `G@Type@Value`.
- **Dependencies:** Code generation pipeline (`glib-mkenums` style), `gskenumtypes.h`.
- **Integration role:** Produces runtime type metadata used by introspection/properties.
- **Risks:** Generated output can drift if templates/enums change without regeneration.
- **Study notes:** Verify generated files in build outputs when adding/modifying enums.

## `sources/desktop/gtk/gsk/gskenumtypes.h.template`
- **Purpose:** Template for generated enum-type declarations/macros.
- **Important symbols/config:** `@enum_name@_get_type()`, `@ENUMPREFIX@_TYPE_@ENUMSHORT@`.
- **Dependencies:** GDK headers, codegen tooling.
- **Integration role:** Public/internal bridge from C enums to `GType`.
- **Risks:** Mismatch with generated `.c` can break runtime type lookups.
- **Study notes:** Keep template token naming consistent with generator expectations.

## `sources/desktop/gtk/gsk/gskfillnode.c`
- **Purpose:** Render node that fills a `GskPath` (winding/even-odd) with child content.
- **Important symbols/config:** `GskFillNode`, `gsk_fill_node_new`, draw fast-path for full-cover `GSK_COLOR_NODE`, pointer-based path diff optimization.
- **Dependencies:** `gskpath`, render-node internals, Cairo fill rule/clip, GDK cairo color helpers.
- **Integration role:** Core vector fill primitive in render graph (`GSK_FILL_NODE`).
- **Risks:** Diff optimization checks path pointer identity, not geometric equality; changes with equivalent-but-distinct path objects force full invalidation.
- **Study notes:** Examine bounds derivation (`path bounds ∩ child bounds`) and behavior for empty intersections.

## `sources/desktop/gtk/gsk/gskfillnode.h`
- **Purpose:** Public API for fill node creation and introspection.
- **Important symbols/config:** `gsk_fill_node_new/get_child/get_path/get_fill_rule`, availability `4.14`.
- **Dependencies:** `gsktypes.h`.
- **Integration role:** Stable API endpoint for path fill composition.
- **Risks:** None beyond normal ownership/type preconditions.
- **Study notes:** Pair transfer annotations with implementation refs/unrefs in `.c`.

## `sources/desktop/gtk/gsk/gskglshader.c`
- **Purpose:** Deprecated `GskGLShader` object: parses GLSL uniforms, stores metadata, packs/unpacks uniform arg blobs, provides builder API.
- **Important symbols/config:** uniform regex (`UNIFORM_MATCHER_RE`), `GskGLUniformType` mapping, `n_textures` inferred from `u_textureN`, `GskShaderArgsBuilder`.
- **Dependencies:** GObject, GBytes, Graphene vec types, debug flags.
- **Integration role:** Legacy shader metadata layer for `GskGLShaderNode`; now mostly compatibility API.
- **Risks:** `gsk_gl_shader_compile()` always returns not-supported; regex parser is intentionally simple and can miss complex declarations; packed arg layout is internal and non-portable.
- **Study notes:** Useful for migration audits: identify old codepaths still depending on deprecated GL shader APIs.

## `sources/desktop/gtk/gsk/gskglshader.h`
- **Purpose:** Public deprecated declarations for `GskGLShader` and `GskShaderArgsBuilder`.
- **Important symbols/config:** full deprecated API surface with `GDK_DEPRECATED_IN_4_16_FOR(GtkGLArea)`.
- **Dependencies:** `gsktypes.h`, `gskenums.h`, varargs.
- **Integration role:** Compatibility header for existing consumers; steers migration toward `GtkGLArea`.
- **Risks:** API still callable but backend support absent in modern renderer path.
- **Study notes:** Treat as legacy contract; prioritize removal/migration in downstream code.

## `sources/desktop/gtk/gsk/gskglshadernode.c`
- **Purpose:** Deprecated render node that references `GskGLShader`, uniform args, and texture-input children.
- **Important symbols/config:** `GskGLShaderNode`, ctor validation (`n_children == shader texture count`), replay filtering, Cairo fallback draw (solid pink).
- **Dependencies:** GL shader API, render-node internals, container-node fallback.
- **Integration role:** Legacy scene-graph node for GL shader effects.
- **Risks:** Non-GL fallback is intentionally obvious pink; diff logic often escalates to impossible redraws; deprecated path may not align with Vulkan-focused backend.
- **Study notes:** Follow replay semantics when children are filtered to empty container nodes; useful for understanding deprecated rendering behavior.

