# Research: sources/desktop/gtk/gsk/gsklineargradientnodeprivate.h

Source group: `group-010494-d50137ffb907`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gtk/gsk/gskglshadernode.h`
- **Purpose:** Public API for `GskGLShaderNode`, a render node that applies a `GskGLShader` with child nodes and argument bytes.
- **Important symbols/config:** `GSK_TYPE_GL_SHADER_NODE`, constructors/getters (`gsk_gl_shader_node_new`, `get_n_children`, `get_args`, `get_shader`), all marked `GDK_DEPRECATED_IN_4_16_FOR(GtkGLArea)`.
- **Dependencies:** `gsktypes.h`, `gskglshader.h`, `GskRenderNode`, `GBytes`, Graphene rects.
- **Integration role:** Legacy shader-node entrypoint in scene graph API; still present for ABI, but migration target is `GtkGLArea`.
- **Risks:** Deprecated path likely receives less maintenance; new code should avoid adding dependencies on this node.
- **Study notes:** Inclusion guard enforces `<gsk/gsk.h>` style; deprecation wrappers are globally suppressed in this header block.

## `sources/desktop/gtk/gsk/gskglshaderprivate.h`
- **Purpose:** Private shader introspection for uniform metadata.
- **Important symbols/config:** `GskGLUniform { name, type, offset }`; `gsk_gl_shader_get_uniforms(shader, &n_uniforms)`.
- **Dependencies:** Private/typed `GskGLShader`, `GskGLUniformType`.
- **Integration role:** Backend code can map packed `args` blobs to typed uniforms via offsets.
- **Risks:** Offset/type ABI coupling; mismatches between shader compilation layout and this metadata can break runtime rendering.
- **Study notes:** Entire file wrapped in ignore-deprecations, consistent with deprecating GL shader node path.

## `sources/desktop/gtk/gsk/gskgradient.c`
- **Purpose:** Core mutable gradient model used by multiple gradient render nodes.
- **Important symbols/config:** lifecycle (`new/copy/init_copy/clear/free`), stop management, interpolation/repeat/hue/premultiplied setters/getters, `gsk_gradient_get_average_color`, `gsk_hue_interpolation_fixup`, `gsk_repeat_to_cairo`.
- **Dependencies:** `gdk_color*`/`GdkColorState`, generated `gradient_stops` array API, Cairo extend enums, math (`logf`, `fabsf`).
- **Integration role:** Canonical gradient representation for linear/radial/conic nodes and Cairo emission paths.
- **Risks:** `rgba_stops` cache is lazily built and reused; if stops mutate after cache creation, stale data risk unless caller discipline avoids mutation. Many functions assume stop existence (e.g., single-color/average paths).
- **Study notes:** Handles non-linear transition hints; hue interpolation supports shorter/longer/increasing/decreasing wrap logic.

## `sources/desktop/gtk/gsk/gskgradientprivate.h`
- **Purpose:** Private gradient type/enum definitions and API.
- **Important symbols/config:** `GskGradientStop`, `GskHueInterpolation`, `GskRepeat`, `struct _GskGradient` fields (`stops`, `interpolation`, `premultiplied`, `opaque`, cached `rgba_stops`).
- **Dependencies:** private `gdkmemoryformatprivate.h`, `gdkcolorprivate.h`, `cairo.h`, rendernode types.
- **Integration role:** Shared internal contract for gradient-producing nodes and cairo interpolation helpers.
- **Risks:** Inline dynamic-array template include (`gdkarrayimpl.c`) means behavior depends on macro setup; misuse can affect memory semantics.
- **Study notes:** `GDK_ARRAY_FREE_FUNC clear_stop` ensures each stop color is finalized on array cleanup.

## `sources/desktop/gtk/gsk/gskinsetshadownode.c`
- **Purpose:** Implementation of inset shadow render node drawing/diff/replay.
- **Important symbols/config:** `GskInsetShadowNode` fields (`outline`, `GdkColor`, `offset`, `spread`, `blur_radius`), constructors `new/new2`, getters, draw split into blurred/non-blurred paths.
- **Dependencies:** rounded-rect helpers, cairo blur/shadow helpers, render-node base class.
- **Integration role:** Scene-graph primitive for CSS-like inset box shadows.
- **Risks:** Blur path is complex region-subtraction logic; correctness/perf regressions possible in corner/side partitioning. Public color getter warns non-sRGB mismatch.
- **Study notes:** Draw early-outs on clear color and clip miss; `preferred_depth = GDK_MEMORY_NONE`.

## `sources/desktop/gtk/gsk/gskinsetshadownode.h`
- **Purpose:** Public API surface for inset shadow node.
- **Important symbols/config:** type macro, constructor with `GdkRGBA`, getters for outline/color/dx/dy/spread/blur radius.
- **Dependencies:** `gsktypes.h`, `GskRenderNode`, `GskRoundedRect`.
- **Integration role:** Stable API used by toolkit/theme code to emit inset shadows.
- **Risks:** Color getter semantic caveat (sRGB assumption) is only documented in `.c`.
- **Study notes:** Available since “ALL” (not version-gated newer than baseline GSK API).

## `sources/desktop/gtk/gsk/gskinsetshadownodeprivate.h`
- **Purpose:** Private extensions for color-state-aware inset shadow construction/access.
- **Important symbols/config:** `gsk_inset_shadow_node_new2` takes `GdkColor` + `graphene_point_t`; private getters for internal color/offset.
- **Dependencies:** private `gdkcolorprivate.h`.
- **Integration role:** Internal call sites can bypass RGBA conversion and preserve richer color data.
- **Risks:** Private API assumes caller passes validated internal color objects.
- **Study notes:** Mirrors public/private split pattern used by outset shadow node.

## `sources/desktop/gtk/gsk/gskisolationnode.c`
- **Purpose:** Implements `GskIsolationNode` (since 4.22), isolating selected rendering semantics around a child.
- **Important symbols/config:** `GskIsolation` bit flags (`BACKGROUND`, `COPY_PASTE`), draw/group behavior, diff behavior with isolated child diff contexts, opacity propagation, replay, GPU occlusion hook.
- **Dependencies:** render-node private API, cairo group ops, replay filter, GPU occlusion helper.
- **Integration role:** Graph-level control node to localize background/copy effects and improve compositional correctness.
- **Risks:** Isolation changes diff/copies semantics; mis-flagging can cause over-invalidation or wrong copy-paste behavior.
- **Study notes:** `gsk_isolation_features_simplify_for_node()` reduces requested features to only needed ones from child traits.

## `sources/desktop/gtk/gsk/gskisolationnode.h`
- **Purpose:** Public API for creating/querying isolation nodes.
- **Important symbols/config:** `gsk_isolation_node_new(child, isolations)`, getters for child and active flags; `GDK_AVAILABLE_IN_4_22`.
- **Dependencies:** `GskIsolation` enum from public types.
- **Integration role:** Exposes isolation as explicit scene-graph primitive for advanced composition.
- **Risks:** Caller must reason about forward-compatible bitmask usage (`GSK_ISOLATION_ALL` guidance in docs).
- **Study notes:** API returns child as non-owning pointer (`transfer none`).

## `sources/desktop/gtk/gsk/gskisolationnodeprivate.h`
- **Purpose:** Private helper declaration for isolation-flag simplification.
- **Important symbols/config:** `gsk_isolation_features_simplify_for_node(features, node)`.
- **Dependencies:** `gskrendernodeprivate.h`.
- **Integration role:** Prepass/optimizer can avoid wrapping nodes with no effective isolation need.
- **Risks:** Pure-function assumption (`G_GNUC_PURE`) depends on node trait access being side-effect free.
- **Study notes:** Minimal header, single utility function.

## `sources/desktop/gtk/gsk/gsklineargradientnode.c`
- **Purpose:** Linear and repeating-linear gradient render node implementation.
- **Important symbols/config:** node structs with embedded `GskGradient`; constructors (`new/new2`, repeating variant), draw path with cairo pattern/interpolation helper, diff/finalize/getters, zero-length handling.
- **Dependencies:** gradient private API, cairo gradient helpers, render-node framework, GDK color-state conversion.
- **Integration role:** Main gradient paint primitive for rectangular bounds.
- **Risks:** Zero-length gradients have special-case fallback semantics; behavior differences across repeat modes are subtle. Cached RGBA stop access is guarded by global lock.
- **Study notes:** `new2` selects node type based on `GSK_REPEAT_REPEAT`; opacity/depth/HDR derived from gradient interpolation state.

## `sources/desktop/gtk/gsk/gsklineargradientnode.h`
- **Purpose:** Public API for linear and repeating linear gradient nodes.
- **Important symbols/config:** constructors from `GskColorStop[]`, getters for start/end and color stops, separate type for repeating node.
- **Dependencies:** render node/types headers, Graphene structs.
- **Integration role:** High-level scene graph interface for gradient fills.
- **Risks:** Public API only exposes deprecated/simple `GskColorStop` format, not full internal gradient options.
- **Study notes:** Repeating constructor is explicit (`gsk_repeating_linear_gradient_node_new`).

## `sources/desktop/gtk/gsk/gsklineargradientnodeprivate.h`
- **Purpose:** Private constructor and utility for internal gradient object use.
- **Important symbols/config:** `gsk_linear_gradient_node_new2(..., const GskGradient*)`, `gsk_linear_gradient_node_is_zero_length`.
- **Dependencies:** `gskgradientprivate.h`, private color types.
- **Integration role:** Enables richer gradient configs (repeat/hue/premultiplied) beyond public stop-only API.
- **Risks:** Internal callers must ensure gradient validity (stop count/order).
- **Study notes:** `is_zero_length` is reused in draw fast path.

## `sources/desktop/gtk/gsk/gskmasknode.c`
- **Purpose:** Implements mask compositing node (`source` masked by `mask`) with multiple mask modes.
- **Important symbols/config:** `GskMaskMode` handling (`ALPHA`, inverted alpha via color matrix, luminance/inverted luminance via mapped surface transform), replay/diff logic.
- **Dependencies:** render-node base/replay, color-matrix helper (`apply_color_matrix_to_pattern`), cairo group/mask APIs.
- **Integration role:** Core compositing primitive for clipping-like and effect workflows.
- **Risks:** `apply_luminance_to_pattern` maps image memory and manipulates pixels directly; pixel format assumptions/perf costs are sensitive. In replay, missing mask has mode-specific fallback.
- **Study notes:** Bounds are intersection of source/mask except inverted-alpha mode (uses source bounds).

## `sources/desktop/gtk/gsk/gskmasknode.h`
- **Purpose:** Public API for mask node creation and inspection.
- **Important symbols/config:** constructor `gsk_mask_node_new(source, mask, mode)` and child/mode getters; available since 4.10.
- **Dependencies:** `GskMaskMode`, `GskRenderNode`.
- **Integration role:** Public entrance for compositing masks in scene trees.
- **Risks:** Header has formatting glitch (`...get_type (...) G_GNUC_CONST;GDK_AVAILABLE...`) that may reduce readability (likely harmless to compiler).
- **Study notes:** Uses direct include guard policy via `<gsk/gsk.h>`.

## `sources/desktop/gtk/gsk/gskoffload.c`
- **Purpose:** Subsurface offload decision engine: traverses render tree, determines whether subsurface nodes can be attached to textures directly and at what stacking.
- **Important symbols/config:** `GskOffload` state stacks (transform/clip), `GskOffloadInfo` updates, `find_texture_to_attach()`, `visit_node()` rule system, attach/detach + diff invalidation in `gsk_offload_new`.
- **Dependencies:** many node types (`clip`, `transform`, `isolation`, `opacity`, `subsurface`, etc.), GDK subsurface APIs, dihedral transform utilities, cairo regions.
- **Integration role:** Performance optimization layer between scene graph and platform surface composition.
- **Risks:** Heuristic-heavy logic; unsupported nodes/composite ops/non-dihedral transforms disable offload. State-stack bugs could miscompute clipping or placement. Only texture-backed content is offloadable.
- **Study notes:** Tracks “offload impossible reason” for debug logs; handles ordering via `place_above` chain and invalidates old/new bounds when offload state changes.

## `sources/desktop/gtk/gsk/gskoffloadprivate.h`
- **Purpose:** Private declarations for offload manager and per-subsurface decision/result metadata.
- **Important symbols/config:** `GskOffloadInfo` fields (texture/source rects, transform, booleans for previous/current offload/raise/background state).
- **Dependencies:** GDK private subsurface API, render node API.
- **Integration role:** Data contract between offload computation and backend applying attachments.
- **Risks:** Bitfield state explosion can make transitional bugs subtle if flags are not consistently updated.
- **Study notes:** API surface is tiny: create/free/offload-info lookup.

## `sources/desktop/gtk/gsk/gskopacitynode.c`
- **Purpose:** Implements opacity wrapper node for one child.
- **Important symbols/config:** `opacity` float clamped [0,1], group render then `cairo_paint_with_alpha`, diff fast-path when opacity unchanged.
- **Dependencies:** render-node base/replay/diff, cairo grouping, clip helpers.
- **Integration role:** Fundamental compositing node used broadly in scene graphs.
- **Risks:** Group rendering allocates intermediate surfaces; can be costly over large bounds.
- **Study notes:** Propagates child traits (`preferred_depth`, HDR, subsurface/paste/blending flags).

## `sources/desktop/gtk/gsk/gskopacitynode.h`
- **Purpose:** Public API for opacity node.
- **Important symbols/config:** constructor + child/opacity getters.
- **Dependencies:** `GskRenderNode`.
- **Integration role:** Stable frontend API for alpha compositing of subtree.
- **Risks:** None obvious at header level; semantics are straightforward.
- **Study notes:** Includes `<cairo.h>` even though API signatures don’t expose cairo types directly.

## `sources/desktop/gtk/gsk/gskoutsetshadownode.c`
- **Purpose:** Implementation of outset shadow render node.
- **Important symbols/config:** extents computation (`gsk_outset_shadow_get_extents`), blurred/unblurred drawing with 9-region optimization, constructors `new/new2`, getters.
- **Dependencies:** rounded-rect/rect helpers, cairo blur/shadow private helpers, GDK color private.
- **Integration role:** Scene primitive for external box shadows (CSS-like).
- **Risks:** Complex clip/extents math; inaccuracies can cause under/overdraw. Public RGBA getter has same non-sRGB caveat.
- **Study notes:** Node bounds are expanded by calculated extents to include blur/spread/offset footprint.

## `sources/desktop/gtk/gsk/gskoutsetshadownode.h`
- **Purpose:** Public API for outset shadow node.
- **Important symbols/config:** constructor with outline/RGBA/dx/dy/spread/blur, getters for all properties.
- **Dependencies:** `gsktypes.h`, rounded rect and render-node types.
- **Integration role:** Public creation/query of external shadow render nodes.
- **Risks:** sRGB-only correctness caveat not visible in header.
- **Study notes:** Mirrors inset shadow API shape for consistency.

## `sources/desktop/gtk/gsk/gskoutsetshadownodeprivate.h`
- **Purpose:** Private constructor/getters using internal `GdkColor` and point offset.
- **Important symbols/config:** `gsk_outset_shadow_node_new2`, `get_gdk_color`, `get_offset`.
- **Dependencies:** private color API.
- **Integration role:** Internal callers keep color-state fidelity and avoid RGBA conversions.
- **Risks:** Internal misuse of color lifetime/state could leak or misrender.
- **Study notes:** Symmetric with inset private header.

## `sources/desktop/gtk/gsk/gskpastenode.c`
- **Purpose:** Introduces paste node (since 4.22) referencing copied content by depth index.
- **Important symbols/config:** struct stores `depth`; constructor sets flags (`contains_paste_node`, `needs_blending`), diff intersects copied region list, opacity contribution uses copied rect at depth.
- **Dependencies:** render-node private diff/opacity context (`data->copies`), rect helpers.
- **Integration role:** Part of copy/paste render-graph semantics and isolation/copy analysis.
- **Risks:** `draw` is `/* FIXME */`, so cairo backend behavior may be incomplete/placeholder.
- **Study notes:** Replay is identity-ref; diff only meaningful when matching bounds/depth.

## `sources/desktop/gtk/gsk/gskpastenode.h`
- **Purpose:** Public API for paste node creation/query.
- **Important symbols/config:** `gsk_paste_node_new(bounds, depth)` and `get_depth`; available in 4.22.
- **Dependencies:** render-node/types.
- **Integration role:** Exposes copy/paste scene mechanism to higher layers.
- **Risks:** Public API exists while one backend draw path remains FIXME.
- **Study notes:** Depth is “which copy to paste”, usually `0`.

## `sources/desktop/gtk/gsk/gskpath.c`
- **Purpose:** Core immutable `GskPath` object implementation: ownership, inspection, geometry queries, traversal/decomposition.
- **Important symbols/config:** boxed type ref/unref; contour-packed storage; bounds/tight-bounds/stroke-bounds; point iteration (`get_start/end/next/previous`); nearest point; structural equality; `foreach` with tolerance and operation filtering.
- **Dependencies:** contour/curve/pathpoint private APIs, cairo conversion, graphene math/rect types.
- **Integration role:** Foundational geometry representation used for drawing, hit-testing, and animation paths.
- **Risks:** Decomposition behavior depends on flags/tolerance; callers may confuse structural equality with visual equality. Traversal trampoline does alignment-copy to avoid UB, indicating sensitive low-level layout assumptions.
- **Study notes:** `gsk_path_to_cairo()` only emits ops Cairo supports, forcing decomposition for unsupported types.

## `sources/desktop/gtk/gsk/gskpath.h`
- **Purpose:** Public API contract for path operations, queries, iteration, and intersections.
- **Important symbols/config:** `GskPathForeachFlags`, `GskPathForeachFunc`, path lifecycle/query APIs, intersection enum/callback, intersection iteration API, autoptr cleanup.
- **Dependencies:** public GSK types, cairo/graphene-related types via signatures.
- **Integration role:** Main frontend API for vector path manipulation in GTK scene kit.
- **Risks:** Iteration APIs expose low-level semantics (ops/weights); misuse of flags can produce approximations unexpectedly.
- **Study notes:** Version evolution visible: core in 4.14, intersections in 4.20, tight bounds/navigation/equality additions in 4.22.

## `sources/desktop/gtk/gsk/gskpathbuilder.c`
- **Purpose:** Mutable builder for constructing `GskPath` contours and operations, with simplification of degenerate curves.
- **Important symbols/config:** builder state (`contours`, current ops/points arrays, flags, current point), add/move/line/quad/cubic/conic/arc/svg-arc/html-arc APIs, add from cairo/pango/path segments, finalize to path.
- **Dependencies:** private path/contour/curve/pathpoint helpers, cairo and pango-cairo, math library, generated array templates.
- **Integration role:** Canonical construction pipeline feeding immutable `GskPath`.
- **Risks:** Nontrivial simplification logic (collinearity, bbox-corner heuristics, cubic→quad reduction) can affect exact geometry; relies on relative-pointer encoding trick for ops, which is subtle and error-prone if modified.
- **Study notes:** Builder resets on `to_path()`; contours are stored reversed during accumulation then flipped before path creation.

## `sources/desktop/gtk/gsk/gskpathbuilder.h`
- **Purpose:** Public API for `GskPathBuilder`.
- **Important symbols/config:** full construction surface: append existing paths/layouts/shapes, absolute/relative segment ops, SVG/HTML arc helpers, finalize to `GskPath`.
- **Dependencies:** public GSK path/rounded-rect/types, cairo and pango types in function signatures.
- **Integration role:** User-facing incremental path authoring API parallel to Cairo-style pen model plus convenience shape methods.
- **Risks:** Large API surface; caller must understand that `to_path()` consumes/reset builder state.
- **Study notes:** `free_to_path()` is preferred in C; `to_path()` primarily supports bindings/languages needing retained builder object.

