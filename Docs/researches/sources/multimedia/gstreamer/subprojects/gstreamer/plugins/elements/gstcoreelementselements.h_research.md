# Research: sources/multimedia/gstreamer/subprojects/gstreamer/plugins/elements/gstcoreelementselements.h

Source group: `group-025267-0f61274bc9cb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gstreamer/plugins/elements/gstcapsfilter.c`
- **Purpose:** Implements `capsfilter` (`GstBaseTransform`) that passes buffers unchanged but constrains negotiated caps.
- **Important symbols/config:** `caps` property (`PROP_FILTER_CAPS`), `caps-change-mode` enum (`IMMEDIATE`, `DELAYED`), `previous_caps` history, `pending_events` queue, `got_sink_caps`.
- **Dependencies:** GStreamer base transform APIs, caps intersection/acceptance APIs, sticky event ordering rules.
- **Integration role:** Negotiation gate in pipelines; can temporarily accept old caps during dynamic reconfiguration (`DELAYED`) and handles caps-before-segment ordering in push mode.
- **Risks:** `previous_caps` can accumulate during frequent cap changes until compatibility cleanup; event/caps ordering logic is subtle and concurrency-sensitive (object lock + pad/event flow).
- **Study notes:** Focus on `transform_caps`, `accept_caps`, `prepare_output_buffer`, and `sink_event` interaction; delayed mode behavior is the core complexity.

## `sources/multimedia/gstreamer/subprojects/gstreamer/plugins/elements/gstcapsfilter.h`
- **Purpose:** Declares `GstCapsFilter` type and public enum for caps-change behavior.
- **Important symbols/config:** `GstCapsFilterCapsChangeMode`, fields `filter_caps`, `filter_caps_used`, `pending_events`, `previous_caps`.
- **Dependencies:** `GstBaseTransform`.
- **Integration role:** Shared ABI surface for the `capsfilter` plugin implementation and plugin API marking.
- **Risks:** Struct contains mutable lists/caps pointers requiring strict locking/lifetime discipline in `.c`.
- **Study notes:** Use this header to map state fields referenced in negotiation/event paths.

## `sources/multimedia/gstreamer/subprojects/gstreamer/plugins/elements/gstclocksync.c`
- **Purpose:** Implements `clocksync` element that throttles buffer/buffer-list output to pipeline clock.
- **Important symbols/config:** Properties `sync`, `ts-offset`, `sync-to-first`, `qos`, `rate`; signal `resync`; QoS running averages; blocking/flush condition handling.
- **Dependencies:** Core `GstElement` pad functions, clock wait APIs, segment/running-time conversion, QoS event APIs.
- **Integration role:** Timing-control element for non-live/live flows; can provide/require clock and emit upstream QoS.
- **Risks:** Property-set path for `sync` appears inconsistent (value assigned before change-check, so provide/lost clock message branch may never trigger as intended); heavy lock/cond + clock unschedule paths are race-prone.
- **Study notes:** Read `gst_clocksync_do_sync`, `sink_event` flush handling, `change_state`, and QoS computations together.

## `sources/multimedia/gstreamer/subprojects/gstreamer/plugins/elements/gstclocksync.h`
- **Purpose:** Declares `GstClockSync` element state.
- **Important symbols/config:** Timing fields (`segment`, `clock_id`, `ts_offset`, `upstream_latency`), synchronization flags (`sync`, `blocked`, `flushing`, `sync_to_first`, `is_first`), QoS accumulators.
- **Dependencies:** `GstElement`, `GstPad`, `GstSegment`, `GCond`.
- **Integration role:** Exposes internal state layout used across chain/event/query/state transitions.
- **Risks:** Mixed atomic and non-atomic fields (`qos_enabled`, `is_first`, others) require careful consistency assumptions.
- **Study notes:** Header comments mark QoS fields as stream-lock protected; verify that contract in implementation paths.

## `sources/multimedia/gstreamer/subprojects/gstreamer/plugins/elements/gstconcat.c`
- **Purpose:** Implements `concat` element that serializes multiple sink pads into one continuous stream.
- **Important symbols/config:** Request pads `sink_%u`; `active-pad` (read-only); `adjust-base` property; per-pad `GstSegment`; `current_start_offset`; pad-switch on EOS.
- **Dependencies:** Custom `GstPad` subclass (`GstConcatPad`), mutex/cond synchronization, serialized event/query forwarding.
- **Integration role:** Multi-input stream stitching for TIME/BYTES segments with continuity adjustments.
- **Risks:** Concurrency around active pad switching/release is intricate; EOS/flush/seek behaviors depend on pad ordering and condition waits; potential deadlock/ordering regressions if lock discipline changes.
- **Study notes:** Critical paths are `gst_concat_pad_wait`, `gst_concat_switch_pad`, sink SEGMENT/EOS event handling, and running-time-offset rewriting.

## `sources/multimedia/gstreamer/subprojects/gstreamer/plugins/elements/gstconcat.h`
- **Purpose:** Declares `GstConcat` element structure.
- **Important symbols/config:** `sinkpads` list (comment: “Last is earliest”), `current_sinkpad`, format/offset tracking, `adjust_base`.
- **Dependencies:** `GstElement`, `GMutex`, `GCond`.
- **Integration role:** State container for request-pad based stream concatenation logic.
- **Risks:** Ordering semantics rely on list manipulation details in `.c`; mismatch can reorder streams unexpectedly.
- **Study notes:** Map `current_start_offset` and `last_stop` semantics when reviewing segment continuity behavior.

## `sources/multimedia/gstreamer/subprojects/gstreamer/plugins/elements/gstcoreelementselements.h`
- **Purpose:** Central declaration list for core-element registration entry points.
- **Important symbols/config:** `GST_ELEMENT_REGISTER_DECLARE(...)` for capsfilter, clocksync, concat, dataurisrc, downloadbuffer, fake*, fd*, etc.
- **Dependencies:** Plugin registration macros and platform guards (`HAVE_SYS_SOCKET_H` / `G_OS_WIN32`).
- **Integration role:** Shared header used by plugin init unit and individual element units.
- **Risks:** Missing/extra declarations can break plugin build or conditional registration.
- **Study notes:** Treat as registration manifest for `coreelements` plugin composition.

## `sources/multimedia/gstreamer/subprojects/gstreamer/plugins/elements/gstcoreelementsplugin.c`
- **Purpose:** Defines `coreelements` plugin entrypoint and registers all contained elements.
- **Important symbols/config:** `plugin_init()` with `GST_ELEMENT_REGISTER(...)` calls; `GST_PLUGIN_DEFINE(...)`.
- **Dependencies:** Element register declarations and GStreamer plugin framework.
- **Integration role:** Single loadable plugin exporting many foundational elements.
- **Risks:** Uses `ret |= ...` aggregation; relies on register macro return semantics across all entries.
- **Study notes:** This file is the integration hub tying all element implementations into runtime discovery.

## `sources/multimedia/gstreamer/subprojects/gstreamer/plugins/elements/gstdataurisrc.c`
- **Purpose:** Implements `dataurisrc` (`GstBaseSrc` + `GstURIHandler`) for `data:` URIs.
- **Important symbols/config:** `uri` property; parsing of RFC2397 pieces (`mimetype`, `;base64`, `charset=`), typefind on decoded buffer, seekable byte-source behavior.
- **Dependencies:** URI decode/glib helpers, base64 decode, `gst_type_find_helper_for_buffer`, BaseSrc create/get_size/get_caps.
- **Integration role:** In-memory source for embedded payload URIs, useful for tests/small assets.
- **Risks:** Entire payload is decoded and stored in memory (`GstBuffer`), so large URIs can be expensive; charset conversion/error handling paths are easy to miss.
- **Study notes:** Key function is `gst_data_uri_src_set_uri`; it enforces state constraints and establishes caps from content/typefind.

## `sources/multimedia/gstreamer/subprojects/gstreamer/plugins/elements/gstdataurisrc.h`
- **Purpose:** Declares `GstDataURISrc` structure and type.
- **Important symbols/config:** private fields `uri` and cached decoded `buffer`.
- **Dependencies:** `GstBaseSrc`.
- **Integration role:** Minimal ABI for implementation and object casting.
- **Risks:** Pointer ownership/lifetime is entirely implementation-managed; external callers should only use properties/URI handler.
- **Study notes:** Simple header; all behavior lives in `.c`.

## `sources/multimedia/gstreamer/subprojects/gstreamer/plugins/elements/gstdownloadbuffer.c`
- **Purpose:** Implements disk-backed buffering/caching element with push/pull source scheduling.
- **Important symbols/config:** Buffering thresholds (`max-size-bytes/time`, `low/high-percent`), temp file config (`temp-template`, `temp-location`, `temp-remove`), sparse-file read/write/seek, buffering message generation.
- **Dependencies:** `GstSparseFile`, pad tasks, mutex/cond (`qlock`/`item_add`), timers/rate estimation, serialized event buffering.
- **Integration role:** Network/download cache layer enabling readahead, random access, and buffering UX signaling.
- **Risks:** Complex multithreaded state machine (chain, src loop/getrange, flush, seeking); disk I/O and sparse hole logic can produce hard-to-debug race or starvation issues.
- **Study notes:** Follow lock macros and state vars (`srcresult`, `sinkresult`, `seeking`, `filling`, `write_pos/read_pos`) through chain/read paths and flush transitions.

## `sources/multimedia/gstreamer/subprojects/gstreamer/plugins/elements/gstdownloadbuffer.h`
- **Purpose:** Declares `GstDownloadBuffer` state and config structures.
- **Important symbols/config:** `GstDownloadBufferSize`, sparse file pointers/positions, buffering/rate metrics, temp-file fields, stored stream/segment events.
- **Dependencies:** `GstElement`, `GstSparseFile`, GLib timers/sync primitives.
- **Integration role:** State schema supporting both push-task and pull-getrange operation.
- **Risks:** Many mutable fields across threads; correctness depends on strict `qlock` usage.
- **Study notes:** Use header as a map for diagnosing buffering percentage and seek behavior.

## `sources/multimedia/gstreamer/subprojects/gstreamer/plugins/elements/gstelements_private.c`
- **Purpose:** Shared internal utilities for multiple elements (flag/meta string formatting and robust writev wrappers).
- **Important symbols/config:** `gst_buffer_get_flags_string`, `gst_buffer_get_meta_string`, `gst_writev_*` APIs, transient-error handling (`EINTR`, `EAGAIN`, optional `EACCES` retry window), cross-platform iovec/write fallbacks.
- **Dependencies:** POSIX I/O, optional `writev`, `GstPoll`, buffer/memory map APIs.
- **Integration role:** Centralized sink-side write logic (used by `fdsink` and potentially similar elements).
- **Risks:** Partial-write bookkeeping is intricate; vector-shift math in buffer-list path is error-prone and worth focused verification.
- **Study notes:** Validate boundary handling around `GST_IOV_MAX`, retry loops, and pointer adjustments after partial writes.

## `sources/multimedia/gstreamer/subprojects/gstreamer/plugins/elements/gstelements_private.h`
- **Purpose:** Internal declarations for helpers in `gstelements_private.c`.
- **Important symbols/config:** exported internal prototypes for flag/meta string and `gst_writev_*`.
- **Dependencies:** `gst/gst.h`.
- **Integration role:** Private contract shared by core element implementations.
- **Risks:** Signature drift between header/impl would break multiple elements; not public API.
- **Study notes:** Small but high-impact due to reuse across I/O-heavy elements.

## `sources/multimedia/gstreamer/subprojects/gstreamer/plugins/elements/gstfakesink.c`
- **Purpose:** Implements `fakesink`, a `GstBaseSink` that consumes and discards buffers/events, mainly for testing.
- **Important symbols/config:** Properties `silent`, `dump`, `signal-handoffs`, `drop-out-of-segment`, `num-buffers`, `state-error`; signals `handoff` and `preroll-handoff`; `last-message` diagnostics.
- **Dependencies:** BaseSink sync/event/render/query hooks; shared private debug helpers for buffer flags/meta.
- **Integration role:** Test/diagnostic sink and pipeline terminator without real output side effects.
- **Risks:** Intentional state-error injection can confuse non-test use; verbose `last-message` path includes dynamic allocation per buffer when not silent.
- **Study notes:** Watch `num-buffers_left` EOS behavior and event/render message formatting for debugging pipelines.

## `sources/multimedia/gstreamer/subprojects/gstreamer/plugins/elements/gstfakesink.h`
- **Purpose:** Declares `GstFakeSink` type, state-error enum, and signal class hooks.
- **Important symbols/config:** `GstFakeSinkStateError` enum and instance fields (`silent`, `dump`, `signal_handoffs`, `num_buffers`).
- **Dependencies:** `GstBaseSink`.
- **Integration role:** Public-facing test element API for control over sink behavior.
- **Risks:** State-error options intentionally violate normal transitions; should stay test-scoped.
- **Study notes:** Enum is marked plugin API in implementation, so compatibility matters.

## `sources/multimedia/gstreamer/subprojects/gstreamer/plugins/elements/gstfakesrc.c`
- **Purpose:** Implements `fakesrc`, a configurable synthetic `GstBaseSrc` for tests.
- **Important symbols/config:** Data mode (`allocate`/`subbuffer`), size mode (`empty`/`fixed`/`random`), fill mode (`zero`/`random`/pattern), `datarate`, `sync`, `is-live`, `format`, handoff and `last-message`.
- **Dependencies:** BaseSrc create/start/stop/get_times/event APIs, shared private helpers for debug strings.
- **Integration role:** Flexible source generator for pipeline and scheduler testing across push/pull/live/timestamp scenarios.
- **Risks:** Large randomized buffers + dump mode can be expensive; many property combinations imply broad behavior surface and test matrix.
- **Study notes:** Core data path is `gst_fake_src_create_buffer` + `gst_fake_src_create`; timestamp logic depends on `datarate` and live clock availability.

## `sources/multimedia/gstreamer/subprojects/gstreamer/plugins/elements/gstfakesrc.h`
- **Purpose:** Declares enums and state for `fakesrc`.
- **Important symbols/config:** Output/data/size/fill enums; instance config fields (`sizemin/max`, `datarate`, `sync`, `can_activate_pull`, `format`, `bytes_sent`).
- **Dependencies:** `GstBaseSrc`.
- **Integration role:** External configuration surface for test source behavior.
- **Risks:** `OutputType` is documented as currently unused, so callers relying on it may see no effect.
- **Study notes:** Header is useful for mapping property semantics to internal generator behavior.

## `sources/multimedia/gstreamer/subprojects/gstreamer/plugins/elements/gstfdsink.c`
- **Purpose:** Implements `fdsink`, a sink writing to a Unix/Win file descriptor with URI handler support (`fd://N`).
- **Important symbols/config:** `fd` property, seekability detection (`fstat`/`lseek`), render/render_list via `gst_writev_*`, unlock/flush integration with `GstPoll`, segment-byte seek handling.
- **Dependencies:** BaseSink APIs, OS fd/syscall layer, shared `gstelements_private` write helpers, URI handler interface.
- **Integration role:** Low-level sink for piping pipeline output to existing descriptors/files/sockets.
- **Risks:** Behavior differs by descriptor type (regular file vs pipe/socket); segment seeks in BYTES only; fd validity and external ownership/lifecycle are caller-sensitive.
- **Study notes:** Review `gst_fd_sink_check_fd`, `gst_fd_sink_event` (SEGMENT seek), and unlock/poll interactions for robustness.

