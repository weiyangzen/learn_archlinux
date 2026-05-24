# Research: sources/multimedia/ffmpeg/libavfilter/vf_nlmeans_vulkan.c

Source group: `group-023520-81a4ed3a1fc5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/libavfilter/vf_nlmeans_vulkan.c`
- **Purpose:** Vulkan compute implementation of NLMeans denoising (`nlmeans_vulkan`) for `AV_PIX_FMT_VULKAN` hardware frames.
- **Important symbols/config:**
  - `NLMeansVulkanContext`: owns Vulkan context, shaders, pools, offsets, options (`s/p/r/t` + per-component overrides).
  - Pipelines: `init_integral_pipeline`, `init_weights_pipeline`, `init_denoise_pipeline`.
  - Push constants: `IntegralPushData`, `WeightsPushData`, `DenoisePushData`.
  - Constants tied to shader ABI: `TYPE_ELEMS`, `TYPE_SIZE`, `WG_SIZE` (must match SPIR-V shaders).
- **Dependencies/integration role:** Uses FFmpeg Vulkan filter infrastructure (`vulkan_filter.h`, `ff_vk_*` helpers), external embedded SPIR-V blobs, and standard AVFilter lifecycle (`ff_vk_filter_init`, `nlmeans_vulkan_filter_frame`, uninit).
- **Risks/edge cases:**
  - ABI drift risk if C push-constant structs or constants diverge from shader definitions.
  - Heavy barrier choreography; subtle sync bugs possible across integral/weights/denoise passes.
  - Memory pressure scales with `t` and resolution (`integral`/`weights` pooled buffers).
  - Odd-size coercion for `r`/`p` is auto-fixed with warnings (user intent may be silently altered).
- **Study notes:** This is a multi-dispatch tiled pipeline: offsets are chunked by `TYPE_ELEMS`, each chunk does vertical+horizontal integral, then weight accumulation, then one denoise pass.

---

## `sources/multimedia/ffmpeg/libavfilter/vf_nnedi.c`
- **Purpose:** CPU NNEDI deinterlacer (`nnedi`) using pretrained weights file and per-pixel neural predictor.
- **Important symbols/config:**
  - `NNEDIContext`: runtime params (`field`, `deint`, `nsize`, `nns`, `qual`, `etype`, `pscrn`), buffers, model coefficients, function pointers.
  - Hard-coded model geometry arrays (`NNEDI_XDIM`, `NNEDI_YDIM`, `NNEDI_NNS`) and required weights blob size `NNEDI_WEIGHTS_SIZE`.
  - Core path: prescreen (`process_old/new`) -> predictor (`predictor`) -> optional interpolation fallback.
- **Dependencies/integration role:** Integrates as slice-threaded AVFilter over many planar/gray/YUV/GBR formats; uses `AVFloatDSPContext` for dot products and loads external `nnedi3_weights.bin`.
- **Risks/edge cases:**
  - Strict weights file size check: any mismatch hard-fails init.
  - Significant memory use: per-thread float buffers + all model variants preallocated.
  - Prescreen/predictor complexity makes correctness/perf sensitive to cache layout and alignment assumptions.
  - Runtime param changes can affect field order/deinterlace behavior; temporal output cadence changes when double-rate modes are enabled.
- **Study notes:** `config_output` halves time base and may double frame rate for both-fields modes; filter keeps previous frame and emits interpolated frames in pairs.

---

## `sources/multimedia/ffmpeg/libavfilter/vf_noise.c`
- **Purpose:** Adds configurable synthetic noise per component (`noise` filter), with uniform/gaussian, temporal/patterned, averaged modes.
- **Important symbols/config:**
  - AVOptions generated via `NOISE_PARAMS` for global/per-plane seed, strength, flags.
  - `init_noise`: precomputes noise table and shift history (`prev_shift`, `rand_shift`).
  - Fast per-line ops: `ff_line_noise_c`, `ff_line_noise_avg_c` (with x86 override hook).
- **Dependencies/integration role:** Planar byte-aligned formats only (`query_formats`), slice-threaded frame processing, in-place when writable.
- **Risks/edge cases:**
  - `NOISE_AVERAGED` + tall frames can disable effective slice parallelism (`slice_threading_impossible`).
  - Different flags strongly change output statistics; user expectations can drift from “film grain” to aggressive distortion.
  - Determinism depends on seeds and temporal mode.
- **Study notes:** Core design is table-driven (precomputed int8 noise + random shift per line) for speed rather than per-pixel RNG.

---

## `sources/multimedia/ffmpeg/libavfilter/vf_noise.h`
- **Purpose:** Shared definitions for `vf_noise.c` and arch-specific optimizations.
- **Important symbols/config:**
  - Limits: `MAX_NOISE`, `MAX_SHIFT`, `MAX_RES`.
  - Mode flags: `NOISE_UNIFORM`, `NOISE_TEMPORAL`, `NOISE_AVERAGED`, `NOISE_PATTERN`.
  - State structs: `FilterParams`, `NoiseContext`.
- **Dependencies/integration role:** Declares C fallback line kernels and `ff_noise_init_x86` hook.
- **Risks/edge cases:** Large fixed arrays in `FilterParams` (`prev_shift`, `rand_shift`) have memory footprint implications per component.
- **Study notes:** Header encodes algorithm assumptions (noise table + shifting windows), not just API signatures.

---

## `sources/multimedia/ffmpeg/libavfilter/vf_normalize.c`
- **Purpose:** RGB normalization/histogram stretching with temporal smoothing, channel linking control, and strength blending.
- **Important symbols/config:**
  - `NormalizeContext`: options (`blackpt`, `whitept`, `smoothing`, `independence`, `strength`), history buffers, LUTs.
  - Core flow in `normalize`: find per-channel min/max -> smooth via rolling history -> compute linked/independent ranges -> build LUT -> apply.
  - Multiple function variants for packed/planar and 8-bit/16-bit data.
- **Dependencies/integration role:** CPU AVFilter for RGB-family formats (packed and GBR planar, incl. high bit depth), runtime-command capable.
- **Risks/edge cases:**
  - Large `smoothing` increases history memory and response lag (intentional but easy to mis-tune).
  - Per-frame global min/max can react strongly to outliers; smoothing mitigates but doesn’t remove exposure pumping.
  - LUT rebuild every frame is compute cost even at low `strength`.
- **Study notes:** `independence` blends fully linked (hue-preserving) and per-channel normalization; this is the key color-behavior control.

---

## `sources/multimedia/ffmpeg/libavfilter/vf_null.c`
- **Purpose:** No-op passthrough video filter (`null`).
- **Important symbols/config:** `ff_vf_null` with metadata-only flag and default input/output pads.
- **Dependencies/integration role:** Useful graph placeholder, timing/graph-structure aid.
- **Risks/edge cases:** None meaningful; behavior is intentionally trivial.
- **Study notes:** Minimal reference implementation of a filter registration entry.

---

## `sources/multimedia/ffmpeg/libavfilter/vf_ocr.c`
- **Purpose:** OCR metadata extraction using Tesseract; writes recognized text/confidence into frame metadata.
- **Important symbols/config:**
  - `OCRContext`: `datapath`, `language`, whitelist/blacklist, `TessBaseAPI*`.
  - `init`: creates Tesseract instance and sets variables.
  - `filter_frame`: `TessBaseAPIRect` + `TessBaseAPIAllWordConfidences`; stores `lavfi.ocr.text` and `lavfi.ocr.confidence`.
- **Dependencies/integration role:** External dependency on `tesseract/capi.h`; metadata-only filter (does not alter pixels).
- **Risks/edge cases:**
  - Init fails hard on invalid datapath/language/vars.
  - Confidence list appended as space-separated fragments in dictionary key; downstream parsers must handle format.
  - OCR quality depends heavily on input quality/preprocessing but filter itself does none.
- **Study notes:** Works on gray and common YUV planar formats; processes luma plane bytes directly.

---

## `sources/multimedia/ffmpeg/libavfilter/vf_opencolorio.c`
- **Purpose:** Color transform filter (`ocio`) using OpenColorIO via C++ wrapper (`ocio_wrapper.hpp`), supporting config/display-view/file transforms.
- **Important symbols/config:**
  - `OCIOContext`: transform selection fields (`config/input/output/display/view/filetransform/inverse`), optional output format string, context params dict.
  - `init`: creates processor variant based on options.
  - `config_props`: finalizes processor with input/output pixel formats; special-case half-float input to float output.
- **Dependencies/integration role:** CPU threaded slice execution calling `ocio_apply` wrapper; negotiates selected RGB/GBR formats including float/half.
- **Risks/edge cases:**
  - Error path maps some failures to generic `AVERROR(EINVAL)`/`AVERROR_EXTERNAL`, reducing diagnosability.
  - In-place vs copied output depends on writability and format match.
  - Behavior depends on external OCIO config correctness and context parameters.
- **Study notes:** Newer code path with explicit processor finalization after format discovery; good place to inspect wrapper API contracts.

---

## `sources/multimedia/ffmpeg/libavfilter/vf_overlay.c`
- **Purpose:** Main software overlay compositor (`overlay`) with expression-driven positioning, many pixel formats, alpha mode handling, and slice threading.
- **Important symbols/config:**
  - `OverlayContext` from `vf_overlay.h`, plus `FFFrameSync` dual-input synchronization.
  - Expression system (`x`, `y`, `eval=init|frame`) via `av_expr`.
  - Extensive blending kernels via macros:
    - packed RGB path (`blend_slice_packed_rgb`)
    - planar YUV/RGB paths with 8/10-bit variants
    - alpha compositing helpers and straight/premultiplied combinations.
- **Dependencies/integration role:** Central CPU overlay implementation; format negotiation depends on selected `format` option and optional explicit `alpha` mode.
- **Risks/edge cases:**
  - Macro-heavy blend code is hard to audit and easy to regress for specific format/alpha combinations.
  - Alpha math differs between straight/premultiplied inputs; mis-specified alpha mode yields visible artifacts.
  - Position normalized to chroma subsampling grid; non-aligned expressions get truncated.
- **Study notes:** `init_slice_fn` chooses exact blend routine at runtime based on output format + alpha modes of both streams.

---

## `sources/multimedia/ffmpeg/libavfilter/vf_overlay.h`
- **Purpose:** Shared overlay declarations/state for software overlay implementation.
- **Important symbols/config:**
  - Enums: expression variable indices (`VAR_*`), output format selector (`OverlayFormat`).
  - `OverlayContext`: expression ASTs, framesync, pixel-step maps, format metadata, per-row/per-slice function pointers.
- **Dependencies/integration role:** Contract between overlay core and optional arch optimizations (`ff_overlay_init_x86`).
- **Risks/edge cases:** Function-pointer-based dispatch requires consistent initialization ordering in `.c`.
- **Study notes:** Captures all per-format/per-alpha runtime dispatch knobs in one struct.

---

## `sources/multimedia/ffmpeg/libavfilter/vf_overlay_cuda.c`
- **Purpose:** CUDA hardware overlay filter (`overlay_cuda`) for `AV_PIX_FMT_CUDA` frames, using a PTX kernel.
- **Important symbols/config:**
  - `OverlayCUDAContext`: CUDA module/function/stream, framesync, expression engine, input format tracking.
  - Supported SW formats constrained (`NV12`, `YUV420P`, `YUVA420P` overlay case).
  - `overlay_cuda_config_output`: validates hwframe contexts/formats, loads PTX, resolves kernel function.
- **Dependencies/integration role:** Integrates with CUDA hwcontext and FFmpeg framesync; blends directly in GPU memory and forwards same hwframe context.
- **Risks/edge cases:**
  - Minimal error checks on per-kernel calls in blend path (return values from helper not used).
  - Format support is narrow and main/overlay compatibility matrix is strict.
  - Uses pushed CUDA context around work; context lifecycle bugs can be costly.
- **Study notes:** Y position is not chroma-normalized, X is normalized for chroma by `normalize_xy(...,1)`; chroma planes adjust coordinates manually.

---

## `sources/multimedia/ffmpeg/libavfilter/vf_overlay_cuda.cu`
- **Purpose:** CUDA kernel implementation `Overlay_Cuda` used by `vf_overlay_cuda.c`.
- **Important symbols/config:**
  - Kernel blends one plane pixel-wise: `main = alpha*overlay + (1-alpha)*main`.
  - Optional external alpha plane via `overlay_alpha` and `alpha_adj_x/y`.
- **Dependencies/integration role:** Compiled to PTX and embedded/loaded by FFmpeg CUDA filter.
- **Risks/edge cases:**
  - Uses float blend then writes to `unsigned char`; precision/rounding is implicit.
  - Bounds checks assume caller passes coherent plane dimensions and offsets.
- **Study notes:** Kernel is intentionally simple; complexity (multi-plane dispatch and coordinate adaptation) lives in host-side C code.

---

## `sources/multimedia/ffmpeg/libavfilter/vf_overlay_opencl.c`
- **Purpose:** OpenCL hardware overlay (`overlay_opencl`) for `AV_PIX_FMT_OPENCL` frames.
- **Important symbols/config:**
  - `OverlayOpenCLContext`: OpenCL filter context, selected kernel, command queue, framesync, subsampling/alpha mode flags, integer positions.
  - `overlay_opencl_load`: inspects main/overlay formats to choose one of `overlay_no_alpha`, `overlay_internal_alpha`, `overlay_external_alpha`.
  - Per-plane enqueue in `overlay_opencl_blend` with subsampling-adjusted positions.
- **Dependencies/integration role:** Uses FFmpeg OpenCL helper layer (`opencl.h`, embedded source `ff_source_overlay_cl`) and framesync.
- **Risks/edge cases:**
  - Position options are integer-only (no expression engine).
  - Logs warning for subsampling misalignment but continues.
  - Relies on OpenCL resource creation at first frame; late init failures happen during processing.
- **Study notes:** Dynamic kernel selection depends on plane/component counts, not just pixel format name.

---

## `sources/multimedia/ffmpeg/libavfilter/vf_overlay_qsv.c`
- **Purpose:** Intel QSV VPP-based overlay compositor (`overlay_qsv`) with scaling/position expressions and global alpha.
- **Important symbols/config:**
  - `QSVOverlayContext`: wraps `QSVVPPContext`, `mfxExtVPPComposite`, framesync, expression vars/options (`x/y/w/h`, `alpha`).
  - `eval_expr`: parses/evaluates overlay geometry expressions repeatedly to resolve interdependencies.
  - `config_main_input`/`config_overlay_input`: fill `mfxVPPCompInputStream` descriptors.
- **Dependencies/integration role:** Hardware filter built on `qsvvpp.h`; supports software and QSV input formats but forbids mixing hw/sw across inputs.
- **Risks/edge cases:**
  - Expression parsing occurs at config time; invalid expressions hard-fail setup.
  - Device mismatch between two QSV hw inputs is rejected.
  - Output time base/frame rate are derived from main input and framesync; PTS is reassigned in callback.
- **Study notes:** Composition is delegated to Media SDK/oneVPL VPP; FFmpeg side mostly handles graph sync, parameter mapping, and frame routing.

