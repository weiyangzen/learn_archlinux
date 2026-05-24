# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/app/app-prelude.h

Source group: `group-024737-755c79da198e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/app/app-prelude.h`
- Purpose: Export/import and deprecation prelude for `gst-app` public API.
- Important symbols/configuration: `GST_APP_API` switches between `GST_API_EXPORT` and `GST_API_IMPORT` via `BUILDING_GST_APP`; deprecation macros (`GST_APP_DEPRECATED*`) are gated by `GST_DISABLE_DEPRECATED`.
- Dependencies: `<gst/gst.h>` for core visibility and GLib deprecation macros.
- Integration role: Included by public headers so ABI/export and deprecation semantics are consistent for library build vs consumer build.
- Risks: Wrong `BUILDING_GST_APP` define causes symbol visibility/link issues; deprecation gating can silently hide warnings.
- Study notes: This file is policy glue, not runtime logic.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/app/app.h`
- Purpose: Convenience umbrella include for app library users.
- Important symbols/configuration: Includes `gstappsrc.h` and `gstappsink.h` only.
- Dependencies: Public appsrc/appsink headers.
- Integration role: Single entry point for C consumers and GIR `--c-include`.
- Risks: Minimal; mostly include-order/packaging correctness.
- Study notes: Good top-level include when auditing public surface area.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/app/gstappsink.c`
- Purpose: Implements `GstAppSink` (`GstBaseSink` subclass) for pulling samples/events from pipelines in application space.
- Important symbols/configuration: Private state (`GstAppSinkPrivate`) tracks queue, caps/segment, EOS/flush, wait flags, queue stats, leaky mode, counters (`in/out/dropped`), callbacks, `silent`; properties include queue limits (`max-buffers/max-bytes/max-time`), `leaky-type`, `emit-signals`, `wait-on-eos`, current-level metrics, and deprecated `drop`; signals/actions include `new-sample`, `new-preroll`, `new-serialized-event`, `pull-*`, `try-pull-*`, `propose-allocation`.
- Dependencies: GStreamer core/base APIs (`GstBaseSink`, events, queries, segments, caps), `gstapputils` queue accounting, `GstVecDeque`, GLib threading primitives.
- Integration role: Sink-side app boundary: streaming thread enqueues buffers/events, app thread pulls via blocking/timed APIs or callbacks/signals; also URI handler protocol `appsink`.
- Risks: Threading/lock ordering correctness is critical (mutex/cond wait with unlock paths), queue growth if limits unset and app is slow, EOS wait behavior can stall if `wait-on-eos=TRUE` with no consumer, mixed event/sample queue requires caller type checks (`try_pull_object`), deprecation mismatch in docs (`set_drop` text references appsrc getter).
- Study notes: Key flow to trace is `render_common` enqueue + backpressure/leak policy, then `try_pull_object` dequeue conversion to `GstSample`; this explains memory behavior and latency.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/app/gstappsink.h`
- Purpose: Public API/type declarations for `GstAppSink`.
- Important symbols/configuration: Type macros, `GstAppSinkCallbacks` and binding-friendly `GstAppSinkSimpleCallbacks` (since 1.28), pull APIs (`pull_sample`, `try_pull_object`, etc.), queue/counter/leaky APIs, deprecated `set/get_drop`.
- Dependencies: `gst/gst.h`, `gst/base/gstbasesink.h`, `app-prelude.h`, `gstappsrc.h` (for shared `GstAppLeakyType`).
- Integration role: Contract used by applications and language bindings for sink pull/callback patterns.
- Risks: ABI padding constraints noted in class struct (“new_event missing as we ran out padding”); callback threading is streaming-thread context and can surprise consumers.
- Study notes: Header annotations (`Since`, transfer semantics) are important for versioned bindings and ownership safety.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/app/gstappsrc.c`
- Purpose: Implements `GstAppSrc` (`GstBaseSrc` subclass) for injecting app-provided buffers/samples/events into a pipeline.
- Important symbols/configuration: `GstAppSrcPrivate` stores queue, delayed events, caps/segments, stream mode, queue limits, latency, block/leaky behavior, EOS/flush, counters, callbacks; properties include `caps`, `size`, `duration`, `stream-type`, `format`, queue limit knobs, `block`, `emit-signals`, `handle-segment-change`, `leaky-type`, and current-level/counter metrics; action signals: `push-buffer`, `push-buffer-list`, `push-sample`, `end-of-stream`; data signals: `need-data`, `enough-data`, `seek-data`.
- Dependencies: GStreamer base source APIs (`create`, `negotiate`, `do_seek`, queries/events), `gstapputils` accounting, `GstVecDeque`, GLib locks/conds.
- Integration role: Source-side app boundary: app pushes data; streaming thread (`create`) pops queue, performs caps/segment/event ordering, emits demand signals, handles random-access seeking callbacks.
- Risks: Backpressure semantics are nuanced (`block` + `enough-data` + leaky policy), incorrect caps/segment handling can break downstream negotiation, random-access mode requires correct seek callback behavior or flow errors, timestamp auto-fill (`do-timestamp`) before PLAYING may be inaccurate (warned), thread-safety around callback replacement and queue flush is subtle.
- Study notes: Core control loop is `gst_app_src_create` + `gst_app_src_push_internal`; understanding delayed event/caps/segment ordering is key to debugging downstream behavior.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/app/gstappsrc.h`
- Purpose: Public API/type declarations for `GstAppSrc`.
- Important symbols/configuration: `GstAppStreamType` (stream/seekable/random-access), `GstAppLeakyType` (none/upstream/downstream), push/EOS APIs, queue/latency/caps controls, classic callbacks and simple callbacks (since 1.28).
- Dependencies: `gst/gst.h`, `gst/base/gstpushsrc.h`, `app-prelude.h`, generated `app-enumtypes.h`.
- Integration role: Defines how applications feed data and receive demand/seek callbacks, including ABI-facing enums and ownership rules.
- Risks: Callback docs imply threading expectations that callers must honor; wrong stream-type/caps choices lead to seek/negotiation issues.
- Study notes: This header is the authoritative contract for application-provided source behavior.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/app/gstapputils.c`
- Purpose: Shared queue accounting helpers for appsrc/appsink.
- Important symbols/configuration: `gst_queue_status_info_reset`, `gst_queue_status_info_is_full`, `gst_queue_status_info_push_event`, `gst_queue_status_info_push`, `gst_queue_status_info_pop`; tracks bytes, buffer count, event count, and time-level via running-time conversion.
- Dependencies: GStreamer miniobject/buffer/event/segment utilities; logging macros.
- Integration role: Centralized logic used by both app elements to enforce limits and expose current-level properties consistently.
- Risks: Time-level calculation depends on valid timestamps/segments; segment resets or missing timestamps can make time-based fullness less intuitive.
- Study notes: If queue metrics look wrong, inspect segment format/time clipping paths here first.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/app/gstapputils.h`
- Purpose: Internal/shared declarations for queue status bookkeeping.
- Important symbols/configuration: `GstQueueStatusInfo` struct (`queued_bytes`, `queued_buffers`, `queued_time`, `num_events`, running-time markers) and helper prototypes.
- Dependencies: `<gst/gst.h>`.
- Integration role: Shared internal interface between `gstappsrc.c` and `gstappsink.c`.
- Risks: Not a public installed header here; API shape changes affect both C files simultaneously.
- Study notes: Small file but central to queue-level observability.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/app/meson.build`
- Purpose: Build/install/package definition for `libgstapp`.
- Important symbols/configuration: Builds library from `gstappsrc.c`, `gstappsink.c`, `gstapputils.c`; generates enum types via `gnome.mkenums_simple` from `gstappsrc.h`; installs headers under `gstreamer-1.0/gst/app`; compiles with `-DBUILDING_GST_APP`; links against `gst_base_dep`; creates pkg-config package `gstreamer-app-1.0`; optional GIR generation with namespace `GstApp`.
- Dependencies: Meson, GObject Introspection tooling, core GStreamer deps (`gst_dep`, `gst_base_dep`).
- Integration role: Connects source/public headers to distributed shared library, pkg-config, override dependency, and introspection artifacts.
- Risks: Enum generation source list currently only `gstappsrc.h` (if enums move, generation must be updated); GIR/static build conditionals can diverge artifacts across build modes.
- Study notes: For packaging or ABI changes, this file is the control point.

