# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/vulkan/shaders/swizzle_and_clobber_alpha.frag

Source group: `group-024351-96e454aea29e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `av12_to_rgb.frag`
- **Purpose:** Converts AV12-like planar input (Y plane + UV plane + separate alpha plane) to RGBA output.
- **Important symbols/config:** `reorder` UBO (`in_reorder_idx`, `out_reorder_idx`, `texSize`, `ColorMatrices matrices`), samplers `inTexture0/1/2`, output `outColor0`.
- **Dependencies:** `color_convert_generic.glsl`, `upsample_nv12.glsl`, `swizzle.glsl`.
- **Integration role:** Vulkan fragment stage in GStreamer video format conversion path; handles alpha-preserving YUV->RGB.
- **Risks:** Correctness depends on reorder indices and matrix values from host; assumes alpha in `inTexture2.x`; no explicit range/gamma handling in shader.
- **Study notes:** Compare with `nv12_to_rgb.frag` to isolate AV12 alpha handling delta.

### `ayuv_to_rgb.frag`
- **Purpose:** Converts packed AYUV input into RGB while preserving alpha.
- **Important symbols/config:** Same `reorder` UBO layout as other convert shaders; single sampler `inTexture0`.
- **Dependencies:** `color_convert_generic.glsl`, `upsample_ayuv.glsl`, `swizzle.glsl`.
- **Integration role:** One-pass AYUV->RGB conversion for Vulkan path.
- **Risks:** Channel-order errors if `in_reorder_idx/out_reorder_idx` mismatch negotiated format; matrix pipeline may not account for transfer-function differences.
- **Study notes:** Pairs with `rgb_to_ayuv.frag`; useful round-trip validation target.

### `bin2array.py`
- **Purpose:** Build helper to convert compiled shader binaries (`.spv`) into C source/header arrays for static embedding.
- **Important symbols/config:** `generate_c_array_data`, `decorate_c_array_data`; CLI flags for element type/size, naming, separators, line breaks, include header.
- **Dependencies:** Python stdlib (`argparse`, `binascii`, `os`, `sys`).
- **Integration role:** Used from `meson.build` custom targets to produce shader blobs consumable by C code.
- **Risks:** Uses `assert` for alignment check (can be disabled with optimized Python); no error handling for missing paths/IO failures; generated array not `const`.
- **Study notes:** Inspect consuming C code to confirm expected mutability and `_size` macro usage.

### `color_convert_generic.glsl`
- **Purpose:** Shared color-matrix conversion utilities and `ColorMatrices` struct.
- **Important symbols/config:** `ColorMatrices { to_RGB_matrix, primaries_matrix, to_YUV_matrix }`, `color_convert_texel`.
- **Dependencies:** None beyond GLSL core math.
- **Integration role:** Central color conversion primitive reused by many RGB<->YUV shaders.
- **Risks:** `FIXME` notes missing gamma remapping; naming (`to_YUV_matrix`) can be semantically confusing in RGB-output contexts, so host-side matrix population must be precise.
- **Study notes:** Validate host-side matrix construction order against this exact multiply chain.

### `identity.frag`
- **Purpose:** Pass-through fragment shader sampling one texture.
- **Important symbols/config:** `inTexture` at set 0 binding 1; outputs `outColor`.
- **Dependencies:** None (no includes).
- **Integration role:** Baseline copy shader for simple blit/identity paths.
- **Risks:** Descriptor binding assumptions must match pipeline layout exactly.
- **Study notes:** Good minimal shader for Vulkan pipeline/debug bring-up.

### `identity.vert`
- **Purpose:** Pass-through vertex shader forwarding position and texcoord.
- **Important symbols/config:** Inputs `inPos`/`inTexCoord`; output `outTexCoord`; writes `gl_Position`.
- **Dependencies:** None.
- **Integration role:** Common fullscreen-quad style vertex stage paired with multiple fragment shaders.
- **Risks:** Attribute location mismatch with vertex input state causes silent rendering issues.
- **Study notes:** Confirm all fragment shaders consume `location=0` texcoord consistently.

### `meson.build`
- **Purpose:** Defines shader build pipeline: GLSL -> SPIR-V -> generated C/H arrays.
- **Important symbols/config:** `gst_vulkan_shader_sources`; compiler selection (`glslc` preferred, fallback `glslang`); optimization/debug/werror options; `custom_target` chain; `bin2array` invocation.
- **Dependencies:** Meson, `glslc` or `glslang`, Python `bin2array.py`.
- **Integration role:** Build-system glue producing embeddable shader sources for gst-plugins-bad Vulkan plugin.
- **Risks:** Hard failure if neither compiler found; stage inference only by suffix `frag/vert`; include/dependency behavior differs slightly between `glslc` and `glslang`.
- **Study notes:** Track generated outputs and their inclusion in final plugin target to understand runtime shader loading.

### `nv12_to_rgb.frag`
- **Purpose:** Converts NV12 (Y + interleaved UV planes) to RGB.
- **Important symbols/config:** `reorder` UBO + two samplers (`inTexture0`, `inTexture1`), output `outColor0`.
- **Dependencies:** `color_convert_generic.glsl`, `upsample_nv12.glsl`, `swizzle.glsl`.
- **Integration role:** Standard semiplanar YUV->RGB path.
- **Risks:** Chroma sampling quality depends on input sampling/filter setup; no explicit color-range clamping in this file.
- **Study notes:** Baseline against `av12_to_rgb.frag` and `yuy2_to_rgb.frag` for format-specific differences.

### `rgb_to_av12.frag`
- **Purpose:** Converts RGBA input to AV12-style outputs: Y plane, UV plane, and alpha plane.
- **Important symbols/config:** 3 render targets (`outColor0/1/2`); computes second sample via `inTexCoord * vec2(2.0)` for chroma data.
- **Dependencies:** `color_convert_generic.glsl`, `swizzle.glsl`.
- **Integration role:** RGB->planar YUV+alpha exporter in Vulkan conversion pipeline.
- **Risks:** Chroma computation is simplistic (single alternate sample, not proper filter/downsample); coordinate scaling assumptions are format/layout dependent.
- **Study notes:** Compare with `rgbx_to_av12.frag` (forced alpha) and `rgb_to_nv12.frag` (no alpha plane).

### `rgb_to_ayuv.frag`
- **Purpose:** Converts RGBA to packed AYUV.
- **Important symbols/config:** Swizzles input, preserves `rgba.a`, converts RGB via matrix chain, swizzles output.
- **Dependencies:** `color_convert_generic.glsl`, `swizzle.glsl`.
- **Integration role:** Packed 4:4:4 YUVA output path.
- **Risks:** Output correctness tightly coupled to `out_reorder_idx`; no explicit quantization/range handling shown here.
- **Study notes:** Natural inverse pair to `ayuv_to_rgb.frag`.

### `rgb_to_nv12.frag`
- **Purpose:** Converts RGB(A) input to NV12 two-plane outputs (Y and UV).
- **Important symbols/config:** Dual outputs `outColor0` (Y) and `outColor1` (UV); uses two source samples to compose luma/chroma.
- **Dependencies:** `color_convert_generic.glsl`, `swizzle.glsl`.
- **Integration role:** RGB->NV12 encoding shader for GPU conversion.
- **Risks:** Chroma downsample strategy is approximate and may produce artifacts; relies on render target routing to distinct planes.
- **Study notes:** Inspect host-side framebuffer attachments to verify plane mapping.

### `rgb_to_yuy2.frag`
- **Purpose:** Converts RGB(A) to packed YUY2-style output.
- **Important symbols/config:** Uses `texSize` and parity (`mod(inTexCoord.x * texSize.x, 2.0)`) to decide neighboring sample and output packing.
- **Dependencies:** `color_convert_generic.glsl`, `swizzle.glsl`.
- **Integration role:** Packed 4:2:2 output conversion path.
- **Risks:** Neighbor selection logic sensitive to texel center conventions and filtering mode; odd/even pixel handling mistakes can swap chroma/luma placement.
- **Study notes:** Compare packing logic with `upsample_yuy2.glsl` for round-trip consistency.

### `rgbx_to_av12.frag`
- **Purpose:** Converts RGBX input to AV12-like outputs with forced opaque alpha plane.
- **Important symbols/config:** Same as `rgb_to_av12.frag`, but `outColor2` writes constant alpha (`1.0`).
- **Dependencies:** `color_convert_generic.glsl`, `swizzle.glsl`.
- **Integration role:** Variant for source formats lacking meaningful alpha.
- **Risks:** Hardcoded alpha may be wrong for pipelines expecting preserved/transcoded alpha semantics.
- **Study notes:** Verify selection criteria between this shader and `rgb_to_av12.frag` in caps negotiation.

### `swizzle.frag`
- **Purpose:** Generic channel reorder fragment shader.
- **Important symbols/config:** `reorder` UBO with `in_reorder_idx` and `out_reorder_idx`; one input sampler.
- **Dependencies:** `swizzle.glsl`.
- **Integration role:** Lightweight format/channel mapping utility without color conversion.
- **Risks:** Invalid swizzle indices can trigger undefined component access.
- **Study notes:** Useful for validating descriptor and UBO plumbing independently of color math.

### `swizzle.glsl`
- **Purpose:** Shared `swizzle` helper overloads for `vec4` and `vec3`.
- **Important symbols/config:** Indexed component reorder by `ivec4`/`ivec3`; include guard `_SWIZZLE_H_`.
- **Dependencies:** None.
- **Integration role:** Reused primitive across nearly all shaders for channel layout normalization.
- **Risks:** No bounds checking on indices; host must guarantee values in valid component range.
- **Study notes:** Central abstraction enabling one shader body to serve many pixel format permutations.

### `swizzle_and_clobber_alpha.frag`
- **Purpose:** Reorders channels and forces alpha to 1.0.
- **Important symbols/config:** Same UBO/sampler layout as `swizzle.frag`; explicit `rgba.a = 1.0`.
- **Dependencies:** `swizzle.glsl`.
- **Integration role:** Utility for converting to opaque formats while remapping channels.
- **Risks:** Intentionally destroys source alpha; must only be used when transparency is irrelevant.
- **Study notes:** Check where pipeline chooses this vs plain `swizzle.frag`.

### `upsample_ayuv.glsl`
- **Purpose:** Helper to read AYUV texel and reorder channels.
- **Important symbols/config:** `upsample_AYUV(sampler2D, vec2, ivec4) -> vec4`.
- **Dependencies:** `swizzle.glsl`.
- **Integration role:** Shared by AYUV conversion shader(s) to keep sampling/reordering logic isolated.
- **Risks:** No interpolation/processing beyond direct fetch; assumes full-resolution chroma input.
- **Study notes:** Minimal helper; correctness mostly in reorder indices.

### `upsample_nv12.glsl`
- **Purpose:** Helper to reconstruct YUV triplet from NV12 planes and reorder components.
- **Important symbols/config:** Reads `Ytex.x`, `UVtex.xy`, then `swizzle(yuv, inReorderIdx.xyz)`.
- **Dependencies:** `swizzle.glsl`.
- **Integration role:** Common NV12 sampling primitive for decode shaders.
- **Risks:** UV sampling coordinate assumptions depend on texture setup and hardware sampling behavior.
- **Study notes:** Keep in sync with any future chroma siting improvements.

### `upsample_yuy2.glsl`
- **Purpose:** Helper to reconstruct YUV from packed YUY2 texture using neighbor texel fetches.
- **Important symbols/config:** Uses `texSize`, parity test on x coordinate, two offset reads; chooses chroma components via `inReorderIdx`.
- **Dependencies:** None explicit includes.
- **Integration role:** Core unpack logic used by `yuy2_to_rgb.frag`.
- **Risks:** Contains explicit `FIXME` on cosited sampling; current approach may be chroma-location inaccurate.
- **Study notes:** High-priority target if visual chroma artifacts appear in YUY2 paths.

### `view_convert.frag`
- **Purpose:** Stereo/multiview compositor converting two eye textures into configured mono/stereo layout.
- **Important symbols/config:** `ViewConvert` UBO (`tex_offset`, `tex_scale`, `tex_size`, `output_type`, `downmix[2]`, reorder indices); constants from `view_defines.h`; samplers `l_tex`, `r_tex`.
- **Dependencies:** `view_defines.h`, `swizzle.glsl`.
- **Integration role:** Multiview mode implementation for Vulkan video rendering/composition.
- **Risks:** Branch-heavy shader (mode-dependent divergence); parity checks rely on float `mod` + int cast; fallback magenta output indicates unsupported mode.
- **Study notes:** Verify host-side `output_type` mapping exactly matches `GstVideoMultiviewMode` values.

### `view_defines.h`
- **Purpose:** Defines integer constants for view conversion modes, aligned to `GstVideoMultiviewMode`.
- **Important symbols/config:** `VIEW_MONO_*`, `VIEW_SIDE_BY_SIDE`, `VIEW_COLUMN_INTERLEAVED`, `VIEW_ROW_INTERLEAVED`, `VIEW_TOP_BOTTOM`, `VIEW_CHECKERBOARD`.
- **Dependencies:** Included by GLSL via preprocessor include extension.
- **Integration role:** Shared contract between host mode selection and shader branch logic.
- **Risks:** Missing explicit value 4 (documented quincunx omission) requires careful compatibility handling.
- **Study notes:** Keep synchronized with upstream enum evolution to avoid mode mismatch bugs.

### `yuy2_to_rgb.frag`
- **Purpose:** Converts packed YUY2 input to RGB.
- **Important symbols/config:** `reorder` UBO with `texSize` and `ColorMatrices`; single sampler; output swizzled RGBA with alpha=1.
- **Dependencies:** `color_convert_generic.glsl`, `upsample_yuy2.glsl`, `swizzle.glsl`.
- **Integration role:** 4:2:2 packed YUV decode path in Vulkan conversions.
- **Risks:** Inherits `upsample_yuy2` chroma siting limitations; final alpha always opaque.
- **Study notes:** Pair test with `rgb_to_yuy2.frag` for packing/unpacking regressions.

