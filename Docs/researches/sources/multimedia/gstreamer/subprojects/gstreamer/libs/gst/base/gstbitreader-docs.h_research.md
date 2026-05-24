# Research: sources/multimedia/gstreamer/subprojects/gstreamer/libs/gst/base/gstbitreader-docs.h

Source group: `group-025255-0bfc80509eea`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gstreamer/libs/gst/base/gstbasesrc.c`

- **Purpose**: Core implementation of `GstBaseSrc`, the base class for source elements supporting push mode always, optional pull mode, live/pseudo-live timing, seek/segment handling, negotiation, and allocator/pool orchestration.
- **Important symbols/configuration**:
  - Locking discipline is explicit and critical: `STREAM_LOCK -> LIVE_LOCK -> OBJECT_LOCK`.
  - Key properties/defaults: `blocksize` (4096), `num-buffers` (-1), `do-timestamp` (false), `automatic-eos` (true).
  - `GstBaseSrcPrivate` holds concurrency-sensitive state: flushing, async start result, pending segment/stream-start/EOS/events, QoS fields, allocator/pool, pending buffer list.
  - Major lifecycle and data-path functions: `gst_base_src_start/stop`, `gst_base_src_loop`, `gst_base_src_get_range`, `gst_base_src_perform_seek`, `gst_base_src_set_flushing`, `gst_base_src_do_sync`.
- **Dependencies**: GLib threading primitives (`GMutex`, `GCond`, atomics), GObject type/property system, GStreamer core (`GstPad`, events/queries/segments, clocks, allocators, buffer pools, tasks).
- **Integration role**:
  - Provides standard source behavior for subclasses via vmethods (`create`, `alloc/fill`, `do_seek`, `query`, `event`, `prepare_allocator`, etc.).
  - Bridges app/pipeline events (`SEEK`, `FLUSH_*`, `EOS`, tag/custom) into safe streaming-state transitions.
  - Handles negotiation and ALLOCATION query to align upstream memory strategy with downstream requirements.
- **Risks**:
  - High deadlock/race risk if subclass violates lock order or unlock/unlock_stop contract.
  - EOS/flush/seek interleavings are subtle; incorrect subclass behavior can cause duplicate EOS, stalled tasks, or stale pending events.
  - Live/pseudo-live timestamp logic is easy to misuse (segment format mismatches, clock unschedule paths).
- **Study notes**:
  - Trace control flow around `gst_base_src_perform_seek()` and `gst_base_src_loop()` first; most behavior converges there.
  - Map each subclass vmethod contract to when/under which lock it is invoked.
  - Pay attention to `automatic_eos` and dynamic-size interactions (`gst_base_src_update_length`).

---

## FILE: `sources/multimedia/gstreamer/subprojects/gstreamer/libs/gst/base/gstbasesrc.h`

- **Purpose**: Public API/ABI contract for `GstBaseSrc`: type macros, instance/class structs, flags, and subclass vmethod surface.
- **Important symbols/configuration**:
  - Flags: `GST_BASE_SRC_FLAG_STARTING`, `GST_BASE_SRC_FLAG_STARTED`.
  - Instance fields expose protected runtime state (`srcpad`, live controls, `segment`, `pending_seek`, counters).
  - Class vmethods define extension points for caps negotiation, seeking, creation/allocation/fill, events/queries, allocator preparation.
  - Public helpers include live/async/format/timestamp controls, negotiation, latency query, segment APIs, allocator/pool APIs, buffer-list submission.
- **Dependencies**: `gst/gst.h`, base prelude visibility macros, GObject type system.
- **Integration role**: Header consumed by source-element subclasses; codifies what base implementation (`gstbasesrc.c`) expects and guarantees.
- **Risks**:
  - Misreading vmethod semantics (especially `unlock`/`unlock_stop`, `create` return rules) causes runtime instability.
  - ABI-sensitive struct/class layout; reserved padding indicates forward-compat commitments.
- **Study notes**:
  - Cross-reference each declared vmethod with default implementation in `.c`.
  - Treat comments on `create`, seeking, and allocator methods as behavioral requirements, not guidance.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gstreamer/libs/gst/base/gstbasetransform.c`

- **Purpose**: Core implementation of `GstBaseTransform`, handling one-sink/one-src filter elements with negotiation, allocation, in-place/non-in-place transforms, QoS, chain/getrange paths.
- **Important symbols/configuration**:
  - Private state tracks passthrough/in-place mode, negotiation caches, QoS stats, allocation objects (`pool`, `allocator`, `query`), and pad mode.
  - Default vmethod stack wires core behavior: caps transform/fixation, allocation decide/propose, query/event handlers, submit/generate pipeline.
  - Central data path: `default_submit_input_buffer()` + `default_generate_output()` + `gst_base_transform_chain()` (push) / `gst_base_transform_getrange()` (pull).
  - `PROP_QOS` toggles QoS-drop behavior.
- **Dependencies**: GStreamer pad/query/caps/allocator/buffer APIs; GLib/GObject; clock-time and segment helpers.
- **Integration role**:
  - Standardizes transform element lifecycle and negotiation flow.
  - Mediates metadata propagation (`copy_metadata`, `transform_meta`) and allocation negotiation with downstream/upstream.
  - Supports advanced subclasses that aggregate/split/drop buffers via `submit_input_buffer`/`generate_output`.
- **Risks**:
  - Pull-mode path is explicitly marked incomplete (`FIXME` around offset/size translation), so subclasses relying on strict pull semantics need caution.
  - Incorrect passthrough/in-place declarations can corrupt buffers or force unnecessary copies.
  - Allocation/meta filtering mistakes can break zero-copy or drop required metadata.
- **Study notes**:
  - Understand the two-stage default processing model (submit then generate) before subclassing.
  - Review reconfigure paths (`gst_base_transform_reconfigure_unlocked`) and how caps changes propagate to allocator setup.
  - QoS drop path (`GST_BASE_TRANSFORM_FLOW_DROPPED`) is central for realtime behavior.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gstreamer/libs/gst/base/gstbasetransform.h`

- **Purpose**: Public API/ABI contract for `GstBaseTransform`, defining subclass model, vmethods, helper APIs, and key constants.
- **Important symbols/configuration**:
  - Pad-name and pad-access macros (`GST_BASE_TRANSFORM_SINK_NAME`, `...SRC_NAME`, pad getters).
  - `GST_BASE_TRANSFORM_FLOW_DROPPED` for controlled no-output outcomes.
  - Class vmethods cover negotiation/caps, allocation negotiation, metadata strategy, transform functions, and custom submit/generate model.
  - Runtime control APIs: passthrough/in-place, QoS enable, gap-aware, passthrough preference, reconfigure sink/src, allocator/pool getters/setters.
- **Dependencies**: GStreamer base/core headers and GObject type machinery.
- **Integration role**: Primary extension interface for filter elements in `gst/base`; used by many codec/format/video/audio transforms.
- **Risks**:
  - Subclass must correctly implement either `transform` or `transform_ip`; bad combinations lead to unsupported flows.
  - Misusing `propose_allocation`/`decide_allocation` can create upstream/downstream memory mismatch.
- **Study notes**:
  - Read vmethod docs as behavioral contracts, especially around ownership (`transfer` annotations) and buffer generation semantics.
  - Keep in sync with `.c` defaults to avoid duplicating already-correct base behavior.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gstreamer/libs/gst/base/gstbitreader-docs.h`

- **Purpose**: Gtk-doc-only dummy header documenting generated/static-inline `GstBitReader` APIs that are not directly parseable from macro-generated code.
- **Important symbols/configuration**:
  - Contains `#error` guard to prevent compilation/use in runtime code.
  - Documents unchecked bit-reader helpers (`skip_*_unchecked`, `get/peek_bits_uint{8,16,32,64}_unchecked`).
- **Dependencies**: Documentation tooling context (`gtk-doc`), `GstBitReader` type from actual runtime headers.
- **Integration role**: Documentation artifact only; helps API docs completeness for inline/macro-expanded functions.
- **Risks**:
  - Including this header in build code is a hard failure by design.
  - “Unchecked” APIs imply caller must ensure bounds elsewhere; docs clarify semantics but no runtime safety here.
- **Study notes**:
  - Treat as doc metadata, not implementation source.
  - For behavior details, pair with real `gstbitreader.h`/implementation where bounds-checked variants and macros are defined.

