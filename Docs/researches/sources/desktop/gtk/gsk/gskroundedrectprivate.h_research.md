# Research: sources/desktop/gtk/gsk/gskroundedrectprivate.h

Source group: `group-010497-f49beb1c8f65`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gtk/gsk/gskroundedclipnode.h`
- **Purpose:** Public API for `GskRoundedClipNode`, a render node that clips a child node with a `GskRoundedRect`.
- **Important symbols/config:** `GSK_TYPE_ROUNDED_CLIP_NODE`, `gsk_rounded_clip_node_new()`, child/clip getters.
- **Dependencies:** `gsktypes.h` (`GskRenderNode`, `GskRoundedRect`), GLib type system macros.
- **Integration role:** One of the public scene-graph node constructors exposed via `<gsk/gsk.h>`.
- **Risks/study notes:** Header-only contract here; correctness depends on implementation-side type checks and clip normalization behavior.

## FILE: `sources/desktop/gtk/gsk/gskroundedrect.c`
- **Purpose:** Core geometry implementation for rounded rectangles (normalization, transforms, containment/intersection, Cairo path conversion, shader packing).
- **Important symbols/config:** `gsk_rounded_rect_normalize*`, `*_contains_*`, `*_intersects_*`, `gsk_rounded_rect_intersection`, `gsk_rounded_rect_path`, `gsk_rounded_rect_to_float`.
- **Dependencies:** Graphene rect/point/size APIs, Cairo, internal rect helpers (`gskrectprivate.h`), dihedral math from GDK.
- **Integration role:** Shared geometric primitive used by clip/border/shadow/render backends and shader upload paths.
- **Risks:** Heavy float equality usage (`==` for geometry); complex intersection logic can return `GSK_INTERSECTION_NOT_REPRESENTABLE`; callers must respect normalized assumptions for predictable results.
- **Study notes:** The normalization follows CSS border-radius clamping semantics and is the key invariant to understand first.

## FILE: `sources/desktop/gtk/gsk/gskroundedrect.h`
- **Purpose:** Public `GskRoundedRect` data structure and primary API.
- **Important symbols/config:** `struct _GskRoundedRect`, `GSK_ROUNDED_RECT_INIT`, init/normalize/offset/shrink/contains/intersects APIs.
- **Dependencies:** `gsktypes.h`, Graphene types.
- **Integration role:** Public geometry contract used by multiple render nodes and user-facing APIs.
- **Risks/study notes:** Public API is intentionally minimal; advanced ops (dihedral/path/intersection enums) are internal/private.

## FILE: `sources/desktop/gtk/gsk/gskroundedrectprivate.h`
- **Purpose:** Internal rounded-rect helpers for rendering/math pipelines.
- **Important symbols/config:** corner-mapping macros (`OPPOSITE_CORNER*`), affine/dihedral transforms, path emit, float serialization, advanced intersection APIs.
- **Dependencies:** private `GdkDihedral`, Cairo.
- **Integration role:** Bridges geometry to GPU/Cairo and internal intersection/decomposition code.
- **Risks/study notes:** Not ABI-stable; macro corner indexing assumptions are critical and guarded by static asserts.

## FILE: `sources/desktop/gtk/gsk/gskshadownode.c`
- **Purpose:** Implementation of `GskShadowNode` rendering one child with one-or-more blurred shadows.
- **Important symbols/config:** `gsk_shadow_node_new/new2`, draw loop with `gsk_cairo_blur_*`, diff inflation by blur radius+offset, lazy `rgba_shadows` cache.
- **Dependencies:** Render-node core/private APIs, Cairo blur helpers, GDK color conversion/state.
- **Integration role:** Scene-graph effect node for drop-shadow composition; participates in replay/diff.
- **Risks:** `gsk_shadow_node_get_shadow()` assumes valid index; thread-protected lazy cache via global lock can serialize access; diff degrades to “impossible” for any shadow-parameter mismatch.

## FILE: `sources/desktop/gtk/gsk/gskshadownode.h`
- **Purpose:** Public shadow-node API and `GskShadow` value type.
- **Important symbols/config:** `struct _GskShadow { color, dx, dy, radius }`, constructor/getters, shadow count accessor.
- **Dependencies:** `gsktypes.h`, `GdkRGBA`.
- **Integration role:** Public scene-graph hook for CSS-like shadow effects.
- **Risks/study notes:** Getter API is read-only; memory ownership remains with node.

## FILE: `sources/desktop/gtk/gsk/gskshadownodeprivate.h`
- **Purpose:** Internal shadow representation using `GdkColor` and point offsets.
- **Important symbols/config:** `GskShadowEntry`, `gsk_shadow_node_new2`, `gsk_shadow_node_get_shadow_entry`.
- **Dependencies:** `gdkcolorprivate.h`.
- **Integration role:** Internal color-state-aware path (avoids repeated RGBA conversions).
- **Risks/study notes:** Conversion boundary between public `GskShadow` and internal `GskShadowEntry` is important for HDR/sRGB correctness.

## FILE: `sources/desktop/gtk/gsk/gskstroke.c`
- **Purpose:** Boxed `GskStroke` implementation (stroke style state + Cairo mapping).
- **Important symbols/config:** ctor/copy/free, setters/getters, `gsk_stroke_to_cairo()`, `gsk_stroke_equal()`, `gsk_stroke_get_join_width()`.
- **Dependencies:** Cairo, GLib boxed type/memory utilities.
- **Integration role:** Shared stroke style object for path stroking nodes and bounds calculations.
- **Risks:** Float exact comparisons in equality; dash validation rejects negatives/NaN; docs say “> 0” but code allows `>= 0` line width.
- **Study notes:** `dash_length` acts as enable/disable flag for dash emission.

## FILE: `sources/desktop/gtk/gsk/gskstroke.h`
- **Purpose:** Public `GskStroke` API (since 4.14).
- **Important symbols/config:** boxed type, line cap/join/miter/dash APIs, `gsk_stroke_to_cairo()`, autoptr cleanup.
- **Dependencies:** `gsktypes.h`, Cairo type forward usage.
- **Integration role:** Public style contract consumed by path/stroke render nodes.
- **Risks/study notes:** Mutating API on heap-allocated boxed type; callers own lifecycle.

## FILE: `sources/desktop/gtk/gsk/gskstrokenode.c`
- **Purpose:** Render node that fills the outline produced by stroking a path with child content.
- **Important symbols/config:** `gsk_stroke_node_new`, `gsk_cairo_stroke_path` (special square-cap handling for zero-length contours), diff/replay/finalize.
- **Dependencies:** Path/contour internals, stroke internals, render-node core, Cairo/GDK.
- **Integration role:** Connects `GskPath` + `GskStroke` into scene graph as compositing node.
- **Risks:** Bounds are `stroke_bounds ∩ child->bounds` (can collapse to empty); doc annotation says transfer-none for `new` while implementation allocates a node (worth cross-checking docs/tooling).
- **Study notes:** Optimization path for color child avoids offscreen group render.

## FILE: `sources/desktop/gtk/gsk/gskstrokenode.h`
- **Purpose:** Public API for stroke render node.
- **Important symbols/config:** ctor + child/path/stroke getters.
- **Dependencies:** `gsktypes.h`.
- **Integration role:** User-facing way to render stroked path fills with arbitrary child content.
- **Risks/study notes:** Getter returns internal pointers; ownership stays with node.

## FILE: `sources/desktop/gtk/gsk/gskstrokeprivate.h`
- **Purpose:** Internal `GskStroke` struct layout and helpers.
- **Important symbols/config:** raw fields (`dash`, `n_dash`, `dash_length`), `GSK_STROKE_INIT_COPY`, `gsk_stroke_clear`, `gsk_stroke_get_join_width`.
- **Dependencies:** public stroke header.
- **Integration role:** Used by nodes needing by-value storage/copy semantics.
- **Risks/study notes:** Correct use of `gsk_stroke_clear()` is required to avoid dash leaks.

## FILE: `sources/desktop/gtk/gsk/gsksubsurfacenode.c`
- **Purpose:** Node that can divert child rendering to a `GdkSubsurface` offload path.
- **Important symbols/config:** `gsk_subsurface_node_new`, `can_diff` by same subsurface pointer, occlusion strategy based on subsurface state/stacking.
- **Dependencies:** render-node core/replay, GPU occlusion/frame internals, `gdksubsurfaceprivate.h`.
- **Integration role:** Internal offloading primitive used by graphics offload infrastructure.
- **Risks:** Behavior branches on runtime subsurface texture/parent state; diff intentionally skips content when offloaded texture exists.
- **Study notes:** Publicly callable in headers, but docs mark creation path as effectively internal/private usage.

## FILE: `sources/desktop/gtk/gsk/gsksubsurfacenode.h`
- **Purpose:** Public declarations for subsurface node.
- **Important symbols/config:** type/ctor/getters; `subsurface` typed as `gpointer`.
- **Dependencies:** `gsktypes.h`.
- **Integration role:** ABI surface for offload-aware nodes.
- **Risks/study notes:** Opaque `gpointer` indicates intentionally hidden concrete subsurface type in public API.

## FILE: `sources/desktop/gtk/gsk/gsktextnode.c`
- **Purpose:** Glyph render-node implementation using Pango glyph strings and GDK color-state.
- **Important symbols/config:** `gsk_text_node_new/new2`, glyph compaction (drops `PANGO_GLYPH_EMPTY`), `has_color_glyphs`, hint-style capture, detailed diff.
- **Dependencies:** Pango/Cairo, render-node core, GDK color/private helpers.
- **Integration role:** Main text primitive in scene graph for pre-shaped glyph runs.
- **Risks:** `gsk_text_node_get_color()` is only correct for sRGB-backed nodes; non-sRGB + color glyph path logs warning and skips normal recolor route.
- **Study notes:** Bounds derive from ink extents and baseline offset, not logical layout bounds.

## FILE: `sources/desktop/gtk/gsk/gsktextnode.h`
- **Purpose:** Public API for text nodes.
- **Important symbols/config:** constructor, font/color/glyph/offset getters, color-glyph query.
- **Dependencies:** `gsktypes.h`, Pango glyph types.
- **Integration role:** External entry point for submitting shaped text to render tree.
- **Risks/study notes:** Header formatting is dense, but API intent is straightforward; color getter caveat lives in `.c` docs.

## FILE: `sources/desktop/gtk/gsk/gsktextnodeprivate.h`
- **Purpose:** Internal text-node helpers and private constructor.
- **Important symbols/config:** `gsk_text_node_new2` with `GdkColor`, glyph serialization hook, font hint-style getter.
- **Dependencies:** `gdkcolorprivate.h`.
- **Integration role:** Lets internal code keep color-state fidelity without public RGBA lossy path.
- **Risks/study notes:** Private constructor should be preferred internally when non-sRGB correctness matters.

## FILE: `sources/desktop/gtk/gsk/gsktexturenode.c`
- **Purpose:** Texture render-node implementation for drawing `GdkTexture` into bounds.
- **Important symbols/config:** normal draw via surface pattern; oversized fallback (`MAX_CAIRO_IMAGE_*`) with tiled image-surface composition; texture diff mapping to node space.
- **Dependencies:** GDK texture/download/color-state APIs, Cairo, render-node core.
- **Integration role:** Standard image primitive for scene graph.
- **Risks:** Oversized fallback can be memory/CPU heavy; manual color-state conversion occurs on downloaded bytes.
- **Study notes:** Bounds are normalized at construction, and opacity/HDR flags are inferred from texture format/color-state.

## FILE: `sources/desktop/gtk/gsk/gsktexturenode.h`
- **Purpose:** Public API for plain texture node.
- **Important symbols/config:** constructor + texture getter.
- **Dependencies:** `gsktypes.h`.
- **Integration role:** Public image-node constructor used widely by widget/render code.
- **Risks/study notes:** Filtering behavior is default linear; dedicated scale node exists for filter control.

## FILE: `sources/desktop/gtk/gsk/gsktexturescalenode.c`
- **Purpose:** Texture node variant with explicit scaling filter control.
- **Important symbols/config:** `filter` (`BILINEAR/NEAREST/GOOD` mapping), clipped offscreen draw to image surface, diff compares filter+texture+bounds.
- **Dependencies:** GDK texture/download APIs, Cairo, render-node core.
- **Integration role:** Precision scaling primitive (e.g., image-editor-like scenarios).
- **Risks:** Offscreen intermediate surface per draw region can add overhead; further outer transforms can still introduce extra filtering.
- **Study notes:** `fully_opaque` requires opaque texture format and integer destination size.

## FILE: `sources/desktop/gtk/gsk/gsktexturescalenode.h`
- **Purpose:** Public API for filtered texture scaling node (since 4.10).
- **Important symbols/config:** constructor, texture getter, filter getter.
- **Dependencies:** `gsktypes.h`.
- **Integration role:** Complements `GskTextureNode` when filter selection must be explicit.
- **Risks/study notes:** API scope is narrow by design; semantics depend on whole-tree transforms.

## FILE: `sources/desktop/gtk/gsk/gsktransform.c`
- **Purpose:** Full immutable transform system implementation (construction, composition, inversion, category analysis, parsing, and geometry transforms).
- **Important symbols/config:** transform class vtable hierarchy; ops (`translate/scale/rotate/skew/perspective/matrix`); conversion APIs (`to_matrix`, `to_2d`, `to_affine`, `to_translate`, `to_2d_components`); parser for CSS-like transform strings.
- **Dependencies:** Graphene math, GTK CSS parser internals, GDK dihedral utilities, rect helpers.
- **Integration role:** Foundational math layer used by transform nodes, parsers, bounds/diff/occlusion fast paths.
- **Risks:** Many exact float comparisons and category assertions; inversion can return `NULL` for non-invertible steps; category misuse can trigger warnings/asserts.
- **Study notes:** Core design is a linked chain of immutable ops with `category = MIN(step, next)` for optimization. Read `GskFineTransformCategory` semantics alongside this file.

## FILE: `sources/desktop/gtk/gsk/gsktransform.h`
- **Purpose:** Public `GskTransform` boxed/refcounted API.
- **Important symbols/config:** lifecycle, parse/print, conversion methods, transform constructors, bounds/point transform helpers.
- **Dependencies:** `gsktypes.h`, `gskenums.h`, Graphene.
- **Integration role:** External contract for creating and inspecting transforms used across GSK APIs.
- **Risks/study notes:** API consumes `next` in builder-style functions; callers must `ref()` first if reusing chains.

## FILE: `sources/desktop/gtk/gsk/gsktransformnode.c`
- **Purpose:** Render node applying a `GskTransform` to one child.
- **Important symbols/config:** draw path for 2D transforms, diff strategies by transform category, opacity propagation through inverse transform, GPU occlusion transform push/pop.
- **Dependencies:** render-node core/replay, transform private API, GDK rectangle/cairo helpers, GPU occlusion/render-pass internals.
- **Integration role:** Scene-graph bridge between transform math and rendering backends.
- **Risks:** Non-2D category draws debug pink fallback in Cairo path; singular 2D matrix early-returns; diff path has strict category-based fallbacks to “impossible”.
- **Study notes:** Copy-mode and opacity handling are tightly coupled to transform category and invertibility.

## FILE: `sources/desktop/gtk/gsk/gsktransformnode.h`
- **Purpose:** Public API for transform node.
- **Important symbols/config:** constructor, child getter, transform getter.
- **Dependencies:** `gsktypes.h`.
- **Integration role:** Public scene-graph wrapper for applying `GskTransform` to arbitrary child content.
- **Risks/study notes:** Getter exposes non-owned transform pointer; lifecycle remains node-owned.

## FILE: `sources/desktop/gtk/gsk/gsktransformprivate.h`
- **Purpose:** Internal transform definitions and helper APIs.
- **Important symbols/config:** `GskFineTransformCategory`, internal `struct _GskTransform`, parser entry, dihedral conversion helper, projective-safe matrix/point/rect transform helpers.
- **Dependencies:** GTK CSS parser internals, private GDK headers.
- **Integration role:** Internal contract that enables aggressive category-based optimization throughout GSK.
- **Risks/study notes:** Category ordering semantics are critical (`>=` checks encode capability subsets).

## FILE: `sources/desktop/gtk/gsk/gsktypes.h`
- **Purpose:** Central forward declarations for major GSK opaque/public types.
- **Important symbols/config:** typedefs for `GskPath`, `GskRenderNode`, `GskRoundedRect`, `GskStroke`, `GskTransform`, etc.
- **Dependencies:** Graphene, GDK, GSK enums.
- **Integration role:** Low-level include to break cyclic dependencies and stabilize public type references.
- **Risks/study notes:** Pure declaration hub; no behavior, but heavily included and ABI-sensitive.

## FILE: `sources/desktop/gtk/gsk/meson.build`
- **Purpose:** Build manifest for GSK sources, headers, generated enums/resources, and static libs.
- **Important symbols/config:** `gsk_public_sources`, `gsk_private_sources`, public header install lists, feature-conditional sources (`have_vulkan`, `broadway_enabled`), `libgsk`/`libgsk_f16c` targets.
- **Dependencies:** Meson + GNOME module, generated shader/resources pipelines, GTK/GDK/Cairo/Graphene/Pango deps.
- **Integration role:** Declares compilation units and installation surface for the whole GSK component.
- **Risks:** Manual file-list maintenance can cause missing/extra object linkage; conditional feature blocks can diverge across build configs.
- **Study notes:** This file is the quickest map of public vs private compilation boundaries for the `gsk/` subtree.

