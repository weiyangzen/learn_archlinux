# Research: sources/multimedia/ffmpeg/libavfilter/metal/vf_yadif_videotoolbox.metal

Source group: `group-023537-349818ca657e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/libavfilter/metal/utils.h`

**Purpose**
- Declares shared Metal utility APIs used by FFmpeg libavfilter Metal code.
- Works around an Apple SDK preprocessor gate so `CoreVideo` exposes Metal interop types/functions (`CVMetalTextureRef`, cache conversion APIs) on older min-target macros.

**Important symbols / configuration**
- Macro shim:
  - Temporarily forces `MAC_OS_X_VERSION_MIN_REQUIRED` to `101100` before including `CoreVideo/CoreVideo.h`.
  - Restores original value afterward via `ORIG_MAC_OS_X_VERSION_MIN_REQUIRED`.
- API declarations:
  - `ff_metal_compute_encoder_dispatch(...)`
  - `ff_metal_texture_from_pixbuf(...)`
- Availability annotations:
  - `API_AVAILABLE(macos(10.11), ios(8.0))`

**Dependencies**
- Apple frameworks: `Metal/Metal.h`, `CoreVideo/CoreVideo.h`, `AvailabilityMacros.h`.

**Integration role**
- Serves as the bridge header for Objective-C Metal helper implementations consumed by filter backends (e.g., VideoToolbox/Metal paths).

**Risks**
- Macro redefinition around SDK headers is fragile if include order changes.
- Assumes CoreVideo gating remains tied to min-version macro behavior noted in comment.

**Study notes**
- This file is mostly compatibility scaffolding + function declarations; behavior is in `utils.m`.

---

## `sources/multimedia/ffmpeg/libavfilter/metal/utils.m`

**Purpose**
- Implements two core helpers:
  - Compute kernel dispatch sizing/dispatch strategy.
  - CVPixelBuffer plane to `CVMetalTextureRef` conversion.

**Important symbols / configuration**
- `ff_metal_compute_encoder_dispatch(...)`:
  - Sets pipeline on encoder.
  - Derives threadgroup size from:
    - `pipeline.threadExecutionWidth`
    - `pipeline.maxTotalThreadsPerThreadgroup / w`
  - Uses `dispatchThreads` when runtime supports (`@available(macOS 10.15, iOS 13, tvOS 14.5)` and `supportsFamily:MTLGPUFamilyCommon3`).
  - Falls back to `dispatchThreadgroups` with ceil-div grid.
- `ff_metal_texture_from_pixbuf(...)`:
  - Calls `CVMetalTextureCacheCreateTextureFromImage(...)` using plane dimensions.
  - Logs FFmpeg error (`av_log(..., AV_LOG_ERROR, ...)`) and returns `NULL` on failure.

**Dependencies**
- FFmpeg logging: `libavutil/log.h`.
- Declared interface: `utils.h`.
- Apple APIs: Metal command encoding + CoreVideo texture cache.

**Integration role**
- Runtime utility layer for all Metal filter kernels; centralizes dispatch policy and pixel-buffer interop error handling.

**Risks**
- `h = maxTotalThreadsPerThreadgroup / w` assumes nonzero `w`; usually true for valid pipeline but worth guarding conceptually.
- Feature gating mixes compile-time macro (`MAC_OS_X_VERSION_10_15`) and runtime checks; older SDK builds may skip optimal path.
- Plane-based width/height calls assume planar format and valid `plane` index from caller.

**Study notes**
- Good place to inspect when debugging “kernel not running efficiently” or CVMetal texture creation failures.

---

## `sources/multimedia/ffmpeg/libavfilter/metal/vf_yadif_videotoolbox.metal`

**Purpose**
- Metal compute shader implementing YADIF deinterlacing for VideoToolbox/Metal filter path.

**Important symbols / configuration**
- Version shim:
  - For `__METAL_VERSION__ < 210`, defines `max3/min3`.
- `deintParams`:
  - `channels`, `parity`, `tff`, `is_second_field`, `skip_spatial_check`, `field_mode`.
  - In this file, active logic uses `channels`, `parity`, `is_second_field`, `skip_spatial_check`; `tff/field_mode` are present but unused here.
- Texture access:
  - `accesstype` aliased to `access::sample`.
  - `tex2D<T>` templates for sampled/read textures with scalar/`float2` specializations.
- Core YADIF math:
  - `spatial_predictor(...)`: directional spatial candidate scoring.
  - `temporal_predictor(...)`: temporal clamp with optional spatial check.
  - `yadif_compute_spatial`, `yadif_compute_temporal`, `yadif`.
- Kernel entry:
  - `kernel void deint(...)`
  - Bounds check.
  - Keeps primary field unchanged (`pos.y % 2 == params.parity`).
  - Interpolates missing field using 1-channel or 2-channel path.
  - Writes `pred.xyyy` to output.

**Dependencies**
- Metal standard headers: `metal_stdlib`, `metal_integer`, `metal_texture`.
- Expects host-side setup of textures/buffer bindings:
  - `dst` at texture 0, `prev/cur/next` at 1/2/3, params at buffer 4.

**Integration role**
- GPU-side implementation of deinterlace stage; paired with host Objective-C code that dispatches this kernel and prepares textures/params.

**Risks**
- Heavy neighbor sampling uses offsets up to ±3 in X and ±2 in Y; safe behavior near borders depends on sampler/read mode configured externally.
- `params` fields not used in this shader may indicate shared struct with other paths; mismatch risk if host and shader layouts diverge.
- Output write `pred.xyyy` implies channel packing assumptions for destination format.

**Study notes**
- For correctness issues, inspect parity handling and `is_second_field` branch first.
- For artifacts, compare effect of `skip_spatial_check` and edge sampling behavior.

