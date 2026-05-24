# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/nvcodec/gstcudabasetransform.h

Source group: `group-024580-0da56b801e42`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/nvcodec/GstNvH264Enc.prs`

**Purpose**
- Preset profile file for `GstNvH264Enc`, defining a “YouTube recommended settings” encoding profile.

**Important symbols/config**
- `[_presets_]`: `version=0.10`, `element-name=GstNvH264Enc`.
- `[Profile YouTube]`:
  - Rate control and quality knobs: `rc-mode=vbr`, `cabac=true`, `bframes=2`, `tune=high-quality`.
  - Default `bitrate=2500` plus resolution/framerate-specific overrides (e.g., `3840x2160@48=60000`, `1920x1080=8000`).

**Dependencies**
- Consumed by GStreamer preset infrastructure for the nvcodec H.264 encoder element.

**Integration role**
- Provides user-facing sane defaults for common upload workflows; avoids manual bitrate tuning for standard output sizes.

**Risks**
- Static bitrate table can become outdated versus platform guidance and modern codecs.
- No explicit GOP/keyframe settings here; final stream compliance depends on element defaults elsewhere.

**Study notes**
- Check where `.prs` profiles are loaded/applied in nvcodec elements and whether dynamic framerate matching logic exists for non-listed modes.

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/nvcodec/cuviddec.h`

**Purpose**
- NVIDIA NVDEC (CUVID) decode API header: enums, structs, and function prototypes for hardware decode and mapped output access.

**Important symbols/config**
- Core handles/types: `CUvideodecoder`, `CUvideoctxlock`.
- Capability/config structs: `CUVIDDECODECAPS`, `CUVIDDECODECREATEINFO`, `CUVIDRECONFIGUREDECODERINFO`.
- Per-picture decode input: `CUVIDPICPARAMS` + codec-specific unions (`h264`, `hevc`, `vp9`, `av1`, etc.).
- Postprocess mapping: `CUVIDPROCPARAMS`.
- API entry points: `cuvidGetDecoderCaps`, `cuvidCreateDecoder`, `cuvidDecodePicture`, `cuvidMapVideoFrame{,64}`, `cuvidReconfigureDecoder`, ctx lock APIs.
- 32/64-bit pointer macro aliasing (`cuvidMapVideoFrame` -> `cuvidMapVideoFrame64` on 64-bit builds).

**Dependencies**
- CUDA driver headers/types (`cuda.h`, `CUstream`, `CUcontext`, `CUdeviceptr`).
- Consumer code must follow CUDA context/threading requirements.

**Integration role**
- Low-level contract used by nvcodec plugin decode path and any CUDA interop pipeline stages.

**Risks**
- ABI/packing sensitivity (bitfields, reserved fields, pointer-size aliases).
- Many “reserved must be zero” constraints; violations can fail on driver updates.
- Thread-safety depends on correct context-lock use in multi-threaded pipelines.

**Study notes**
- Verify which subset is actually used by current plugin code (especially AV1/HEVC fields and `cuvidGetDecodeStatus` support gating).

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/nvcodec/gstcudabasetransform.c`

**Purpose**
- Abstract base class (`GstBaseTransform`-derived) for CUDA-based video transforms.

**Important symbols/config**
- Property: `cuda-device-id` (`-1` auto-select).
- Lifecycle hooks: `start`, `stop`, `set_caps`, `query`, `before_transform`, `transform_meta`.
- Context/stream management:
  - `gst_cuda_ensure_element_context`, `gst_cuda_stream_new`.
  - Runtime context switch in `before_transform` if incoming CUDA memory context differs.
- Metadata policy:
  - Passes through video-only meta tags without deep transform.

**Dependencies**
- GStreamer core/base/video APIs and `gst/cuda` helper APIs.
- Subclasses expected to implement optional `set_info` virtual.

**Integration role**
- Shared foundation to reduce duplicated CUDA context/caps/stream handling in concrete elements.

**Risks**
- `gst_cuda_base_transform_get_unit_size()` computes `ret` but always returns `TRUE`; can mask caps parse failure.
- Dynamic context switching mid-stream can trigger reconfigure churn and subtle pool renegotiation behavior.

**Study notes**
- Audit subclasses for assumptions about stable `filter->context` and stream lifetime across `before_transform` updates.

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/nvcodec/gstcudabasetransform.h`

**Purpose**
- Public type declaration for `GstCudaBaseTransform`.

**Important symbols/config**
- `GstCudaBaseTransform` fields: `context`, `stream`, `in_info`, `out_info`, `device_id`.
- Class vfunc: `set_info(...)` for subclass-specific caps/info setup.
- Type/check macros and autoptr cleanup helper.

**Dependencies**
- `gstbase`, `gstvideo`, and `gstcuda` headers.

**Integration role**
- Defines ABI/API surface for plugin-internal/external subclassing.

**Risks**
- Struct fields are exposed; ABI-sensitive if changed across versions.

**Study notes**
- Confirm plugin API stability expectations (`gst_type_mark_as_plugin_api` is set in `.c`).

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/nvcodec/gstcudacompositor.cpp`

**Purpose**
- CUDA video compositor element (`cudacompositor`) built on `GstVideoAggregator`, with per-pad placement/scaling/alpha/blending.

**Important symbols/config**
- Pad properties: `xpos`, `ypos`, `width`, `height`, `alpha`, `operator` (`source`/`over`), `sizing-policy` (`none`/`keep-aspect-ratio`).
- Element properties: `cuda-device-id`, `ignore-inactive-pads`.
- Key flow:
  - Per-pad `prepare_frame` uploads non-CUDA buffers into CUDA pool fallback.
  - Per-pad converter (`GstCudaConverter`) configured with destination rectangle and blending.
  - `aggregate_frames` clears output background then composites each prepared pad.
- Negotiation/allocation:
  - CUDA-only caps templates with broad format list.
  - Custom `fixate_src_caps` chooses output size/fps from sink pads.
  - Allocation path enforces CUDA pool/context compatibility and stream propagation.

**Dependencies**
- `GstVideoAggregator`, `GstCudaContext/Stream/Memory`, `GstCudaConverter`, CUDA driver memset/stream calls.

**Integration role**
- Multi-input GPU compositor in nvcodec stack; central composition point before encode/display/download.

**Risks**
- Crop meta copy bug in upload path: `new_cmeta->width` assigned twice, `height` not assigned.
- Full `CuStreamSynchronize` at end of aggregate can limit throughput/overlap.
- Complex sizing/aspect logic + negative coordinates can produce edge clipping surprises.

**Study notes**
- Validate pad obscured checks and sizing-policy math with PAR edge cases and crop metadata.
- Benchmark impact of unconditional stream sync in real pipelines.

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/nvcodec/gstcudacompositor.h`

**Purpose**
- Type declarations for compositor element and its custom aggregator pad.

**Important symbols/config**
- `G_DECLARE_FINAL_TYPE` for:
  - `GstCudaCompositorPad` (`GstVideoAggregatorPad` subclass)
  - `GstCudaCompositor` (`GstVideoAggregator` subclass)

**Dependencies**
- GStreamer core/video/cuda headers.

**Integration role**
- Minimal public header exposing type system hooks used by plugin registration/introspection.

**Risks**
- Lightweight; most behavior is private in `.cpp`.

**Study notes**
- Pair with `.cpp` to understand per-pad properties exposed via child-proxy.

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/nvcodec/gstcudaconverter.cpp`

**Purpose**
- GPU frame converter/scaler/blender: format conversion, color-range/matrix conversion, crop/transform, optional alpha blend, CUDA kernel dispatch.

**Important symbols/config**
- Color math helpers:
  - `gst_cuda_color_range_adjust_matrix_unorm`
  - `gst_cuda_yuv_to_rgb_matrix_unorm`
  - `gst_cuda_rgb_to_yuv_matrix_unorm`
- Constant buffer (`ConstBuffer`) carries matrix, viewport, border, alpha/blend, transform coefficients.
- Kernel strategy:
  - Precompiled PTX if available (`NVCODEC_CUDA_PRECOMPILED`), else NVRTC compile to CUBIN/PTX with global caches (`g_cubin_table`, `g_ptx_table`).
- Format mapping table (`format_map`) maps `GstVideoFormat` to CUDA texture sampling layout.
- Fallback paths:
  - Unpack kernels for packed RGB formats.
  - Device copy into fallback CUDA memory when direct texture binding unavailable.
- Runtime properties drive conversion rectangle, source crop, orientation, border fill, alpha/blend.

**Dependencies**
- GStreamer CUDA internals/private NVRTC helpers, CUDA driver APIs (`CuModule*`, `CuLaunchKernel`, `CuMemcpy2DAsync`, stream sync), embedded `.cu` kernel sources.

**Integration role**
- Shared compute engine used by compositor (and likely other CUDA elements) to normalize many format/color/layout combinations.

**Risks**
- Property consistency bug: `PROP_ALPHA`/`PROP_BLEND` update const buffer but not `priv->alpha`/`priv->blend`; getters can return stale values.
- Border-color calculation loop appears suspicious (`border_rgba[i]` used inside `j` loop), though currently masked by zero border default.
- Runtime NVRTC/driver module load failures are critical path; cache/global state needs thread-safe correctness (lock exists, but error handling complexity is high).
- Potential performance penalties when fallback memory copies or forced stream syncs are triggered.

**Study notes**
- Trace when direct texture acquisition fails to estimate fallback frequency.
- Verify colorimetry behavior for primaries/transfer (explicit FIXME says not fully handled).

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/nvcodec/gstcudaconverter.h`

**Purpose**
- Public API/header for `GstCudaConverter` object.

**Important symbols/config**
- Constructor: `gst_cuda_converter_new(in_info, out_info, context, config)`.
- Main operation: `gst_cuda_converter_convert_frame(..., CUstream, gboolean *synchronized)`.
- Exposes `context` plus private pointer with padding for ABI growth.

**Dependencies**
- `gst/video` + `gst/cuda` types and CUDA stream handle type.

**Integration role**
- Reusable conversion primitive consumed by higher-level nvcodec elements (notably compositor).

**Risks**
- Public object with private internals: ABI stability relies on reserved padding and consistent behavior across versions.

**Study notes**
- Inspect call sites to understand expected `synchronized` semantics and whether callers rely on internal fallback-sync behavior.

