# Research: sources/multimedia/ffmpeg/libavfilter/vf_transpose_vulkan.c

Source group: `group-023526-ce3eecb9c188`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/libavfilter/vf_thumbnail_cuda.c`
- **Purpose:** CUDA implementation of `thumbnail` filter; picks one representative frame from each `n`-frame batch by comparing per-frame color histograms against batch average.
- **Key symbols/config:** `ThumbnailCudaContext`, `thumb_frame`, `HIST_SIZE`, option `n`; CUDA entry points `Thumbnail_uchar/_uchar2/_ushort/_ushort2` loaded from PTX.
- **Dependencies:** FFmpeg HW frame/CUDA internals (`hwcontext_cuda_internal.h`, `ff_cuda_load_module`), CUDA textures/kernels, `ff_filter_frame` scheduling.
- **Integration role:** Registered as `ff_vf_thumbnail_cuda` with `FILTER_SINGLE_PIXFMT(AV_PIX_FMT_CUDA)`; buffers input frames, emits one selected frame per batch and flushes one more on EOF.
- **Risks:** `thumbnail()` ignores return codes from `thumbnail_kernel()` calls; async D2H copy is used then host histogram scaling happens without explicit stream sync; `uninit` frame-free loop stops at first NULL `buf`, so later cached frames could leak in sparse states.
- **Study notes:** Selection metric is SSE to mean histogram (`frame_sum_square_err`); chroma bins for 4:2:0-like formats are multiplied by 4 to compensate subsampling.

## `sources/multimedia/ffmpeg/libavfilter/vf_thumbnail_cuda.cu`
- **Purpose:** CUDA kernels that build 256-bin (or split 2x256-bin) histograms from luma/chroma planes.
- **Key symbols:** `Thumbnail_uchar`, `Thumbnail_uchar2`, `Thumbnail_ushort`, `Thumbnail_ushort2`; all use `atomicAdd` into global histogram.
- **Dependencies:** Texture fetch (`tex2D`) and CUDA vector types (`uchar2`, `ushort2`).
- **Integration role:** Compiled to PTX, loaded by `vf_thumbnail_cuda.c`.
- **Risks:** Heavy `atomicAdd` contention on popular bins can throttle performance on large frames.
- **Study notes:** 16-bit inputs are quantized to 8-bit bins via `(value + 128) >> 8`.

## `sources/multimedia/ffmpeg/libavfilter/vf_tile.c`
- **Purpose:** Packs successive frames into a grid (contact sheet style).
- **Key symbols/config:** `TileContext`; options `layout`, `nb_frames`, `margin`, `padding`, `color`, `overlap`, `init_padding`.
- **Dependencies:** `FFDrawContext` for blank areas, rectangle copy/fill helpers, filter link fps/timebase propagation.
- **Integration role:** `ff_vf_tile` accumulates frames until tile is full, outputs composed frame, supports overlap by cloning previous output and shifting cells.
- **Risks:** Memory overhead for `prev_out_ref` when overlap enabled; behavior relies on careful bounds checks (present in `init`/`config_props`).
- **Study notes:** Output frame rate is scaled by `1/(nb_frames-overlap)`.

## `sources/multimedia/ffmpeg/libavfilter/vf_tiltandshift.c`
- **Purpose:** Creates a slit-scan-like effect by assembling each output frame from columns of successive input frames.
- **Key symbols/config:** `TiltandshiftContext`; options `tilt`, `start`, `end`, `hold`, `pad`; padding modes `TILT_NONE/FRAME/BLACK`.
- **Dependencies:** `AVFifo` for queued frames, `av_image_copy` for 1-column copies, `av_image_alloc` for black-column source.
- **Integration role:** `ff_vf_tiltandshift` buffers frames until enough columns exist, emits synthesized frame, drains/pads on EOF.
- **Risks:** Can retain many queued frames (`width - pad`) for wide video; black padding path depends on correct colorspace/range handling.
- **Study notes:** `tilt=0` copies column 0 from each source frame (static slit), `tilt=1` advances source column with destination column.

## `sources/multimedia/ffmpeg/libavfilter/vf_tinterlace.c`
- **Purpose:** Temporal interlacing toolkit (`tinterlace`) plus compatibility `interlace` wrapper.
- **Key symbols/config:** Modes `MODE_MERGE`, `DROP_*`, `PAD`, `INTERLEAVE_*`, `INTERLACEX2`, `MERGEX2`; flags `VLPF`, `CVLPF`, `EXACT_TB`, `BYPASS_IL`.
- **Dependencies:** Pixel-format descriptors, low-pass line functions (8/16-bit), CC FIFO (`ff_ccfifo_*`), optional x86 asm init.
- **Integration role:** Produces interlaced/field-combined outputs with mode-specific fps/timebase adjustments and interlace flags.
- **Risks:** Complex mode/timebase interactions are error-prone; low-pass flags silently cleared for unsupported modes; substantial behavior differences between `tinterlace` and `interlace` defaults.
- **Study notes:** `copy_picture_field()` is the core primitive; filtering is applied only when generating interlaced fields from progressive detail.

## `sources/multimedia/ffmpeg/libavfilter/vf_tmidequalizer.c`
- **Purpose:** Temporal Midway Equalization: temporally stabilizes contrast by mapping each frame histogram toward neighborhood histograms.
- **Key symbols/config:** `radius`, `sigma`, `planes`; ring buffer state (`frames`, `histogram`, `change`, `cur_frame`, `del_frame`).
- **Dependencies:** Per-plane histogram build (`compute_histogram8/16`), per-pixel remap (`apply_contrast_change8/16`), Gaussian-like temporal kernel.
- **Integration role:** Keeps a `2*radius+1` frame window, emits remapped center frame, pads head/tail by cloning edge frames.
- **Risks:** Very high memory cost at high bit depth/radius (hist arrays scale with `2^depth * nb_frames * planes`); startup/flush logic is complex and stateful.
- **Study notes:** Works on many planar YUV/GBR formats; disabled timeline mode returns cloned center frame without processing.

## `sources/multimedia/ffmpeg/libavfilter/vf_tonemap.c`
- **Purpose:** CPU float-domain tonemapping (HDR/scene-referred scaling) for GBR float formats.
- **Key symbols/config:** Algorithms `linear/gamma/clip/reinhard/hable/mobius`; options `param`, `desat`, `peak`.
- **Dependencies:** `ff_determine_signal_peak`, `ff_update_hdr_metadata`, luma coefficients from `libavutil/csp`.
- **Integration role:** `ff_vf_tonemap` is slice-threaded; processes `AV_PIX_FMT_GBRPF32`/`GBRAPF32`, preserves/generates alpha.
- **Risks:** Assumes linear light input (warns only); desaturation is disabled permanently in-context if colorspace metadata is missing once.
- **Study notes:** Tonemap is done via scaling by brightest channel to reduce clipping-induced hue shifts.

## `sources/multimedia/ffmpeg/libavfilter/vf_tonemap_opencl.c`
- **Purpose:** OpenCL HDR tonemap/color-conversion path (primarily P010 input to NV12/P010 output).
- **Key symbols/config:** `TonemapOpenCLContext`; options mirror CPU algorithms plus `transfer/matrix/primaries/range/format/threshold`.
- **Dependencies:** OpenCL runtime, generated kernel header + `ff_source_tonemap_cl` + `ff_source_colorspace_common_cl`, color-matrix helpers.
- **Integration role:** `ff_vf_tonemap_opencl` on `AV_PIX_FMT_OPENCL`; builds kernel once, runs per-frame with peak and util buffer for scene detection.
- **Risks:** Implementation is intentionally limited (asserted TRC/colorspace/primaries subsets, P010 input only); TODO notes one-frame delay in peak detection; fail paths call `clFinish` assuming queue exists.
- **Study notes:** Kernel compile-time macros encode transfer/primaries transforms and selected tonemap function.

## `sources/multimedia/ffmpeg/libavfilter/vf_tonemap_vaapi.c`
- **Purpose:** VAAPI VPP HDR tone-mapping using driver HDR pipeline and HDR10 metadata.
- **Key symbols/config:** `HDRVAAPIContext`; options `format`, `matrix`, `primaries`, `transfer`, `display`, `light`.
- **Dependencies:** VAAPI VPP framework, HDR side data (`MASTERING_DISPLAY_METADATA`, `CONTENT_LIGHT_LEVEL`), VA HDR caps/buffers.
- **Integration role:** `ff_vf_tonemap_vaapi` configures VAProc HDR filter, updates parameter buffer per frame, and optionally writes output HDR side data (HDR-to-HDR case).
- **Risks:** Requires mastering display metadata on input; missing metadata causes hard error; behavior depends strongly on driver capability flags (`HDR_TO_SDR`/`HDR_TO_HDR`).
- **Study notes:** Defaults to BT.709 signaling for HDR→SDR unless overridden; output format defaults to NV12 (SDR) or P010 (HDR).

## `sources/multimedia/ffmpeg/libavfilter/vf_tpad.c`
- **Purpose:** Temporal padding filter: add/clone frames at start and/or end.
- **Key symbols/config:** options `start/stop`, `start_mode/stop_mode` (`add` vs `clone`), `start_duration/stop_duration`, `color`.
- **Dependencies:** Activation API (`activate`), draw utils for solid-color frame generation, frame-rate based duration math.
- **Integration role:** `ff_vf_tpad` offsets PTS by inserted start padding, then appends end padding after input EOF.
- **Risks:** Duration-to-frame conversion depends on valid input frame rate; indefinite `stop=-1` with add/clone can generate unbounded tail by design.
- **Study notes:** Uses cached first/last frame for clone modes; color path restricts formats to draw-supported pixel formats only when needed.

## `sources/multimedia/ffmpeg/libavfilter/vf_transpose.c`
- **Purpose:** Software transpose/rotate for CPU frames.
- **Key symbols/config:** `dir` and `passthrough`; per-pixel-size transpose vtables (`8/16/24/32/48/64-bit blocks`), optional x86 overrides.
- **Dependencies:** `transpose.h` enums, slice threading (`ff_filter_execute`), pixdesc/pixstep utilities.
- **Integration role:** `ff_vf_transpose` swaps dimensions/SAR when needed and applies blockwise transpose per plane.
- **Risks:** Only formats with equal chroma subsampling axes are accepted; legacy `dir>3` compatibility path is deprecated behavior.
- **Study notes:** Uses 8x8 kernels plus remainder blocks for cache-friendly processing.

## `sources/multimedia/ffmpeg/libavfilter/vf_transpose_cuda.c`
- **Purpose:** CUDA transpose/rotate/flip implementation for hardware CUDA frames.
- **Key symbols/config:** `TransposeCUDAContext`; kernels `Transpose_Cuda_{uchar,ushort,uchar2,ushort2,uchar4}`; options include `reversal/hflip/vflip`.
- **Dependencies:** CUDA module loading (`ff_vf_transpose_cuda_ptx_data`), texture sampling, HW frame context reallocation for output size.
- **Integration role:** `ff_vf_transpose_cuda` handles supported SW formats in CUDA surfaces, preserves passthrough logic, outputs CUDA frames.
- **Risks:** Kernel launch and texture setup are complex around planar vs semi-planar UV; error propagation depends on CUDA async semantics.
- **Study notes:** Uses linear filtering specifically for 4:2:2 UV handling (`is_422_uv`) to avoid chroma artifacts during coordinate remap.

## `sources/multimedia/ffmpeg/libavfilter/vf_transpose_cuda.cu`
- **Purpose:** CUDA kernel code for coordinate-mapped transpose/flip operations.
- **Key symbols:** `map_input_ncoords`, templated `Transpose_Cuda<T, DST1, FACTOR>`, instantiated kernels for 1/2/4-channel 8/16-bit types.
- **Dependencies:** `vector_helpers.cuh` conversions (`from_floatN`, `saturate_rintf`), texture fetch path.
- **Integration role:** PTX backend for `vf_transpose_cuda.c`.
- **Risks:** Correctness hinges on `dir` enum mapping shared with C side; normalized-coordinate math must stay consistent with destination geometry.
- **Study notes:** `DST1` template supports dual-destination writes for split U/V planar paths in one launch.

## `sources/multimedia/ffmpeg/libavfilter/vf_transpose_npp.c`
- **Purpose:** Legacy NVIDIA NPP-based transpose/rotate path for CUDA frames.
- **Key symbols/config:** two-stage pipeline (`STAGE_ROTATE`, `STAGE_TRANSPOSE`), NPP direction enums, passthrough options.
- **Dependencies:** NPP (`nppiRotate_8u_C1R`, `nppiTranspose_8u_C1R`), CUDA frame contexts, VA-style staged frame buffers.
- **Integration role:** `ff_vf_transpose_npp` constructs needed stages depending on direction and executes them per frame.
- **Risks:** Explicitly deprecated in logs; format support is narrow (`YUV420P`, `YUV444P` only) and 8-bit C1 kernels limit flexibility.
- **Study notes:** Some directions are decomposed into rotate + transpose, not a single operation.

## `sources/multimedia/ffmpeg/libavfilter/vf_transpose_opencl.c`
- **Purpose:** OpenCL transpose for hardware OpenCL frames.
- **Key symbols/config:** `TransposeOpenCLContext`, `dir`, `passthrough`, OpenCL kernel `"transpose"`.
- **Dependencies:** OpenCL filter framework (`ff_opencl_filter_*`), `ff_source_transpose_cl`, per-plane kernel dispatch.
- **Integration role:** `ff_vf_transpose_opencl` performs per-plane transposition and SAR inversion on non-passthrough paths.
- **Risks:** Rejects formats where `log2_chroma_w != log2_chroma_h` (e.g., many 4:2:2); fail path calls `clFinish` even if queue may be uninitialized.
- **Study notes:** Kernel work size is derived from output image per plane; no explicit local work size is set.

## `sources/multimedia/ffmpeg/libavfilter/vf_transpose_vaapi.c`
- **Purpose:** VAAPI VPP transpose/rotate/flip using pipeline rotation/mirror states.
- **Key symbols/config:** `TransposeVAAPIContext`; maps `dir` to `VA_ROTATION_*` and `VA_MIRROR_*`; passthrough support.
- **Dependencies:** VAAPI VPP caps query, render path (`ff_vaapi_vpp_render_picture`), `transpose.h` enums.
- **Integration role:** `ff_vf_transpose_vaapi` configures hardware pipeline and applies transform per frame on VA surfaces.
- **Risks:** Strong dependence on driver support flags; invalid `va_context` early return path does not free input frame.
- **Study notes:** Only 90°/270° modes swap output dimensions in config.

## `sources/multimedia/ffmpeg/libavfilter/vf_transpose_vt.c`
- **Purpose:** VideoToolbox hardware transpose/flip via `VTPixelRotationSession`.
- **Key symbols/config:** `TransposeVtContext`, session properties for rotation and vertical/horizontal flip, passthrough logic.
- **Dependencies:** VideoToolbox APIs, `AV_PIX_FMT_VIDEOTOOLBOX` hwframes handling/recreation.
- **Integration role:** `ff_vf_transpose_vt` rotates CVPixelBuffers on Apple platforms, recreating output hwframes context when width/height swap is needed.
- **Risks:** Metadata/SAR handling is less explicit than CPU/OpenCL variants; behavior depends on VT property support and session state.
- **Study notes:** Direction mapping includes `reversal`, `hflip`, `vflip` in addition to classic transpose rotations.

## `sources/multimedia/ffmpeg/libavfilter/vf_transpose_vulkan.c`
- **Purpose:** Vulkan compute-shader transpose path for Vulkan frames.
- **Key symbols/config:** `TransposeVulkanContext`, shader module `ff_transpose_comp_spv`, runtime `dir` push-constant, passthrough.
- **Dependencies:** FFmpeg Vulkan filter framework (`ff_vk_*`), compute queue family, descriptor-set image bindings.
- **Integration role:** `ff_vf_transpose_vulkan` allocates output Vulkan frame and runs compute shader via exec pool.
- **Risks:** Output dimensions are always swapped in config (may be incorrect for non-90° transforms if those dirs are used); SAR handling in `filter_frame` appears inconsistent with other transpose filters.
- **Study notes:** `dir` is runtime-settable (`AV_OPT_FLAG_RUNTIME_PARAM`) because shader consumes it as push constant.

