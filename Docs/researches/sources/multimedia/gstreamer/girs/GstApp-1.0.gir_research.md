# Research: sources/multimedia/gstreamer/girs/GstApp-1.0.gir

Source group: `group-023713-6c0fd09e4bc1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/girs/GstApp-1.0.gir`

### Purpose
GI metadata for `gstreamer-app-1.0` (`libgstapp-1.0.so.0`), exposing `GstApp` APIs (mainly `AppSink` and `AppSrc`) to language bindings. It describes callable methods, properties, signals, callback types, ownership rules, and version gates.

### Important symbols and configuration
- Core types:
  - `GstApp.AppSink` (subclass of `GstBase.BaseSink`, implements `Gst.URIHandler`)
  - `GstApp.AppSrc` (subclass of `GstBase.BaseSrc`, implements `Gst.URIHandler`)
- Queue/backpressure controls:
  - `max-buffers`, `max-bytes`, `max-time`, `current-level-*`, `in/out/dropped`, `silent`
  - `AppLeakyType` enum: `none`, `upstream`, `downstream`
- Data flow APIs:
  - AppSink pull APIs: `pull_sample`, `pull_preroll`, `pull_object`, `try_pull_*`
  - AppSrc push APIs: `push_buffer`, `push_buffer_list`, `push_sample`, `end_of_stream`
- AppSrc stream configuration:
  - `AppStreamType` enum: `stream`, `seekable`, `random-access`
  - `stream-type`, `size`, `duration`, `format`, `is-live`, latency settings
- Callback models:
  - Legacy C callback structs (`AppSinkCallbacks`, `AppSrcCallbacks`, introspectable=0)
  - Binding-friendly simple callback objects (`AppSinkSimpleCallbacks`, `AppSrcSimpleCallbacks`, since 1.28)
  - `set_callbacks` and `set_simple_callbacks` are mutually exclusive.

### Dependencies
- GIR includes: `Gst-1.0`, `GstBase-1.0`
- C include: `gst/app/app.h`
- Heavy use of GLib/GObject conventions (`glib:get-property`, signals, callbacks, `DestroyNotify`, ref/unref lifetimes).

### Integration role
Acts as the ABI/API contract for introspection consumers (PyGObject, GJS, Rust GI bindings, etc.), ensuring bindings understand:
- exact method signatures,
- thread/context expectations (many signals/callbacks run on streaming thread),
- memory ownership (`transfer-ownership`, nullable),
- availability by GStreamer version (1.2/1.6/1.10/1.14/1.20/1.24/1.28/1.28.3 notes).

### Risks and footguns
- Unbounded queues can cause memory growth if app side does not drain quickly.
- Blocking behavior (`pull_*`, AppSrc `block=TRUE`) can stall producer/consumer threads.
- EOS/state handling is subtle (`NULL` return can mean EOS/stop/timeout; check `is_eos` and state).
- Thread-safety and callback semantics differ across versions; callback replacement became safer later.
- `drop` is deprecated in favor of `leaky-type`; mixed old/new usage can cause confusion.
- `pull_object`/`try_pull_object` may return different object types in future; callers must type-check.
- Caps/segment handling pitfalls:
  - AppSrc generally expects fixed caps for negotiated media.
  - `push_sample` can replace caps dynamically.
  - `handle-segment-change` currently documents time-format limitations.

### Study notes
- This GIR is auto-generated; source-of-truth behavior lives in `gstappsink.c/h` and `gstappsrc.c/h`.
- For binding work, prioritize:
  - ownership annotations,
  - signal vs callback performance tradeoffs,
  - version-gated APIs and deprecations,
  - queue and backpressure properties as primary tuning knobs.

