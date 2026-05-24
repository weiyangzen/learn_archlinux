# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/d3dshader/plugin-hlsl/PSMain_sample_bgra_to_vuya_limited_premul.hlsl

Source group: `group-024392-9fea9c75660b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/d3dshader/plugin-hlsl/CSMain_fisheye_equirect.hlsl`
- **Purpose:** Compute-shader UV LUT generator mapping an equirectangular output view into fisheye source UVs.
- **Key symbols/config:** `uvLUT` (`RWTexture2D<float4>`), `Parameters` cbuffer (`fisheyeCenter`, `fisheyeRadius`, `maxAngle`, `horizontalFOV`, `verticalFOV`, `roiOffset/roiScale`, `RotationMatrix`), `[numthreads(8,8,1)]`.
- **Dependencies/integration:** Consumed by D3D shader pipeline for fisheye transforms; writes `xy` as source UV and `w` as valid/invalid mask (`0` out-of-view).
- **Risks/study notes:** `rollAngle` is declared but unused; `acos(rotatedRay.z)` assumes normalized/clamped domain and can be numerically fragile at edges.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/d3dshader/plugin-hlsl/CSMain_fisheye_panorama.hlsl`
- **Purpose:** Build LUT from panoramic output coordinates to fisheye input using equidistant fisheye model and optional donut crop (`innerRadius`).
- **Key symbols/config:** `innerRadius` controls excluded center via `minTheta`; `phi` spans full `2π` with `rollAngle`; `fishUV.w` used as visibility.
- **Dependencies/integration:** Same LUT workflow as other fisheye shaders; keeps cbuffer shape compatible with shared host-side binding.
- **Risks/study notes:** `horizontalFOV`, `verticalFOV`, and `RotationMatrix` are intentionally unused; can confuse maintainers unless host code requires uniform cbuffer layout.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/d3dshader/plugin-hlsl/CSMain_fisheye_perspective.hlsl`
- **Purpose:** Generate LUT mapping perspective output rays (pinhole) into fisheye source UVs.
- **Key symbols/config:** `invFocalLenX/Y` drive ray slope; `RotationMatrix` rotates camera direction; `maxAngle` clips rays outside fisheye coverage.
- **Dependencies/integration:** Used when output projection is perspective rather than panorama/equirect.
- **Risks/study notes:** `horizontalFOV`, `verticalFOV`, `rollAngle` are unused; correctness depends on host-provided `invFocalLen*` calibration.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/d3dshader/plugin-hlsl/CSMain_mipgen.hlsl`
- **Purpose:** Generic compute mipmap generation (up to 4 levels per dispatch) for `float4` textures.
- **Key symbols/config:** `GenerateMipsCB` (`SrcMipLevel`, `NumMipLevels`, `SrcDimension`, `TexelSize`), odd/even dimension cases, LDS (`groupshared`) channel-split arrays, bitmask-based reduction (`0x9`, `0x1B`).
- **Dependencies/integration:** Adapted from LearningDirectX12; uses `SrcMip` + `OutMip1..4` UAV chain and `LinearClampSampler`.
- **Risks/study notes:** Branch paths assume correct `SrcDimension`; odd-size handling reduces undersampling but still approximate; power-of-two textures remain preferred.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/d3dshader/plugin-hlsl/CSMain_mipgen_ayuv.hlsl`
- **Purpose:** Mip generation for AYUV-like packing, averaging only YUV channels and forcing alpha to 1.
- **Key symbols/config:** Reads `.yzw`, writes `float4(1.0f, Src1)`; LDS stores 3 channels (`gs_Y/U/V`).
- **Dependencies/integration:** Same reduction topology as `CSMain_mipgen`; format-specialized for AYUV plane semantics.
- **Risks/study notes:** Hard-coded alpha fill may be wrong for content expecting propagated alpha.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/d3dshader/plugin-hlsl/CSMain_mipgen_gray.hlsl`
- **Purpose:** Mip generation specialization for single-channel grayscale textures.
- **Key symbols/config:** `Texture2D<float>` / `RWTexture2D<float>` and single LDS array `gs_R`.
- **Dependencies/integration:** Same dispatch and odd-dimension logic as base mipgen, but scalar path reduces bandwidth.
- **Risks/study notes:** Same `SrcDimension` correctness requirement; no color/alpha handling by design.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/d3dshader/plugin-hlsl/CSMain_mipgen_vuya.hlsl`
- **Purpose:** Mip generation for VUYA-style 4-channel textures, averaging VUY and forcing alpha to 1.
- **Key symbols/config:** Reads `.xyz`, writes `float4(Src1, 1.0f)`; LDS per Y/U/V semantic channels.
- **Dependencies/integration:** Mirrors AYUV variant but for different channel order.
- **Risks/study notes:** Alpha is discarded/constant; verify expected alpha semantics in downstream compositor.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/d3dshader/plugin-hlsl/CSMain_nv12_to_r8_load.hlsl`
- **Purpose:** Copy alpha/luma plane from NV12-related texture into R8 destination via integer `Load` (no resampling).
- **Key symbols/config:** `CopyParams` includes multiple sizes; runtime uses only `DstSize` for bounds and direct `AlphaTex.Load`.
- **Dependencies/integration:** Format conversion utility path for exact texel transfer.
- **Risks/study notes:** Several cbuffer fields unused here, likely for cross-shader ABI consistency; assumes 1:1 texel mapping.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/d3dshader/plugin-hlsl/CSMain_nv12_to_r8_sample.hlsl`
- **Purpose:** Same conversion target as load variant, but supports scaling/cropping via normalized sampling.
- **Key symbols/config:** UV computed from `DstSize` and `AlphaViewSize/AlphaTexSize`; `SampleLevel(..., 0.0f)`.
- **Dependencies/integration:** Used when source view and destination dimensions differ.
- **Risks/study notes:** Output quality/filtering depends on bound sampler; coordinate math assumes conventional top-left orientation and aligned view sizes.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/d3dshader/plugin-hlsl/CSMain_p010_to_a420_10_load.hlsl`
- **Purpose:** Convert P010 + optional alpha plane into planar A420-10 outputs (`Y/U/V/A`) using point load.
- **Key symbols/config:** `MainY`, `MainUV`, optional `AlphaY`, `FillAlpha`; division by `64.0f` converts high-bit-packed 10-bit stored-in-16 to normalized 10-bit domain.
- **Dependencies/integration:** Writes full-res Y/A and half-res U/V (`DstSize >> 1`).
- **Risks/study notes:** Correctness depends on expected P010 packing and normalized texture interpretation; `alpha_max = 1023/65535` is intentional for 10-bit max in 16-bit UNORM container.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/d3dshader/plugin-hlsl/CSMain_p010_to_a420_10_sample.hlsl`
- **Purpose:** Scaled/sampled version of P010→A420-10 conversion.
- **Key symbols/config:** Separate UV calculations for main luma, alpha view, and chroma plane; uses sampler-based `SampleLevel`.
- **Dependencies/integration:** For resizes or view-windowed conversion cases.
- **Risks/study notes:** Chroma sampling grid (`chromaSize`) must match downstream chroma siting assumptions; filtering may shift chroma if sampler state is not carefully chosen.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/d3dshader/plugin-hlsl/CSMain_weave_interlace_1.hlsl`
- **Purpose:** Re-weave two single-channel field textures into one interlaced frame.
- **Key symbols/config:** `FieldOrder` toggles top/bottom-first interpretation; per-line source select using `y & 1`.
- **Dependencies/integration:** One of a typed family (`_1`, `_2`, `_4`) for different channel counts.
- **Risks/study notes:** `Mode` is present but unused; wrong `FieldOrder` causes temporal combing/parity inversion.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/d3dshader/plugin-hlsl/CSMain_weave_interlace_2.hlsl`
- **Purpose:** Same weave algorithm as `_1`, for 2-channel textures.
- **Key symbols/config:** `Texture2D<float2>` → `RWTexture2D<unorm float2>`.
- **Dependencies/integration:** Used for dual-component planes (e.g., UV-like packed chroma).
- **Risks/study notes:** Same parity risks as `_1`; `Mode` unused.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/d3dshader/plugin-hlsl/CSMain_weave_interlace_4.hlsl`
- **Purpose:** Same weave algorithm for 4-channel textures.
- **Key symbols/config:** `Texture2D<float4>` path, otherwise identical control flow.
- **Dependencies/integration:** Interlacing support for RGBA/VUYA-like frames.
- **Risks/study notes:** Same `FieldOrder` sensitivity; `Mode` still unused.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/d3dshader/plugin-hlsl/CSMain_yadif_1.hlsl`
- **Purpose:** Compute-shader YADIF deinterlacer for single-channel data, adapted from FFmpeg logic.
- **Key symbols/config:** `YADIFData` (`g_primary_line`, `g_is_second`), spatial predictor (`SpatialPred`), temporal clamp (`TemporalPred`), neighborhood sampling around missing lines.
- **Dependencies/integration:** Uses `prevTex`, `curTex`, `nextTex`; writes progressive output per-pixel.
- **Risks/study notes:** Heavy memory access pattern; quality depends on correct frame cadence and `g_is_second` sequencing.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/d3dshader/plugin-hlsl/CSMain_yadif_1_10.hlsl`
- **Purpose:** 10-bit-safe variant of YADIF single-channel shader.
- **Key symbols/config:** Same algorithm as `CSMain_yadif_1`, but final output clamped to `1023.0/65535.0`.
- **Dependencies/integration:** For 10-bit-in-16bit normalized pixel formats.
- **Risks/study notes:** Clamp avoids out-of-range ringing; still relies on host providing normalized 10-bit samples.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/d3dshader/plugin-hlsl/CSMain_yadif_1_12.hlsl`
- **Purpose:** 12-bit-safe YADIF single-channel variant.
- **Key symbols/config:** Final clamp uses `4095.0/65535.0`; otherwise identical to base.
- **Dependencies/integration:** Targets 12-bit-in-16bit workflows.
- **Risks/study notes:** Same cadence/parity requirements as other YADIF variants.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/d3dshader/plugin-hlsl/CSMain_yadif_2.hlsl`
- **Purpose:** YADIF deinterlacer for 2-channel textures, processing both components independently.
- **Key symbols/config:** Vector loads (`float2`) with per-component calls to `SpatialPred`/`TemporalPred`.
- **Dependencies/integration:** Parallel-chroma or dual-plane packed deinterlacing path.
- **Risks/study notes:** Doubles predictor work vs scalar; ensure component semantics warrant independent filtering.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/d3dshader/plugin-hlsl/CSMain_yadif_4.hlsl`
- **Purpose:** YADIF deinterlacer for 4-channel textures, component-wise.
- **Key symbols/config:** Computes predictors for `.x/.y/.z/.w` separately.
- **Dependencies/integration:** RGBA/VUYA full-frame deinterlacing path.
- **Risks/study notes:** Computationally heaviest YADIF variant; alpha gets filtered too (may be undesirable for some content).

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/d3dshader/plugin-hlsl/PSMain_checker.hlsl`
- **Purpose:** Pixel shader generating colored checker pattern with configurable size and alpha.
- **Key symbols/config:** `CheckerConstBuffer` (`width`, `height`, `checker_size`, `alpha`), parity from `fmod`.
- **Dependencies/integration:** Utility/test pattern renderer.
- **Risks/study notes:** Uses `0.5 * texture * size / checker_size`, so visual square size may be half-intuitive versus parameter name.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/d3dshader/plugin-hlsl/PSMain_checker_luma.hlsl`
- **Purpose:** Fixed luma-like checker pattern for single-plane outputs.
- **Key symbols/config:** Constants: `blocksize=8`, `high=(0.667,0,0,1)`, `low=(0.333,0,0,1)`; branch by pixel coordinates.
- **Dependencies/integration:** Likely calibration/test texture generation for luma plane formats.
- **Risks/study notes:** Hard-coded levels/size; not parameterized at runtime.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/d3dshader/plugin-hlsl/PSMain_checker_rgb.hlsl`
- **Purpose:** RGB grayscale checker generator.
- **Key symbols/config:** `high=(0.667,0.667,0.667,1)`, `low=(0.333,0.333,0.333,1)`.
- **Dependencies/integration:** Visual QA pattern for RGB render targets.
- **Risks/study notes:** Same static `blocksize`/branching style as luma variant.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/d3dshader/plugin-hlsl/PSMain_checker_vuya.hlsl`
- **Purpose:** Checker pattern in VUYA-like channel ordering.
- **Key symbols/config:** `high=(0.5,0.5,0.667,1)`, `low=(0.5,0.5,0.333,1)` toggles luma-like component while holding chroma neutral.
- **Dependencies/integration:** Pattern for YUV-family surface validation.
- **Risks/study notes:** Assumes channel interpretation matches VUYA ordering in pipeline.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/d3dshader/plugin-hlsl/PSMain_color.hlsl`
- **Purpose:** Pass-through pixel shader for interpolated vertex color.
- **Key symbols/config:** `PS_INPUT` with `COLOR`; returns `input.Color`.
- **Dependencies/integration:** Minimal shader for solid/gradient draw paths.
- **Risks/study notes:** No clamping/transform; relies on upstream color space/state setup.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/d3dshader/plugin-hlsl/PSMain_sample.hlsl`
- **Purpose:** Basic texture sampling pixel shader.
- **Key symbols/config:** `Texture2D shaderTexture`, `SamplerState samplerState`, `input.Texture`.
- **Dependencies/integration:** Core textured-quad render path reused widely.
- **Risks/study notes:** Behavior fully tied to externally bound sampler/filter/address modes.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/d3dshader/plugin-hlsl/PSMain_sample_bgra_to_vuya_full.hlsl`
- **Purpose:** Convert sampled BGRA/RGB content to VUYA under full-range BT.709-like coefficients.
- **Key symbols/config:** `RGB2YCbCr` matrix + `Offset(0,0.5,0.5)`; output reordered as `(V,U,Y,A)`.
- **Dependencies/integration:** Color-space conversion step for YUV pipeline outputs.
- **Risks/study notes:** Assumes source is linearized as expected by matrix; no gamut management beyond fixed matrix.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/d3dshader/plugin-hlsl/PSMain_sample_bgra_to_vuya_full_premul.hlsl`
- **Purpose:** Full-range BGRA→VUYA conversion with premultiplied-alpha input handling (`rgb *= a`).
- **Key symbols/config:** Same matrix as full-range non-premul version; alpha passed through.
- **Dependencies/integration:** Used when source blending semantics require premultiplied conversion.
- **Risks/study notes:** Premultiplication before YUV transform changes luma/chroma at translucent edges, intentionally.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/d3dshader/plugin-hlsl/PSMain_sample_bgra_to_vuya_limited.hlsl`
- **Purpose:** Limited-range BGRA→VUYA conversion (TV range offsets/scales).
- **Key symbols/config:** Limited-range matrix and `Offset(0.0625,0.5,0.5)`; currently multiplies `rgb *= a`.
- **Dependencies/integration:** YUV limited-range output path.
- **Risks/study notes:** Naming suggests non-premul, but code premultiplies; likely worth verifying against `_limited_premul` variant.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/d3dshader/plugin-hlsl/PSMain_sample_bgra_to_vuya_limited_premul.hlsl`
- **Purpose:** Limited-range conversion variant labeled premul.
- **Key symbols/config:** Uses limited matrix/offset but **does not** premultiply (`rgb` used directly).
- **Dependencies/integration:** Companion to previous shader.
- **Risks/study notes:** Appears behavior/name mismatch versus `_limited`; potential swap bug or naming inversion risk.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/d3dshader/plugin-hlsl/PSMain_sample_premul.hlsl`
- **Purpose:** Premultiply sampled RGB by alpha.
- **Key symbols/config:** `premul_sample.rgb = saturate(sample.rgb * sample.a)`, alpha unchanged.
- **Dependencies/integration:** Utility shader before compositing paths expecting premultiplied data.
- **Risks/study notes:** `saturate` clips HDR/extended values.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/d3dshader/plugin-hlsl/PSMain_sample_scrgb.hlsl`
- **Purpose:** Convert scRGB-like sample to SDR-ish sRGB output without tone-mapping curve beyond scaling and clamp.
- **Key symbols/config:** `sdr_white_level` constant, scale by `80/sdr_white_level`, `srgb_encode`.
- **Dependencies/integration:** HDR-to-SDR presentation path.
- **Risks/study notes:** Hard-coded `80` nit reference and `saturate` can crush highlights.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/d3dshader/plugin-hlsl/PSMain_sample_scrgb_tonemap.hlsl`
- **Purpose:** scRGB to SDR path with simple Reinhard-like per-channel tone mapping before sRGB encoding.
- **Key symbols/config:** `sample.rgb /= sdr_white_level`, then `x/(1+x)*80`, clamp, gamma encode.
- **Dependencies/integration:** Alternative HDR downmap shader for softer highlight roll-off.
- **Risks/study notes:** Per-channel mapping can shift hue under strong highlights; not scene-referred/global tone mapping.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/d3dshader/plugin-hlsl/PSMain_snow.hlsl`
- **Purpose:** Procedural noise/snow overlay shader.
- **Key symbols/config:** `time`, `alpha`, hash-like `get_rand(sin(dot(...)))`, grayscale output.
- **Dependencies/integration:** Visual effect/test generator.
- **Risks/study notes:** Pseudo-random pattern is deterministic and may show structured artifacts; `#else` string uses `TimeConstBuffer` name while HLSL side says `SnowConstBuffer` (semantic name mismatch, though register binding may still work).

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/d3dshader/plugin-hlsl/VSMain_color.hlsl`
- **Purpose:** Vertex shader pass-through for position+color.
- **Key symbols/config:** `VS_INPUT`/`VS_OUTPUT` identical fields; returns input directly.
- **Dependencies/integration:** Paired with `PSMain_color`.
- **Risks/study notes:** Assumes input already in clip space.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/d3dshader/plugin-hlsl/VSMain_coord.hlsl`
- **Purpose:** Vertex pass-through for position+texture coordinates.
- **Key symbols/config:** Preserves `POSITION` and `TEXCOORD`.
- **Dependencies/integration:** Common companion for sample/checker pixel shaders.
- **Risks/study notes:** No transform matrix stage; caller must provide clip-space quad geometry.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/d3dshader/plugin-hlsl/VSMain_pos.hlsl`
- **Purpose:** Minimal vertex pass-through for position-only draws.
- **Key symbols/config:** Single `Position` attribute.
- **Dependencies/integration:** Used with pixel shaders that do not need texture/color interpolants.
- **Risks/study notes:** Same clip-space assumption as other pass-through VS shaders.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/d3dshader/plugin-hlsl/collect_hlsl_headers.py`
- **Purpose:** Build helper that aggregates generated per-shader bytecode headers into one include + unordered_map table.
- **Key symbols/config:** CLI args `--input --output --prefix --name`; emits `MAKE_BYTECODE(...)` map entries.
- **Dependencies/integration:** Used by Meson custom targets to produce `plugin_hlsl_ps.h`, `plugin_hlsl_vs.h`, `plugin_hlsl_cs.h`.
- **Risks/study notes:** `os.listdir()` order is unsorted (nondeterministic output ordering); header comment says `collect_hlsl_header.py` (typo vs file name).

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/d3dshader/plugin-hlsl/hlsl.h`
- **Purpose:** Master include list of inline HLSL source-string headers for plugin runtime usage.
- **Key symbols/config:** Includes all `PSMain_*`, `VSMain_*`, `CSMain_*` files currently supported.
- **Dependencies/integration:** Central compile-time registration point when using source-embedded shader text.
- **Risks/study notes:** Manual list can drift from `meson.build` shader list if not updated together.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/d3dshader/plugin-hlsl/meson.build`
- **Purpose:** Build orchestration for HLSL compilation (`fxc`), then aggregation into PS/VS/CS bytecode tables.
- **Key symbols/config:** `hlsl_sources`, `shader_model='5_0'`, `custom_target` calls with `/D BUILDING_HLSL=1` and `ENTRY_POINT=<unique>`.
- **Dependencies/integration:** Produces per-shader headers and grouped tables via `collect_hlsl_headers.py`; exports into `hlsl_precompiled`.
- **Risks/study notes:** Relies on legacy `fxc` and SM5.0; any shader list update requires consistency with `hlsl.h` and runtime lookup names.

