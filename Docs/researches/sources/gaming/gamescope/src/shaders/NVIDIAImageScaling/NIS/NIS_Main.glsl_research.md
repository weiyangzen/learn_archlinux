# Research: sources/gaming/gamescope/src/shaders/NVIDIAImageScaling/NIS/NIS_Main.glsl

Source group: `group-017879-f88b51141aec`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/gamescope/src/shaders/NVIDIAImageScaling/NIS/NIS_Config.h`

- **Purpose**
  - Host-side configuration and static data for NIS v1.0.3.
  - Defines the constant-buffer layout (`NISConfig`) that must match shader expectations.
  - Provides runtime parameter builders (`NVScalerUpdateConfig`, `NVSharpenUpdateConfig`) and built-in filter coefficient banks.

- **Important symbols/config**
  - `NISConfig` is `256`-byte aligned and includes all scaler/sharpen constants, source/destination normalization, and viewport metadata.
  - `NISHDRMode`: `None`, `Linear`, `PQ` controls HDR-specific tuning.
  - `NISGPUArchitecture` + `NISOptimizer` provide recommended dispatch geometry (`block width/height`, `thread group size`).
  - `NVScalerUpdateConfig(...)` clamps sharpness, derives adaptive sharpen/limit ramps, sets viewport defaults, validates dimensions and allowed scale range (`0.5..1.0` per axis).
  - `NVSharpenUpdateConfig(...)` reuses scaler config path with equal input/output dimensions.
  - Coefficient tables:
    - `coef_scale`, `coef_usm` as `float[64][8]`.
    - `coef_scale_fp16`, `coef_usm_fp16` as packed `uint16_t[64][8]`.

- **Dependencies**
  - Standard C++ headers only: `<algorithm>`, `<cmath>`, `<cstdint>`.
  - No direct GPU API calls; this is data preparation consumed by shader dispatch code.

- **Integration role**
  - CPU-side “contract” between app and NIS shaders.
  - Supplies constants and coefficient assets that `NIS_Main.*` / `NIS_Scaler.h` consume via bound CBV/UBO + textures.

- **Risks**
  - Struct layout mismatch between C++ and shader constant buffer causes subtle artifacts.
  - Scale constraints reject extreme factors; callers must handle `false` return.
  - Wrong HDR mode selection materially changes sharpening behavior.
  - Using wrong coefficient format (fp32 vs fp16 path) can degrade quality.

- **Study notes**
  - Verify binary layout and alignment against GLSL/HLSL buffer packing in your backend.
  - Track where coef arrays are uploaded to `coef_scaler`/`coef_usm` textures.
  - Treat `NISOptimizer` as heuristic defaults; profile per GPU/driver.

---

## FILE: `sources/gaming/gamescope/src/shaders/NVIDIAImageScaling/NIS/NIS_Main.glsl`

- **Purpose**
  - Vulkan-style GLSL compute entrypoint wiring NIS constants/resources to `NVScaler` or `NVSharpen`.

- **Important symbols/config**
  - Requires `GL_EXT_shader_16bit_storage` and `GL_EXT_shader_explicit_arithmetic_types`.
  - `NIS_SCALER` compile-time switch selects scaler vs sharpen path.
  - Uniform block mirrors `NISConfig` field order.
  - Bindings:
    - `0`: constants
    - `1`: linear clamp sampler
    - `2`: input texture
    - `3`: output image
    - `4/5` (scaler mode): coefficient textures
  - Includes `NIS_Scaler.h` and dispatches via `NVScaler(...)` or `NVSharpen(...)`.
  - `local_size_x = NIS_THREAD_GROUP_SIZE`.

- **Dependencies**
  - Depends entirely on macros/functions/types provided by `NIS_Scaler.h`.
  - Requires descriptor set layout compatibility with host code.

- **Integration role**
  - Thin adapter layer for Vulkan GLSL pipeline creation and descriptor binding.

- **Risks**
  - Any binding/order mismatch with host descriptors breaks output silently.
  - Extension requirements may reduce portability on constrained drivers.
  - Thread-group size must match pipeline specialization/compile-time defines.

- **Study notes**
  - Validate descriptor set `set=0` binding map against engine pipeline layout.
  - Confirm shader compile flags define `NIS_SCALER`/precision options as intended.

---

## FILE: `sources/gaming/gamescope/src/shaders/NVIDIAImageScaling/NIS/NIS_Main.hlsl`

- **Purpose**
  - HLSL compute entrypoint equivalent to `NIS_Main.glsl`, supporting DXC Vulkan attributes and classic register syntax.

- **Important symbols/config**
  - `NIS_DXC` toggles Vulkan attributes (`[[vk::binding]]`, `[[vk::push_constant]]` macros).
  - `NIS_SCALER` chooses scaler vs sharpen.
  - Constant buffer layout matches `NISConfig`.
  - Resource bindings/registers:
    - `b0`: constants
    - `s0`: sampler
    - `t0` (or NV12 split `t0/t3`): input
    - `u0`: output
    - `t1/t2`: scaler coefficients
  - Includes `NIS_Scaler.h`, entrypoint calls `NVScaler` or `NVSharpen`.
  - `[numthreads(NIS_THREAD_GROUP_SIZE,1,1)]`.

- **Dependencies**
  - Requires `NIS_Scaler.h` implementation and consistent macro definitions (`NIS_NV12_SUPPORT`, precision mode, etc.).

- **Integration role**
  - DirectX/Vulkan-HLSL integration shim; same algorithm core as GLSL path.

- **Risks**
  - NV12 path uses separate Y/UV textures with specific register expectations.
  - Cross-compiler differences (`FXC` vs `DXC`) can affect type/precision behavior.
  - Register collisions if integrated into larger shader packs without remapping.

- **Study notes**
  - Audit compile matrix: DXC+Vulkan, DXC+DX12, legacy HLSL targets.
  - Keep CB field order locked with C++ and GLSL variants.

---

## FILE: `sources/gaming/gamescope/src/shaders/NVIDIAImageScaling/NIS/NIS_Scaler.h`

- **Purpose**
  - Core NIS algorithm implementation shared across HLSL/GLSL.
  - Contains both full **NVScaler** (upscale + adaptive sharpening) and **NVSharpen** (sharpen-only) compute paths.

- **Important symbols/config**
  - Major compile-time controls:
    - `NIS_SCALER`, `NIS_HDR_MODE`, `NIS_VIEWPORT_SUPPORT`, `NIS_NV12_SUPPORT`, `NIS_USE_HALF_PRECISION`, `NIS_CLAMP_OUTPUT`, `NIS_TEXTURE_GATHER`.
    - Workgroup geometry: `NIS_BLOCK_WIDTH`, `NIS_BLOCK_HEIGHT`, `NIS_THREAD_GROUP_SIZE`.
  - Cross-language abstraction macros map types, sampling, stores, barriers, unroll pragmas.
  - Luma handling:
    - `getY(...)` adapts to SDR/PQ/Linear HDR.
    - HDR linear path uses compression/scaling correction.
  - Edge-aware logic:
    - `GetEdgeMap`, `GetInterpEdgeMap` detect/weight dominant directions (0/45/90/135).
  - Scaler path highlights:
    - Shared-memory tiling for luma, edge map, and filter banks.
    - `FilterNormal` + `AddDirFilters` + `EvalPoly6` blend isotropic and directional responses.
    - Uses coefficient textures loaded into shared memory.
  - Sharpen-only path highlights:
    - 5x5 local support, directional USM (`GetDirUSM`) and ringing limiter (`CalcLTIFast`/`EvalUSM`).

- **Dependencies**
  - Expects constants/resources declared by `NIS_Main.glsl` or `NIS_Main.hlsl`.
  - Depends on externally supplied coefficient textures for scaler mode.

- **Integration role**
  - This is the algorithm engine; `NIS_Main.*` are just wrappers.
  - Encodes NVIDIA’s recommended post-process placement and color-space assumptions in comments and code paths.

- **Risks**
  - Heavy macro surface can create invalid combinations or silent behavior changes.
  - Shared-memory sizing and thread geometry are tightly coupled; wrong compile defines can break correctness/perf.
  - HDR mode mismatch with actual input transfer function leads to over/under sharpening.
  - NV12 and viewport branches add edge-condition complexity (bounds, coordinates, chroma handling).

- **Study notes**
  - Read in two passes: first compile-time macro matrix, then runtime kernels (`NVScaler`, `NVSharpen`).
  - Validate dispatch dimensions against chosen block/thread constants.
  - For debugging artifacts, inspect edge weights, phase indices, and HDR correction branch first.

