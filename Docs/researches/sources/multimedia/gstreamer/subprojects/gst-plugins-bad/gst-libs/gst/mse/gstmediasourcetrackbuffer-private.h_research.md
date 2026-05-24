# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/mse/gstmediasourcetrackbuffer-private.h

Source group: `group-024402-2e2bd6640b55`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/mse/gstappendpipeline-private.h`
- **Purpose:** Private API for `GstAppendPipeline`, the parser/dispatch component that converts appended bytes into per-track samples/events for MSE.
- **Important symbols:** `GstAppendPipelineCallbacks` (`received_init_segment`, `new_sample`, `duration_changed`, `eos`, `error`), lifecycle (`new/reset/stop`), append path (`append/eos`), and track/introspection getters.
- **Dependencies:** GStreamer core + app (`GstBuffer`, `GstSample`, `GstFlowReturn`) and `GstMediaSourceTrack`.
- **Integration role:** Used internally by `GstSourceBuffer` to parse incoming segments and feed track buffers.
- **Risk/study note:** Interface is callback-driven and stateful; callers must handle async callbacks and partial initialization correctly.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/mse/gstappendpipeline.c`
- **Purpose:** Implements an internal `appsrc -> parsebin -> per-track appsink` pipeline with a background bus task to detect stream collection, samples, EOS, and errors.
- **Important symbols/config:** `BackgroundTask`, `Track`, `InitSegment`; custom markers `END_OF_APPEND`, `ABORT`, `SHUTDOWN`; sample patch helpers for missing PTS/DTS/duration.
- **Dependencies:** `gstappsrc`, `gstappsink`, `parsebin`, `GstBus/GstTask`, media-type support checks via `gstmsemediatype`.
- **Integration role:** Core parser adapter between raw appended bytes and `GstMediaSourceTrack` objects consumed by `GstSourceBuffer`.
- **Risks:** Uses `g_error()` for some runtime failures (process-aborting); mixed locking/read paths can race; timestamp patching (`duration=1/60s`) is heuristic and may skew timeline behavior.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/mse/gstmediasource-private.h`
- **Purpose:** Private `GstMediaSource` internals and helpers beyond public API.
- **Important symbols:** Internal struct fields (`element`, `event_queue`, `buffers`, `active_buffers`, `duration`, `ready_state`), helpers (`is_attached`, `open`, `seek`, `get_source_element`).
- **Dependencies:** `gstmediasource.h`, event queue, `GstMseSrc`.
- **Integration role:** Shared state contract used by `gstmediasource.c` and `gstmsesrc.c`.
- **Risk/study note:** Private struct layout means tight coupling; changes ripple across multiple units.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/mse/gstmediasource.c`
- **Purpose:** Implements W3C-like MediaSource object: attach/detach, SourceBuffer management, duration/live range, EOS, and event emission.
- **Important symbols/config:** Ready states (`CLOSED/OPEN/ENDED`), signals (`on-source-open/ended/close`), properties (`source-buffers`, `active-source-buffers`, `duration`, `position`).
- **Dependencies:** `GstSourceBuffer`, `GstSourceBufferList`, `GstMseSrc`, async `GstMseEventQueue`.
- **Integration role:** Top-level MSE controller coordinating SourceBuffers and attached playback element.
- **Risks:** `rebuild_active_source_buffers_unlocked()` appears to append inactive buffers into active list too (likely logic bug); some API docs mention state constraints not consistently enforced in code paths.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/mse/gstmediasource.h`
- **Purpose:** Public API/type definitions for MediaSource abstraction.
- **Important symbols:** Enums for `GstMediaSourceReadyState`, `GstMediaSourceError`, `GstMediaSourceEOSError`; `GstMediaSourceRange`; add/remove/end-of-stream/live-range APIs.
- **Dependencies:** Exposes `GstMseSrc` and `GstSourceBufferList` integration to API users.
- **Integration role:** External contract for applications using MSE in GStreamer.
- **Risk/study note:** Behavior is spec-aligned in intent; verify implementation details against Web MSE edge cases.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/mse/gstmediasourcesamplemap-private.h`
- **Purpose:** Private container API for coded samples indexed by DTS/PTS plus coded-frame-group boxed type.
- **Important symbols:** `GstMediaSourceSampleMap`, `GstMediaSourceCodedFrameGroup`, iterators by DTS/PTS, range removal and size/storage introspection.
- **Dependencies:** GObject + `GstSample` timing semantics.
- **Integration role:** Storage/index backbone for `GstMediaSourceTrackBuffer`.
- **Risk/study note:** Callers must supply valid DTS/PTS/duration before insertion.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/mse/gstmediasourcesamplemap.c`
- **Purpose:** Implements deduplicated sample map (`GHashTable`) plus ordered `GSequence` indexes and coded-frame-group iteration/removal logic.
- **Important symbols/config:** comparators (`compare_dts/compare_pts`), `remove_range()` via keyframe-group boundaries, custom `GstIterator` implementations.
- **Dependencies:** `gstmselogging`, boxed coded-frame-group type.
- **Integration role:** Enables buffered-range queries and eviction granularity aligned to coded frame groups.
- **Risks:** `get_highest_end_time()` begin/end-iterator check looks fragile for small sequences; range removal is keyframe-group-based, so requested time windows may remove broader data than naive callers expect.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/mse/gstmediasourcetrack-private.h`
- **Purpose:** Private track object API representing one logical media track queue.
- **Important symbols:** `GstMediaSourceTrackType`, constructors, active flag, initial caps, queue push/pop/eos/flush, type conversion helpers.
- **Dependencies:** GStreamer `GstDataQueue` usage in implementation.
- **Integration role:** Shared data channel between SourceBuffer parsing and MseSrc output pads.
- **Risk/study note:** Queue operations are central for flow control and EOS propagation.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/mse/gstmediasourcetrack.c`
- **Purpose:** Implements track metadata + sample/event queue behavior.
- **Important symbols/config:** Properties (`track-type`, `track-id`, `active`, `initial-caps`, `queue-size`), `on-not-empty` signal, `gst_data_queue`.
- **Dependencies:** `mse-enumtypes`, `gst/base/gstdataqueue.h`.
- **Integration role:** Producer-consumer boundary where track feed tasks enqueue and `GstMseSrcPad` dequeues.
- **Risks:** Queue fullness threshold keyed to visible-item count (not bytes/time) may not reflect memory pressure; EOS is represented as queued event object and must be handled by consumers.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/mse/gstmediasourcetrackbuffer-private.h`
- **Purpose:** Private per-track timeline buffer API (sample storage, timestamp processing, ranges, EOS wait/iter).
- **Important symbols:** `process_init_segment`, `set_group_start`, `remove_range`, `get_ranges`, `iter_samples`, EOS/new-data wait APIs.
- **Dependencies:** Built over `GstMediaSourceSampleMap`.
- **Integration role:** Intermediate per-track timeline state used by SourceBuffer track feed tasks.
- **Risk/study note:** Iterator/cookie contract requires careful synchronization by callers.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/mse/gstmediasourcetrackbuffer.c`
- **Purpose:** Implements thread-safe per-track sample storage with optional sequence-mode timestamp rewriting.
- **Important symbols/config:** `Timestamps` state (`group_start/end`, `offset`), mutex/cond for new data, iterator resync via `master_cookie`.
- **Dependencies:** `gstmediasourcesamplemap`, `gstmediasource.h` (for range type), logging.
- **Integration role:** Feeds source pads and supports buffered-range computations/eviction.
- **Risks:** Sequence-mode `timestamps_process()` ignores original sample timestamps by design (sets PTS/DTS from generated timeline), which is correct only for specific append modes; range merge tolerance (`max(100ms,2x max_duration)`) is heuristic.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/mse/gstmseeventqueue-private.h`
- **Purpose:** Private async event-dispatch queue abstraction.
- **Important symbols:** `GstMseEventQueueCallback`, `gst_mse_event_queue_new`, `gst_mse_event_queue_push`.
- **Dependencies:** `GstDataQueue`, `GstTask`.
- **Integration role:** Used by MediaSource/SourceBuffer to schedule spec-like events off calling thread.
- **Risk/study note:** Callback executes on queue task thread, not necessarily main/UI thread.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/mse/gstmseeventqueue.c`
- **Purpose:** Implements queue worker task that pops items and invokes callback.
- **Important symbols/config:** `never_full()` queue policy (unbounded), `task_func`, dispose/finalize flushing/join behavior.
- **Dependencies:** GStreamer base data queue + task primitives.
- **Integration role:** Event ordering and asynchronous emission backbone for MSE objects.
- **Risks:** Unbounded queue can grow under sustained producer bursts; callback failures are not isolated/retried.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/mse/gstmselogging-private.h`
- **Purpose:** Internal logging helpers and debug category declarations.
- **Important symbols:** `GST_CAT_DEFAULT`, `gst_mse_init_logging()`, `gst_mse_enum_value_nick()`.
- **Dependencies:** GStreamer debug subsystem.
- **Integration role:** Shared tracing setup across all MSE components.
- **Risk/study note:** Multiple init calls occur; expected to be harmless in GStreamer debug category init patterns.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/mse/gstmselogging.c`
- **Purpose:** Defines and initializes MSE debug category and enum nick helper.
- **Important symbols:** `GST_DEBUG_CATEGORY (gst_mse_debug)`.
- **Dependencies:** GLib type system for enum reflection.
- **Integration role:** Utility module consumed pervasively.
- **Risk/study note:** `gst_mse_enum_value_nick()` assumes enum value lookup succeeds; unexpected values could dereference null enum entry.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/mse/gstmsemediatype-private.h`
- **Purpose:** Private media-type parsing/capability API for MIME+codecs handling.
- **Important symbols:** `GstMediaSourceMediaType`, parse/support/generate-timestamp/reset/free helpers.
- **Dependencies:** GLib strings and GStreamer caps.
- **Integration role:** Used by MediaSource and SourceBuffer creation/validation.
- **Risk/study note:** Parsing and capability checks are central to accepting/rejecting content types.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/mse/gstmsemediatype.c`
- **Purpose:** Implements relaxed MIME parser, codec mapping to caps, and runtime support checks against installed factories.
- **Important symbols/config:** `patch_media_type()` normalization (e.g., `video/mp4 -> video/quicktime`), codec prefix mapping (`avc/hvc1/vp9/mp4a/...`), `generate_timestamps_formats` (`audio/mpeg`, `audio/aac`).
- **Dependencies:** GStreamer element-factory registry queries.
- **Integration role:** Gatekeeper for `is_type_supported` and append-mode defaults.
- **Risks:** Support answers depend on runtime plugin set; parser accepts partially-structured inputs and may not match strict browser behavior for all edge-case MIME strings.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/mse/gstmsesrc-private.h`
- **Purpose:** Private control surface from MediaSource side into `GstMseSrc`.
- **Important symbols:** duration/error signaling, stream emission, attach/detach hooks.
- **Dependencies:** `gstmsesrc.h`, `gstmediasource.h`, track private type.
- **Integration role:** Bridges object-model API and source-element runtime behavior.
- **Risk/study note:** Tight bidirectional coupling; lock discipline matters.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/mse/gstmsesrc.c`
- **Purpose:** Implements MSE source element (`GstElement`) with dynamic source pads, per-track push tasks, seek handling, stream collection, and HTML-like ready-state tracking.
- **Important symbols/config:** `GstMseSrcPad`, `ReadyStateUpdateTask`, `flow_combiner`, thresholds (`5s` future, `50s` enough), URI handler protocol `mse://`.
- **Dependencies:** `GstMediaSource`, `GstSourceBuffer` APIs, `GstMediaSourceTrack`, `GstStreamCollection`, `GstTask`.
- **Integration role:** Playback-facing endpoint consuming track queues from SourceBuffers and pushing downstream.
- **Risks:** Concurrency complexity (pad tasks + ready-state task + seek/flush paths); ready-state updates are 1-second polling (coarse/reactivity tradeoff); unsupported seek formats/rates are hard-rejected.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/mse/gstmsesrc.h`
- **Purpose:** Public API for MSE source element and its ready-state model.
- **Important symbols:** `GstMseSrcReadyState`, accessors (`position`, `duration`, `ready-state`, per-type track counts), `GstMseSrcPad` type.
- **Dependencies:** GStreamer element API.
- **Integration role:** External contract for applications/pipelines that consume `mse` protocol sources.
- **Risk/study note:** Ready-state semantics mirror HTML media element, but exact transitions depend on implementation heuristics in `gstmsesrc.c`.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/mse/gstsourcebuffer-private.h`
- **Purpose:** Private SourceBuffer extensions and callback contract used by MediaSource internals.
- **Important symbols:** `GstSourceBufferCallbacks` (`duration_changed`, `received_init_segment`, `active_state_changed`), buffering/seek/active helpers.
- **Dependencies:** Public `gstsourcebuffer.h`.
- **Integration role:** Allows MediaSource to react to SourceBuffer internals without exposing extra public API.
- **Risk/study note:** Callback ordering and lock context are important for avoiding re-entrancy issues.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/mse/gstsourcebuffer.c`
- **Purpose:** Implements SourceBuffer append pipeline orchestration, track buffer storage, async append task, event emission, buffering queries, and seek/abort hooks.
- **Important symbols/config:** `AppendToBufferTask`, `TrackFeedTask`, `append_mode`, append window/timestamp offset, `size_limit` eviction, event queue (`on-update-start/update/update-end/error/abort`).
- **Dependencies:** `GstAppendPipeline`, `GstMediaSourceTrackBuffer`, `GstMseEventQueue`, `GstMediaSource`.
- **Integration role:** Central data-path component between app-provided segment bytes and playable per-track queues for `GstMseSrc`.
- **Risks:** `gst_source_buffer_remove()` is stubbed (always `TRUE`); append-window-start validation condition appears incorrect (likely rejects valid values); heavy iterator-based track feeding may scale poorly with long timelines.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/mse/gstsourcebuffer.h`
- **Purpose:** Public SourceBuffer API exposed to applications.
- **Important symbols:** Append mode enum, buffered query, append/remove/abort, timestamp offset and append-window APIs.
- **Dependencies:** GStreamer core and MSE prelude.
- **Integration role:** Main ingestion/control API applications call after creating buffers via `GstMediaSource`.
- **Risk/study note:** Public contract is broad, but some behaviors are currently partial in implementation (notably `remove`).

