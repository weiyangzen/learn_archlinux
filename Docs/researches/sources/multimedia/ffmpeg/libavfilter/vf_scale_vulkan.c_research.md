# Research: sources/multimedia/ffmpeg/libavfilter/vf_scale_vulkan.c

Source group: `group-023523-37d8819c7a8e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/libavfilter/vf_scale.c`
- **Purpose**: Core CPU `scale` filter (libswscale-backed) plus legacy `scale2ref`; handles resize, pixel format conversion, SAR/color/chroma metadata propagation, and runtime expression updates.
- **Important symbols/config**:
  - `ScaleContext`: owns `SwsContext`, expression ASTs (`w_pexpr`, `h_pexpr`), dynamic vars (`var_values`), colorspace/range/primaries/transfer overrides, SAR/aspect flags.
  - Expression vars include `iw/ih/ow/oh`, frame vars `n/t`, reference vars `ref_*`, and legacy `main_*` aliases.
  - `eval` mode (`init` vs `frame`), `force_original_aspect_ratio`, `force_divisible_by`, `reset_sar`, `flags`, `param0/1`.
- **Dependencies**: `libswscale`, `libavutil/eval`, `scale_eval.h`, `FFFrameSync`.
- **Integration role**: Baseline software scaler in libavfilter; can add a dynamic `ref` input when expressions reference `ref_*`; powers both single-input and ref-driven workflows.
- **Risks/pitfalls**:
  - Complex expression validation path (self-reference, circularity, mode restrictions) is easy to misuse.
  - Reconfigures filter state when input/ref properties change; frequent dynamic changes can increase overhead.
  - Side-data stripping on size/color changes may surprise downstream consumers if not expected.
- **Study notes**: `config_props` + `scale_frame` are the main execution path; `check_exprs` and `scale_eval_dimensions` define most behavioral edge cases.

## `sources/multimedia/ffmpeg/libavfilter/vf_scale_cuda.c`
- **Purpose**: CUDA hardware-frame scaler/converter (`scale_cuda`) that dispatches PTX kernels.
- **Important symbols/config**:
  - `CUDAScaleContext`: CUDA module/functions/stream, format metadata, interpolation mode (`nearest/bilinear/bicubic/lanczos`), `param`, `passthrough`.
  - `supported_formats[]` maps FFmpeg pixel formats to kernel name suffixes (`planar8`, `semiplanar10`, `rgba`, etc.).
  - `cudascale_load_functions()` resolves kernel symbols like `Subsample_Bicubic_planar8_semiplanar8`.
- **Dependencies**: CUDA hwcontext, FFmpeg CUDA loader (`ff_cuda_load_module`), PTX blob (`ff_vf_scale_cuda_ptx_data`), `scale_eval`.
- **Integration role**: GPU path for CUDA frames (`FILTER_SINGLE_PIXFMT(AV_PIX_FMT_CUDA)`), handling resize + format conversion + crop-aware sampling.
- **Risks/pitfalls**:
  - Strict format whitelist; unsupported in/out combinations fail at runtime.
  - CUDA context push/pop correctness is critical; failures can cascade.
  - `passthrough` behavior changes allocation path and can hide conversion expectations.
- **Study notes**: Host-side orchestration is in `cudascale_config_props`/`scalecuda_resize`; all pixel math lives in `.cu`.

## `sources/multimedia/ffmpeg/libavfilter/vf_scale_cuda.cu`
- **Purpose**: CUDA kernel source implementing sampling + format conversion matrix for `scale_cuda`.
- **Important symbols/config**:
  - Conversion structs `Convert_<in>_<out>` encode per-format read/convert/write logic.
  - Sampling kernels: `Subsample_Nearest`, `Subsample_Bilinear`, `Subsample_Bicubic` (also reused for Lanczos coeffs).
  - Massive macro expansion emits exported kernels for format/interp combinations.
- **Dependencies**: `vf_scale_cuda.h`, CUDA texture objects, vector helpers (`vector_helpers.cuh`).
- **Integration role**: Compute backend selected by symbol name from `vf_scale_cuda.c`.
- **Risks/pitfalls**:
  - Macro-generated combinatorics are hard to audit; regressions can be format-specific.
  - Bit-depth/range conversion behavior (`mpeg_range`) is subtle and easy to misinterpret.
- **Study notes**: Read in three layers: conversion helpers -> sampling functions -> kernel export macros.

## `sources/multimedia/ffmpeg/libavfilter/vf_scale_cuda.h`
- **Purpose**: Shared ABI between CUDA host code and kernels.
- **Important symbols/config**:
  - `SCALE_CUDA_PARAM_DEFAULT`.
  - `CUDAScaleKernelParams` struct: source textures, destination pointers, geometry/crop, algo param, range flag.
- **Dependencies**: CUDA types (`cudaTextureObject_t`/`CUtexObject`, `CUdeviceptr`).
- **Integration role**: Contract for `cuLaunchKernel` argument layout.
- **Risks/pitfalls**: Any struct layout/type drift between C and CU compilation units breaks kernel execution.
- **Study notes**: Keep this file in sync with both caller (`call_resize_kernel`) and kernel signatures.

## `sources/multimedia/ffmpeg/libavfilter/vf_scale_d3d11.c`
- **Purpose**: Direct3D11 hardware scaler using `ID3D11VideoProcessor`.
- **Important symbols/config**:
  - `ScaleD3D11Context` stores D3D11 device/context/video-processor objects and output hwframe pool.
  - Options: `width`, `height`, `format` (practically NV12/P010 in processor config).
  - `scale_d3d11_configure_processor()` initializes processor lazily on first frame.
- **Dependencies**: D3D11VA hwcontext, COM video interfaces, `scale_eval`.
- **Integration role**: `scale_d3d11` filter for `AV_PIX_FMT_D3D11` pipelines.
- **Risks/pitfalls**:
  - Processor/output view lifecycle is per-frame sensitive; leaks/stale refs would be costly.
  - Runtime format support appears narrow (NV12/P010) despite generic option type.
- **Study notes**: Frame path is straightforward: create input/output views -> `VideoProcessorBlt` -> copy props -> forward.

## `sources/multimedia/ffmpeg/libavfilter/vf_scale_d3d12.c`
- **Purpose**: Direct3D12 hardware scaler using video process command lists.
- **Important symbols/config**:
  - `ScaleD3D12Context`: command queue/list/allocator, fence sync, processor capability state.
  - Helpers: `get_dxgi_colorspace`, `get_input_framerate`, processor feature probing via `CheckFeatureSupport`.
  - Supports NV12/P010 output mapping.
- **Dependencies**: D3D12VA hwcontext internals, D3D12 video APIs, `scale_eval`.
- **Integration role**: `scale_d3d12` filter for `AV_PIX_FMT_D3D12` graph segments.
- **Risks/pitfalls**:
  - Synchronization correctness (input fence waits, output fence signaling/refcounting) is critical.
  - Resource-state transitions assume `COMMON` before/after; upstream/downstream state expectations matter.
  - Format support is constrained.
- **Study notes**: Focus on `scale_d3d12_filter_frame` barrier+dispatch+fence flow; this is the core correctness path.

## `sources/multimedia/ffmpeg/libavfilter/vf_scale_npp.c`
- **Purpose**: CUDA/NPP-based scaler/format converter (`scale_npp`, `scale2ref_npp`), explicitly marked deprecated.
- **Important symbols/config**:
  - Multi-stage pipeline (`DEINTERLEAVE` -> `RESIZE` -> `INTERLEAVE`) with per-stage hwframe contexts.
  - Expression engine mirrors CPU scale (including `eval` mode and `scale2ref` vars).
  - `interp_algo` uses NPP interpolation enums; `format` option accepts `"same"` sentinel.
- **Dependencies**: NPP (`nppi*`), CUDA hwcontext, `scale_eval`.
- **Integration role**: Older NVIDIA path for CUDA frames, including NV12<->planar staging.
- **Risks/pitfalls**:
  - Limited format list (`YUV420P`, `YUVA420P`, `NV12`, `YUV444P`).
  - NPP API use in resize path is 8-bit C1R-centric; format-depth expansion is limited.
  - Deprecation implies long-term maintenance risk.
- **Study notes**: `init_processing_chain` explains when stages are enabled and when passthrough is possible.

## `sources/multimedia/ffmpeg/libavfilter/vf_scale_vaapi.c`
- **Purpose**: VAAPI VPP-based scaler (`scale_vaapi`) with optional color metadata conversion.
- **Important symbols/config**:
  - `ScaleVAAPIContext` embeds `VAAPIVPPContext` first (required layout pattern).
  - Options include size expressions, output format, VA scaling mode, color primaries/transfer/matrix/range/chroma location, SAR/aspect controls.
  - Uses `ff_vaapi_vpp_*` helpers for pipeline setup/rendering.
- **Dependencies**: VAAPI VPP framework (`vaapi_vpp.h`), `scale_eval`.
- **Integration role**: Hardware scaler for VAAPI surfaces with optional color-tag rewriting.
- **Risks/pitfalls**:
  - Behavior depends heavily on driver support for selected mode/format/metadata.
  - Pass-through shortcut triggers when no effective transform is requested.
- **Study notes**: `scale_vaapi_config_output` is the policy gate; `scale_vaapi_filter_frame` mainly feeds VAProc pipeline params.

## `sources/multimedia/ffmpeg/libavfilter/vf_scale_vt.c`
- **Purpose**: VideoToolbox hardware-frame scaler (`scale_vt`) via `VTPixelTransferSession`.
- **Important symbols/config**:
  - `ScaleVtContext` stores transfer session, dimension expressions, optional output color metadata mappings.
  - Sets `kVTScalingMode_CropSourceToCleanAperture`; converts FFmpeg crop fields to VT clean-aperture attachment.
- **Dependencies**: VideoToolbox/CoreFoundation, VT hwcontext mapping helpers, `scale_eval`.
- **Integration role**: Apple-platform HW scaling for `AV_PIX_FMT_VIDEOTOOLBOX`.
- **Risks/pitfalls**:
  - Correctness depends on clean-aperture coordinate conversion (center-relative offsets).
  - Color conversion support is limited by VT mapping availability.
- **Study notes**: Watch the crop metadata construction in `scale_vt_filter_frame`; that is the nontrivial part.

## `sources/multimedia/ffmpeg/libavfilter/vf_scale_vulkan.c`
- **Purpose**: Vulkan compute scaler (`scale_vulkan`) with optional RGB->YUV conversion and Bayer debayer path.
- **Important symbols/config**:
  - `ScaleVulkanContext` owns Vulkan exec pool/shader/sampler and push constants (`yuv_matrix`, crop rect).
  - GLSL snippets are composed at runtime for scaling and output layout (`NV12`, `YUV420P`, `YUV444P`).
  - Options: `scaler` (bilinear/nearest), `debayer`, output format, output range.
- **Dependencies**: FFmpeg Vulkan filter framework, SPIR-V compiler, optional swscale fallback, colorspace helpers.
- **Integration role**: Flexible HW scaler/converter for `AV_PIX_FMT_VULKAN`; can dispatch custom compute or fall back to swscale in constrained conversion cases.
- **Risks/pitfalls**:
  - Format-conversion support is intentionally narrow (RGB-like input to selected YUV outputs).
  - Debayer mode disallows scaling; format constraints are strict.
  - Runtime shader generation/compilation adds complexity and potential startup cost.
- **Study notes**: `scale_vulkan_config_output` captures capability policy; `init_filter` shows descriptor/push-constant architecture.

## `sources/multimedia/ffmpeg/libavfilter/vf_scdet.c`
- **Purpose**: CPU scene-change detector (`scdet`) using SAD-based frame difference, adding metadata and optional frame dropping.
- **Important symbols/config**:
  - `SCDetContext`: stores previous frame, SAD function pointer, `prev_mafd`, threshold, `sc_pass`.
  - Metadata keys: `lavfi.scd.mafd`, `lavfi.scd.score`, `lavfi.scd.time`.
  - Pixel format list includes common RGB/YUV 8/9/10/12-bit planar variants.
- **Dependencies**: `scene_sad.h` SAD dispatch (`ff_scene_sad_get_fn`), libavutil image/pixdesc/timestamp.
- **Integration role**: Lightweight analysis filter; can act as metadata annotator or scene-frame gate.
- **Risks/pitfalls**:
  - Uses only luma plane for planar YUV (`nb_planes=1`), so chroma-only changes are ignored.
  - Frame size mismatch resets continuity (no score from prev frame).
- **Study notes**: Score metric is `clip(min(mafd, |mafd-prev_mafd|),0,100)`; understand this before tuning thresholds.

## `sources/multimedia/ffmpeg/libavfilter/vf_scdet_vulkan.c`
- **Purpose**: Vulkan-accelerated scene-change detector mirroring `scdet` semantics with GPU SAD accumulation.
- **Important symbols/config**:
  - `SceneDetectVulkanContext`: Vulkan exec/shader state, pooled SAD buffer, `prev/cur` frame history, threshold/sc_pass.
  - `SceneDetectBuf` holds per-slice SAD totals (`SLICES=16`) written by compute shader.
  - Uses specialized SPIR-V blob `ff_scdet_comp_spv_*`.
- **Dependencies**: Vulkan filter framework, descriptor/buffer barriers, timestamp helpers.
- **Integration role**: HW-device variant of `scdet` for `AV_PIX_FMT_VULKAN`, preserving metadata behavior.
- **Risks/pitfalls**:
  - Synchronization/barrier correctness is essential for valid host-read SAD results.
  - Keeps cloned previous/current frames; lifecycle bugs would affect memory usage/correctness.
- **Study notes**: `evaluate()` reproduces CPU-style MAFD/score logic; shader path only changes where SAD is computed, not scoring semantics.

