# Research: sources/multimedia/gstreamer/subprojects/gstreamer/libs/gst/base/gstaggregator.h

Source group: `group-025252-628d63379cd3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gstreamer/libs/gst/base/README`

- **Purpose**: Minimal roadmap note for `gst/base` classes; currently only mentions `GstBaseSink`.
- **Important symbols/config**: None; comment suggests uncertainty about generic pull-mode support in `GstBaseSink`.
- **Dependencies**: N/A (documentation fragment).
- **Integration role**: Historical/maintainer note, not API-defining.
- **Risks**: High ambiguity; not reliable as design guidance.
- **Study notes**: Treat as stale context and rely on headers/source for behavior.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gstreamer/libs/gst/base/base-prelude.h`

- **Purpose**: Export/import and deprecation macro prelude for `gst-base` public headers.
- **Important symbols/config**:
  - `GST_BASE_API`: resolves to `GST_API_EXPORT` when `BUILDING_GST_BASE`, otherwise `GST_API_IMPORT`.
  - Deprecation macros: `GST_BASE_DEPRECATED`, `GST_BASE_DEPRECATED_FOR`, `GST_BASE_DEPRECATED_TYPE`, `..._TYPE_FOR`.
  - Controlled by `GST_DISABLE_DEPRECATED`.
- **Dependencies**: `<gst/gst.h>` and core GLib deprecation macros (`G_DEPRECATED`, etc.).
- **Integration role**: ABI boundary for the whole `gst/base` library; all public headers should include this.
- **Risks**: Mis-set `BUILDING_GST_BASE` or deprecation toggles can break symbol visibility or warning behavior.
- **Study notes**: Central place to understand binary visibility policy across the library.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gstreamer/libs/gst/base/base.h`

- **Purpose**: Umbrella include for the `gst-base` library APIs.
- **Important symbols/config**: Pulls in base abstractions (`GstBaseSrc/Sink/Transform/Parse`, `GstAggregator`, `GstAdapter`, readers/writers, queue helpers, typefind helpers).
- **Dependencies**: `base-prelude.h` plus all listed component headers.
- **Integration role**: Consumer-facing “single include” entrypoint.
- **Risks**: Broad include surface may increase compile-time coupling.
- **Study notes**: Good inventory of what `gst-base` exports publicly.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gstreamer/libs/gst/base/gstadapter.c`

- **Purpose**: Implements `GstAdapter`, a byte-stream adapter over queued `GstBuffer`s for fixed-size reads/scans.
- **Important symbols/config**:
  - Internal state: `bufqueue` (`GstVecDeque`), `size`, `skip`, `assembled_data`, timestamp/offset tracking, discontinuity tracking.
  - Core APIs: `push/map/unmap/copy/flush/take`, buffer/list variants (`*_buffer[_fast]`, `*_list`, `*_buffer_list`), availability checks.
  - Metadata/time helpers: `prev_pts/dts/offset`, `*_at_offset`, `*_at_discont`, `distance_from_discont`.
  - Scan APIs: `gst_adapter_masked_scan_uint32[_peek]`.
  - `DEFAULT_SIZE` for assembled scratch buffer.
- **Dependencies**: GObject, GstBuffer/GstMeta APIs, `gst_private.h`, `gstqueuearray`/`GstVecDeque`.
- **Integration role**: Shared utility for parsers/demuxers/decoders needing re-chunking and stream parsing over arbitrary upstream buffer boundaries.
- **Risks**:
  - **Not MT-safe** by design; caller must serialize access.
  - `map()` pointers are short-lived and invalid after next adapter operation.
  - Performance cliffs when frequent reassembly/copy occurs.
  - Correctness depends on caller honoring `flush/clear` on discontinuity/flush/eos/state transitions.
- **Study notes**: Distinguish copy-heavy paths (`take`, assembled buffer) vs zero/min-copy paths (`*_fast`, list APIs). Timestamp-distance tracking is key for deriving sample timestamps.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gstreamer/libs/gst/base/gstadapter.h`

- **Purpose**: Public API contract for `GstAdapter`.
- **Important symbols/config**:
  - Type macros and opaque structs (`GstAdapter`, `GstAdapterClass`).
  - Full API surface matching `.c` (byte access, buffer/list extraction, timing/offset introspection, masked scan).
  - Autoptr cleanup: `G_DEFINE_AUTOPTR_CLEANUP_FUNC(GstAdapter, gst_object_unref)`.
- **Dependencies**: `<gst/gst.h>`, `base-prelude.h`.
- **Integration role**: Stable ABI-facing declaration used by plugins/elements.
- **Risks**: API misuse (ownership, size preconditions) can cause flow bugs or assertions.
- **Study notes**: Start here for call contracts; cross-check implementation for performance characteristics of similarly named variants (`take_buffer` vs `take_buffer_fast`).

---

## FILE: `sources/multimedia/gstreamer/subprojects/gstreamer/libs/gst/base/gstaggregator.c`

- **Purpose**: Implements `GstAggregator`/`GstAggregatorPad` base classes for mixers/muxers aggregating multiple sink-pad streams into one src stream.
- **Important symbols/config**:
  - Heavy concurrency model with explicit lock ordering (`PAD_LOCK`, `PAD_FLUSH_LOCK`, `SRC_LOCK`, object locks).
  - Core loop: queue serialized events/queries per pad, wait until pads are ready (or timeout in live mode), negotiate, call subclass `aggregate()`.
  - Mandatory downstream ordering handled centrally: stream-start, caps, segment, EOS (`gst_aggregator_finish_buffer[_list]`, `gst_aggregator_push_src_event`).
  - Live/latency logic: properties `latency`, `min-upstream-latency`, start-time selection enum/property, force-live, ignore-inactive-pads.
  - Negotiation/allocation hooks: `update_src_caps`, `fixate_src_caps`, `negotiate`, `decide_allocation`, `prepare_allocator`, `propose_allocation`.
  - Pad queue accounting and consumption signals (`buffer-consumed`, current-level-* properties).
  - GAP handling: converts GAP events to GAP/DROPPABLE buffers, optional missing-data meta.
- **Dependencies**: GstElement/Pads/Events/Queries/Clock/Segment/Caps/BufferPool/Allocator; GLib threading primitives.
- **Integration role**: Core infrastructure for higher-level aggregators (audio/video mixers, muxers), abstracting sync, event ordering, flow/error handling, and pad lifecycle.
- **Risks**:
  - Concurrency complexity: lock ordering violations can deadlock.
  - Subclass contract sensitivity: must chain up on key virtuals and call `gst_aggregator_selected_samples()` correctly.
  - Live-mode edge cases: timeout-driven aggregation, inactive pad handling, latency reconfiguration.
  - Flush/seek interleavings are subtle; wrong subclass behavior can stall or desync.
- **Study notes**: Understand three phases: pre-queue (sink event/query), src task aggregate loop, and finalize push path. For subclassing, mandatory focus is `aggregate()`, optional `clip()` and caps/allocation hooks.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gstreamer/libs/gst/base/gstaggregator.h`

- **Purpose**: Public API and subclassing contract for `GstAggregator` and `GstAggregatorPad`.
- **Important symbols/config**:
  - Type macros and structs for aggregator/pad.
  - `GstAggregatorClass` vfunc table: mandatory `aggregate`, numerous optional hooks (event/query, clipping, caps/allocation negotiation, pad creation, timing).
  - Public helper APIs: finish/push/set caps, latency set/get, allocator/pool access, segment update, sample-selection signal integration, inactive-pad/live controls.
  - Enum `GstAggregatorStartTimeSelection` (`ZERO`, `FIRST`, `SET`, `NOW`).
- **Dependencies**: `gst.h`, `base-prelude.h`.
- **Integration role**: Defines how plugin authors implement robust multi-input aggregation while reusing base-class control flow.
- **Risks**:
  - Misinterpreting ownership/transfer annotations in vfuncs and APIs.
  - Overriding vfuncs without chaining to parent can break mandatory semantics.
  - Using non-`GstAggregatorPad` pad types violates assumptions.
- **Study notes**: Treat this as the authoritative subclassing checklist; pair each overridden vfunc with corresponding behavior in `gstaggregator.c`.

