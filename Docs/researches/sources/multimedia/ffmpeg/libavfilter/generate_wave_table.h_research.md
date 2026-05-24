# Research: sources/multimedia/ffmpeg/libavfilter/generate_wave_table.h

Source group: `group-023504-57e3ba37e7e0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/libavfilter/f_select.c`
- **Purpose:** Implements `select` (video) / `aselect` (audio) filters that evaluate an expression per frame and route/drop frames, with optional multi-output routing.
- **Key symbols/config:** `SelectContext`, `var_names`/`enum var_name`, `init()`, `config_input()`, `select_frame()`, `activate()`, `get_scene_score()`, `get_concatdec_select()`, dynamic output option `outputs`/`n`.
- **Dependencies:** `libavutil/eval` expression engine, frame metadata APIs, scene SAD helper (`scene_sad.h`), internal filter scheduling helpers from `filters.h`.
- **Integration role:** Core conditional gating/routing primitive in filter graphs; can expose scene score metadata (`lavfi.scene_score`) and concat demux interval selection variable.
- **Risks:** Expression semantics are non-trivial (`0` drop, `NaN`/negative => output0, positive => output index by `ceil(res)-1`); scene detection only valid for supported pixel formats; scene activation based on substring `"scene"` in expression is heuristic.
- **Study notes:** Track lifecycle of `VAR_*` state (`prev_*`, `selected_n`, audio sample counters) and EOF/wanted propagation macros in `activate()`.

### `sources/multimedia/ffmpeg/libavfilter/f_sendcmd.c`
- **Purpose:** Implements `(a)sendcmd`, executing filter graph commands when timeline intervals are entered/left/active.
- **Key symbols/config:** `SendCmdContext`, `Interval`, `Command`, parser chain (`parse_interval*`, `parse_command*`), flags `enter/leave/expr`, options `commands`/`filename`.
- **Dependencies:** `av_parse_time`, expression eval (`av_expr_parse_and_eval`), graph command dispatch (`avfilter_graph_send_command`).
- **Integration role:** Time-driven automation layer for runtime reconfiguration of other filters in the same graph.
- **Risks:** Per-frame scan across all intervals is O(intervals); `expr` arguments can fail at runtime and abort filtering; `TI=(T-TS)/(TE-TS)` can become unstable on zero-length intervals.
- **Study notes:** Grammar is strict (`;` interval separator, `,` command separator, optional `[flags]`), with comment skipping and detailed parser diagnostics.

### `sources/multimedia/ffmpeg/libavfilter/f_sidedata.c`
- **Purpose:** Implements `sidedata`/`asidedata` to select frames by presence of side data or delete side data.
- **Key symbols/config:** `SideDataContext`, modes `SIDEDATA_SELECT`/`SIDEDATA_DELETE`, `type` option including many `AVFrameSideDataType` constants.
- **Dependencies:** Frame side-data APIs (`av_frame_get_side_data`, `av_frame_remove_side_data`, output-link side-data mutation helpers).
- **Integration role:** Metadata hygiene/control filter before downstream consumers sensitive to side data.
- **Risks:** `delete` with `type=-1` removes all side data; `select` drops frames lacking specified side data (can silently thin streams).
- **Study notes:** `config_props()` can remove side-data declarations from outlink, while `filter_frame()` handles per-frame side-data mutation.

### `sources/multimedia/ffmpeg/libavfilter/f_streamselect.c`
- **Purpose:** Implements `streamselect`/`astreamselect` for N-input remapping to M outputs, with runtime `map` command support.
- **Key symbols/config:** `StreamSelectContext`, dynamic pads via `parse_definition()`, `parse_mapping()`, `process_command("map")`, framesync callback `process_frame()`.
- **Dependencies:** `FFFrameSync` for timestamp-aligned frame events, `av_frame_clone`, dynamic pad append helpers.
- **Integration role:** Graph-level stream router/switcher for synchronized multi-input scenarios.
- **Risks:** Runtime map changes can diverge from statically created output pad count; audio dedup logic (`last_pts`) may skip frames on equal-PTS edge cases.
- **Study notes:** Output link media properties are copied from mapped input in `config_output()`, and all mapped outputs are produced by cloning source frames.

### `sources/multimedia/ffmpeg/libavfilter/f_zmq.c`
- **Purpose:** Implements `zmq`/`azmq` filters that receive external commands over ZeroMQ and forward them to graph filters.
- **Key symbols/config:** `ZMQContext`, options `bind_address`/`b`, `parse_command()`, non-blocking receive loop in `filter_frame()`.
- **Dependencies:** libzmq (`zmq_ctx_new`, `zmq_socket`, `zmq_msg_recv`, `zmq_send`), graph command dispatch.
- **Integration role:** External control plane for live filter graphs.
- **Risks:** Commands are only processed when frames flow through the filter; simple token parsing can limit complex command/arg forms; error handling relies on per-frame loop behavior.
- **Study notes:** Reply format includes numeric status + error string + optional command response payload.

### `sources/multimedia/ffmpeg/libavfilter/fflcms2.c`
- **Purpose:** Thin wrapper including codec-side LCMS2 implementation into `libavfilter`.
- **Key symbols/config:** Single include of `libavcodec/fflcms2.c`.
- **Dependencies:** Direct compile-time coupling to codec module.
- **Integration role:** Code sharing/reuse across FFmpeg components.
- **Risks:** Tight include-based coupling can make refactors harder and blur ownership boundaries.
- **Study notes:** Real logic lives in the codec-side source.

### `sources/multimedia/ffmpeg/libavfilter/fflcms2.h`
- **Purpose:** Header bridge exposing codec LCMS2 declarations to `libavfilter`.
- **Key symbols/config:** Include guard + `#include "libavcodec/fflcms2.h"`.
- **Dependencies:** Codec header ABI.
- **Integration role:** Shared color-management interfaces across libs.
- **Risks:** Cross-library header dependency can propagate API changes widely.
- **Study notes:** No independent filter-side API declared here.

### `sources/multimedia/ffmpeg/libavfilter/file_open.c`
- **Purpose:** Re-exports/compiles shared file-open implementation into `libavfilter`.
- **Key symbols/config:** Single include of `libavutil/file_open.c`.
- **Dependencies:** `libavutil` file-open internals.
- **Integration role:** Utility code reuse without duplication.
- **Risks:** Include-based implementation sharing complicates ownership and symbol tracking.
- **Study notes:** Behavior defined in upstream included file.

### `sources/multimedia/ffmpeg/libavfilter/filters.h`
- **Purpose:** Central internal API for filter runtime, pad/link internals, scheduling, status propagation, format declaration helpers.
- **Key symbols/config:** `AVFilterPad` internals, `FilterLink`, `FFFilter`, macros `FILTER_*`, `FF_FILTER_FORWARD_*`, `TS2*`, pad append APIs, frame consume/request APIs.
- **Dependencies:** `avfilter.h`, `libavutil` types, internal graph runtime.
- **Integration role:** Backbone contract every internal filter implementation relies on.
- **Risks:** Macro-heavy control flow (many macros `return` early) is easy to misuse; internal ABI is fragile for out-of-tree code.
- **Study notes:** Understand `activate()` model and status/wanted forwarding macros before modifying any modern filter.

### `sources/multimedia/ffmpeg/libavfilter/formats.c`
- **Purpose:** Implements format negotiation data structures and merge logic (pixel/sample formats, rates, channel layouts, color metadata, alpha modes).
- **Key symbols/config:** merger functions (`merge_*`, `can_merge_*`), negotiation tables (`mergers_video`, `mergers_audio`), `ff_default_query_formats()`, format list constructors/refcount utilities.
- **Dependencies:** `libavutil` pixdesc/samplefmt/channel layout APIs, internal `formats.h`/`filters.h`.
- **Integration role:** Core graph construction phase deciding where automatic converters (`scale`, `aresample`, `premultiply_dynamic`) are needed.
- **Risks:** Merge/refcount macros are complex and bug-prone if changed; channel-layout merging mixes known/unknown layouts with nuanced rules; wrong merge behavior can force quality loss or invalid graphs.
- **Study notes:** Key design point: format lists are shared objects with back-references so merging updates all linked pads.

### `sources/multimedia/ffmpeg/libavfilter/formats.h`
- **Purpose:** Public internal declarations for format negotiation types/functions used by filter implementations.
- **Key symbols/config:** `AVFilterFormats`, `AVFilterChannelLayouts`, `AVFilterNegotiation`, helper APIs `ff_set_common_*`, `ff_make_*`, `ff_formats_ref/unref/changeref`.
- **Dependencies:** `avfilter.h` core types.
- **Integration role:** Interface layer for filter `query_formats()` implementations and negotiation engine.
- **Risks:** Semantics around “all layouts/counts” and encoded channel-count layouts (`FF_COUNT2LAYOUT`) are subtle.
- **Study notes:** Read together with `formats.c`; docs in this header explain the end-to-end negotiation algorithm and rationale.

### `sources/multimedia/ffmpeg/libavfilter/framepool.c`
- **Purpose:** Implements reusable AVFrame buffer pooling for video/audio frame allocation.
- **Key symbols/config:** `FFFramePool`, `ff_frame_pool_get()`, `ff_frame_pool_video_reinit()`, `ff_frame_pool_audio_reinit()`, internal init helpers.
- **Dependencies:** `AVBufferPool`, image/sample buffer size helpers, pixel format descriptors.
- **Integration role:** Allocation efficiency layer used by many filters to reduce malloc churn and support aligned buffers.
- **Risks:** Reinit paths fully uninit then recreate; if reinit fails, pool state becomes cleared (important when relying on old pool persistence assumptions).
- **Study notes:** Video allocates per-plane pools; audio uses one pool reused across planes/buffers depending on planar/interleaved format.

### `sources/multimedia/ffmpeg/libavfilter/framepool.h`
- **Purpose:** Declares frame-pool API and `FFFramePool` structure.
- **Key symbols/config:** pool fields for media type/format/geometry/channels/alignment and API entry points.
- **Dependencies:** `libavutil` frame/buffer types.
- **Integration role:** Internal allocator contract for filters and default buffer getters.
- **Risks:** Header comments about reinit behavior should be verified against implementation in this code snapshot.
- **Study notes:** Thread-safe allocation claim applies to `ff_frame_pool_get()` use; pool configuration changes still require explicit reinit logic.

### `sources/multimedia/ffmpeg/libavfilter/framequeue.c`
- **Purpose:** Implements non-thread-safe generic AVFrame queue with global queue limits and sample-aware accounting.
- **Key symbols/config:** `ff_framequeue_add/take/peek`, `ff_framequeue_skip_samples`, circular-buffer resizing, consistency checks.
- **Dependencies:** `framequeue.h`, frame/sample utility APIs.
- **Integration role:** Shared queue primitive for filters needing buffered frame/sample flow control.
- **Risks:** Not thread-safe; resizing logic depends on power-of-two `allocated`; skipping samples mutates frame data pointers/pts in-place (must be coordinated with callers).
- **Study notes:** Maintains both frame and sample cumulative counters for robust accounting/debug assertions.

### `sources/multimedia/ffmpeg/libavfilter/framequeue.h`
- **Purpose:** Declares queue structures and API for buffering AVFrame pointers.
- **Key symbols/config:** `FFFrameQueueGlobal`, `FFFrameQueue`, inline stats helpers (`queued_frames`, `queued_samples`).
- **Dependencies:** `libavutil/frame.h`.
- **Integration role:** Common buffering contract reused across filter internals.
- **Risks:** API explicitly requires external synchronization for concurrent access.
- **Study notes:** `samples_skipped` marker exists for consumers that peek+partially consume audio frames.

### `sources/multimedia/ffmpeg/libavfilter/framerate.h`
- **Purpose:** Declares shared context/utilities for frame-rate conversion filter logic.
- **Key symbols/config:** `FrameRateContext`, blend function typedefs/macros, scene-detect fields (`sad`, `prev_mafd`), interpolation thresholds.
- **Dependencies:** `scene_sad.h`, filter core types.
- **Integration role:** Shared state/model for framerate interpolation implementations and arch-specific acceleration hooks.
- **Risks:** Many timing/state fields (`pts0/pts1/delta/start_pts/n`) must stay consistent to avoid jitter/dup/drop artifacts.
- **Study notes:** Scene score and interpolation windows (`interp_start/end`) are central to blend-vs-cut decisions.

### `sources/multimedia/ffmpeg/libavfilter/framesync.c`
- **Purpose:** Implements multi-input frame synchronization engine used by composite filters.
- **Key symbols/config:** `FFFrameSync` lifecycle (`preinit/init/configure/uninit/activate`), EOF policies, sync levels, timestamp modes (`TS_DEFAULT/TS_NEAREST`), dualinput helpers.
- **Dependencies:** internal link APIs from `filters.h`, frame ownership APIs.
- **Integration role:** Critical scheduling layer for filters combining streams with differing rates/timestamps.
- **Risks:** EOF/extrapolation rules are subtle; incorrect `sync/before/after` configuration can stall graphs or terminate early; frame ownership (`get` clone vs transfer) easy to misuse.
- **Study notes:** Core loop is `consume_from_fifos()` + `framesync_advance()`; understand when `frame_ready` is asserted and cleared.

### `sources/multimedia/ffmpeg/libavfilter/framesync.h`
- **Purpose:** Declares framesync API, enums, data structures, and helper macros for filter integration.
- **Key symbols/config:** `FFFrameSync`, `FFFrameSyncIn`, `EOFAction`, `FFFrameSyncExtMode`, `FFFrameTSSyncMode`, class/child macros.
- **Dependencies:** `bufferqueue.h`, `avfilter` types/options model.
- **Integration role:** Contract used by multi-input filters to delegate synchronization complexity.
- **Risks:** Configuration defaults (`repeatlast`, `shortest`, EOF action) can materially change output semantics.
- **Study notes:** Macro helpers (`FRAMESYNC_DEFINE_*`) integrate framesync options into filter AVClass trees.

### `sources/multimedia/ffmpeg/libavfilter/gblur.h`
- **Purpose:** Declares Gaussian blur filter context and function pointers.
- **Key symbols/config:** `GBlurContext` parameters (`sigma`, `steps`, plane settings), temporary buffers, function hooks (`horiz_slice`, `verti_slice`, `postscale_slice`), x86 init.
- **Dependencies:** `avfilter.h`.
- **Integration role:** Shared declaration for `gblur` implementation and SIMD dispatch.
- **Risks:** Buffer sizing/alignment and per-plane geometry must match format subsampling/depth handling.
- **Study notes:** Architecture hook `ff_gblur_init_x86()` likely swaps in optimized kernels.

### `sources/multimedia/ffmpeg/libavfilter/generate_wave_table.c`
- **Purpose:** Generates sampled waveform lookup tables (sine/triangle) for multiple audio sample formats.
- **Key symbols/config:** `ff_generate_wave_table()`, `WaveType`, phase offset computation, format-specific packing.
- **Dependencies:** math functions/constants, sample format enums.
- **Integration role:** Utility for synthesis/modulation filters needing reusable periodic tables.
- **Risks:** Assumes supported output formats (`S16/S32/FLT/DBL`); unsupported format triggers assertion.
- **Study notes:** Output range mapping is `d = normalized*(max-min)+min`, then rounded for integer formats.

### `sources/multimedia/ffmpeg/libavfilter/generate_wave_table.h`
- **Purpose:** Declares wave-table generator API and waveform enum.
- **Key symbols/config:** `enum WaveType { WAVE_SIN, WAVE_TRI }`, `ff_generate_wave_table()`.
- **Dependencies:** `libavutil/samplefmt.h`.
- **Integration role:** Small shared utility interface for audio waveform table generation.
- **Risks:** Extending wave types requires synchronized changes in switch statements and callers.
- **Study notes:** Header is minimal; implementation details live in `.c`.

### `sources/multimedia/ffmpeg/libavfilter/gradfun.h`
- **Purpose:** Declares gradfun debanding filter context and DSP hooks.
- **Key symbols/config:** `GradFunContext` params (`strength`, `thresh`, `radius`, chroma sizes), temp buffer, function pointers (`filter_line`, `blur_line`), C and x86 entry points.
- **Dependencies:** `avfilter.h`.
- **Integration role:** Shared interface enabling arch-optimized gradfun implementations.
- **Risks:** Threshold/radius tuning directly affects detail loss vs banding removal; per-line DSP callbacks must honor buffer contracts.
- **Study notes:** Separate C fallback functions are exposed for portability/testing.

### `sources/multimedia/ffmpeg/libavfilter/graphdump.c`
- **Purpose:** Produces ASCII-art dump of an `AVFilterGraph` with per-link media properties.
- **Key symbols/config:** `avfilter_graph_dump()`, internal `avfilter_graph_dump_to_buf()`, `print_link_prop()`.
- **Dependencies:** `AVBPrint`, pix/sample format naming, channel layout description APIs.
- **Integration role:** Diagnostics/observability utility for graph topology and negotiated link parameters.
- **Risks:** Output is human-readable only (not stable machine format); large graphs can create large buffers.
- **Study notes:** Uses two-pass buffer sizing (count-only then real write) for exact allocation.

