# Research: sources/multimedia/gstreamer/subprojects/gstreamer/tests/examples/streamiddemux/streamiddemux-stream.c

Source group: `group-025308-ee770acf04df`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gstreamer/tests/examples/streamiddemux/meson.build`

**Purpose**
- Defines a single test/example binary: `streamiddemux-stream` from `streamiddemux-stream.c`.
- Marked `install: false`, so it is for in-tree example/testing, not runtime installation.

**Important symbols/config**
- `dependencies: [gst_dep, gmodule_dep, mathlib]`
- `c_args: gst_c_args`

**Dependencies / integration role**
- Ties this example into GStreamer’s Meson test/examples build graph.
- Uses common project-level dependency objects (`gst_dep`, `gmodule_dep`) and shared compile flags (`gst_c_args`).

**Risks / notes**
- Build correctness depends on upstream Meson variables being defined in parent scopes.
- No per-target warning/strictness flags here; quality gates rely on global project config.

---

### `sources/multimedia/gstreamer/subprojects/gstreamer/tests/examples/streamiddemux/streamiddemux-stream.c`

**Purpose**
- End-to-end GStreamer example that stress-tests stream ID mux/demux behavior with `NUM_STREAM` (13) concurrent audio branches.
- Pipeline shape (logical):  
  `audiotestsrc -> audioconvert -> capsfilter -> vorbisenc -> oggmux -> funnel -> streamiddemux -> queue -> streamsynchronizer -> filesink`

**Important symbols/configuration**
- `NUM_STREAM 13`: fixed fan-out width for all arrays and loops.
- `App` struct: stores all per-stream and shared elements/pads/probe IDs.
- `pad_added_cnt` (global): increments as demux emits dynamic source pads.
- `src_pad_added_cb`: links each new demux pad into `queue[i]`, then installs downstream blocking probe on `queue src`.
- `blocked_cb`: intended barrier point; once all outputs are blocked, calls `sink_do_reconfigure`.
- `sink_do_reconfigure`: requests `streamsynchronizer` sink pads, finds linked src pads via internal-links iterator, then links queue->sync->filesink.
- Runtime params:
  - `audiotestsrc.wave = stream index`
  - `audiotestsrc.num-buffers = 2000`
  - `caps = "audio/x-raw,channels=1;"`
  - file outputs: `filesink_<idx>.ogg`

**Dependencies**
- GStreamer core API (`gst/gst.h`) and dynamic pad/probe/event loop patterns.
- Elements expected from installed plugins: `audiotestsrc`, `audioconvert`, `capsfilter`, `vorbisenc`, `oggmux`, `funnel`, `streamiddemux`, `streamsynchronizer`, `queue`, `filesink`.
- GLib main loop and signals (`g_main_loop_*`, `g_signal_connect`).

**Integration role**
- Serves as a focused regression/example harness for `streamiddemux` + `streamsynchronizer` interaction under multi-stream dynamic pad handling.
- Demonstrates delayed sink-side relinking using pad blocking probes.

**Risks / correctness concerns visible in snippet**
- Likely bug in `blocked_cb`:
  - checks `if (app->queue_srcpad[i] == FALSE)` instead of `app->pad_blocked[i]`, so “all blocked” logic is wrong.
- `set_blocked(app, blocked)` ignores `blocked` argument; always removes probes.
- `pad_added_cnt` has no bounds guard vs `NUM_STREAM`.
- Iterator/pad/resource hygiene issues:
  - `sink_do_reconfigure` creates iterator per loop but frees only once after loop.
  - Several acquired refs/caps/allocated strings are not released (`gst_caps_unref`, pad unrefs, `g_free` for `g_strdup_printf` result).
- Error handling is minimal:
  - `bus_call` exits on error/EOS but does not print diagnostics.
  - Most `gst_pad_link*` / factory-make return values are unchecked.

**Study notes**
- Good file to study dynamic pad choreography: `pad-added` callback + blocking probe + deferred relink.
- Compare with other GStreamer examples for proper probe-state tracking and refcount cleanup patterns.
- If used beyond toy/regression scope, add bounds checks, link-result checks, and cleanup/unref discipline.

