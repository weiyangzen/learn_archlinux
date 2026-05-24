# Research: sources/multimedia/gstreamer/subprojects/gstreamer/plugins/elements/gstoutputselector.h

Source group: `group-025269-02c4c70bdf0d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gstreamer/plugins/elements/gstmultiqueue.c`
- **Purpose:** Implements `multiqueue`, a multi-stream queue element with request `sink_%u` pads and paired `src_%u` pads, designed to prevent per-stream starvation and handle non-linked outputs gracefully.
- **Important symbols/config:** `GstSingleQueue` (per-stream state), `GstMultiQueueItem` (queued object wrapper with ordering ID), `GstMultiQueuePad` (pad subclass with per-pad properties), properties like `max-size-*`, `use-buffering`, `low/high-watermark`, `sync-by-running-time`, `use-interleave`, `unlinked-cache-time`, `min-interleave-time`, and signals `underrun`/`overrun`.
- **Dependencies:** GStreamer core (`GstElement`, pads, segments, events/queries), `GstDataQueue`, GLib threading primitives (`GMutex`, `GCond`, atomics, weak refs), plugin registration via `gstcoreelementselements.h`.
- **Integration role:** Core fan-in/fan-out buffering primitive for demuxed multi-track pipelines; coordinates fairness/timing across streams and supports dynamic pad lifecycle in PLAYING.
- **Risks:** High concurrency complexity (global `qlock` + `reconf_lock` ordering is critical), subtle `srcresult`/EOS/drop state machine, serialized query waiting can deadlock if invariants regress, and dynamic queue growth (`max_size.visible` bumping) can mask upstream/downstream imbalance.
- **Study notes:** Compare with `gstqueue.c` for shared timing logic (`apply_segment`, `apply_buffer`, running-time conversion); focus on `compute_high_id`, `compute_high_time`, and `wake_up_next_non_linked` for non-linked throttling behavior; `extra-size-*` is explicitly marked not implemented.

### FILE: `sources/multimedia/gstreamer/subprojects/gstreamer/plugins/elements/gstmultiqueue.h`
- **Purpose:** Declares `GstMultiQueue`/`GstMultiQueueClass` and internal state layout used by `gstmultiqueue.c`.
- **Important symbols/config:** `sync_by_running_time`, `use_interleave`, queue list/cookie, `max_size`/`extra_size`, buffering thresholds/percent, global ordering (`counter`, `highid`, `high_time`), locks (`qlock`, `reconf_lock`, `buffering_post_lock`), interleave tracking, and `unlinked_cache_time`.
- **Dependencies:** `gst/gst.h`, `gst/base/gstdataqueue.h`, GLib types.
- **Integration role:** Private implementation contract between class init/runtime code and per-queue logic; exposes plugin API type registration.
- **Risks:** Header presents internal fields (ABI-sensitive internals); macro `GST_IS_MULTI_QUEUE_CLASS(obj)` appears to reference `klass` instead of `obj`, which is error-prone if used.
- **Study notes:** Lock comments in struct are important for understanding race boundaries in `.c`.

### FILE: `sources/multimedia/gstreamer/subprojects/gstreamer/plugins/elements/gstoutputselector.c`
- **Purpose:** Implements `output-selector`, routing one sink stream to one of multiple request src pads (`src_%u`) with runtime pad switching.
- **Important symbols/config:** Properties `active-pad`, `resend-latest`, `pad-negotiation-mode` (`NONE`/`ALL`/`ACTIVE`); `pending_srcpad` vs `active_srcpad` switch model; stored `segment`/`segment_seqnum`; cached `latest_buffer` for resend.
- **Dependencies:** GStreamer pad/event/query APIs, sticky-event forwarding, element class/pad template registration.
- **Integration role:** Dynamic output routing component for branch switching without rebuilding topology; supports renegotiation strategy via pad negotiation mode.
- **Risks:** Switch only succeeds when target pad is linked; resend path pushes cached buffer without extra scheduling control; frequent pad-switch churn can repeatedly trigger segment/sticky replay; correctness relies on object lock discipline around pending/active pad and latest buffer.
- **Study notes:** `gst_output_selector_chain()` intentionally rechecks `pending_srcpad` in a loop to avoid pushing to a stale pad after probe-triggered switch; seek dedup via `segment_seqnum` prevents duplicate SEEK propagation.

### FILE: `sources/multimedia/gstreamer/subprojects/gstreamer/plugins/elements/gstoutputselector.h`
- **Purpose:** Declares `GstOutputSelector` object/class and `GstOutputSelectorPadNegotiationMode` enum.
- **Important symbols/config:** Fields for sink pad, active/pending src pads, pad count, negotiation mode, current segment state, resend-latest buffer cache.
- **Dependencies:** `gst/gst.h`.
- **Integration role:** Type/interface contract for the selector implementation and plugin API enum exposure.
- **Risks:** Struct exposes operational internals directly; behavior depends on locking through `GST_OBJECT_LOCK` in `.c` (no explicit mutex members here).
- **Study notes:** Enum semantics are central to CAPS/event forwarding behavior and should be mapped directly to query/event code paths in `.c`.

### FILE: `sources/multimedia/gstreamer/subprojects/gstreamer/plugins/elements/gstqueue.c`
- **Purpose:** Implements single-stream `queue` element for thread decoupling with bounded buffering, optional leaking, thresholds, and serialized event/query handling.
- **Important symbols/config:** Properties for current levels, `max-size-*`, `min-threshold-*`, `leaky`, `silent`, `flush-on-eos`, `notify-levels`; signals `underrun`, `running`, `overrun`, `pushing`; queue storage `GstVecDeque` with `GstQueueItem`.
- **Dependencies:** GStreamer core, `gstqueue.h`, `gstqueuearray.h`, GLib mutex/condvars, debug categories.
- **Integration role:** Fundamental buffering primitive in pipelines; provides backpressure control and latency/position adjustments on src queries.
- **Risks:** Complex state transitions around FLUSH/EOS/NOT_LINKED/`unexpected`; serialized query waiting depends on task progress and condition signaling; leaky modes intentionally alter continuity (`DISCONT`) and can drop data/events.
- **Study notes:** Core control flow is `chain` enqueue + src task `gst_queue_loop` dequeue; compare its time accounting and sticky-event flush behavior with `multiqueue` to understand shared design lineage and divergence.

### FILE: `sources/multimedia/gstreamer/subprojects/gstreamer/plugins/elements/gstqueue.h`
- **Purpose:** Declares `GstQueue` type, queue size struct, leaky mode enum, and class signals.
- **Important symbols/config:** `GstQueueSize`, `GstQueueLeaky`, state fields (`srcresult`, `eos`, `unexpected`), thresholds/max/current levels, queue/deque, synchronization primitives, segment/time-tracking fields, query synchronization fields, `flush_on_eos`.
- **Dependencies:** `gst/gst.h`, `gst/base/gstqueuearray.h`.
- **Integration role:** Internal runtime contract used heavily by `gstqueue.c` for lock-protected producer/consumer behavior.
- **Risks:** Large private-state surface in header increases maintenance risk; many fields are concurrency-sensitive and must stay consistent with lock/macros in implementation.
- **Study notes:** `GST_QUEUE_CLEAR_LEVEL` and condition-variable fields (`item_add`, `item_del`, `query_handled`) are key to understanding queue wake/sleep behavior.

