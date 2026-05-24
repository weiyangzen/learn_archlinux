# Research: sources/multimedia/ffmpeg/libavfilter/f_graphmonitor.c

Source group: `group-023503-d4fa13338d2d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/libavfilter/drawutils.c`
- **Purpose:** Core pixel-format-aware drawing primitives for filters: init drawing context, convert RGBA to frame-native component values, copy/fill/blend rectangles, blend masks, and expose supported formats.
- **Important symbols/config:**
  - `FFDrawContext` population via `ff_draw_init2()` (format validation, subsampling, pixel step, color range/space defaults, alpha mode).
  - `ff_draw_color()` converts 8-bit RGBA into per-plane packed values (RGB passthrough or RGB→YUV matrix + range remap).
  - `ff_fill_rectangle()`, `ff_blend_rectangle()`, `ff_blend_mask()` implement low-level compositing for 8/16-bit components.
  - `FF_DRAW_PROCESS_ALPHA` alters whether alpha plane is processed.
- **Dependencies/integration:** Uses `AVPixFmtDescriptor`, colorspace helpers (`av_csp_luma_coeffs_from_avcsp`, `ff_fill_rgb2yuv_table`), and filter format helpers (`ff_add_format`).
- **Risks/notes:**
  - Many format/layout cases intentionally return `ENOSYS`; support is narrower than “all pix_fmts”.
  - Big-endian pixel formats are rejected in init; blending logic is little-endian-centric.
  - `ff_blend_mask()` receives `endianness` but does not use it in this implementation.
  - Correctness depends on callers giving coordinates/sizes consistent with subsampling expectations.

### `sources/multimedia/ffmpeg/libavfilter/drawutils.h`
- **Purpose:** Public API/struct contract for draw utilities used by multiple libavfilter components.
- **Important symbols/config:**
  - `FFDrawContext` (format descriptor, subsampling, range/csp/alpha, conversion matrix).
  - `FFDrawColor` packed union storage per plane.
  - APIs: `ff_draw_init2`, `ff_draw_color`, rectangle copy/fill/blend, mask blend, rounding helper, supported-format enumeration.
- **Dependencies/integration:** Includes `avfilter.h` + `pixfmt.h`; consumed by visual filters needing generic drawing.
- **Risks/notes:** Header comments state semantic constraints (e.g., subsampling alignment) that callers must enforce.

---

### `sources/multimedia/ffmpeg/libavfilter/ebur128.c`
- **Purpose:** Embedded loudness engine (derived from libebur128) implementing EBU R128/BS.1770 metrics and sample-peak tracking.
- **Important symbols/config:**
  - `FFEBUR128StateInternal`: ring buffer, biquad state, histograms, channel map, peak arrays.
  - `ff_ebur128_init()/destroy()` lifecycle; mode-dependent window sizing (M/S/I/LRA/SAMPLE_PEAK).
  - `EBUR128_FILTER` + `EBUR128_ADD_FRAMES_PLANAR` macros: filtering and block update path.
  - Histogram-based gating (`ebur128_calc_relative_threshold`, `ebur128_gated_loudness`, LRA percentile computation).
- **Dependencies/integration:** Uses libavutil alloc/thread primitives (`ff_thread_once`), math/log functions, and exposed API in `ebur128.h`.
- **Risks/notes:**
  - API here only instantiates `double` input path in this file.
  - Channel default mapping is heuristic by index; nonstandard layouts should set channels explicitly.
  - Correct integrated/LRA behavior depends on feeding enough frames to fill required windows.

### `sources/multimedia/ffmpeg/libavfilter/ebur128.h`
- **Purpose:** Public loudness library interface and enums for channel roles + measurement modes.
- **Important symbols/config:**
  - `enum channel` (BS.1770 speaker roles + `FF_EBUR128_DUAL_MONO`).
  - `enum mode` bitmasks controlling enabled computations/cost.
  - `FFEBUR128State` opaque-ish state carrier.
  - APIs for add-frames, loudness global/short-term/range, thresholds, sample peaks, channel remap.
- **Dependencies/integration:** Used by higher-level filters (notably `f_ebur128.c`) or other internal users.
- **Risks/notes:** Comments mention mode/API expectations; misuse (wrong mode for queried metric) returns `EINVAL`.

---

### `sources/multimedia/ffmpeg/libavfilter/edge_common.c`
- **Purpose:** Shared edge-detection helpers: gradient direction quantization, non-maximum suppression, double-threshold stage.
- **Important symbols/config:**
  - `get_rounded_direction()` quantizes Sobel `(gx,gy)` into 4 bins.
  - Includes `edge_template.c` twice for `DEPTH=8` and `DEPTH=16` sobel/gaussian functions.
  - `ff_non_maximum_suppression()` keeps local maxima along rounded gradient direction.
  - `ff_double_threshold()` keeps strong edges and weak edges connected to strong neighbors.
- **Dependencies/integration:** Used by edge/canny-like filters via `edge_common.h`.
- **Risks/notes:** Threshold stage checks only immediate neighborhood once; this is simpler than full recursive hysteresis.

### `sources/multimedia/ffmpeg/libavfilter/edge_common.h`
- **Purpose:** Declarations for sobel/gaussian/non-max/double-threshold shared routines.
- **Important symbols/config:** `enum AVRoundedDirection`, `PROTO_SOBEL`, `PROTO_GAUSSIAN_BLUR`, and function contracts.
- **Dependencies/integration:** Consumed by edge-related filters and compiled with template-generated implementations.
- **Risks/notes:** Docs have minor naming/typo inconsistencies but function intent is clear.

### `sources/multimedia/ffmpeg/libavfilter/edge_template.c`
- **Purpose:** Template implementation for 8/16-bit sobel and gaussian blur (5x5 sigma 1.4).
- **Important symbols/config:**
  - Macro-generated names `ff_sobel_8/16`, `ff_gaussian_blur_8/16`.
  - Sobel magnitude uses `|gx|+|gy|` and direction from `get_rounded_direction`.
  - Border handling: copies edges instead of filtering full kernel there.
- **Dependencies/integration:** Included by `edge_common.c` with `DEPTH` macro variants.
- **Risks/notes:** Uses integer arithmetic and fixed kernel normalization (`/159`), so behavior is deterministic but approximate.

---

### `sources/multimedia/ffmpeg/libavfilter/f_bench.c`
- **Purpose:** Metadata-only timing marker filter pair (`bench`/`abench`) for measuring elapsed wall-clock time between start/stop points in a filtergraph.
- **Important symbols/config:**
  - `action=start|stop`, metadata key `lavfi.bench.start_time`.
  - Tracks per-instance `min/max/sum/n`, logs per-frame timing and running average.
- **Dependencies/integration:** Uses frame metadata dict + `av_gettime`; intended to bracket graph regions.
- **Risks/notes:** Measures wall time, not media timestamps; sensitive to scheduling/load.

### `sources/multimedia/ffmpeg/libavfilter/f_cue.c`
- **Purpose:** Delays forwarding until a target Unix microsecond cue, with preroll and buffering controls.
- **Important symbols/config:**
  - Options: `cue`, `preroll`, `buffer`.
  - Stateful `activate()` phases (`status` 0..4): establish base pts, preroll passthrough, wait for buffer/cue, timed release.
- **Dependencies/integration:** Works for audio/video via shared logic and default pads.
- **Risks/notes:** Busy-waits with `av_usleep` loop before cue; behavior depends on system clock (`av_gettime`) and queue depth.

### `sources/multimedia/ffmpeg/libavfilter/f_drawgraph.c`
- **Purpose:** Renders up to 4 metadata value streams as RGBA graph video (`drawgraph`/`adrawgraph`).
- **Important symbols/config:**
  - Keys `m1..m4`, color expressions `fg1..fg4` (`AVExpr` over `MIN/MAX/VAL`), `mode=bar|dot|line`, `slide` modes.
  - `slide=picture` accumulates all values and renders once at EOF; other modes render progressively.
  - Output format fixed to `AV_PIX_FMT_RGBA`.
- **Dependencies/integration:** Consumes metadata from incoming frames; emits synthetic video at configured rate/size.
- **Risks/notes:** Large runs in `slide=picture` can grow memory (`values[]` realloc). Missing metadata points are stored as `NAN` and skipped.

### `sources/multimedia/ffmpeg/libavfilter/f_ebur128.c`
- **Purpose:** Full FFmpeg `ebur128` filter: EBU R128 loudness scanner with optional video meter, metadata injection, sample/true peak reporting.
- **Important symbols/config:**
  - `EBUR128Context` with DSP biquads, 400ms/3s integrators, histograms, channel weighting, peak subsystems.
  - Options: `video`, `meter`, `metadata`, `peak=sample|true`, `dualmono`, `panlaw`, `target`, `gauge`, `scale`.
  - Dynamic outputs: optional video + mandatory audio; audio input forced to `AV_SAMPLE_FMT_DBL`.
- **Dependencies/integration:** Uses `f_ebur128.h` DSP hooks, optionally `libswresample` for 192kHz true-peak oversampling, and frame metadata logging/export.
- **Risks/notes:**
  - True-peak mode hard-requires swresample build support.
  - Histogram gating precision depends on constants (`ABS_THRES`, `HIST_GRAIN`).
  - When metadata/true-peak enabled, processing cadence enforces 100ms frame granularity.

### `sources/multimedia/ffmpeg/libavfilter/f_ebur128.h`
- **Purpose:** DSP-facing ABI for `f_ebur128.c`, including C and x86-optimized function hooks.
- **Important symbols/config:**
  - `EBUR128Biquad`, `EBUR128DSPContext` (filter coeffs/state buffers/function pointers).
  - `static_assert` layout checks ensure binary layout expected by optimized code.
- **Dependencies/integration:** Used by `f_ebur128.c` and x86 init path (`ff_ebur128_init_x86`).
- **Risks/notes:** Struct layout is ABI-sensitive; field reordering would break optimized implementations.

---

### `sources/multimedia/ffmpeg/libavfilter/f_graphmonitor.c`
- **Purpose:** Visual diagnostics filter (`graphmonitor`/`agraphmonitor`) that renders live filtergraph/link stats as RGBA frames.
- **Important symbols/config:**
  - Options: `size`, `opacity`, `mode` flags (`compact/nozero/noeof/nodisabled`), metric flags (`queue`, counts, pts/time deltas, format/rate/etc.), output `rate`.
  - Iterates all filters in `ctx->graph`, prints per-input/per-output link state.
- **Dependencies/integration:** Reads internal `FilterLink` counters/timestamps and filter disabled/EOF state.
- **Risks/notes:**
  - Potentially heavy for large graphs due to full-graph traversal each output frame.
  - Flag constants for `frame_count_in/out` labels appear swapped in option table mapping, so users should validate observed output semantics.

### `sources/multimedia/ffmpeg/libavfilter/f_interleave.c`
- **Purpose:** Multi-input temporal interleaver for video/audio (`interleave`/`ainterleave`), emitting next frame by smallest timestamp.
- **Important symbols/config:**
  - Dynamic inputs (`nb_inputs`), `duration=longest|shortest|first`.
  - `activate()` waits until all non-EOF inputs have at least one queued frame, then picks minimum rescaled PTS.
  - Video output timebase forced to `AV_TIME_BASE_Q`; validates geometry/SAR consistency across video inputs.
- **Dependencies/integration:** Standard filter scheduling + queued-frame APIs; good for mux-like temporal merge in filtergraph.
- **Risks/notes:** Frames with `AV_NOPTS_VALUE` are dropped with warning; deterministic output requires valid timestamps.

### `sources/multimedia/ffmpeg/libavfilter/f_latency.c`
- **Purpose:** Reports observed filter-chain latency (`latency`/`alatency`) via min/max counter deltas.
- **Important symbols/config:**
  - Uses previous upstream link counters vs this link output counters.
  - Logs min/max on uninit.
- **Dependencies/integration:** Relies on internal `FilterLink` `frame_count_*` / `sample_count_*`.
- **Risks/notes:** Metric is counter-delta heuristic, not wall-clock latency.

### `sources/multimedia/ffmpeg/libavfilter/f_loop.c`
- **Purpose:** Loop a window of audio samples (`aloop`) or video frames (`loop`) for N repeats or infinite.
- **Important symbols/config:**
  - Shared options: `loop`, `size`, `start`, `time`.
  - Audio path uses `AVAudioFifo` (`fifo` + `left`) and sample-based state.
  - Video path caches cloned frames and re-emits with `pts_offset`.
- **Dependencies/integration:** Standard default pads; separate activate paths for audio/video.
- **Risks/notes:**
  - Memory scales with buffered loop window (`size` samples/frames).
  - PTS/duration continuity is manually adjusted; unusual upstream timing may expose discontinuities.

### `sources/multimedia/ffmpeg/libavfilter/f_metadata.c`
- **Purpose:** Metadata manipulation filter (`metadata`/`ametadata`) supporting select/add/modify/delete/print.
- **Important symbols/config:**
  - Modes and compare functions (`same_str`, prefix/suffix, numeric less/equal/greater, expression).
  - Optional expression parser (`AVExpr`) with vars `VALUE1/2` aliases.
  - Print target can be log or user-specified file/pipe (`file`, `direct`).
- **Dependencies/integration:** Uses `AVDictionary` on frames, AVIO for output, timeline-generic metadata-only behavior.
- **Risks/notes:** Numeric comparisons parse floats/doubles from strings; malformed values simply fail comparison.

### `sources/multimedia/ffmpeg/libavfilter/f_perms.c`
- **Purpose:** Test/utility filter (`perms`/`aperms`) that manipulates output frame writability permissions.
- **Important symbols/config:**
  - Modes: `none|ro|rw|toggle|random`, runtime changeable.
  - Random mode seeded via user seed or `av_get_random_seed`.
  - Converts RO→RW by making frame writable; RW→RO by cloning.
- **Dependencies/integration:** Useful for testing downstream assumptions around frame mutability.
- **Risks/notes:** RW→RO cloning adds copy/ref overhead; random mode changes behavior nondeterministically unless seed fixed.

### `sources/multimedia/ffmpeg/libavfilter/f_realtime.c`
- **Purpose:** Throttle processing speed to realtime-like pacing (`realtime`/`arealtime`).
- **Important symbols/config:**
  - Options: `limit` (discontinuity threshold), `speed` factor.
  - Computes target sleep from frame PTS mapped to wall clock; resets delta on large discontinuity.
- **Dependencies/integration:** Uses `av_gettime_relative` + `av_usleep`; metadata-only filter flag.
- **Risks/notes:** Depends on accurate input timestamps; can stall throughput intentionally.

### `sources/multimedia/ffmpeg/libavfilter/f_reverse.c`
- **Purpose:** Reverse filter for video (`reverse`) and audio (`areverse`) by buffering then flushing in reverse order.
- **Important symbols/config:**
  - Stores arrays of frames, pts, duration; realloc growth.
  - Video: emit buffered frames at EOF with original pts sequence reversed.
  - Audio: additionally reverses sample order inside each emitted frame (planar/packed per sample format).
- **Dependencies/integration:** EOF-triggered output model; needs full clip buffering.
- **Risks/notes:** High memory usage for long inputs; latency is entire stream.

### `sources/multimedia/ffmpeg/libavfilter/f_segment.c`
- **Purpose:** Split one stream into multiple output pads (`segment`/`asegment`) at specified frame/sample counts or timestamps.
- **Important symbols/config:**
  - Options: `timestamps` or `frames`/`samples` (mutually exclusive), supports relative `+` notation in parser.
  - Dynamic outputs `output0..outputN`, each closed with EOF when boundary crossed.
  - Audio path can consume partial frames (`ff_inlink_consume_samples`) to honor precise split points.
- **Dependencies/integration:** Uses dynamic outputs and per-media split logic; metadata-only flag set.
- **Risks/notes:** Invalid/unsorted split definitions can produce early errors or unexpected segment transitions; last segment extends to `INT64_MAX` sentinel.

