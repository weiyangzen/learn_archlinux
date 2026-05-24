# Research: sources/graphics/mesa/src/gallium/auxiliary/vl/vl_mpeg12_bitstream.c

Source group: `group-021006-f72850a80142`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/gallium/auxiliary/vl/vl_codec.c`
- **Purpose:** Central gate for codec/profile availability (`vl_codec_supported`) before querying driver capability.
- **Important symbols/config:** `static_assert(PIPE_VIDEO_PROFILE_MAX == 28)` forces manual table update when new profiles are added; checks `VIDEO_CODEC_*` build flags and `encode` vs decode entrypoint selection.
- **Dependencies/integration:** Uses `pipe_screen->get_video_param(..., PIPE_VIDEO_CAP_SUPPORTED)` as final runtime authority; sits between compile-time feature toggles and per-driver capabilities.
- **Risks/study notes:** Profile checks are hand-maintained and range-based; future profile additions can silently misroute unless both assert and mapping logic are updated.

### `sources/graphics/mesa/src/gallium/auxiliary/vl/vl_codec.h`
- **Purpose:** Public declaration of codec support helper for VL callers.
- **Important symbols/config:** `vl_codec_supported(struct pipe_screen*, enum pipe_video_profile, bool encode)`.
- **Dependencies/integration:** Requires Gallium video enums/types from `pipe/p_video_codec.h`; consumed by higher-level video paths.
- **Risks/study notes:** Very thin API; behavior details live entirely in `vl_codec.c`.

### `sources/graphics/mesa/src/gallium/auxiliary/vl/vl_compositor.c`
- **Purpose:** High-level compositor orchestration: init/cleanup, layer setup, color/deinterlace conversion workflows, and render path dispatch (compute vs graphics).
- **Important symbols/config:** `vl_compositor_init`, `vl_compositor_init_state`, `vl_compositor_set_*_layer`, `vl_compositor_render`, `vl_compositor_yuv_deint_full`, `vl_compositor_convert_rgb_to_yuv`; capability flags `pipe_cs_composit_supported` / `pipe_gfx_supported`.
- **Dependencies/integration:** Bridges API-facing state (`vl_compositor_state`) to backend implementations in `vl_compositor_cs.c` and `vl_compositor_gfx.c`; consumes shader constructors from `vl_compositor_gfx.h` and CSC utilities.
- **Risks/study notes:** Several helpers mutate caller-provided rects (`dst_rect` plane scaling), so caller reuse must be careful; shader init failures are mostly soft-return paths that can leave partially configured layers.

### `sources/graphics/mesa/src/gallium/auxiliary/vl/vl_compositor.h`
- **Purpose:** Main compositor API and data model for VL.
- **Important symbols/config:** Layer/state structs, enums for deinterlace/rotation/mirror/chroma location/plane, constants (`VL_COMPOSITOR_MAX_LAYERS`, dirty-area sentinels).
- **Dependencies/integration:** Pulls Gallium pipe state/video types and `vl_csc_matrix`; used by both CS and GFX compositor backends and video postprocessing users.
- **Risks/study notes:** API exposes many raw pointers (`fs`, `cs`, `samplers`, `blend`) with implicit backend contracts; comments indicate mixed historical paths and evolving functionality.

### `sources/graphics/mesa/src/gallium/auxiliary/vl/vl_compositor_cs.c`
- **Purpose:** Compute-shader compositor backend, including NIR shader generation and per-layer dispatch logic.
- **Important symbols/config:** `cs_shader`/`cs_viewport` UBO layout, shader builders (`create_video_buffer_shader`, `create_yuv_progressive_shader`, `create_rgb_yuv_shader`, `create_weave_shader`, `create_rgba_shader`), TRC/PQ conversions, blend handling.
- **Dependencies/integration:** Heavy NIR builder usage plus Gallium compute pipeline (`create_compute_state`, `launch_grid`, image/sampler binding); called via `vl_compositor_cs_render`.
- **Risks/study notes:** UBO packing is manual and tightly coupled to shader param indices; any layout drift breaks rendering silently. Rotation/mirror math and chroma offsets are complex and good candidates for targeted validation tests.

### `sources/graphics/mesa/src/gallium/auxiliary/vl/vl_compositor_cs.h`
- **Purpose:** CS compositor backend interface.
- **Important symbols/config:** `vl_compositor_cs_render`, shader lifecycle (`vl_compositor_cs_init_shaders`, `vl_compositor_cs_cleanup_shaders`).
- **Dependencies/integration:** Included by core compositor to switch execution path.
- **Risks/study notes:** Simple interface; correctness depends on shared struct conventions in `vl_compositor.h`.

### `sources/graphics/mesa/src/gallium/auxiliary/vl/vl_compositor_gfx.c`
- **Purpose:** Graphics-pipeline compositor backend using TGSI ureg shaders, vertex uploads, and draw calls.
- **Important symbols/config:** Shader creators (`create_vert_shader`, multiple `create_frag_shader_*`), vertex generation (`gen_rect_verts`, `gen_vertex_data`), CSC constant upload (`set_csc_matrix`), render entry `vl_compositor_gfx_render`.
- **Dependencies/integration:** Uses legacy TGSI path and Gallium draw helpers (`util_draw_arrays`, upload manager); alternative to compute backend.
- **Risks/study notes:** TGSI path is older and stateful; correctness depends on matching VS/FS semantics and vertex packing stride. Rotation/mirror and dirty-area logic is duplicated (and can diverge) relative to CS backend.

### `sources/graphics/mesa/src/gallium/auxiliary/vl/vl_compositor_gfx.h`
- **Purpose:** Declarations for GFX compositor shader creation and render entrypoint.
- **Important symbols/config:** `create_frag_shader_*`, `create_vert_shader`, `vl_compositor_gfx_render`.
- **Dependencies/integration:** Used by `vl_compositor.c` for lazy shader init and rendering.
- **Risks/study notes:** API exposes backend internals (shader constructors) to core compositor; coupling is intentional but tight.

### `sources/graphics/mesa/src/gallium/auxiliary/vl/vl_csc.c`
- **Purpose:** Builds color-space conversion and color-primaries transform matrices for video processing.
- **Important symbols/config:** `vl_csc_get_rgbyuv_matrix`, `vl_csc_get_primaries_matrix`, format bit-depth detection (`format_bpc`), range adjustment via `util_get_*_range_coeffs` and `util_ycbcr_adjust_*`.
- **Dependencies/integration:** Relies on `util/u_ycbcr.h` coefficient tables and matrix helpers; matrices are consumed by compositor shader constants.
- **Risks/study notes:** Conversion correctness depends on enum-to-coefficient mapping and bit-depth assumptions from plane 0; unsupported/odd formats are `UNREACHABLE`.

### `sources/graphics/mesa/src/gallium/auxiliary/vl/vl_csc.h`
- **Purpose:** CSC type and function declarations.
- **Important symbols/config:** `typedef float vl_csc_matrix[3][4]`; two matrix generation APIs.
- **Dependencies/integration:** Included by compositor and other VPP code.
- **Risks/study notes:** Header is stable and minimal; behavior complexity is entirely in implementation.

### `sources/graphics/mesa/src/gallium/auxiliary/vl/vl_defines.h`
- **Purpose:** Shared VL constants (macroblock/block geometry, component/frame limits).
- **Important symbols/config:** `VL_MACROBLOCK_WIDTH/HEIGHT`, `VL_NUM_COMPONENTS`, `VL_MAX_SURFACES`, `VL_MAX_REF_FRAMES`.
- **Dependencies/integration:** Used broadly across buffer creation, decode, and vertex-buffer helpers.
- **Risks/study notes:** Hardcoded assumptions (3 components, 2 refs) are foundational; extending codec models may require sweeping updates.

### `sources/graphics/mesa/src/gallium/auxiliary/vl/vl_deint_filter.c`
- **Purpose:** Motion-adaptive deinterlacing filter (legacy graphics path, with compute fallback trigger).
- **Important symbols/config:** Init/cleanup/check/render API; shader generators for copy/deint variants; field handling and per-plane blend-mask rendering.
- **Dependencies/integration:** Uses TGSI shaders, vertex quads (`vl_vb_upload_quads`), and `vl_video_buffer_create`; defers to CS path when `prefer_compute_for_multimedia`.
- **Risks/study notes:** Buffer format checks are strict (expects 4:2:0 behavior). Error paths are explicit but long. `spatial_filter` parameter currently does not affect shader logic in shown code path.

### `sources/graphics/mesa/src/gallium/auxiliary/vl/vl_deint_filter.h`
- **Purpose:** Deinterlacer state struct and public API.
- **Important symbols/config:** `struct vl_deint_filter` includes both GFX and CS state handles; `vl_deint_filter_*` functions.
- **Dependencies/integration:** Consumed by video postprocessing pipelines requiring field reconstruction.
- **Risks/study notes:** Mixed backend fields in one struct increase lifecycle complexity; callers must respect init/check/render sequencing.

### `sources/graphics/mesa/src/gallium/auxiliary/vl/vl_deint_filter_cs.c`
- **Purpose:** Compute implementation of deinterlacing (newer 2025 path), generating NIR compute shaders.
- **Important symbols/config:** `create_deint_shader(field)`, per-pixel field parity branch, weave vs linear blending based on temporal diff thresholds; `vl_deint_filter_cs_render`.
- **Dependencies/integration:** Uses rect samplers, image store, and compute dispatch; selected by deint filter init when compute preferred and interleaved input.
- **Risks/study notes:** Explicitly rejects non-interleaved mode (`if (!filter->interleaved) return false`), narrowing applicability vs GFX path. Shader math mirrors legacy behavior; parity/offset correctness is critical.

### `sources/graphics/mesa/src/gallium/auxiliary/vl/vl_deint_filter_cs.h`
- **Purpose:** CS deinterlacer interface.
- **Important symbols/config:** `vl_deint_filter_cs_init/cleanup/render`.
- **Dependencies/integration:** Called from generic deinterlacer wrapper.
- **Risks/study notes:** Thin API; main risk is backend capability mismatch at runtime.

### `sources/graphics/mesa/src/gallium/auxiliary/vl/vl_mpeg12_bitstream.c`
- **Purpose:** Software MPEG-1/2 slice/macroblock bitstream parser feeding Gallium decoder macroblock interface.
- **Important symbols/config:** Large VLC tables (spec Annex B mappings), table init (`init_tables`), motion vector decode, DCT decode (`decode_dct`), slice decode (`decode_slice`), entrypoint `vl_mpg12_bs_decode`.
- **Dependencies/integration:** Uses `util/vl_vlc` bitreader and calls `decoder->decode_macroblock(...)`; acts as front-end parser for drivers expecting macroblock-level submission.
- **Risks/study notes:** Highly stateful parsing with many profile/structure branches; subtle off-by-one or table errors are hard to debug. `tables_initialized` static flag is process-global and not synchronized (potential race in multithreaded first-use).

### `sources/graphics/mesa/src/gallium/auxiliary/vl/vl_mpeg12_bitstream.h`
- **Purpose:** MPEG-12 bitstream parser state/API declaration.
- **Important symbols/config:** `struct vl_mpg12_bs` fields (`decoder`, `desc`, `vlc`, predictors).
- **Dependencies/integration:** Used where software parsing is needed before hardware macroblock decode submission.
- **Risks/study notes:** Exposes internal parser state type; callers should treat as opaque-in-practice and reinit per stream/context.

### `sources/graphics/mesa/src/gallium/auxiliary/vl/vl_stubs.c`
- **Purpose:** Stubbed-out implementations that `assert(0)` for builds lacking full VL components.
- **Important symbols/config:** Stubs for `vl_video_buffer_*` and `vl_mpg12_bs_*`.
- **Dependencies/integration:** Link-time placeholders to satisfy symbols in restricted configurations.
- **Risks/study notes:** Any accidental runtime path into this file is fatal; build-system selection must ensure real implementations are used when functionality is required.

### `sources/graphics/mesa/src/gallium/auxiliary/vl/vl_types.h`
- **Purpose:** Shared small vertex POD structs (`vertex2f`, `vertex4f`, etc.).
- **Important symbols/config:** Float/short vector structs used in compositor and vertex-buffer packing.
- **Dependencies/integration:** Included across VL rendering helpers and shader input assembly.
- **Risks/study notes:** Layout stability matters for vertex stride assumptions.

### `sources/graphics/mesa/src/gallium/auxiliary/vl/vl_vertex_buffers.c`
- **Purpose:** Utilities for creating/uploading vertex buffers and vertex-element layouts for VL decode/postproc passes.
- **Important symbols/config:** `vl_vb_upload_quads`, `vl_vb_upload_pos`, `vl_vb_get_ves_ycbcr`, `vl_vb_get_ves_mv`, lifecycle (`vl_vb_init/map/unmap/cleanup`).
- **Dependencies/integration:** Used by deinterlacer and potentially other VL blocks requiring structured per-block/per-MV vertex streams.
- **Risks/study notes:** Typo in API name `vl_vb_attributes_per_plock` suggests legacy artifact; map/unmap assumes successful mappings and caller discipline.

### `sources/graphics/mesa/src/gallium/auxiliary/vl/vl_vertex_buffers.h`
- **Purpose:** Vertex-buffer helper API and data structures for block/MV uploads.
- **Important symbols/config:** `enum VS_INPUT`, `vl_motionvector`, `vl_ycbcr_block`, `vl_vertex_buffer`.
- **Dependencies/integration:** Contract for consumers generating per-block decode geometry/state.
- **Risks/study notes:** Struct packing and enum values are ABI-like for shader input assumptions; changes ripple into shader code.

### `sources/graphics/mesa/src/gallium/auxiliary/vl/vl_video_buffer.c`
- **Purpose:** Core implementation of planar `pipe_video_buffer` allocation, view/surface creation, format handling, and associated-data management.
- **Important symbols/config:** Format mapping (`vl_get_plane_format`, `vl_get_video_buffer_formats`), plane order (`vl_video_buffer_plane_order`), capability check, create variants (`create`, `create_ex`, `create_ex2`, `create_as_resource`), lazy sampler-view builders.
- **Dependencies/integration:** Central allocator/helper used by compositor, deinterlacer, and decode paths; hooks into Gallium `pipe_context`/`pipe_screen`.
- **Risks/study notes:** Plane/view swizzle logic for packed/subsampled formats is nuanced; errors can produce subtle channel swaps. Assumes known planar formats in `vl_video_buffer_plane_order` with assert on unknowns.

### `sources/graphics/mesa/src/gallium/auxiliary/vl/vl_video_buffer.h`
- **Purpose:** Video-buffer API/struct definitions and size-adjust helper.
- **Important symbols/config:** `struct vl_video_buffer`, `vl_video_buffer_adjust_size`, creation and query APIs.
- **Dependencies/integration:** Primary interface for VL buffer users and driver helpers.
- **Risks/study notes:** `vl_video_buffer_adjust_size` embeds chroma/interlace geometry policy; consumers must align with codec expectations.

### `sources/graphics/mesa/src/gallium/auxiliary/vl/vl_winsys.h`
- **Purpose:** Platform abstraction for VL screen/winsys integration across X11/DRM/Win32.
- **Important symbols/config:** `struct vl_screen` callbacks (drawable texture, dirty area, timestamps, back texture), platform-specific constructors (`vl_dri*`, `vl_win32*`, `vl_drm_screen_create`).
- **Dependencies/integration:** Bridge between frontend/display integration and Gallium `pipe_screen`.
- **Risks/study notes:** Heavy compile-time `#ifdef` branching; behavior differs strongly by platform build flags.

### `sources/graphics/mesa/src/gallium/auxiliary/vl/vl_winsys_dri.c`
- **Purpose:** DRI/X11 helper implementation for visual/depth mapping and XCB screen lookup.
- **Important symbols/config:** `vl_dri2_format_for_depth`, `vl_dri_get_screen_for_root`, red-mask probing for 30-bit format choice.
- **Dependencies/integration:** Used by DRI winsys creation flow to choose compatible render formats from X11 depth/visual info.
- **Risks/study notes:** 30-bit format selection depends on red-mask heuristic; environment-specific visuals can affect color format outcome.

