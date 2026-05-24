# Research: sources/graphics/mesa/src/gallium/auxiliary/util/u_surface_test.cpp

Source group: `group-021003-50c0c06c88e2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/gallium/auxiliary/util/u_simple_shaders.c`
- **Purpose:** Factory for many small TGSI shaders (VS/FS/GS/TCS) used by blits, clears, passthrough paths, MSAA resolve, depth/stencil packing, and layered rendering.
- **Important symbols/config:** `util_make_*` family; key knobs include `window_space`, `layered`, stream-output info, `use_txf`, `use_persp`, `sample_shading`, `has_txq`, `write_all_cbufs`, `use_const_buf`, texture/return-type enums.
- **Dependencies:** Gallium `pipe_context` shader state creation APIs, TGSI ureg builder (`tgsi_ureg.h`), TGSI text compiler (`tgsi_text_translate`), semantic/interpolate name tables.
- **Integration role:** Central utility layer for drivers/helpers (notably blit/clear/test paths) to avoid hardcoding many hand-written shaders per backend.
- **Risks:** Heavy reliance on legacy TGSI text/IR; many paths `assert` on translation failure; fixed token/text buffers; behavior differences when `has_txq==false` (reduced clamping guarantees); depth/stencil packing/unpacking logic is format-sensitive and easy to regress.

### `sources/graphics/mesa/src/gallium/auxiliary/util/u_simple_shaders.h`
- **Purpose:** Public declarations for the shader factory helpers in `u_simple_shaders.c`.
- **Important symbols/config:** Exposes constructors for passthrough, blit (color/depth/stencil/MSAA), resolve, geometry/tess passthrough, ZS packing, clear/stencil helpers.
- **Dependencies:** TGSI enums and `pipe_format`/`pipe_context` types from Gallium headers.
- **Integration role:** Stable include point for utility/tests/drivers needing canned shaders.
- **Risks:** Broad API surface; callers must pair created shader handles with proper driver destruction paths.

### `sources/graphics/mesa/src/gallium/auxiliary/util/u_split_draw.c`
- **Purpose:** Computes safe split sizes for large **non-indexed** draws under hardware max-vertex limits.
- **Important symbols/config:** `u_split_draw(info, max_verts, count, step)`; mode-specific split rules (points/lines/strips/triangles).
- **Dependencies:** Primitive enums from `pipe/p_defines.h`, one-time warnings via `debug_warn_once`.
- **Integration role:** Used by callers that loop draw submissions while preserving primitive continuity (`step` may be smaller than `count`).
- **Risks:** `LINE_LOOP`/default modes are only partially handled (warn + truncation), so topology edge behavior may differ from ideal.

### `sources/graphics/mesa/src/gallium/auxiliary/util/u_split_draw.h`
- **Purpose:** API contract + usage docs for `u_split_draw`.
- **Important symbols/config:** Documents `count` as in/out and `step` as forward progress amount.
- **Dependencies:** `pipe_draw_info` types from `p_state.h`.
- **Integration role:** Clarifies caller loop semantics for split draws.
- **Risks:** Assumes caller uses updated `count/step` correctly; misuse can duplicate/skip vertices.

### `sources/graphics/mesa/src/gallium/auxiliary/util/u_split_prim.h`
- **Purpose:** Inline primitive-splitting state machine with callbacks for emission and edge-flag toggling.
- **Important symbols/config:** `struct util_split_prim`, `util_split_prim_init`, `util_split_prim_next`; fields like `repeat_first`, `close_first`, `edgeflag_off` maintain strip/fan/polygon continuity.
- **Dependencies:** Primitive mode enums, debug/assert helpers.
- **Integration role:** More flexible than `u_split_draw` because it can emit callback-driven chunks and edge-state transitions.
- **Risks:** Unsupported adjacency primitives hit `assert(0)`; correctness depends on caller-provided `emit/edge` callbacks and valid `max_verts`.

### `sources/graphics/mesa/src/gallium/auxiliary/util/u_sse.h`
- **Purpose:** SSE2 portability/helper header with math, transpose, lerp, blend, and pixel-stretch routines.
- **Important symbols/config:** `mm_mullohi_epi32`, `mm_mullo_epi32` (SSE2 fallback), `transpose*`, `util_sse2_blend_*`, `util_sse2_lerp_*`, `util_sse2_stretch_row_8unorm`.
- **Dependencies:** Built only under `DETECT_ARCH_SSE`; uses `<emmintrin.h>` and compiler attributes/macros.
- **Integration role:** Reusable SIMD building blocks for software pixel/format operations and fast filtering/blending.
- **Risks:** Fixed-point interpolation precision tradeoffs are explicit; several routines have strict preconditions (`dst_width % 4 == 0`, SIMD packing assumptions).

### `sources/graphics/mesa/src/gallium/auxiliary/util/u_suballoc.c`
- **Purpose:** Simple rolling suballocator over one Gallium buffer resource.
- **Important symbols/config:** `u_suballocator_init/destroy/alloc`; allocation aligns offsets, rotates to a new backing buffer when full, optional zero-init (`zero_buffer_memory`).
- **Dependencies:** `pipe_context/screen` resource creation, `clear_buffer` or mapped memset fallback, alignment helpers.
- **Integration role:** Lightweight transient allocation for uploads/constant-like chunks without creating one resource per request.
- **Risks:** No synchronization/thread-safety logic here; allocation failure only nulls `outbuf` (caller must handle `out_offset` carefully).

### `sources/graphics/mesa/src/gallium/auxiliary/util/u_suballoc.h`
- **Purpose:** Declares `u_suballocator` state and APIs.
- **Important symbols/config:** Tracks current `buffer`, `offset`, resource creation parameters (`bind/usage/flags`), zeroing policy.
- **Dependencies:** Gallium resource/context types.
- **Integration role:** Shared utility interface for components needing suballocated buffer slices.
- **Risks:** Lifetime management is manual (`destroy` required to release `buffer` ref).

### `sources/graphics/mesa/src/gallium/auxiliary/util/u_surface.c`
- **Purpose:** Core CPU fallback and helper logic for surface/resource copy, clear, fill, and copy-region-compatible blit checks.
- **Important symbols/config:** `util_resource_copy_region`, `u_default_clear_texture`, `util_clear_texture_sw`, `util_clear_render_target`, `util_clear_depth_stencil`, `util_can_blit_via_copy_region`, `util_try_blit_via_copy_region`.
- **Dependencies:** Format metadata/pack-unpack utilities, transfer mapping APIs, pipe clear/copy hooks, logging.
- **Integration role:** Critical fallback layer when drivers lack specialized HW paths; also gatekeeper deciding when blits can degrade to memcpy-like copy.
- **Risks:** Transfer-map fallbacks can be slow and are unsuitable for some cases (comments mention multisample limits); many correctness checks are asserts (debug-only); depth/stencil partial-clear paths require careful RMW masking.

### `sources/graphics/mesa/src/gallium/auxiliary/util/u_surface.h`
- **Purpose:** Public API for surface/copy/clear helpers.
- **Important symbols/config:** Declares fill/copy box helpers, texture clear entrypoints, and copy-region blit capability checks.
- **Dependencies:** `pipe_state` and color packing types.
- **Integration role:** Shared utility boundary for drivers/tests/helpers.
- **Risks:** Callers must respect format/box alignment and resource bounds expected by implementations.

### `sources/graphics/mesa/src/gallium/auxiliary/util/u_surface_test.cpp`
- **Purpose:** GTest coverage for `util_can_blit_via_copy_region` format-compatibility decisions.
- **Important symbols/config:** `test_resource_with_format`, `test_blit_with_formats`; tests same-format pass, sRGB encode fail, RGBA/RGBX asymmetry, and resource/view mismatch rejection.
- **Dependencies:** GoogleTest, `u_surface.h`, Gallium format/blit structs.
- **Integration role:** Locks down subtle “memcpy-legal blit” policy to prevent regressions in format compatibility logic.
- **Risks:** Narrow scope (focused on format logic); does not cover geometry/scissor/filter/sample-count rejection paths.

### `sources/graphics/mesa/src/gallium/auxiliary/util/u_tests.c`
- **Purpose:** Runtime utility test harness for Gallium contexts (graphics + compute) and selected driver capabilities.
- **Important symbols/config:** `util_run_tests`; tests include window-space VS behavior, null sampler view behavior, constant buffer read, rasterizer-discard/queries, sync-file fences, texture barriers (sampler/fbfetch + MSAA), compute image clear, compute clear/copy texture, NV12 export validation.
- **Dependencies:** CSO context, TGSI text compiler, util shader/surface helpers, winsys handles, optional Linux `libsync`.
- **Integration role:** End-to-end smoke/regression testing of common utility and driver contract behavior.
- **Risks:** Capability-dependent behavior with SKIP paths; uses random data in some tests; `util_run_tests` ends with `exit(0)` (intended for dedicated test runs, not embedders).

### `sources/graphics/mesa/src/gallium/auxiliary/util/u_tests.h`
- **Purpose:** Public declarations for utility test entrypoints.
- **Important symbols/config:** `util_test_constant_buffer`, `util_run_tests`.
- **Dependencies:** Pipe forward declarations and `PUBLIC` visibility macro.
- **Integration role:** Header bridge for invoking test harness from driver/test binaries.
- **Risks:** `util_run_tests` is process-terminating per implementation, so call site context matters.

### `sources/graphics/mesa/src/gallium/auxiliary/util/u_texture.c`
- **Purpose:** Converts normalized 2D texcoords for a quad into cubemap STR coordinates for a selected face.
- **Important symbols/config:** `util_map_texcoords2d_onto_cubemap(face, in_st, in_stride, out_str, out_stride)`; per-face mapping formulas.
- **Dependencies:** Cube face enums and debug asserts.
- **Integration role:** Small math helper for cube-map sampling/rendering setup paths.
- **Risks:** Invalid face triggers assert; assumes input coords in `[0,1]` as documented.

### `sources/graphics/mesa/src/gallium/auxiliary/util/u_texture.h`
- **Purpose:** Declaration/docs for cubemap texcoord mapping helper.
- **Important symbols/config:** Documents 4-vertex input, stride semantics, normalized coordinate requirement.
- **Dependencies:** Common compiler/export macros.
- **Integration role:** Utility API for callers preparing cube map coordinates.
- **Risks:** No runtime validation in header contract; misuse can silently produce wrong sampling vectors.

