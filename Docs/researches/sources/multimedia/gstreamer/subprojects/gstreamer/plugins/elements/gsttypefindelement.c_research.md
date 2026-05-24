# Research: sources/multimedia/gstreamer/subprojects/gstreamer/plugins/elements/gsttypefindelement.c

Source group: `group-025270-2b2049381515`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gstreamer/plugins/elements/gstqueue2.c`
- **Purpose:** Implements `queue2`, a threaded queue element that decouples sink/src flow and supports three buffering backends: in-memory deque, temp file download buffering, and ring-buffer timeshift buffering.
- **Important symbols/configuration:** `QUEUE_IS_USING_*` mode macros, size limits (`max-size-buffers/bytes/time`), buffering controls (`use-buffering`, low/high watermark + deprecated percent variants), bitrate sources (`use-tags-bitrate`, `use-bitrate-query`), ring buffer (`ring-buffer-max-size`), temp file options (`temp-template`, `temp-remove`).
- **Core mechanics:** Two-thread model (`chain` on sink + `loop` task on src), guarded by `qlock` and condition variables (`item_add`, `item_del`), with explicit wake/sleep macros; tracks `cur_level` in buffers/bytes/time/rate_time; posts `GST_MESSAGE_BUFFERING` with derived stats.
- **Dependencies:** GStreamer core (`GstPad`, events/queries, tasks, segments, flow returns), GLib sync/timers/containers, file I/O (`fseek/fread/fwrite` or ring `memcpy`), platform branches (`G_OS_WIN32`, `__BIONIC__`).
- **Integration role:** Central pipeline primitive for backpressure isolation, network buffering UX (`BUFFERING` messages), and pull-mode read-behind for demuxers/sources needing random access.
- **Risks/notes:** Concurrency and state transitions are complex (flush/seek/EOS/not-linked paths); serialized query forwarding intentionally restricted to avoid deadlocks; ring-range overwrite logic is intricate and error-prone; timestamp estimation in `buffer_list_apply_time()` uses a bitrate/size scale form inconsistent with single-buffer path (worth verifying for unit correctness).

### FILE: `sources/multimedia/gstreamer/subprojects/gstreamer/plugins/elements/gstqueue2.h`
- **Purpose:** Private type/state definition for `GstQueue2`.
- **Important symbols/configuration:** `GstQueue2Size` (buffers/bytes/time/rate_time), `GstQueue2Range` (source offsets + ring-buffer offsets + read/write cursors), full `GstQueue2` runtime state (pads, flow state, timers, watermarks, temp-file/ring storage, query coordination).
- **Dependencies:** `gst/gst.h`, `gst/base/gstqueuearray.h`, stdio `FILE*`.
- **Integration role:** Encodes all cross-thread/shared mutable state used by `gstqueue2.c`.
- **Risks/notes:** Header is effectively internal ABI for this plugin; many fields are synchronization-sensitive and must stay consistent with lock/cond usage in implementation.

### FILE: `sources/multimedia/gstreamer/subprojects/gstreamer/plugins/elements/gstsparsefile.c`
- **Purpose:** Sparse byte-range storage helper: tracks written ranges and permits reads only where data is known available.
- **Important symbols/configuration:** `GstSparseRange` linked list, cached `write_range`/`read_range`, `gst_sparse_file_write/read`, range introspection (`get_range_before/after`), errno-to-domain mapping (`GST_SPARSE_FILE_IO_ERROR`).
- **Dependencies:** GLib memory/error APIs, GStreamer logging, stdio/fd I/O with platform-specific seek macro.
- **Integration role:** Utility for download/timeshift-style components that need hole-aware buffering semantics.
- **Risks/notes:** Not thread-safe; uses `gsize` offsets (32-bit limit risk on 32-bit targets); `set_fd()` rejects `fd == 0` (valid fd but probably intentionally disallowed here); short-read/error handling distinguishes `ferror`/`feof` but callers must treat partial data carefully.

### FILE: `sources/multimedia/gstreamer/subprojects/gstreamer/plugins/elements/gstsparsefile.h`
- **Purpose:** Declares sparse-file API and I/O error enum.
- **Important symbols/configuration:** `GstSparseFile` opaque type; read/write/clear/free/range-query APIs; large `GstSparseFileIOErrorEnum`.
- **Dependencies:** GLib base types and `GError`.
- **Integration role:** Contract for internal sparse buffering utilities.
- **Risks/notes:** Comment indicates enum/API is not intended as stable public API in current form.

### FILE: `sources/multimedia/gstreamer/subprojects/gstreamer/plugins/elements/gststreamiddemux.c`
- **Purpose:** Demultiplexes a single serialized input stream into dynamic src pads keyed by `STREAM_START` stream-id.
- **Important symbols/configuration:** `active-pad` property, `stream_id_pairs` hash map, dynamic pad template `src_%u`, event-driven pad creation/switching.
- **Dependencies:** GStreamer element/pad/event APIs, GLib hash table + iterator helpers.
- **Integration role:** Counterpart to funnel-like serialization, restoring per-stream branches without sync guarantees between them.
- **Risks/notes:** Buffers before any valid `STREAM_START` yield `NOT_NEGOTIATED`; non-flush/EOS events are dropped if no active src pad; no inter-stream scheduling/synchronization logic (expected but important for pipeline design).

### FILE: `sources/multimedia/gstreamer/subprojects/gstreamer/plugins/elements/gststreamiddemux.h`
- **Purpose:** Type and struct definition for `GstStreamidDemux`.
- **Important symbols/configuration:** `sinkpad`, `nb_srcpads`, `active_srcpad`, `stream_id_pairs`.
- **Dependencies:** `gst/gst.h`.
- **Integration role:** Minimal state container backing dynamic stream-id pad routing.
- **Risks/notes:** Runtime correctness depends on strict event ordering (`STREAM_START` before data for each stream).

### FILE: `sources/multimedia/gstreamer/subprojects/gstreamer/plugins/elements/gsttee.c`
- **Purpose:** Implements `tee` (1-to-N fanout) with request src pads, push-mode fanout, optional pull-mode constraints, and allocation-query aggregation.
- **Important symbols/configuration:** Properties `has-chain`, `pull-mode` (`NEVER`/`SINGLE`), `allow-not-linked`, `silent`, deprecated `alloc-pad`; per-pad state in `GstTeePad` (`pushed`, `result`, `removed`).
- **Core mechanics:** Request/release dynamic `src_%u` pads with stable index tracking; fanout loop handles concurrent pad list mutation via `pads_cookie` restart; forwards sticky events to newly created pads.
- **Dependencies:** GStreamer pad/task/query APIs, GLib hash table/list/locking.
- **Integration role:** Primary branching primitive; expects downstream `queue`/`multiqueue` per branch to prevent head-of-line blocking.
- **Risks/notes:** Backpressure from one branch still affects upstream without branch queues; allocation query aggregation can fail when branches are transiently unlinked (unless `allow-not-linked=true`); pull mode intentionally limited to avoid ambiguous multi-pull semantics.

### FILE: `sources/multimedia/gstreamer/subprojects/gstreamer/plugins/elements/gsttee.h`
- **Purpose:** Public type declarations for `GstTee` and `GstTeePullMode`.
- **Important symbols/configuration:** Internal fields for sink/alloc pad, pad index map, pull-mode state, `allow_not_linked`.
- **Dependencies:** `gst/gst.h`.
- **Integration role:** Defines control/state surface consumed by `gsttee.c`.
- **Risks/notes:** `alloc-pad` is deprecated in implementation; consumers should not build new logic around it.

### FILE: `sources/multimedia/gstreamer/subprojects/gstreamer/plugins/elements/gsttypefindelement.c`
- **Purpose:** `typefind` element: determines stream caps using registered typefinders, then transitions to pass-through.
- **Important symbols/configuration:** Modes (`MODE_TYPEFIND`, `MODE_NORMAL`, `MODE_ERROR`), properties `caps`, `minimum`, `force-caps`, signal `have-type`; chain-mode thresholds (`2 KiB` min, `128 KiB` max); adapter-backed buffering.
- **Core mechanics:** Supports push and pull scheduling; in push mode accumulates data in `GstAdapter` and retries typefind; in pull mode can self-drive with a task using `getrange` helper; caches post-caps events during typefinding and replays after caps decision.
- **Dependencies:** GStreamer core + `gsttypefindhelper`, adapter, segment/event/query handling, URI query + extension heuristics.
- **Integration role:** Early pipeline identification stage used by higher-level autoplugging (e.g., before demux/decoder selection).
- **Risks/notes:** GAP handling during typefinding is explicitly incomplete (`FIXME`); forcing pull-mode behavior can surface push/pull incompatibility errors; low-probability matches defer until more data and can fail at EOS if confidence never rises.

### FILE: `sources/multimedia/gstreamer/subprojects/gstreamer/plugins/elements/gsttypefindelement.h`
- **Purpose:** Type/state declaration for `GstTypeFindElement`.
- **Important symbols/configuration:** Pads, probability/caps fields, mode flag, adapter, cached events, optional `force_caps`, pull-task segment/offset state.
- **Dependencies:** `gst/gstinfo.h`, `gst/gstelement.h`, `gst/base/gstadapter.h`.
- **Integration role:** Captures the dual-mode (typefind vs passthrough) state machine used by `gsttypefindelement.c`.
- **Risks/notes:** Mixed streaming/task state means ordering of mode/caps/event updates is critical for correctness.

