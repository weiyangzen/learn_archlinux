# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/adaptivedemux2/gstadaptivedemux-private.h

Source group: `group-024930-341478b347fd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/adaptivedemux2/downloadhelper.c`
- **Purpose:** Asynchronous transfer engine for adaptive demux, handling HTTP (`libsoup`) and `file://` reads, range requests, progress/completion callbacks, and lifecycle of transfer threads/tasks.
- **Important symbols/config:** `DownloadHelper`, `DownloadHelperTransfer`, `CHUNK_BUFFER_SIZE` (32768), `DownloadFlags` usage, transfer thread (`transfer_context` + `GMainLoop`), `active_transfers`, `transfer_requests` queue, per-request `GCancellable`.
- **Dependencies:** GLib threading/async (`GTask`, `GMainContext`, `GAsyncQueue`, `GCond`), GIO streams/files, libsoup wrapper APIs (`_soup_*`), GStreamer buffers/clock/logging, `downloadrequest.*`.
- **Integration role:** Sits between stream scheduler and transport; `gstadaptivedemux-stream.c` submits/cancels `DownloadRequest`s through this helper, and receives data via request callbacks (`progress`, `completion`, `error`).
- **Risks:** Complex lock/callback interleaving (`transfer_lock` + request lock) can deadlock/regress if ordering changes; duplicate completion paths appear in `on_file_ready()`/`on_request_sent()` error branches (possible double-finish); range normalization (`range_start < 1024 => 0`) is a server workaround that may surprise strict callers.
- **Study notes:** Read state transitions around `submit_transfer()`, `on_request_sent()/on_file_ready()`, `on_read_ready()`; inspect cancellation behavior in `downloadhelper_stop()` and blocking mode wait loop; verify header parsing/redirect updates in `handle_response_headers()` + `soup_msg_restarted_cb()`.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/adaptivedemux2/downloadhelper.h`
- **Purpose:** Public API contract for download helper creation/start/stop, request submit/cancel, and blocking fetch helpers.
- **Important symbols/config:** `DownloadFlags` (`COMPRESS`, `FORCE_REFRESH`, `HEADERS_ONLY`, `BLOCKING`), `HTTP_STATUS_IS_SUCCESSFUL`, `RFC8673_LAST_BYTE_POS`.
- **Dependencies:** `gstadaptivedemuxutils.h` for clock type, `downloadrequest.h` for request object.
- **Integration role:** Used by stream layer and demux core as transport abstraction.
- **Risks:** Flags compose multiple behaviors; misuse (e.g., `HEADERS_ONLY` on `file://`) is rejected in implementation.
- **Study notes:** Map each API to implementation behavior in `downloadhelper.c` and to stream state machine calls in `gstadaptivedemux-stream.c`.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/adaptivedemux2/downloadrequest.c`
- **Purpose:** Ref-counted mutable request object carrying URI/range/state/headers/timing plus accumulated data buffer and callback dispatch.
- **Important symbols/config:** `DownloadRequestPrivate` (buffer, caps, lock, callbacks), states, `download_request_begin_download()`, `download_request_take_buffer(_range)`, `download_request_add_buffer()`, `download_request_get_caps()`.
- **Dependencies:** GLib atomics/locks, GStreamer buffers/caps/typefind.
- **Integration role:** Shared state handoff between downloader thread and stream scheduler/parser callbacks; central location for progress/completion/error dispatch logic.
- **Risks:** `download_request_get_age()` appears broken: `_get_age_header()` looks up `"Date"` and parses with `atoi`; local `age` is shadowed so function likely always returns `0`; range-splitting in `take_buffer_range()` is easy to misuse if offset assumptions change.
- **Study notes:** Track lock expectations (“called with lock held” comments) and callback dispatch semantics; verify all code paths maintain `request->state` consistency.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/adaptivedemux2/downloadrequest.h`
- **Purpose:** Data model/API for download request lifecycle, buffering access, caps detection, and callback registration.
- **Important symbols/config:** `DownloadRequestState` enum, `DownloadRequest` fields (`in_use`, `send_progress`, `range_*`, `headers`, timing fields), callback typedef.
- **Dependencies:** GStreamer core types (`GstBuffer`, `GstCaps`, `GstClockTime`, `GstStructure`).
- **Integration role:** Shared contract across downloader, stream logic, and any subclass override of submit logic.
- **Risks:** Struct is mutable and shared across threads; callers must respect lock API.
- **Study notes:** Understand ownership/ref rules (`ref/unref`, `take_buffer`) before modifying stream callback code.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/adaptivedemux2/gstadaptivedemux-period.c`
- **Purpose:** Period-level orchestration: create/manage period objects, default/transfer track selection, stream flow aggregation, stop/reset stream tasks, wake input streams based on output progress.
- **Important symbols/config:** `gst_adaptive_demux_period_new/ref/unref`, `gst_adaptive_demux_period_select_default_tracks`, `gst_adaptive_demux_period_transfer_selection`, `gst_adaptive_demux_period_combine_stream_flows`, `next_input_wakeup_time`.
- **Dependencies:** Demux private state (`tracks`, `periods`, seqnum), stream/track APIs.
- **Integration role:** Bridges manifest-period model to runtime stream/track activation and output-thread wakeup behavior.
- **Risks:** Track matching across periods is simplistic (`stream_id` equality only); gaps in mapping can cause unexpected selection fallback behavior.
- **Study notes:** Follow lock assumptions (`TRACKS_LOCK`, `manifest_lock`) when tracing selection changes and wake scheduling.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/adaptivedemux2/gstadaptivedemux-private.h`
- **Purpose:** Internal demux private struct, synchronization primitives, scheduler/segment/track/buffering coordination macros, and internal function declarations.
- **Important symbols/config:** Lock macros (`TRACKS_LOCK`, `GST_MANIFEST_LOCK`, `SEGMENT_LOCK`), `GstAdaptiveDemuxPrivate` fields (`scheduler_task`, `periods`, buffering flags, retry/backoff config), custom flow code `GST_ADAPTIVE_DEMUX_FLOW_SWITCH`.
- **Dependencies:** GStreamer base utils (`GstAdapter`, `GstFlowCombiner`), internal types/loop utilities.
- **Integration role:** Cross-file backbone defining shared concurrency model and state ownership.
- **Risks:** Macro-heavy lock API can hide lock order mistakes; scheduler lock/unlock wrappers are critical for deadlock avoidance.
- **Study notes:** Establish lock hierarchy early when reviewing bugs: manifest lock vs tracks lock vs segment lock vs scheduler lock.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/adaptivedemux2/gstadaptivedemux-stream.c`
- **Purpose:** Core stream state machine for adaptive download/parse/push, retry/backoff, live waiting, buffering gating, chunked download, bitrate estimation/switching, and parser/track linkage.
- **Important symbols/config:** Stream states (`START_FRAGMENT`, `WAITING_*`, `DOWNLOADING`, `EOS`, `ERRORED`), callbacks (`on_download_progress/error/complete`), scheduling (`gst_adaptive_demux_loop_call[_delayed]`), parser setup (`parsebin`), bitrate logic (`NUM_LOOKBACK_FRAGMENTS` moving average).
- **Dependencies:** `downloadhelper`, `downloadrequest`, demux private APIs, parsebin/tsdemux, track/period helpers.
- **Integration role:** Main execution path from manifest fragment metadata to transport requests to parsed buffers/events on track pads.
- **Risks:** Highly asynchronous state transitions can race with cancellation/restart; parser pad-to-track matching is heuristic and may fail for ambiguous multiplexed collections; retry policy differs for live vs VOD and can mask root failures.
- **Study notes:** Trace one full fragment lifecycle (`update_fragment_info` → `begin_download_uri` → progress parsing → `finish_fragment` → `advance_fragment`); inspect conditions that set `need_header/need_index` and chunk continuation.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/adaptivedemux2/gstadaptivedemux-stream.h`
- **Purpose:** Public internal interface/class contract for adaptive stream subclasses and base stream instance data layout.
- **Important symbols/config:** `GstAdaptiveDemux2StreamClass` virtuals (`update_fragment_info`, `submit_request`, `finish_fragment`, `need_another_chunk`, `select_bitrate`, etc.), `GstAdaptiveDemux2StreamFragment`, stream state enum.
- **Dependencies:** GStreamer object system, demux forward types, `DownloadRequest`.
- **Integration role:** Defines extension points used by HLS/DASH-like subclasses while reusing common transport/parsing/scheduling logic in `.c`.
- **Risks:** Subclass contract is strict; incorrect virtual implementation can violate base state assumptions.
- **Study notes:** When debugging subclass behavior, first check which virtuals are overridden and whether they chain/align with default expectations.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/adaptivedemux2/gstadaptivedemux-track.c`
- **Purpose:** Track queueing/dequeueing, sink pad handlers, sticky-event handling, gap synthesis/drain, buffering level accounting, and per-track bin/pad creation.
- **Important symbols/config:** `TrackQueueItem`, `gst_adaptive_demux_track_flush`, `_track_sink_chain_function`, `_track_sink_event_function`, `gst_adaptive_demux_track_dequeue_data_locked`, `gst_adaptive_demux_track_update_level_locked`.
- **Dependencies:** Demux locks/state (`global_output_position`, `segment_seqnum`), `gst_vec_deque`, `gst_event_store`, GStreamer pad/event/buffer APIs.
- **Integration role:** Converts parser output into time-aware per-track queues consumed by output loop; drives buffering metrics and wake decisions.
- **Risks:** Timestamp fallback logic for missing PTS/DTS may propagate drift; segment seqnum filtering can silently drop late buffers/events after seeks; gap splitting/draining complexity is sensitive in reverse playback.
- **Study notes:** Validate queue time bookkeeping (`input_time`, `output_time`, `level_time`) when investigating buffering stalls or A/V discontinuities.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/adaptivedemux2/gstadaptivedemux-types.h`
- **Purpose:** Central forward declarations and type macros for adaptive demux core objects.
- **Important symbols/config:** Forward typedefs for stream/track/period/demux classes, `GST_TYPE_ADAPTIVE_DEMUX` macros.
- **Dependencies:** GObject type system.
- **Integration role:** Breaks header cycles and provides common type casting macros used across module.
- **Risks:** Minimal; mostly compile-time glue.
- **Study notes:** Useful starting point for mapping object relationships before diving into implementation files.

