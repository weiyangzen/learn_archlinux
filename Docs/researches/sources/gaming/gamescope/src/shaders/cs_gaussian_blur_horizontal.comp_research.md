# Research: sources/gaming/gamescope/src/shaders/cs_gaussian_blur_horizontal.comp

Source group: `group-017876-86dcce91f8d1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/gamescope/src/shaders/alphamode.h`
- **Purpose:** Encodes per-layer alpha blending behavior for compositing.
- **Important symbols:** `alpha_mode_premult`, `alpha_mode_coverage`, `alpha_mode_none`, `alpha_mode_max_bits`, `get_layer_alphamode`, `BlendLayer` overloads (`vec4`/`vec3` output).
- **Dependencies:** Expects packed `u_alphaMode` bits from uniform state; used by composite passes.
- **Integration role:** Central blend policy used after each layer sample in composite/blur/RCAS passes.
- **Risks/study notes:** Bit packing width (`4`) must match CPU-side packing; `none` mode overwrites destination (`layer * opacity`) rather than blending.

## `sources/gaming/gamescope/src/shaders/blit_push_data.h`
- **Purpose:** Shared scalar-layout UBO for compositing parameters.
- **Important symbols:** Per-layer `u_scale/u_offset/u_opacity/u_ctm`, global `u_borderMask/u_frameId/u_blur_radius`, packed `u_shaderFilter/u_alphaMode`, HDR scalars (`u_linearToNits`, etc.).
- **Dependencies:** Must match host-side struct layout exactly (`GL_EXT_scalar_block_layout`).
- **Integration role:** Included by multiple compute shaders for consistent parameter ABI.
- **Risks/study notes:** Any host/shader layout drift breaks all passes silently (wrong transforms, wrong blend modes).

## `sources/gaming/gamescope/src/shaders/blur.h`
- **Purpose:** Texture sampling helper + separable Gaussian blur kernel implementation.
- **Important symbols:** `textureCond`, `gaussian_blur`, large radius→`steps/weights/offsets` table, optional `BLUR_DONT_SCALE`.
- **Dependencies:** Uses `u_scale/u_offset/u_borderMask`, `get_layer_colorspace`, `colorspace_plane_degamma_tf`, `apply_layer_color_mgmt`.
- **Integration role:** Reused by blur compositing and dedicated blur passes; performs linearized accumulation and optional vertical-pass color management.
- **Risks/study notes:** Large branch table can be expensive to maintain; verify coordinate normalization paths per caller (`unnormalized` + `BLUR_DONT_SCALE` combinations).

## `sources/gaming/gamescope/src/shaders/colorimetry.h`
- **Purpose:** Color transfer, luminance, primary conversion, LUT sampling, and inverse tone mapping utilities.
- **Important symbols:** `srgbToLinear/linearToSrgb`, PQ/nits/scRGB converters, `bt2446a_inverse_tonemapping`, `colorspace_*` transform helpers, LUT functions (`perform_1dlut`, `perform_3dlut_tetrahedral`), Rec.709/2020 matrices.
- **Dependencies:** Uses constants/enums from descriptor headers, uniforms (`u_linearToNits`, `u_nitsToLinear`, ITM params), and `heatmap.h`.
- **Integration role:** Core color pipeline used before/after blending and in layer color-management flow.
- **Risks/study notes:** Numerical stability/branch behavior in BT.2446 inverse path is complex; comments indicate deliberate non-intuitive handling (e.g., scRGB/PQ shaper path).

## `sources/gaming/gamescope/src/shaders/composite.h`
- **Purpose:** Common compositing helpers for sampling, filtering, debug markers, color management, and output encoding.
- **Important symbols:** `sampleRegular`, `sampleBandLimited`, `sampleBilinear`, `sampleLayerEx`, `apply_layer_color_mgmt`, `encodeOutputColor`, `compositing_debug`.
- **Dependencies:** Includes `colorimetry.h`, `shaderfilter.h`, `alphamode.h`; uses descriptor-set resources/specialization constants and push-data UBO.
- **Integration role:** Main shared logic for most compute compositor entry points.
- **Risks/study notes:** `sampleLayerEx` is dense (bounds, filter mode, CTM, LUT/ITM); subtle ordering mistakes here affect all compositing paths.

## `sources/gaming/gamescope/src/shaders/cs_composite_blit.comp`
- **Purpose:** Baseline layer compositing compute shader.
- **Important symbols:** `sampleLayer` wrapper selecting YCbCr vs regular samplers; `main` blend loop using `BlendLayer`.
- **Dependencies:** `descriptor_set.h`, `blit_push_data.h`, `composite.h`.
- **Integration role:** Standard non-blur compositor path writing `dst`.
- **Risks/study notes:** First layer is pre-multiplied by opacity outside `BlendLayer`; behavior differs from subsequent layers by design.

## `sources/gaming/gamescope/src/shaders/cs_composite_blur.comp`
- **Purpose:** Composite pass that starts from a pre-blurred source texture then overlays remaining layers.
- **Important symbols:** `BLUR_DONT_SCALE`, blur seed from `s_samplers[VKR_BLUR_EXTRA_SLOT]`, loop starts at `c_blur_layer_count`.
- **Dependencies:** `blit_push_data.h`, `composite.h`, `blur.h`.
- **Integration role:** Used when blur background is always needed.
- **Risks/study notes:** Writes alpha as `0`; downstream must treat target as RGB-focused buffer.

## `sources/gaming/gamescope/src/shaders/cs_composite_blur_cond.comp`
- **Purpose:** Conditional blur compositor: only uses blurred backdrop when foreground coverage warrants it.
- **Important symbols:** `finalRevAlpha` accumulation, threshold `0.95`, dual path (blurred backdrop vs normal layer composition).
- **Dependencies:** Same include stack as `cs_composite_blur.comp`.
- **Integration role:** Optimization/quality tradeoff path to avoid unnecessary blur work/appearance.
- **Risks/study notes:** Heuristic threshold is hardcoded; visual transitions around cutoff may need tuning.

## `sources/gaming/gamescope/src/shaders/cs_composite_rcas.comp`
- **Purpose:** Composite shader variant integrating AMD RCAS sharpening on layer 0 before blending overlays.
- **Important symbols:** Custom `layers_t` (with `u_layer0Offset`, `u_c1`), `FsrRcasF`, `ARmp8x8` swizzled 4-pixel processing, `rcasComposite`.
- **Dependencies:** `composite.h`, `ffx_a.h`, `ffx_fsr1.h`.
- **Integration role:** High-quality upscaling/sharpening path merged with normal compositor behavior.
- **Risks/study notes:** Layer index remapping (`layerIdx-1` for non-base layers) is easy to break; local size/layout assumptions tied to FSR guidance.

## `sources/gaming/gamescope/src/shaders/cs_easu.comp`
- **Purpose:** AMD FSR EASU upscale pass (FP32).
- **Important symbols:** UBO `c1..c4`, `FsrEasuF`, gather callbacks `FsrEasuRF/GF/BF`, 8x8 remap execution pattern.
- **Dependencies:** `descriptor_set.h`, `ffx_a.h`, `ffx_fsr1.h`.
- **Integration role:** Dedicated upscale stage producing sharpen-ready or final intermediate texture.
- **Risks/study notes:** Assumes coefficient setup correctness from host; output alpha fixed to `1`.

## `sources/gaming/gamescope/src/shaders/cs_easu_fp16.comp`
- **Purpose:** Half-precision EASU variant.
- **Important symbols:** `A_HALF`, `FSR_EASU_H`, `f16vec` gather and output path.
- **Dependencies:** Same as FP32 variant plus `GL_EXT_shader_explicit_arithmetic_types_float16`.
- **Integration role:** Performance-oriented alternative on hardware with good FP16 throughput.
- **Risks/study notes:** Precision tradeoffs vs FP32 path; extension support required.

## `sources/gaming/gamescope/src/shaders/cs_gaussian_blur_horizontal.comp`
- **Purpose:** Horizontal Gaussian blur/composite pass over layers.
- **Important symbols:** Per-layer blur sampling, YCbCr branch, post-pass `colorspace_plane_regamma_tf` using layer 0 colorspace.
- **Dependencies:** Custom local `layers_t`, `composite.h`, `blur.h`.
- **Integration role:** One stage in blur pipeline (horizontal pass), likely paired with vertical handling elsewhere.
- **Risks/study notes:** Comment admits YCbCr blending is technically incorrect; regamma choice from layer 0 may not reflect mixed-layer colorspaces.

## `sources/gaming/gamescope/src/shaders/cs_nis.comp`
- **Purpose:** NVIDIA Image Scaling (NIS) compute upscale/sharpen pass (FP32).
- **Important symbols:** `const_buffer` tuning params, texture aliases (`in_texture`, `coef_scaler`, `coef_usm`), `NVScaler`.
- **Dependencies:** `descriptor_set.h`, vendor include `NIS_Scaler.h`.
- **Integration role:** Alternative upscale path to FSR.
- **Risks/study notes:** Heavy reliance on externally defined NIS constants/coeff textures and thread group size macro.

## `sources/gaming/gamescope/src/shaders/cs_nis_fp16.comp`
- **Purpose:** NIS half-precision variant.
- **Important symbols:** `NIS_USE_HALF_PRECISION`, otherwise same interface as FP32 NIS.
- **Dependencies:** Same as `cs_nis.comp` plus FP16 extension.
- **Integration role:** Performance variant where FP16 is favorable.
- **Risks/study notes:** Precision/quality parity with FP32 depends on content and GPU.

## `sources/gaming/gamescope/src/shaders/cs_rgb_to_nv12.comp`
- **Purpose:** Convert composited RGB source to NV12 planes (luma + subsampled chroma).
- **Important symbols:** Fixed constants for compositor globals, `u_outputCTM`, `u_halfExtent`, `applyColorMatrix`, writes to `dst_luma/dst_chroma`.
- **Dependencies:** `descriptor_set.h` + `composite.h` reused for sampling/color helpers.
- **Integration role:** Output format conversion path for video/encode/display pipelines requiring NV12.
- **Risks/study notes:** Uses hardcoded transfer constants and a `todo: fix` bounds comment; matrix and transfer assumptions are critical for color correctness.

## `sources/gaming/gamescope/src/shaders/descriptor_set.h`
- **Purpose:** Shared descriptor bindings, specialization constants, and enum-like constants for shader behavior.
- **Important symbols:** `c_layerCount`, `c_ycbcrMask`, debug flags, `c_colorspaceMask`, `c_output_eotf`, `c_itm_enable`; bindings for `dst`, samplers, LUTs; `get_layer_colorspace`.
- **Dependencies:** `descriptor_set_constants.h`.
- **Integration role:** Common ABI contract across nearly all shaders in this directory.
- **Risks/study notes:** Specialization constant IDs and bit widths must stay synchronized with host code (`renderervulkan.hpp` note).

## `sources/gaming/gamescope/src/shaders/descriptor_set_constants.h`
- **Purpose:** Central slot/count macros for descriptor and layer limits.
- **Important symbols:** `VKR_TARGET_SLOTS`, `VKR_SAMPLER_SLOTS`, `VKR_MAX_LAYERS`, reserved slots for blur/NIS coefficient textures, `VKR_LUT3D_COUNT`.
- **Dependencies:** Included by descriptor and other shader headers.
- **Integration role:** Prevents magic numbers drift across shader files.
- **Risks/study notes:** Any change ripples through descriptor layouts and host binding logic.

## `sources/gaming/gamescope/src/shaders/ffx_a.h`
- **Purpose:** AMD FidelityFX portability/utility header spanning CPU/GPU, GLSL/HLSL, type abstraction, math helpers, packing, approximations, wave ops, color helpers, and remap utilities.
- **Important symbols/config:** Feature toggles (`A_GPU`, `A_GLSL`, `A_HALF`, etc.), generic types (`AF*`, `AU*`), remap helper `ARmp8x8`, extensive conversion/approximation helpers used by FSR/NIS-adjacent code.
- **Dependencies:** Designed as upstream reusable infrastructure; included by FSR passes.
- **Integration role:** Foundation layer enabling same FidelityFX shader logic across toolchains and precisions.
- **Risks/study notes:** Very large and macro-heavy; safest maintenance strategy is treat as vendor code, minimize local edits, and isolate any patches.

