# Research: sources/multimedia/ffmpeg/libavfilter/vsrc_gfxcapture_shader.h

Source group: `group-023531-490355cc54e6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/libavfilter/vf_yadif_cuda.c`
- **Purpose:** CUDA-backed YADIF deinterlacing filter wrapper for `AV_PIX_FMT_CUDA` frames; manages FFmpeg filter lifecycle and kernel dispatch.
- **Important symbols/config:** `DeintCUDAContext`, `call_kernel()`, `filter()`, `config_input()/config_output()`, `ff_vf_yadif_cuda`; kernel choices via `cu_func_uchar/_uchar2/_ushort/_ushort2`; thread block config `BLOCKX=32`, `BLOCKY=16`; mode bit `yadif.mode & 2` toggles spatial check skip.
- **Dependencies:** FFmpeg YADIF core (`yadif.h`), CUDA driver API via `CudaFunctions`, embedded PTX (`ff_vf_yadif_cuda_ptx_*`), HW frame/device contexts.
- **Integration role:** Bridges generic YADIF frame triplet logic (`prev/cur/next`) to GPU execution, preserving HW frame flow and output HW context.
- **Risks:** Pixel format support is narrow (1/2-byte samples, 1/2 channels); context push/pop and module unload must stay balanced; kernel launch return in `filter()` is not explicitly checked per plane (error visibility mostly via logs/macros).
- **Study notes:** Track how `dst_pitch` is passed as pixels-per-channel while source pitch is bytes; verify kernel argument contract matches `.cu` side exactly.

## `sources/multimedia/ffmpeg/libavfilter/vf_yadif_cuda.cu`
- **Purpose:** Implements CUDA kernels for YADIF spatial+temporal interpolation.
- **Important symbols/config:** `spatial_predictor`, `temporal_predictor`, `yadif_single<T>`, `yadif_double<T>`, exported kernels `yadif_uchar/ushort/uchar2/ushort2`.
- **Dependencies:** CUDA texture fetch (`tex2D`) and texture objects created by C wrapper; parity/tff from host.
- **Integration role:** Computational core called from `vf_yadif_cuda.c` via named kernel entry points.
- **Risks:** Edge sampling relies on texture addressing behavior (out-of-range coordinates); arithmetic uses `int` intermediates (safe for 8/16-bit but worth validating for overflow assumptions).
- **Study notes:** `src_width/src_height` args are currently unused in device code; useful to confirm whether left for ABI consistency/future bounds logic.

## `sources/multimedia/ffmpeg/libavfilter/vf_yadif_videotoolbox.m`
- **Purpose:** Metal compute implementation of YADIF for `AV_PIX_FMT_VIDEOTOOLBOX`.
- **Important symbols/config:** `YADIFVTContext`, `mtlYadifParams`, `call_kernel()`, `do_init()/do_uninit()`, `do_config_input()/do_config_output()`, `ff_vf_yadif_videotoolbox`; availability guards and `YADIF_VT_CTX_SIZE` workaround.
- **Dependencies:** Metal (`MTLDevice`, pipeline, command queue), CoreVideo texture cache, FFmpeg VideoToolbox HW contexts, embedded metallib blob.
- **Integration role:** Parallel backend to CUDA YADIF for Apple platforms, sharing FFmpeg YADIF control path.
- **Risks:** Availability-sensitive struct sizing is fragile (mitigated by `static_assert`); synchronous `waitUntilCompleted` per dispatch may limit throughput; unsupported pixel layouts are hard-failed.
- **Study notes:** Parameter buffer includes `field_mode`/`is_second_field`; correlate with Metal shader to confirm semantic parity with CUDA backend.

## `sources/multimedia/ffmpeg/libavfilter/vf_yaepblur.c`
- **Purpose:** CPU edge-preserving blur using local-statistics estimator (summed-area-table accelerated).
- **Important symbols/config:** `YAEPContext`, SAT buffers `sat/square_sat`, thread funcs `pre_calculate_row_*`, `pre_calculate_col`, `filter_slice_*`; options `radius`, `planes`, `sigma`.
- **Dependencies:** FFmpeg threading (`ff_filter_execute`), pixel format descriptors, planar image utils.
- **Integration role:** Slice-threaded video filter supporting many planar YUV/GBR/GRAY formats (8–16 bit).
- **Risks:** `sat/square_sat` allocated once from input full width/height; per-plane reuse with smaller chroma planes is valid but easy to misunderstand; large `radius`/high-resolution can increase `uint64_t` accumulation pressure.
- **Study notes:** Formula blends source with local mean weighted by variance and `sigma`; inspect behavior when variance is near zero vs very high.

## `sources/multimedia/ffmpeg/libavfilter/vf_zoompan.c`
- **Purpose:** Generates zoom/pan animation by cropping+rescaling each source frame into multiple output frames.
- **Important symbols/config:** Expression vars (`var_names`), `ZPContext`, `output_single_frame()`, `activate()` state machine; options `z/x/y/d/s/fps`.
- **Dependencies:** Expression evaluator (`av_expr_*`), libswscale per-frame scaling.
- **Integration role:** Timing-aware transform filter expanding input frame count based on duration expression.
- **Risks:** Allocates and initializes `SwsContext` per output frame (performance cost); expression errors abort current input frame processing.
- **Study notes:** Chroma-aligned crop (`x/y` masked by subsampling); carries state across inputs via `prev_zoom`, `prev_nb_frames`, `x/y`.

## `sources/multimedia/ffmpeg/libavfilter/vf_zscale.c`
- **Purpose:** High-quality resize/colorspace/depth/chroma conversion via zimg with runtime-reconfigurable dimensions.
- **Important symbols/config:** `ZScaleContext`; conversion helpers (`convert_*`), `format_init()`, `graphs_build()`, `filter_slice()`, `process_command()`; extensive options (`w/h`, `dither`, `filter`, matrix/transfer/primaries/range/chroma in/out, `npl`, `agamma`, `param_a/b`).
- **Dependencies:** zimg API/graph builder, FFmpeg format negotiation, expression evaluation, slice threading.
- **Integration role:** Core advanced scaler/color pipeline in libavfilter, including HDR-oriented transfer/primaries handling.
- **Risks:** Graph rebuild logic is subtle (format/params diffs); per-thread graph/tmp buffers demand careful lifecycle; dynamic dimension expressions can fail or self-reference.
- **Study notes:** Supports no-op pass-through when nothing changes; manually fills alpha when converting from non-alpha to alpha outputs.

## `sources/multimedia/ffmpeg/libavfilter/video.c`
- **Purpose:** Shared video-buffer allocation helpers for filters.
- **Important symbols/config:** `ff_video_default_filterpad`, `ff_default_get_video_buffer2()`, `ff_default_get_video_buffer()`, `ff_get_video_buffer()`, `ff_null_get_video_buffer()`.
- **Dependencies:** frame pool (`framepool.h`), HW frames API (`av_hwframe_get_buffer`), link internals.
- **Integration role:** Central allocator path used by many filters for consistent frame properties and HW/SW handling.
- **Risks:** Correctness depends on link format/hw_frames_ctx coherence; custom pad allocators can override behavior.
- **Study notes:** `ff_default_get_video_buffer2` propagates SAR/colorspace/range/alpha to new SW frames.

## `sources/multimedia/ffmpeg/libavfilter/video.h`
- **Purpose:** Public/internal declarations for video filter helper APIs.
- **Important symbols/config:** declarations for buffer helpers; `ff_video_default_filterpad`; format helper prototypes `ff_fmt_is_regular_yuv`, `ff_fmt_is_forced_full_range`.
- **Dependencies:** `avfilter.h`, `filters.h`.
- **Integration role:** Common include for filters needing canonical buffer acquisition and pad defaults.
- **Risks:** None direct; API contract stability matters widely.
- **Study notes:** Minimal but foundational header for libavfilter video modules.

## `sources/multimedia/ffmpeg/libavfilter/vidstabutils.c`
- **Purpose:** Glue between FFmpeg and libvidstab for pixel-format mapping, memory hooks, and logging.
- **Important symbols/config:** `ff_vidstab_pix_fmts`, `ff_av2vs_pixfmt()`, `ff_vs_init()`, `vs2av_log()`.
- **Dependencies:** `libvidstab` global function pointers/constants, FFmpeg alloc/log APIs.
- **Integration role:** Shared utility layer for vidstab-based filters (transform detect/apply paths).
- **Risks:** Uses global mutable libvidstab hooks; ordering/thread-safety expectations depend on caller init discipline.
- **Study notes:** Unsupported pixel format returns `PF_NONE` and logs error through filter context.

## `sources/multimedia/ffmpeg/libavfilter/vidstabutils.h`
- **Purpose:** Declarations for vidstab utility functions and supported pixel-format list.
- **Important symbols/config:** `ff_vidstab_pix_fmts`, `ff_av2vs_pixfmt`, `ff_vs_init`.
- **Dependencies:** `vid.stab/libvidstab.h`, `avfilter.h`.
- **Integration role:** Contract header consumed by vidstab filter implementations.
- **Risks:** None direct.
- **Study notes:** Documentation comments clarify conversion/init intent.

## `sources/multimedia/ffmpeg/libavfilter/vmaf_motion.h`
- **Purpose:** Interface for VMAF motion feature computation helpers.
- **Important symbols/config:** `VMAFMotionDSPContext` function pointers (`sad`, `convolution_x/y`), `VMAFMotionData` state buffers and accumulators, `ff_vmafmotion_init/process/uninit`.
- **Dependencies:** AVFrame/video types; optional x86 init hook `ff_vmafmotion_init_x86`.
- **Integration role:** Reusable primitive for filters/metrics that need VMAF-style motion signal.
- **Risks:** Buffer/stride expectations are strict; misuse can corrupt motion stats.
- **Study notes:** Keeps running `motion_sum` and `nb_frames` for aggregate metric reporting.

## `sources/multimedia/ffmpeg/libavfilter/vsink_nullsink.c`
- **Purpose:** Terminal sink that discards all input frames.
- **Important symbols/config:** `filter_frame()` frees frame and returns success; filter `ff_vsink_nullsink`.
- **Dependencies:** Basic avfilter core only.
- **Integration role:** Utility sink for benchmarking/testing/filtergraph termination.
- **Risks:** Intentionally drops all data; easy misuse if added accidentally in production graph.
- **Study notes:** No outputs, single video input pad.

## `sources/multimedia/ffmpeg/libavfilter/vsrc_amf.c`
- **Purpose:** AMD AMF screen-capture video source (`vsrc_amf`) producing AMF surface frames (or host frames fallback path).
- **Important symbols/config:** `AMFGrabContext`; init/uninit, `amf_init_vsrc`, `amf_config_props`, `amf_capture_frame`; options: monitor index, framerate, duplication mode, capture mode.
- **Dependencies:** AMF SDK (`DisplayCapture`), FFmpeg AMF hwcontext, Windows timer precision APIs.
- **Integration role:** Hardware-accelerated screen source in filtergraph, HW-frame aware.
- **Risks:** COM/AMF object lifetime and error paths are complex; timer precision changes are process-global-ish on Windows; capture returns frequent `EAGAIN`/repeat states by design.
- **Study notes:** Supports derived AMF device from existing hw_device_ctx; wraps AMF surface pointer into `AVBuffer` with custom release callback.

## `sources/multimedia/ffmpeg/libavfilter/vsrc_cellauto.c`
- **Purpose:** Procedural video source generating 1D elementary cellular automaton evolution visualized as mono frames.
- **Important symbols/config:** `CellAutoContext`; pattern init from file/string/random; `evolve()`, `fill_picture()`, `request_frame()`; options include `rule`, `random_fill_ratio`, `seed`, `scroll`, `stitch`, `start_full`.
- **Dependencies:** FFmpeg file/map/random/LFG utilities; outputs `AV_PIX_FMT_MONOBLACK`.
- **Integration role:** Synthetic generator source for demos/tests/artistic pipelines.
- **Risks:** Width/pattern mismatch errors; stitched vs non-stitched boundary behavior materially changes output.
- **Study notes:** Frame content encodes each row as packed 1bpp bytes; `generation` drives scrolling semantics.

## `sources/multimedia/ffmpeg/libavfilter/vsrc_ddagrab.c`
- **Purpose:** Windows Desktop Duplication API capture source with D3D11 HW-frame output and optional mouse compositing.
- **Important symbols/config:** `DdagrabContext`; DXGI setup (`init_dxgi_dda`), probing (`probe_output_format`), hwframes init, frame loop (`ddagrab_request_frame`), pointer handling (`update_mouse_pointer`, `draw_mouse_pointer`); many options (`output_idx`, `framerate`, crop offsets, `output_fmt`, `allow_fallback`, `dup_frames`, etc.).
- **Dependencies:** D3D11/DXGI (incl optional `IDXGIOutput5`), FFmpeg D3D11 hwcontext, embedded shaders.
- **Integration role:** Main Windows GPU-native desktop source feeding D3D11 filtergraphs.
- **Risks:** Many COM resources and API edge cases; format changes at runtime treated as fatal output-changed; duplication timing and frame duplication policy can affect smoothness/latency.
- **Study notes:** Uses microsecond-based pacing (`TIMER_RES`), preserves last frame for duplication when timeout/no-present occurs.

## `sources/multimedia/ffmpeg/libavfilter/vsrc_ddagrab_shaders.h`
- **Purpose:** Embedded precompiled HLSL bytecode for mouse-pointer composition pass.
- **Important symbols/config:** `vertex_shader_bytes`, `pixel_shader_bytes`; commented source stub documents original shader logic.
- **Dependencies:** Consumed by `vsrc_ddagrab.c` D3D11 pipeline creation.
- **Integration role:** Avoids runtime shader compilation dependency.
- **Risks:** Bytecode/source drift risk if shader logic changes without regenerating blobs.
- **Study notes:** Vertex shader maps pixel-space quad to NDC; pixel shader samples pointer texture.

## `sources/multimedia/ffmpeg/libavfilter/vsrc_gfxcapture.c`
- **Purpose:** Front-facing filter registration/options for modern graphics capture source (`gfxcapture`), with logic implemented in companion C++ layer.
- **Important symbols/config:** option table covering window/monitor matching, crop/resize/scaling modes, cursor/border capture, output format; filter descriptor `ff_vsrc_gfxcapture`.
- **Dependencies:** `vsrc_gfxcapture.h` API (`ff_gfxcapture_init/uninit/config_props/activate`).
- **Integration role:** Config surface between FFmpeg CLI/filtergraph and backend capture engine.
- **Risks:** Behavior highly dependent on backend implementation not shown here; many mutually interacting options.
- **Study notes:** Exposes regex-based window selection and multiple resize policies (`crop`, `scale`, `scale_aspect`).

## `sources/multimedia/ffmpeg/libavfilter/vsrc_gfxcapture.h`
- **Purpose:** Shared C/C++ interface for gfxcapture backend.
- **Important symbols/config:** `GfxCaptureContext` fields; enums `GfxResizeMode`, `GfxScaleMode`, `GfxMonitorIdx`; function prototypes with `NOEXCEPT`.
- **Dependencies:** AVFilter/AVUtil types; opaque `GfxCaptureContextCpp`.
- **Integration role:** ABI boundary for C filter wrapper calling C++ implementation.
- **Risks:** Cross-language ABI expectations require strict struct/prototype stability.
- **Study notes:** Context includes both selector inputs (regex/handles) and rendering policy fields (scale/output/premult).

## `sources/multimedia/ffmpeg/libavfilter/vsrc_gfxcapture_shader.h`
- **Purpose:** Inline HLSL source for gfxcapture render/scaling/color-fix pipeline.
- **Important symbols/config:** `render_shader_src`; shaders `main_vs`, `main_ps`, `main_ps_bicubic`; helpers `texBicubic`, un/premultiply, linear→sRGB.
- **Dependencies:** Compiled/used by gfxcapture backend (not in this snippet).
- **Integration role:** Provides flexible scaling and alpha/color conversion in capture path.
- **Risks:** Shader precision/perf trade-offs (bicubic especially); alpha and sRGB conversion toggles (`to_unpremult`, `to_srgb`) must align with host-side flags.
- **Study notes:** Full-screen triangle VS approach minimizes vertex setup; bicubic path bypassed when source and destination sizes match.

