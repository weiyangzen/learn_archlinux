# Research: sources/gaming/dxvk/src/dxvk/shaders/dxvk_present_frag_ms_blit.frag

Source group: `group-017821-b7268ec089eb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/dxvk/src/dxvk/shaders/dxvk_color_space.glsl`
- **Purpose:** Shared color-space utility include for present/cursor shaders.
- **Important symbols/config:** Vulkan color-space IDs, `SDR_NITS=203`, Rec.709↔XYZ↔Rec.2020 matrices, transfer helpers (`linear_to_srgb`, `srgb_to_linear`, `nits_to_pq`, `pq_to_nits`, `nits_to_sc_rgb`, `sc_rgb_to_nits`).
- **Dependencies:** Pure GLSL math; included by present/cursor shader units.
- **Integration role:** Centralizes SDR/HDR conversions so fragment shaders can map between scene-linear, scRGB, and HDR10 PQ.
- **Risks:** Assumes fixed SDR reference white (203 nits) and fixed primaries; wrong upstream assumptions can shift brightness/chroma. No explicit gamut clipping in matrix transforms.
- **Study notes:** This file defines the color pipeline vocabulary used everywhere else; verify host-side color-space specialization constants against these IDs.

## `sources/gaming/dxvk/src/dxvk/shaders/dxvk_cursor_frag.frag`
- **Purpose:** Fragment shader for cursor compositing/output conversion.
- **Important symbols/config:** Specialization constants `s_color_space`, `s_srgb`; sampled cursor texture via bindless sampler index in push constants; `linear_to_output`.
- **Dependencies:** Includes `dxvk_color_space.glsl`; uses sampler array + texture object split bindings.
- **Integration role:** Converts sampled cursor color to swapchain target color space (sRGB/scRGB/HDR10 PQ), then premultiplies RGB by alpha.
- **Risks:** Flag semantics (`s_srgb`) are easy to misconfigure, causing double/omitted gamma conversion. Premultiply-at-end assumes blend path expects premultiplied cursor.
- **Study notes:** Compare with `dxvk_present_common.glsl` cursor compositing path for consistency.

## `sources/gaming/dxvk/src/dxvk/shaders/dxvk_cursor_vert.vert`
- **Purpose:** Vertex shader generating a screen-space quad for cursor.
- **Important symbols/config:** Derives 2D quad coordinates from `gl_VertexIndex`; uses push constants `dst_extent`, `cursor_offset`, `cursor_extent`.
- **Dependencies:** None besides Vulkan push-constant layout agreement.
- **Integration role:** Places cursor quad in normalized device coordinates and forwards UVs.
- **Risks:** Integer extent/offset math assumes valid non-zero destination extent and consistent coordinate space with fragment shader.
- **Study notes:** Minimal full-screen-quad-style shader, but for sub-rect cursor placement.

## `sources/gaming/dxvk/src/dxvk/shaders/dxvk_dummy_frag.frag`
- **Purpose:** No-op fragment shader stub.
- **Important symbols/config:** Empty `main`.
- **Dependencies:** None.
- **Integration role:** Likely placeholder pipeline component for passes where no color output work is needed.
- **Risks:** None in isolation.
- **Study notes:** Check C++ pipeline creation call sites for why this stub is required.

## `sources/gaming/dxvk/src/dxvk/shaders/dxvk_formats.glsl`
- **Purpose:** Shader-side numeric definitions of Vulkan `VkFormat` enum values.
- **Important symbols/config:** Large set of `#define VK_FORMAT_* (...)` constants.
- **Dependencies:** Used by format-switch logic in compute shaders (notably mipgen).
- **Integration role:** Enables specialization/runtime branching by Vulkan format inside GLSL.
- **Risks:** Must stay synchronized with Vulkan enum values and project expectations; drift breaks format dispatch silently.
- **Study notes:** This is a compatibility table, not behavior; behavior lives in per-format switch blocks elsewhere.

## `sources/gaming/dxvk/src/dxvk/shaders/dxvk_mipgen.comp`
- **Purpose:** High-performance compute mipmap generator supporting many formats and odd/even mip geometry.
- **Important symbols/config:** 
- `MAX_MIP_COUNT=6`, `local_size_x=512`, `USE_SUBGROUP_PATH`.
- Specialization constants: `c_format`, `c_format_dwords`.
- Bindings: sampler heap, base mip texture array, destination image array (`queuefamilycoherent`), atomic counter buffer reference.
- Core helpers: format mode selection, pack/unpack conversions, quantization, block/morton mapping, subgroup shuffle reduction, LDS storage, tail finalization.
- **Dependencies:** Requires many Vulkan/GLSL extensions (subgroup, memory model, buffer reference, scalar layout, explicit arithmetic types, formatted image load).
- **Integration role:** Generates first mip block per workgroup, writes intermediate/shared mip, then one final workgroup per layer finishes tail mips using atomic counter synchronization.
- **Risks:** Very high complexity and extension dependence. `c_format_dwords` must exactly match format packing or LDS corruption occurs. Sync correctness depends on queue-family/image semantics and proper counter initialization by host.
- **Study notes:** Most critical areas are format pack/unpack parity, odd-size mip handling (`compute_read_rect`/`compute_write_rect`), and subgroup-size-dependent fast paths.

## `sources/gaming/dxvk/src/dxvk/shaders/dxvk_present_common.glsl`
- **Purpose:** Shared present/composite/color-conversion logic used by multiple present fragment variants.
- **Important symbols/config:** Specialization constants for sampling mode, gamma LUT use, source/destination color spaces, sRGB flags, HUD/cursor compositing toggles. Push constants carry source/destination offsets/extents and sampler indices.
- **Dependencies:** Includes `dxvk_color_space.glsl`; requires nonuniform + samplerless texture extensions.
- **Integration role:** Defines pipeline stages: source decode to scRGB (`input_to_sc_rgb`) → optional HUD/cursor blend in linear SDR domain → optional gamma LUT → destination encode (`sc_rgb_to_output`).
- **Risks:** Multiple boolean/path combinations can produce subtle conversion mismatches if host-side specialization constants are inconsistent. Pass-through mode has distinct rules that can surprise integration.
- **Study notes:** This file is the policy center for present color management; all present fragment variants delegate to it.

## `sources/gaming/dxvk/src/dxvk/shaders/dxvk_present_frag.frag`
- **Purpose:** Basic non-MSAA present fragment shader (nearest texel fetch path).
- **Important symbols/config:** Uses `gl_FragCoord` + offset math; calls shared `input_to_sc_rgb`, `composite_image`, `sc_rgb_to_output`.
- **Dependencies:** Includes `dxvk_present_common.glsl`.
- **Integration role:** Straight present path without custom scaling interpolation.
- **Risks:** Correctness depends almost entirely on shared common include and push constant offsets.
- **Study notes:** Minimal wrapper around common present logic.

## `sources/gaming/dxvk/src/dxvk/shaders/dxvk_present_frag_blit.frag`
- **Purpose:** Blit/scaling present fragment shader with manual interpolation in correct color space.
- **Important symbols/config:** Uses interpolated `i_coord`, derivatives (`dFdx/dFdy`) to detect subpixel coverage and optimize integer-like scaling, then manual bilinear mix of four texels after conversion to scRGB.
- **Dependencies:** Includes `dxvk_present_common.glsl`.
- **Integration role:** Handles scaled present while preserving color correctness by interpolating after source-space normalization.
- **Risks:** Derivative-based branch behavior can vary with rasterization conditions; edge clamping logic must align with source rect assumptions.
- **Study notes:** Key design choice: interpolate colors post `input_to_sc_rgb`, not in encoded source space.

## `sources/gaming/dxvk/src/dxvk/shaders/dxvk_present_frag_ms.frag`
- **Purpose:** MSAA present path (no blit), resolving samples in shader.
- **Important symbols/config:** `c_samples` specialization constant; accumulates `texelFetch` from `texture2DMS`, averages, then composite/output-convert.
- **Dependencies:** Includes `dxvk_present_common.glsl`.
- **Integration role:** Explicit sample averaging for multisampled source images.
- **Risks:** Performance scales with `c_samples`; assumes sample index ordering and `c_samples` specialization are valid.
- **Study notes:** Resolve is done in scRGB-converted space, preserving color correctness across HDR/SDR paths.

## `sources/gaming/dxvk/src/dxvk/shaders/dxvk_present_frag_ms_blit.frag`
- **Purpose:** MSAA + blit/scaling present path with sample-position-aware fetches.
- **Important symbols/config:** Static `sample_positions` table for 2/4/8/16x patterns; `pos_index = c_samples - 2`; per-sample coordinate offset and fetch; average then composite/output-convert.
- **Dependencies:** Includes `dxvk_present_common.glsl`.
- **Integration role:** Combines scaling and MSAA resolve while approximating proper sample footprint mapping.
- **Risks:** Only safe for supported sample counts represented by table; incorrect `c_samples` would index invalid positions. Quality depends on assumed sample pattern matching actual API pattern.
- **Study notes:** This is the most specialized present fragment variant; verify host only compiles/uses legal sample counts.

## `sources/gaming/dxvk/src/dxvk/shaders/dxvk_present_vert.vert`
- **Purpose:** Vertex shader generating a full-screen triangle/quad coordinates for present passes.
- **Important symbols/config:** Computes `o_coord` and clip-space position from `gl_VertexIndex` bit operations.
- **Dependencies:** Consumed by present fragment variants expecting `i_coord`.
- **Integration role:** Supplies normalized source mapping coordinates for blit variants and full-screen raster coverage.
- **Risks:** Vertex-index convention must match draw call topology/vertex count.
- **Study notes:** Lightweight geometry stage; behavior is defined by index math rather than vertex buffers.

