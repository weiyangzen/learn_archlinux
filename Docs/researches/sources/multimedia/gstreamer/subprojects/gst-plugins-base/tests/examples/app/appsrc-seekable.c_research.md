# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/examples/app/appsrc-seekable.c

Source group: `group-024847-b68eece5b699`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/examples/app/appsink-src.c`
- **Purpose**: Demonstrates bridging two pipelines by pulling raw audio from `appsink` and pushing copied buffers into `appsrc` for playback.
- **Important symbols/config**:
  - `audio_caps`: fixed raw audio format (`S16LE`, mono, `8000 Hz`).
  - `ProgramData`: holds source/sink pipelines and `GMainLoop`.
  - `on_new_sample_from_sink()`: `pull_sample` -> `gst_buffer_copy` -> `gst_app_src_push_buffer`.
  - `on_source_message()` forwards source EOS to sink `appsrc` via `gst_app_src_end_of_stream`.
  - `sync=false`, `emit-signals=true` on `appsink`; `format=GST_FORMAT_TIME` on `appsrc`.
- **Dependencies**: GStreamer core (`gst/gst.h`), app library (`gstappsrc`, `gstappsink`), GLib main loop/file utils.
- **Integration role**: Example test app showing app-level relay of decoded media between separate pipelines with explicit bus handling.
- **Risks**:
  - Explicit buffer copy per sample adds CPU/memory overhead.
  - `appsrc` is non-blocking by default; can queue entire file in memory.
  - Minimal error detail logging (`Received error` only).
- **Study notes**: Good baseline for understanding `appsink` signal-driven pull and cross-pipeline EOS propagation.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/examples/app/appsink-src2.c`
- **Purpose**: Same relay pattern, but uses `gst_app_src_push_sample()` so sample caps are forwarded automatically.
- **Important symbols/config**:
  - `on_new_sample_from_sink()`: pushes `GstSample` directly (no manual buffer copy/caps string).
  - Source pipeline: `audiotestsrc num-buffers=200 ! wavenc ! wavparse ! appsink`.
  - Sink pipeline: `appsrc ! audioconvert ! audioresample ! autoaudiosink`.
  - `appsrc format=GST_FORMAT_TIME`.
- **Dependencies**: Same as previous file (GStreamer core + app API + GLib).
- **Integration role**: Demonstrates a cleaner appsrc ingestion API (`push_sample`) and dynamic caps handoff.
- **Risks**:
  - Same backpressure/memory growth concern if `appsrc` not set to block.
  - Still light on structured error reporting.
- **Study notes**: Compare directly with `appsink-src.c` to see when `push_sample` can replace manual caps/buffer handling.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/examples/app/appsrc-ra.c`
- **Purpose**: Shows `appsrc` in **random-access** mode feeding `playbin` from an mmapped file with seek support.
- **Important symbols/config**:
  - `App` state includes mapped file data, length, and current `offset`.
  - `feed_data()`: serves exactly requested size and sets `GST_BUFFER_OFFSET` / `OFFSET_END`.
  - `seek_data()`: updates offset on seek requests.
  - `found_source()`: gets playbin-created `appsrc`, sets `"size"` and `stream-type=random-access`.
  - Uses `deep-notify::source` to hook internal `appsrc`.
- **Dependencies**: GStreamer core/playbin APIs, GLib mapped-file API, GLib main loop.
- **Integration role**: Canonical pattern for file-like byte-addressable custom source behind `appsrc://` URI.
- **Risks**:
  - Global singleton state (`s_app`) limits reuse/thread-safety.
  - `g_error("received error")` can be abrupt for test harnesses.
  - Assumes mapped file stays valid for wrapped memory lifetime.
- **Study notes**: Key distinction vs seekable/streaming examples is explicit random-access offsets and requested-size response behavior.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/examples/app/appsrc-seekable.c`
- **Purpose**: Demonstrates `appsrc` in **seekable push** mode, still seek-capable but producer chooses chunk size.
- **Important symbols/config**:
  - `CHUNK_SIZE=4096`; `feed_data()` ignores requested `size` and emits fixed-size chunks.
  - `seek_data()` supports repositioning.
  - `found_source()` sets `"size"` and `stream-type=seekable`.
- **Dependencies**: Same stack as `appsrc-ra.c`.
- **Integration role**: Models sources like HTTP range-enabled endpoints where seeking exists but data is emitted in producer-defined chunking.
- **Risks**:
  - Fixed chunk size may be suboptimal for latency/throughput in real pipelines.
  - Same global state and coarse error handling pattern.
- **Study notes**: Useful contrast with `appsrc-ra.c`: both seek, but random-access serves requested size; seekable push serves arbitrary producer chunking.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/examples/app/appsrc-stream.c`
- **Purpose**: Streaming-mode (`appsrc` default) push example with simple backpressure via `need-data`/`enough-data`.
- **Important symbols/config**:
  - `read_data()` runs in idle handler, pushes `CHUNK_SIZE=4096` from mapped file.
  - `start_feed()` adds idle source; `stop_feed()` removes it.
  - `found_source()` sets `"size"` (optional hint) and wires need/enough signals.
- **Dependencies**: GStreamer core/playbin + GLib main loop/mapped-file.
- **Integration role**: Pattern for continuous producer scheduling in main loop without seek support.
- **Risks**:
  - Main-loop idle feeding can starve other work if not tuned.
  - No explicit timestamping logic; format-dependent behavior.
- **Study notes**: Best example here for understanding appsrc backpressure control hooks.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/examples/app/appsrc-stream2.c`
- **Purpose**: Streaming-mode **pull-style** example: feed only when `need-data` fires (no idle producer loop).
- **Important symbols/config**:
  - `feed_data()` pushes one fixed-size chunk per callback.
  - `found_source()` only connects `need-data`; no `enough-data` handler needed.
  - Comments call out live-source usage and optional `do-timestamp`.
- **Dependencies**: Same as `appsrc-stream.c`.
- **Integration role**: Minimal-latency/minimal-queue source pattern for event-driven producers.
- **Risks**:
  - Still no flow-return handling beyond basic progression.
  - Timestamping left to integrator; can cause A/V sync issues in real live cases.
- **Study notes**: Compare with `appsrc-stream.c` to understand scheduling tradeoff: callback-driven pull vs idle-driven push.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/examples/app/appsrc_ex.c`
- **Purpose**: Minimal in-process pipeline linking `appsrc -> identity -> appsink`, round-tripping synthetic buffers.
- **Important symbols/config**:
  - Constructs pipeline manually (`gst_pipeline_new`, `gst_element_factory_make`, `gst_element_link`).
  - Pushes 10 buffers (`100` bytes each) with deterministic byte patterns.
  - Uses `gst_app_src_end_of_stream()` and drains sink via `gst_app_sink_pull_sample()` until EOS.
- **Dependencies**: GStreamer core + appsrc/appsink API + standard C.
- **Integration role**: Sanity/teaching example for direct appsrc/appsink usage without parse-launch/playbin complexity.
- **Risks**:
  - No caps/timestamps set; fine for raw test buffers but unrealistic for media pipelines.
  - Busy loop around EOS polling/pulling may not scale.
- **Study notes**: Good first file for understanding basic appsrc/appsink control flow and object lifecycle.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/examples/app/meson.build`
- **Purpose**: Build manifest for all app examples in this directory.
- **Important symbols/config**:
  - `app_examples` list: `appsrc_ex`, `appsrc-stream`, `appsrc-stream2`, `appsrc-ra`, `appsrc-seekable`, `appsink-src`, `appsink-src2`.
  - `foreach` creates non-installed executables from `@0@.c`.
  - Uses `gst_plugins_base_args`, include dirs `[configinc, libsinc]`, deps `[gst_dep, app_dep]`.
- **Dependencies**: Meson build system + GStreamer base project dependency variables defined upstream.
- **Integration role**: Ensures these examples compile as test/example binaries during project builds.
- **Risks**:
  - File list is manual; new examples require explicit addition.
  - `install: false` means binaries won’t be packaged/deployed automatically.
- **Study notes**: This file is the authoritative map of which app examples are part of the build/test surface.

