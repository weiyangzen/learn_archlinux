# Research: sources/multimedia/ffmpeg/libavfilter/vf_xfade_opencl.c

Source group: `group-023530-ea4c610c6f40`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/libavfilter/vf_xfade.c`
- **Purpose**: CPU implementation of `xfade`; blends two same-size/same-rate video inputs with many transition styles (plus expression-based custom mode).
- **Important symbols/config**
  - `XFadeContext`: transition type, `duration/offset`, timing state (`start_pts`, `duration_pts`, `inputs_offset_pts`, `pts`), plane/depth info, function pointer `transitionf`, optional parsed `AVExpr *e`.
  - `xfade_options`: very large transition enum surface, `duration`, `offset`, `expr` (custom).
  - `pix_fmts`: planar YUV/GBR/GRAY families incl. 8–16-bit variants.
  - Transition macros (`FADE_TRANSITION`, `WIPE*`, `SLIDE*`, etc.) generate 8-bit and 16-bit kernels.
- **Dependencies**
  - Core libavfilter scheduling APIs (`activate`, inlink/outlink consume/request/status).
  - `libavutil/eval` for custom expression transitions.
  - Slice threading via `ff_filter_execute`.
- **Integration role**
  - Software fallback/primary implementation; strict input compatibility checks (size, time base, CFR, frame rate).
  - Handles pre-transition passthrough, active crossfade, and post-transition forwarding of second stream with PTS offset normalization.
- **Risks**
  - Huge macro-generated surface increases maintenance and consistency risk across transitions/bit-depth paths.
  - Custom expr path is powerful but expensive (per-pixel `av_expr_eval`).
  - Progress convention is inverted (`1 -> first input`, `0 -> second`) relative to some other implementations; backend parity needs care.
- **Study notes**
  - Read `config_output()` + `xfade_activate()` first; they define all timing and state-machine behavior.
  - `forward_frame()` is key for post-transition timestamp continuity.

### `sources/multimedia/ffmpeg/libavfilter/vf_xfade_opencl.c`
- **Purpose**: GPU/OpenCL version of `xfade` with a smaller transition set and optional user-provided OpenCL kernel (`source` + `kernel`).
- **Important symbols/config**
  - `XFadeOpenCLContext`: OpenCL program/kernel/queue handles, transition/timing state, dual-input EOF and switching flags (`xfade_is_over`, `need_second`, `eof[]`).
  - Options: transition enum (custom + 9 built-ins), `duration`, `offset`, custom kernel source/name.
  - `xfade_opencl_load()`: program load + kernel selection.
- **Dependencies**
  - `opencl.h/opencl_source.h`, FFmpeg OpenCL helper APIs (`ff_opencl_filter_*`), `AV_PIX_FMT_OPENCL` hardware frames.
- **Integration role**
  - Hardware-frame-aware filter (`FF_FILTER_FLAG_HWFRAME_AWARE`) for OpenCL pipelines.
  - Similar stream-state behavior to CPU path: passthrough before transition, blending window, then forwarding second stream.
- **Risks**
  - Uses deprecated-style `clCreateCommandQueue` API path; portability/driver behavior may vary.
  - Custom transition mode relies on external kernel ABI matching expected args/order.
  - Timing/progress mapping differs in expression form from CPU/Vulkan; cross-backend semantic drift is a regression risk.
- **Study notes**
  - Validate kernel argument order in `xfade_frame()` when adding/altering kernels.
  - Check `get_video_buffer()` optimization logic (`xfade_is_over || !need_second`) when debugging zero-copy behavior.

### `sources/multimedia/ffmpeg/libavfilter/vf_xfade_vulkan.c`
- **Purpose**: Vulkan compute implementation of `xfade` using precompiled SPIR-V shader (`ff_xfade_comp_spv_*`).
- **Important symbols/config**
  - `XFadeVulkanContext`: Vulkan execution pool/shader/sampler objects, timing/passthrough/status state.
  - `XFadeParameters { float progress; }` push constant to shader.
  - Transition options: subset (fade/wipe/slide/circle/dissolve/pixelize/corner wipes).
- **Dependencies**
  - FFmpeg Vulkan filter framework (`vulkan_filter.h`), descriptor/pipeline helpers, Vulkan HW frames (`AV_PIX_FMT_VULKAN`).
- **Integration role**
  - GPU backend parallel to CPU/OpenCL, sharing similar `activate()` state machine and timestamp-offset forwarding logic.
  - Initializes compute pipeline lazily on first blended frame.
- **Risks**
  - Feature parity is intentionally reduced vs CPU `xfade` (fewer transitions).
  - Shader specialization constants encode transition/plane count; shader and C enum ordering must stay aligned.
  - Progress direction differs from CPU formula (here elapsed/duration); correctness depends on shader-side convention.
- **Study notes**
  - Start with `init_vulkan()` to understand descriptor layout and specialization setup.
  - `forward_frame()` and `activate()` mirror CPU design; useful for cross-backend bug comparisons.

### `sources/multimedia/ffmpeg/libavfilter/vf_xmedian.c`
- **Purpose**: Implements both:
  - `xmedian`: per-pixel median across multiple synchronized input streams.
  - `tmedian`: per-pixel median across a temporal window of successive frames.
- **Important symbols/config**
  - `XMedianContext`: input/window sizing (`nb_inputs`, `radius`), percentile-based index, per-plane geometry/linesizes, frame buffers, framesync state.
  - Runtime options: `planes`, `percentile`; plus `inputs` (`xmedian`) or `radius` (`tmedian`).
  - `MEDIAN_SLICE` macro: 8/16-bit threaded median core with local `values[256]`.
- **Dependencies**
  - FFmpeg framesync for multi-input alignment (`xmedian` path).
  - libavutil qsort (`AV_QSORT`) and image utilities.
- **Integration role**
  - Same core median kernel reused for spatial multi-input and temporal rolling-window variants.
  - Dynamic input pad creation for `xmedian`.
- **Risks**
  - Computationally heavy: per-pixel sort of up to `nb_inputs`; scales poorly at high input counts.
  - Fixed `values[256]` assumes max inputs <= 255 (currently enforced by option bounds); future bound changes could overflow.
  - `tmedian` buffers and shifts full frame-pointer window each frame; memory/latency considerations for larger radii.
- **Study notes**
  - `update_index()` explains percentile behavior for odd/even window sizes.
  - `process_frame()` vs `tmedian_filter_frame()` cleanly shows framesync-based vs rolling-buffer modes.

### `sources/multimedia/ffmpeg/libavfilter/vf_xpsnr.c`
- **Purpose**: Computes perceptually weighted XPSNR between `main` and `reference`; writes per-frame metadata and optional stats file.
- **Important symbols/config**
  - `XPSNRContext`: component/depth geometry, rolling temporal buffers (`buf_org_m1/m2`), block metrics arrays (`sse_luma`, `weights`), accumulated stats.
  - Key routines: `calc_squared_error_and_weight()`, `get_wsse()`, `do_xpsnr()`, `get_avg_xpsnr()`.
  - Options: `stats_file` (`f` alias).
- **Dependencies**
  - `framesync` dual-input flow, `psnr` DSP (`ff_psnr_init`), `xpsnr` DSP hooks.
  - Metadata via `lavfi.xpsnr.xpsnr.{y/u/v|r/g/b}` keys.
- **Integration role**
  - Metadata-only analysis filter (`AVFILTER_FLAG_METADATA_ONLY`) for quality evaluation workflows.
  - Logs aggregate component averages at uninit.
- **Risks**
  - Heavy CPU/memory path, especially 8-bit mode (per-frame conversion to int16 planar buffers).
  - Block-based weighting logic is complex; edge/boundary and frame-rate branching paths are error-prone.
  - In shown code, one branch calls `highds(...)` without assigning return to `sa_act`; likely fragile/bug-prone hotspot to verify.
- **Study notes**
  - Read `get_wsse()` end-to-end; it is the algorithmic center (block sizing, luma weighting, chroma weighting reuse).
  - Timebase mismatch only warns, so consumers should ensure aligned inputs for trustworthy metrics.

### `sources/multimedia/ffmpeg/libavfilter/vf_yadif.c`
- **Purpose**: Classic YADIF deinterlacer filter; reconstructs missing lines using spatial/temporal checks.
- **Important symbols/config**
  - Core macros `FILTER` and `CHECK` implement predictor search and temporal clamping.
  - 8-bit and 16-bit paths (`filter_line_c`/`filter_line_c_16bit`) plus dedicated edge-safe functions.
  - `filter_slice()` does per-plane/per-slice threaded processing with parity/TFF handling.
- **Dependencies**
  - Shared YADIF framework in `yadif.h` (`ff_yadif_*` control flow, options, request/filter frame helpers).
  - Optional x86 asm init (`ff_yadif_init_x86`).
- **Integration role**
  - Software deinterlacing stage with slice threading and broad planar YUV/GBR support.
  - Uses common yadif output-config logic, then wires per-depth filter function pointers.
- **Risks**
  - Macro-dense implementation is hard to reason about and modify safely.
  - Border handling is subtle; correctness depends on splitting “interior fast path” vs edge-safe path to avoid invalid reads.
  - Mode/parity interactions can be regression-prone when changing cadence logic.
- **Study notes**
  - Understand `filter_slice()` comments and edge math first; they explain why two filtering paths exist.
  - Compare with `ff_yadif_config_output_common` and shared yadif lifecycle in `yadif.h` for full control-flow context.

