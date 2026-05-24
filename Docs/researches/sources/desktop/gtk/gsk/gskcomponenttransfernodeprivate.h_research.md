# Research: sources/desktop/gtk/gsk/gskcomponenttransfernodeprivate.h

Source group: `group-010491-ac6906df5aa8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gtk/gsk/gen-gsk-gresources-xml.py`
- **Purpose:** Build `gsk.resources.xml` from shader inputs (`.glsl`, `.spv`), with deterministic aliases under `/org/gtk/libgsk`.
- **Key symbols/config:** `replace_if_changed()` avoids timestamp churn/rebuilds; CLI contract `OUTPUT [INPUT...]`; `-` prints XML to stdout.
- **Dependencies:** Python stdlib `os`, `sys`, `filecmp`.
- **Integration role:** Build-time helper for GResource manifest generation for GL/Vulkan shader assets.
- **Risks/study notes:** Strict suffix filtering throws on unknown files; alias uses `basename` so name collisions across directories are possible.

## FILE: `sources/desktop/gtk/gsk/gsk.h`
- **Purpose:** Umbrella public header for GSK API.
- **Key symbols/config:** Defines `__GSK_H_INSIDE__` gate, includes public node/renderer/types headers, then undefines gate.
- **Dependencies:** Entire GSK public surface, including CPU/GPU renderers.
- **Integration role:** Canonical include point (`#include <gsk/gsk.h>`) enforcing include discipline.
- **Risks/study notes:** Changes here affect ABI/API exposure and include dependencies project-wide.

## FILE: `sources/desktop/gtk/gsk/gskarithmeticnode.c`
- **Purpose:** Implements `GskArithmeticNode` (CSS filter-effects arithmetic compositing between two child nodes).
- **Key symbols/config:** `factors[4]` (`k1..k4`), `color_state`, class vfuncs (`draw/diff/replay/get_children/finalize`), constructor `gsk_arithmetic_node_new()`.
- **Dependencies:** Cairo image mapping, GDK color conversion, render-node replay/diff infrastructure.
- **Integration role:** Private render node used for per-pixel arithmetic compositing in Cairo fallback path.
- **Risks/study notes:** CPU pixel loop is expensive; constructor rejects non-default color states (returns `NULL` + warning); confirm doc formula text (`i1*i1` in comment) vs implemented `i1*i2`.

## FILE: `sources/desktop/gtk/gsk/gskarithmeticnodeprivate.h`
- **Purpose:** Private declaration of arithmetic node type/API.
- **Key symbols/config:** `GSK_TYPE_ARITHMETIC_NODE`, `new/get_first/get_second/get_factors/get_color_state`.
- **Dependencies:** `gsktypes.h`, compile-time include guard via `__GSK_H_INSIDE__`/`GTK_COMPILATION`.
- **Integration role:** Internal contract for other GSK internals needing arithmetic-node creation/introspection.
- **Risks/study notes:** Private header; signature/semantic changes require synchronized `.c` and call sites.

## FILE: `sources/desktop/gtk/gsk/gskblendnode.c`
- **Purpose:** Implements `GskBlendNode` for two-child blend-mode compositing.
- **Key symbols/config:** `GskBlendMode`→`cairo_operator_t` map, `gsk_blend_node_new/new2`, stored `color_state`.
- **Dependencies:** Cairo group compositing, render replay/diff, GDK color state.
- **Integration role:** Blend render node for CSS-like blend operations.
- **Risks/study notes:** Non-sRGB color-state draw path only warns (“not implemented yet”); `new2` currently enforces default color state.

## FILE: `sources/desktop/gtk/gsk/gskblendnode.h`
- **Purpose:** Public API for blend node.
- **Key symbols/config:** `gsk_blend_node_new()`, getters for bottom/top child and blend mode.
- **Dependencies:** GSK public types/enums.
- **Integration role:** User-facing construction/introspection of blend nodes.
- **Risks/study notes:** Public ABI; behavior tied to backend support limits from implementation.

## FILE: `sources/desktop/gtk/gsk/gskblendnodeprivate.h`
- **Purpose:** Private blend-node extensions.
- **Key symbols/config:** `gsk_blend_node_new2()` with `GdkColorState`, `gsk_blend_node_get_color_state()`.
- **Dependencies:** Private render-node internals.
- **Integration role:** Internal callers can pass explicit color state.
- **Risks/study notes:** Must stay consistent with draw-path color-state constraints.

## FILE: `sources/desktop/gtk/gsk/gskblurnode.c`
- **Purpose:** Implements `GskBlurNode` (single-child blur effect).
- **Key symbols/config:** Box-blur helpers (`blur_once`, `blur_image_surface`), `radius`, expanded bounds via `gsk_cairo_blur_compute_pixels`.
- **Dependencies:** Cairo image surfaces, `gskcairoblurprivate.h`, render diff/replay/opacity logic.
- **Integration role:** CPU blur fallback node with dirty-region inflation and opacity propagation.
- **Risks/study notes:** CPU-heavy (3-pass blur); large radii can be costly; opacity/diff expansion must stay in sync with blur kernel math.

## FILE: `sources/desktop/gtk/gsk/gskblurnode.h`
- **Purpose:** Public API for blur node.
- **Key symbols/config:** `gsk_blur_node_new()`, child/radius getters.
- **Dependencies:** GSK types.
- **Integration role:** Exposed blur effect node in render trees.
- **Risks/study notes:** Radius semantics depend on internal Cairo approximation, not exact Gaussian.

## FILE: `sources/desktop/gtk/gsk/gskbordernode.c`
- **Purpose:** Implements `GskBorderNode` rendering rounded borders with per-side width/color.
- **Key symbols/config:** `outline`, `border_width[4]`, `border_color[4]`, `uniform_width/color` flags, mesh-based multicolor rendering path.
- **Dependencies:** Rounded-rect helpers, Cairo mesh patterns, GDK color abstractions.
- **Integration role:** Border primitive node for CSS-like border rendering.
- **Risks/study notes:** `get_colors()` lazily caches RGBA with global lock; mesh path complexity can be fragile; constructor copy/init sequence deserves careful maintenance.

## FILE: `sources/desktop/gtk/gsk/gskbordernode.h`
- **Purpose:** Public API for border node.
- **Key symbols/config:** `new`, `get_outline`, `get_widths`, `get_colors`.
- **Dependencies:** `GskRoundedRect`, `GdkRGBA`.
- **Integration role:** Exposes border primitive to API consumers.
- **Risks/study notes:** Public colors getter returns sRGB RGBA representation, not full internal color-state object.

## FILE: `sources/desktop/gtk/gsk/gskbordernodeprivate.h`
- **Purpose:** Private border-node APIs.
- **Key symbols/config:** `new2` with `GdkColor`, uniformity queries, raw color getter.
- **Dependencies:** `gdkcolorprivate.h`.
- **Integration role:** Internal codepaths avoid lossy RGBA conversions.
- **Risks/study notes:** Internal callers must manage `GdkColor` lifecycle expectations.

## FILE: `sources/desktop/gtk/gsk/gskboundingboxprivate.h`
- **Purpose:** Inline utility type/functions for axis-aligned bounding boxes.
- **Key symbols/config:** `GskBoundingBox {min,max}`, init/copy/union/intersection/contains/corner extraction.
- **Dependencies:** Graphene geometry and `GskCorner`.
- **Integration role:** Lightweight geometry primitive used across render internals.
- **Risks/study notes:** Header-only inline math; precision/epsilon handling must be consistent with rect logic elsewhere.

## FILE: `sources/desktop/gtk/gsk/gskcairoblur.c`
- **Purpose:** Generic Cairo A8 blur utilities (box-blur approximation of Gaussian).
- **Key symbols/config:** `GAUSSIAN_SCALE_FACTOR`, `_boxblur`, `gsk_cairo_blur_surface`, `gsk_cairo_blur_start/finish_drawing`, `GskBlurFlags`.
- **Dependencies:** Cairo surfaces/context transforms, GDK color-source helpers, math/string ops.
- **Integration role:** Shared blur backend used by blur/shadow rendering paths.
- **Risks/study notes:** Works on `CAIRO_FORMAT_A8` only; radius<=1 is effectively no-op; transform/device-scale handling is subtle and easy to regress.

## FILE: `sources/desktop/gtk/gsk/gskcairoblurprivate.h`
- **Purpose:** Private blur API declarations and blur-flag enum.
- **Key symbols/config:** `GSK_BLUR_X/Y/REPEAT`, blur surface + start/finish drawing APIs.
- **Dependencies:** Cairo + GDK private color types.
- **Integration role:** Internal contract for any node/helper implementing blurred masks/shadows.
- **Risks/study notes:** Flag semantics (`REPEAT`) affect sampling behavior and output bounds.

## FILE: `sources/desktop/gtk/gsk/gskcairogradient.c`
- **Purpose:** Interpolates gradient color stops for Cairo rendering, including hue-strategy handling.
- **Key symbols/config:** `adjust_hue()`, `gsk_cairo_interpolate_color_stops()`, transition-hint exponent mapping.
- **Dependencies:** GDK color-state conversion, interpolation color spaces (notably OKLCH).
- **Integration role:** Used by gradient nodes to synthesize intermediate stops in render color space.
- **Risks/study notes:** Transition-hint edge handling (`<=0`, `>=1`) intentionally degenerates; callers must ensure stop ordering and callback safety.

## FILE: `sources/desktop/gtk/gsk/gskcairogradientprivate.h`
- **Purpose:** Private gradient interpolation API.
- **Key symbols/config:** `GskColorStopCallback`, interpolation function prototype.
- **Dependencies:** Gradient/color private headers.
- **Integration role:** Shared helper interface for gradient node implementations.
- **Risks/study notes:** Callback contract is central; misuse can leak or mis-handle stop ownership.

## FILE: `sources/desktop/gtk/gsk/gskcaironode.c`
- **Purpose:** Implements `GskCairoNode` that stores/paints a Cairo surface/recording.
- **Key symbols/config:** `surface` member, `get_draw_context`, `set_surface` (private), color-state conversion on draw.
- **Dependencies:** Cairo recording/image surfaces, GDK color-state conversion.
- **Integration role:** Bridge node for custom Cairo drawing content in render trees.
- **Risks/study notes:** `set_surface` is single-assignment (`self->surface == NULL`); non-sRGB draw path incurs extra offscreen conversion cost.

## FILE: `sources/desktop/gtk/gsk/gskcaironode.h`
- **Purpose:** Public Cairo-node API.
- **Key symbols/config:** `new`, `get_draw_context`, `get_surface`.
- **Dependencies:** Cairo public headers.
- **Integration role:** User entry point for embedding Cairo drawing in GSK scene graph.
- **Risks/study notes:** Caller owns returned `cairo_t*` and must `cairo_destroy()`.

## FILE: `sources/desktop/gtk/gsk/gskcaironodeprivate.h`
- **Purpose:** Private setter for Cairo node surface.
- **Key symbols/config:** `gsk_cairo_node_set_surface()`.
- **Dependencies:** Public Cairo node header.
- **Integration role:** Internal render paths can inject existing surfaces.
- **Risks/study notes:** Must respect one-time assignment invariant.

## FILE: `sources/desktop/gtk/gsk/gskcairorenderer.c`
- **Purpose:** Implements `GskCairoRenderer` fallback renderer.
- **Key symbols/config:** realize/unrealize attach to `GdkCairoContext`; `render`; `render_texture`; tiling path for >32767 dimensions.
- **Dependencies:** Renderer base/private APIs, GDK draw context/texture, Cairo.
- **Integration role:** CPU fallback/comparison renderer for render-node trees.
- **Risks/study notes:** Explicitly incomplete (no 3D support); large-view tiling recursion can be expensive; deprecated GDK APIs are still used behind ignore-deprecation guards.

## FILE: `sources/desktop/gtk/gsk/gskcairorenderer.h`
- **Purpose:** Public type/API for Cairo renderer.
- **Key symbols/config:** type macros, `gsk_cairo_renderer_new()`.
- **Dependencies:** `gskrenderer.h`, Cairo.
- **Integration role:** Enables selecting/instantiating Cairo backend.
- **Risks/study notes:** Public docs already warn about capability limitations.

## FILE: `sources/desktop/gtk/gsk/gskcairoshadow.c`
- **Purpose:** Shadow rendering helpers (generic, side, corner optimized paths).
- **Key symbols/config:** `gsk_cairo_shadow_draw`, `_draw_corner`, `_draw_side`, corner mask cache keyed by radius/corner size.
- **Dependencies:** Blur helpers, rounded-rect helpers, Cairo pattern/mask APIs.
- **Integration role:** Shared implementation for shadow-like nodes/effects.
- **Risks/study notes:** Static cache lifetime is process-long; fallback path used for inset/overlap cases; geometry math is sensitive to rounding.

## FILE: `sources/desktop/gtk/gsk/gskcairoshadowprivate.h`
- **Purpose:** Private shadow helper declarations.
- **Key symbols/config:** `GskShadowSide` enum, blur-need probe, draw APIs.
- **Dependencies:** blur private API and rounded-rect types.
- **Integration role:** Internal shadow rendering contract.
- **Risks/study notes:** Side/corner APIs expect caller-managed clipping and `drawn_rect` usage discipline.

## FILE: `sources/desktop/gtk/gsk/gskclipnode.c`
- **Purpose:** Implements rectangular clip node for one child.
- **Key symbols/config:** stored `clip` rect, draw with `cairo_clip`, diff region intersection logic, opacity and occlusion hooks.
- **Dependencies:** render-node private APIs, replay, occlusion subsystem.
- **Integration role:** Fundamental structural node that constrains child rendering/bounds.
- **Risks/study notes:** Diff/opacity logic is non-trivial; clip normalization/intersection correctness is critical for damage tracking.

## FILE: `sources/desktop/gtk/gsk/gskclipnode.h`
- **Purpose:** Public API for clip node.
- **Key symbols/config:** `new`, `get_child`, `get_clip`.
- **Dependencies:** Graphene rect + GSK types.
- **Integration role:** Exposes rectangular clipping in public render graph API.
- **Risks/study notes:** Bounds become child∩clip; callers should not assume child bounds survive unchanged.

## FILE: `sources/desktop/gtk/gsk/gskcolormatrixnode.c`
- **Purpose:** Implements color-matrix transform node for one child.
- **Key symbols/config:** `color_matrix`, `color_offset`, `apply_color_matrix_to_pattern()`, `new/new2`.
- **Dependencies:** Cairo surface mapping, Graphene matrix/vec, GDK color-state conversion.
- **Integration role:** Pixel-wise color transform stage in render pipeline.
- **Risks/study notes:** CPU per-pixel transform is costly; only default color states allowed in constructor; conversion between premultiplied/unpremultiplied paths must remain exact.

## FILE: `sources/desktop/gtk/gsk/gskcolormatrixnode.h`
- **Purpose:** Public API for color-matrix node.
- **Key symbols/config:** `new`, child/matrix/offset getters.
- **Dependencies:** Graphene + GSK types.
- **Integration role:** Public color-transform node construction.
- **Risks/study notes:** Header has a minor formatting artifact (`...CONST;GDK_AVAILABLE...`) worth cleanup but not semantic.

## FILE: `sources/desktop/gtk/gsk/gskcolormatrixnodeprivate.h`
- **Purpose:** Private color-matrix extensions/helpers.
- **Key symbols/config:** `new2` with bounds/color-state, `get_color_state`, `apply_color_matrix_to_pattern`.
- **Dependencies:** render-node private APIs.
- **Integration role:** Internal callers can control bounds and rendering color state explicitly.
- **Risks/study notes:** Shared helper is side-effectful on Cairo pattern/surfaces; caller ordering matters.

## FILE: `sources/desktop/gtk/gsk/gskcolornode.c`
- **Purpose:** Implements solid color fill node.
- **Key symbols/config:** stores `GdkColor`; public RGBA getter (sRGB caveat); private `new2/get_gdk_color`.
- **Dependencies:** GDK color private helpers, cairo fill.
- **Integration role:** Base primitive for flat fills and occlusion fast paths.
- **Risks/study notes:** `gsk_color_node_get_color()` is explicitly only correct for sRGB; internal `GdkColor` should be preferred for color-state-aware code.

## FILE: `sources/desktop/gtk/gsk/gskcolornode.h`
- **Purpose:** Public color node API.
- **Key symbols/config:** `new`, `get_color`.
- **Dependencies:** `GdkRGBA`, `graphene_rect_t`.
- **Integration role:** Public primitive to paint solid rectangles.
- **Risks/study notes:** Public getter returns RGBA view, not full color-state metadata.

## FILE: `sources/desktop/gtk/gsk/gskcolornodeprivate.h`
- **Purpose:** Private color-node APIs.
- **Key symbols/config:** `new2` using `GdkColor`, `get_gdk_color`.
- **Dependencies:** `gdkcolorprivate.h`.
- **Integration role:** Internal creation without lossy RGBA conversion.
- **Risks/study notes:** Keep private/public constructors behavior aligned.

## FILE: `sources/desktop/gtk/gsk/gskcomponenttransfer.c`
- **Purpose:** Implements boxed `GskComponentTransfer` value type and constructors/parser/printing/equality.
- **Key symbols/config:** transfer kinds (identity/levels/linear/gamma/discrete/table), CSS parser integration, `G_DEFINE_BOXED_TYPE`.
- **Dependencies:** GLib memory/boxed type system, GTK CSS parser internals, private transfer helpers.
- **Integration role:** Reusable transfer-function object used by component-transfer render node and CSS parsing.
- **Risks/study notes:** Discrete/table constructors deep-copy arrays; parser caps function-argument count at 24; numeric validation/clamping is deferred to apply stage.

## FILE: `sources/desktop/gtk/gsk/gskcomponenttransfer.h`
- **Purpose:** Public API for component transfer objects (since 4.20).
- **Key symbols/config:** constructors, copy/free/equal, boxed type macro.
- **Dependencies:** GSK types and versioned availability macros.
- **Integration role:** User-facing value object for per-channel transfer functions.
- **Risks/study notes:** API takes mutable `float *values` pointers but implementation copies immediately.

## FILE: `sources/desktop/gtk/gsk/gskcomponenttransfernode.c`
- **Purpose:** Implements `GskComponentTransferNode` applying per-channel transfer functions to one child.
- **Key symbols/config:** `transfer[4]`, `color_state`, CPU pixel loop in `draw`, `new/new2`, per-channel getter.
- **Dependencies:** component-transfer private apply/copy/clear functions, cairo image surfaces, color-state conversion.
- **Integration role:** Filter node for per-channel tone mapping/effects.
- **Risks/study notes:** `gsk_component_transfer_node_diff()` currently calls `gsk_render_node_diff_impossible()` unconditionally after optional child diff (likely logic bug/regression); constructor enforces default color states.

## FILE: `sources/desktop/gtk/gsk/gskcomponenttransfernode.h`
- **Purpose:** Public API for component-transfer node.
- **Key symbols/config:** `new`, `get_child`, `get_transfer`.
- **Dependencies:** `GskComponentTransfer`, `GdkColorChannel`.
- **Integration role:** Exposes channel-transfer filter in public scene graph.
- **Risks/study notes:** Semantics depend on transfer object correctness; alpha transfer affects opacity assumptions.

## FILE: `sources/desktop/gtk/gsk/gskcomponenttransfernodeprivate.h`
- **Purpose:** Private component-transfer node extensions.
- **Key symbols/config:** `new2` with explicit color state, private color-state getter.
- **Dependencies:** public node header + internal color-state types.
- **Integration role:** Internal callers can operate in explicit color spaces.
- **Risks/study notes:** Must mirror ownership/refcount behavior in `.c`.

## FILE: `sources/desktop/gtk/gsk/gskcomponenttransferprivate.h`
- **Purpose:** Private struct layout + inline operations for `GskComponentTransfer`.
- **Key symbols/config:** `GskComponentTransferKind`, `init_copy`, `clear`, `apply`, parser/print declarations.
- **Dependencies:** GTK CSS parser internals, math helpers (`powf`, `floorf`).
- **Integration role:** Core computational logic shared by constructors, nodes, parser.
- **Risks/study notes:** `apply()` discrete/table loops are linear in table size (small capped inputs mitigate this); table/discrete boundary behavior at `c==1` falls back to last value by design.

## FILE: `sources/desktop/gtk/gsk/gskcompositenode.c`
- **Purpose:** Implements `GskCompositeNode` using Porter-Duff ops with child+mask.
- **Key symbols/config:** op classification helpers (`bound_by_source`, `clears_background/foreground`), Cairo draw path with mask/full-opaque fast path, opacity propagation.
- **Dependencies:** render/replay/container helpers, Cairo operators/masks.
- **Integration role:** Advanced compositing primitive (since 4.22) for background-aware operations.
- **Risks/study notes:** Non-opaque mask path is complex/offscreen-heavy; opacity modeling intentionally conservative for several ops.

## FILE: `sources/desktop/gtk/gsk/gskcompositenode.h`
- **Purpose:** Public API for composite node.
- **Key symbols/config:** `new`, getters for child/mask/operator.
- **Dependencies:** `GskPorterDuff` enum.
- **Integration role:** Public scene-graph access to Porter-Duff compositing.
- **Risks/study notes:** API availability gated to 4.22.

## FILE: `sources/desktop/gtk/gsk/gskconicgradientnode.c`
- **Purpose:** Implements conic gradient render node using Cairo mesh patches.
- **Key symbols/config:** `GskGradient gradient`, `center`, `rotation`, cached `angle`; helper interpolation and per-segment patch generation.
- **Dependencies:** gradient private APIs, cairo gradient interpolation helper, GDK color conversions.
- **Integration role:** Gradient primitive with color-space-aware interpolation support.
- **Risks/study notes:** Mesh tessellation and inserted stops increase complexity; review indexing/`n_stops` vs interpolated stop-array usage carefully when modifying.

## FILE: `sources/desktop/gtk/gsk/gskconicgradientnode.h`
- **Purpose:** Public API for conic gradient node.
- **Key symbols/config:** `new`, center/rotation/angle getters, color-stop accessors.
- **Dependencies:** `GskColorStop`, Graphene point/rect.
- **Integration role:** User-facing conic gradient construction/introspection.
- **Risks/study notes:** Caller must provide valid monotonic stops and at least 2 entries.

## FILE: `sources/desktop/gtk/gsk/gskconicgradientnodeprivate.h`
- **Purpose:** Private constructor taking `GskGradient`.
- **Key symbols/config:** `gsk_conic_gradient_node_new2(...)`.
- **Dependencies:** gradient private representation.
- **Integration role:** Internal reuse from APIs that already built a `GskGradient`.
- **Risks/study notes:** Header lacks `#pragma once`/include guard in snippet; verify full-tree conventions.

## FILE: `sources/desktop/gtk/gsk/gskcontainernode.c`
- **Purpose:** Implements `GskContainerNode` holding an ordered child list.
- **Key symbols/config:** `n_children`, `children`, `disjoint`, cached `opaque`; diff algorithm with `gsk_diff` and `MAX_RECTS_IN_DIFF`.
- **Dependencies:** diff subsystem, replay, occlusion, rect/opacity utilities.
- **Integration role:** Core scene-graph aggregation node and diff/damage engine workhorse.
- **Risks/study notes:** Diff-abort threshold trades precision for performance; cached opacity only safe under `!contains_paste && !clears_background`.

## FILE: `sources/desktop/gtk/gsk/gskcontainernode.h`
- **Purpose:** Public container-node API.
- **Key symbols/config:** `new`, `get_n_children`, `get_child`.
- **Dependencies:** GSK base types.
- **Integration role:** Primary public node for grouping render nodes.
- **Risks/study notes:** Children order defines paint order and blending semantics.

## FILE: `sources/desktop/gtk/gsk/gskcontainernodeprivate.h`
- **Purpose:** Private container helpers.
- **Key symbols/config:** `gsk_container_node_diff_with()`, `gsk_container_node_is_disjoint()`.
- **Dependencies:** render-node private diff structures.
- **Integration role:** Internal optimizations for diffing and overlap reasoning.
- **Risks/study notes:** Disjoint flag is one-way certainty (`TRUE` means non-overlap; `FALSE` is inconclusive).

