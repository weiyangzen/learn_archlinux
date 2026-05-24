# Research: sources/multimedia/ffmpeg/libavfilter/colorspacedsp_yuv2yuv_template.c

Source group: `group-023502-e6bf27f88b4d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/libavfilter/avfilter_internal.h`
- **Purpose:** Internal ABI for libavfilter core graph/link/filter state; explicitly not for individual filter implementations.
- **Key symbols/config:** `FilterLinkInternal` (frame pool/queue, status flags, init state), `FFFilterContext` (`ready`, `execute`, command queue), `FFFilterGraph` (sink heap, threading hooks, global frame queues), helpers `ff_link_internal()`, `fffilterctx()`, `fffiltergraph()`.
- **Dependencies/integration:** Ties public `AVFilter*` structs to private extensions used by scheduler (`ff_filter_graph_run_once`), format negotiation, command processing, threading.
- **Risks/study notes:** Struct layout casting is fragile (public struct must remain first field); command/status/ready semantics are central for deadlock/debug analysis.

### `sources/multimedia/ffmpeg/libavfilter/avfiltergraph.c`
- **Purpose:** Core filtergraph lifecycle and execution: allocate/free graph, add/remove filters, validate/configure links, negotiate formats, schedule processing.
- **Key symbols/config:** `filtergraph_options` (`thread_type`, `threads`, `scale_sws_opts`, `aresample_swr_opts`, `max_buffered_frames`), heavy negotiation pipeline (`query_formats` → reduce/swap/pick), sink-link heap (`ff_avfilter_graph_update_heap`, `avfilter_graph_request_oldest`), command APIs.
- **Dependencies/integration:** Uses format-merging API (`formats.*`), buffersink/buffersrc behavior, internal filter activation API, per-link status/PTS tracking.
- **Risks/study notes:** Complex EAGAIN-driven negotiation loop and auto-inserted converters are major failure points; scheduling fairness and EOF handling depend on correct `ready`, `frame_wanted_out`, heap invariants.

### `sources/multimedia/ffmpeg/libavfilter/avfilterres.rc`
- **Purpose:** Windows DLL version/resource metadata for `libavfilter`.
- **Key symbols/config:** `VERSIONINFO`, `FILEVERSION/PRODUCTVERSION` from `LIBAVFILTER_VERSION_*`, filename suffix macros (`BUILDSUF`, `SLIBSUF`).
- **Dependencies/integration:** Build-time metadata wiring via `version.h`, `ffversion.h`, `config.h`; affects Windows binary properties only.
- **Risks/study notes:** Low runtime risk; ensure version macros stay aligned with release tooling.

### `sources/multimedia/ffmpeg/libavfilter/bbox.c`
- **Purpose:** Compute minimal bounding rectangle of pixels above threshold for 8-bit and 16-bit data.
- **Key symbols/config:** `BBOX` macro generates `bbox_8`/`bbox_16`; exported `ff_calculate_bounding_box`.
- **Dependencies/integration:** Shared utility likely used by detection/mask-style filters; requires caller-provided plane pointer/linesize/depth.
- **Risks/study notes:** O(w*h) edge scans can be hot on large frames; `bbox` unchanged when no hit (caller must handle prior contents).

### `sources/multimedia/ffmpeg/libavfilter/bbox.h`
- **Purpose:** Public internal header for bounding-box helper API.
- **Key symbols/config:** `FFBoundingBox`, `ff_calculate_bounding_box(...)` contract.
- **Dependencies/integration:** Included by filters/utilities needing thresholded region extents.
- **Risks/study notes:** API assumes single-plane scalar values; caller must pass correct `depth` and `linesize`.

### `sources/multimedia/ffmpeg/libavfilter/blend.h`
- **Purpose:** Shared definitions for blend filters/modes.
- **Key symbols/config:** `enum BlendMode` (large mode set), `FilterParams` (`mode`, `opacity`, optional expr, blend function ptr), `SliceParams` for threaded eval state.
- **Dependencies/integration:** Used by blend filter implementations and arch init (`ff_blend_init_x86`).
- **Risks/study notes:** Large enum/function dispatch matrix; expression path and per-slice state are error-prone under threading.

### `sources/multimedia/ffmpeg/libavfilter/blend_modes.c`
- **Purpose:** Depth-specialized per-pixel blend kernel implementations (macro-generated).
- **Key symbols/config:** `DEPTH`-conditioned numeric model (8/16/int, 32/float), mode kernels via `fn(...)`, helpers/macros for compositing math and clipping.
- **Dependencies/integration:** Included/instantiated by build system for multiple depths; consumed by blend filter dispatch table.
- **Risks/study notes:** Macro density is high; numeric behavior differs across integer/float paths (rounding, clipping, overflow assumptions).

### `sources/multimedia/ffmpeg/libavfilter/boxblur.c`
- **Purpose:** Parse/evaluate boxblur per-plane radius/power parameters from expressions and validate bounds.
- **Key symbols/config:** Variables for expression eval (`w,h,cw,ch,hsub,vsub`), `ff_boxblur_eval_filter_params`, fallback copy of luma params to chroma/alpha.
- **Dependencies/integration:** Uses `av_expr_parse_and_eval`, pixel format descriptor chroma subsampling data.
- **Risks/study notes:** Invalid expressions/radius constraints fail hard; parameter inheritance allocates strings (ownership/lifetime must be respected by caller).

### `sources/multimedia/ffmpeg/libavfilter/boxblur.h`
- **Purpose:** Shared boxblur parameter definitions/API.
- **Key symbols/config:** `FilterParam { radius, power, radius_expr }`, plane constants `Y/U/V/A`, evaluator declaration.
- **Dependencies/integration:** Consumed by actual blur filter implementation.
- **Risks/study notes:** `radius_expr` memory management is external to this API contract.

### `sources/multimedia/ffmpeg/libavfilter/bufferqueue.h`
- **Purpose:** Simple fixed-size frame ring queue utility (`FFBufQueue`), inline-only.
- **Key symbols/config:** `FF_BUFQUEUE_SIZE` (default 64), `ff_bufqueue_add/peek/get/discard_all`.
- **Dependencies/integration:** Used by filters needing lightweight local buffering.
- **Risks/study notes:** Not thread-safe; overflow drops oldest tail frame with warning (lossy by design).

### `sources/multimedia/ffmpeg/libavfilter/buffersink.c`
- **Purpose:** Implementation of terminal sink filters (`buffersink` video, `abuffersink` audio) and frame retrieval API behavior.
- **Key symbols/config:** `BufferSinkContext`, `av_buffersink_get_frame[_flags|_samples]`, `activate`, format-query funcs (`vsink_query_formats`, `asink_query_formats`), modern array options plus deprecated legacy options.
- **Dependencies/integration:** Pulls from inlink FIFO/status, cooperates with graph scheduler (`ff_filter_graph_run_once`), exports accessor APIs for negotiated properties.
- **Risks/study notes:** Peek vs consume semantics (`peeked_frame`) can confuse callers; mixing old/new option styles rejected; warning limit exponentially increases, useful for backpressure diagnosis.

### `sources/multimedia/ffmpeg/libavfilter/buffersink.h`
- **Purpose:** Public API docs/declarations for sink-side application extraction of filtered frames/samples.
- **Key symbols/config:** `AV_BUFFERSINK_FLAG_PEEK`, `AV_BUFFERSINK_FLAG_NO_REQUEST`, property accessors, `av_buffersink_set_frame_size`.
- **Dependencies/integration:** Application-facing side of `buffersink.c`.
- **Risks/study notes:** Header warns not to mix `get_samples` and `get_frame` on same sink; caller must uninit copied channel layout.

### `sources/multimedia/ffmpeg/libavfilter/buffersrc.c`
- **Purpose:** Implementation of source filters (`buffer`, `abuffer`) that inject application-provided frames into filtergraphs.
- **Key symbols/config:** `BufferSourceContext`, parameter API (`av_buffersrc_parameters_*`), add/write/close/status calls, strict format-change checks macros.
- **Dependencies/integration:** Pushes frames into graph via `ff_filter_frame`; optional immediate run via `AV_BUFFERSRC_FLAG_PUSH`; negotiates constrained output formats in `query_formats`.
- **Risks/study notes:** On-the-fly media property changes are mostly rejected (audio hard fail, video warning/risk); EOF and failed-request counters affect pipeline control logic.

### `sources/multimedia/ffmpeg/libavfilter/buffersrc.h`
- **Purpose:** Public API/docs for feeding frames into source filters.
- **Key symbols/config:** `AV_BUFFERSRC_FLAG_*`, `AVBufferSrcParameters`, frame add/write/close/status functions.
- **Dependencies/integration:** Consumer-facing contract for `buffersrc.c`.
- **Risks/study notes:** Ownership semantics differ between `write_frame` and `add_frame`; misuse causes leaks or unexpected frame mutation expectations.

### `sources/multimedia/ffmpeg/libavfilter/bwdifdsp.c`
- **Purpose:** Core C DSP kernels for BWDIF deinterlacing (8/16-bit) plus CPU-specific dispatch init.
- **Key symbols/config:** Coefficient tables (`coef_lf/hf/sp`), macro-built filters (`FILTER_INTRA/LINE/EDGE`), `ff_bwdif_init_filter_line`.
- **Dependencies/integration:** Used by bwdif filter runtime; optional x86/aarch64 overrides.
- **Risks/study notes:** Macroized math is hard to audit; temporal/spatial clipping logic is sensitive to off-by-one stride/ref offsets.

### `sources/multimedia/ffmpeg/libavfilter/bwdifdsp.h`
- **Purpose:** BWDIF DSP function table and exported C/arch entry points.
- **Key symbols/config:** `BWDIFDSPContext` function pointers including `filter_line3`, inline `ff_bwdif_filter_line3_c`.
- **Dependencies/integration:** Filter code selects kernels through this context.
- **Risks/study notes:** Correct `prefs/mrefs` stride conventions are critical; wrong bit-depth init gives invalid interpretation of buffers.

### `sources/multimedia/ffmpeg/libavfilter/ccfifo.c`
- **Purpose:** Closed-caption (CEA-608/708) rate-adaptation FIFO for A53 side data across frame-rate contexts.
- **Key symbols/config:** `ff_ccfifo_init/extract/inject`, framerate lookup table for expected tuple counts, dual FIFOs (`608` and `708`), passthrough fallback.
- **Dependencies/integration:** Works on `AV_FRAME_DATA_A53_CC` side data during filter processing.
- **Risks/study notes:** Unsupported framerates silently passthrough (with one-time warning); queue limits may drop data implicitly if producer/consumer rates diverge.

### `sources/multimedia/ffmpeg/libavfilter/ccfifo.h`
- **Purpose:** Header/API for CC FIFO utility.
- **Key symbols/config:** `CCFifo` state fields, `CC_BYTES_PER_ENTRY`, helpers (`ff_ccfifo_getoutputsize`, `ff_ccfifo_ccdetected`).
- **Dependencies/integration:** Shared by caption-aware filters.
- **Risks/study notes:** API expects tuple-aligned byte lengths; wrong sizes produce `EINVAL` in inject path.

### `sources/multimedia/ffmpeg/libavfilter/colorchannelmixer_template.c`
- **Purpose:** Depth-specialized slice kernels for colorchannelmixer in planar and packed RGBA variants.
- **Key symbols/config:** `DEPTH`-dependent `pixel/cpixel/ROUND`, per-pixel LUT or float matrix path, preserve-color workflow (`preserve_color`, `preservel`, `preserve_amount`).
- **Dependencies/integration:** Template included by filter implementation to emit 8/16/float variants and threaded slice funcs.
- **Risks/study notes:** Alpha handling toggles (`have_alpha`) and packed channel mapping (`rgba_map`) are common bug surfaces.

### `sources/multimedia/ffmpeg/libavfilter/colorspace.c`
- **Purpose:** Color science utilities: matrix math, RGB↔YUV/XYZ table builders, HDR peak metadata helpers.
- **Key symbols/config:** `ff_matrix_*`, `ff_fill_rgb2xyz_table`, `ff_fill_rgb2yuv_table`, `ff_determine_signal_peak`, `ff_update_hdr_metadata`, `REFERENCE_WHITE`.
- **Dependencies/integration:** Used by colorspace-related filters and HDR metadata-aware transforms.
- **Risks/study notes:** Assumes valid coefficient domains; fallback peak heuristics (PQ vs HLG default) are policy choices affecting tone mapping behavior.

### `sources/multimedia/ffmpeg/libavfilter/colorspace.h`
- **Purpose:** Declarations for colorspace utility functions/constants.
- **Key symbols/config:** Function prototypes and `REFERENCE_WHITE`.
- **Dependencies/integration:** Included across colorspace conversion filters.
- **Risks/study notes:** Minimal; correctness depends on callers using consistent coefficient/metadata semantics.

### `sources/multimedia/ffmpeg/libavfilter/colorspacedsp.c`
- **Purpose:** Instantiates and registers colorspace DSP kernels across bit-depth/chroma-subsampling combinations.
- **Key symbols/config:** Repeated inclusion of `colorspacedsp_template.c` with `BIT_DEPTH` and `SS_W/SS_H`; dispatch setup in `ff_colorspacedsp_init`; `multiply3x3_c`.
- **Dependencies/integration:** Backend for colorspace filter runtime; optional x86 overrides.
- **Risks/study notes:** Template instantiation matrix is easy to break during refactors; pointer table completeness is critical.

### `sources/multimedia/ffmpeg/libavfilter/colorspacedsp.h`
- **Purpose:** Function pointer API/types for YUV/RGB/YUV conversions and matrix multiply kernel dispatch.
- **Key symbols/config:** `yuv2rgb_fn`, `rgb2yuv_fn`, `rgb2yuv_fsb_fn`, `yuv2yuv_fn`, `ColorSpaceDSPContext`, `BitDepthIndex`, `ChromaSubsamplingIndex`.
- **Dependencies/integration:** Used by colorspace filters and arch init modules.
- **Risks/study notes:** Caller must select matching bit-depth/subsampling indexes; mismatch yields corrupted output.

### `sources/multimedia/ffmpeg/libavfilter/colorspacedsp_template.c`
- **Purpose:** Core templated implementations of YUV↔RGB, RGB→YUV (including Floyd–Steinberg dithering), and inclusion of YUV→YUV templates.
- **Key symbols/config:** `SS_W/SS_H`, `BIT_DEPTH`, generated fn naming macros, internal coefficient scaling/offset math.
- **Dependencies/integration:** Included multiple times by `colorspacedsp.c`.
- **Risks/study notes:** High arithmetic complexity; fixed-point shifts/rounding and error-diffusion scratch indexing are sensitive to boundary handling.

### `sources/multimedia/ffmpeg/libavfilter/colorspacedsp_yuv2yuv_template.c`
- **Purpose:** Template for direct YUV bit-depth/range/conversion matrix transform kernels.
- **Key symbols/config:** `IN_BIT_DEPTH`/`OUT_BIT_DEPTH`, coefficient usage with offsets and clipping.
- **Dependencies/integration:** Included from `colorspacedsp_template.c` to generate all in/out depth variants per subsampling.
- **Risks/study notes:** Shift/offset math must stay consistent with coefficient normalization; subtle quantization differences can appear across depth paths.

### `sources/multimedia/ffmpeg/libavfilter/convolution.h`
- **Purpose:** Shared convolution/sobel context and inline reference kernels/setup helpers.
- **Key symbols/config:** `ConvolutionContext` (per-plane matrices, setup/filter callbacks), `MatrixMode`, `setup_3x3`, `filter_sobel`/`filter16_sobel`, `ff_sobel_init`.
- **Dependencies/integration:** Used by convolution/sobel-like filters; optional x86 init hooks.
- **Risks/study notes:** Edge handling uses mirrored coordinates; plane copy/enable logic and per-depth dispatch must match negotiated pixel format.

### `sources/multimedia/ffmpeg/libavfilter/dialoguenhance_template.c`
- **Purpose:** Template DSP path for stereo dialogue enhancement using RDFT analysis/synthesis and center extraction.
- **Key symbols/config:** `DEPTH`-dependent numeric type/FFT type, windowing, flux-based VAD (`calc_vad`), spectral gain shaping (`get_final`), overlap-add.
- **Dependencies/integration:** Uses `libavutil/tx` transform API; called by dialogue-enhance filter implementation.
- **Risks/study notes:** Stateful buffers (`prev_vad`, previous spectra) require strict frame ordering/size assumptions; FFT size/overlap tuning impacts artifacts.

### `sources/multimedia/ffmpeg/libavfilter/dnn_filter_common.c`
- **Purpose:** Shared lifecycle/utilities for DNN-based filters (init, option parsing, execute, async result, teardown).
- **Key symbols/config:** `ff_dnn_init`, output-name splitter (`separate_output_names`), backend-specific validation (TF/TH), post-proc setter helpers, execute/get_result/flush wrappers.
- **Dependencies/integration:** Bridges filters to `DNNModule` abstraction from `dnn_interface.h`.
- **Risks/study notes:** Output-name parsing capped by `MAX_SUPPORTED_OUTPUTS_NB`; backend option compatibility and deprecated `backend_configs` path can confuse configuration.

### `sources/multimedia/ffmpeg/libavfilter/dnn_filter_common.h`
- **Purpose:** Macros and declarations for defining DNN-capable filter classes with backend child-class iteration.
- **Key symbols/config:** `DNN_FILTER_CHILD_CLASS_ITERATE`, `AVFILTER_DNN_DEFINE_CLASS[_EXT]`, public helper declarations.
- **Dependencies/integration:** Included by individual DNN filters to reduce boilerplate and expose backend sub-options.
- **Risks/study notes:** Macro-based class construction hides wiring; backend masks must be accurate to expose correct options.

### `sources/multimedia/ffmpeg/libavfilter/dnn_interface.h`
- **Purpose:** Central backend-agnostic DNN interface/types used by libavfilter DNN filters and backend modules.
- **Key symbols/config:** Backend/type enums (`DNN_TF/OV/TH`, `DNNFunctionType`, layouts), `DNNData`, `DNNModel`, `DnnContext`, `DNNModule` vtable, helper layout index functions.
- **Dependencies/integration:** Contract layer between filter code and backend implementations (`ff_get_dnn_module`).
- **Risks/study notes:** ABI-like surface: changes ripple across all backends/filters; async semantics (`DAST_*`) and layout conventions must be consistently honored.

