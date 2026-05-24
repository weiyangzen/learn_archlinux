# Research: sources/multimedia/gstreamer/subprojects/gstreamer/tests/examples/clocksync/clocksync-resync.c

Source group: `group-025301-583417446ee4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gstreamer/tests/examples/clocksync/clocksync-resync.c`

**Purpose**
- Demonstration/test app for `GstClockSync` `"resync"` signal behavior under a simulated upstream stall.
- Shows recovering timestamp offset (`ts-offset`) without changing element state, using pipeline:
  `videotestsrc ! timeoverlay ! clocksync ! autovideosink`.

**Important symbols / configuration**
- `TestData`:
  - `clocksync`: element handle used for property/signal control.
  - `sinkpad`: pad where downstream blocking probe is attached.
  - `block_id`: probe ID for later removal.
- `bus_call(...)`: handles `EOS` and `ERROR`, exits main loop.
- `timeout_cb(...)`: after 5s, attaches `GST_PAD_PROBE_TYPE_BLOCK_DOWNSTREAM` to `clocksync` sink pad.
- `after_blocking_timeout_cb(...)`: after another 5s, emits `"resync"`, removes probe, schedules shutdown in 10s.
- `shutdown_cb(...)`: quits main loop.
- Key property: `g_object_set(clocksync, "sync-to-first", TRUE, NULL);`
  - Comment notes `"resync"` is only effective when `sync-to-first` is enabled.
- Pipeline string:
  - `autovideosink sync=false` (sink not clock-synced itself, isolating `clocksync` behavior).

**Dependencies**
- GStreamer core (`<gst/gst.h>`), GLib main loop/timers/signals.
- Runtime availability of `videotestsrc`, `timeoverlay`, `clocksync`, `autovideosink` plugins.

**Integration role**
- Lives in `tests/examples`, so it is an instructional/validation example rather than production library code.
- Useful for developers integrating `GstClockSync` in pipelines where running-time progression can become non-linear (stalls, gaps).

**Risks / caveats**
- No NULL checks after `gst_bin_get_by_name` / `gst_element_get_static_pad`; malformed pipeline or missing element name would crash.
- Uses timed sequencing assumptions (5s block, 5s unblock); behavior can vary with system load.
- `autovideosink sync=false` may hide end-to-end sync effects seen in real playback pipelines.
- Probe callback is no-op; this intentionally blocks via probe type only, but may be misunderstood as “processing” probe logic.

**Study notes**
- Good reference for dynamic runtime control with:
  - pad probes (`gst_pad_add_probe` / `gst_pad_remove_probe`),
  - signal emission (`g_signal_emit_by_name(..., "resync")`),
  - timer-driven fault injection.
- Confirms a pattern: stall simulation + explicit resync trigger + continued PLAYING state.

---

### `sources/multimedia/gstreamer/subprojects/gstreamer/tests/examples/clocksync/meson.build`

**Purpose**
- Build definition for the example executable `clocksync-resync`.

**Important symbols / configuration**
- `executable('clocksync-resync', 'clocksync-resync.c', ...)`
- `install: false`: example is built for test/dev use, not installed system-wide.
- `dependencies: [gst_dep]`: links against GStreamer dependency bundle defined elsewhere.
- `c_args: gst_c_args`: applies project-level GStreamer C compiler flags.

**Dependencies**
- Meson build system.
- Predefined `gst_dep` and `gst_c_args` from parent/subproject build context.

**Integration role**
- Hooks this example into the GStreamer subproject build graph.
- Keeps example aligned with shared compiler/linker settings used by other GStreamer components.

**Risks / caveats**
- Relies on external Meson variables (`gst_dep`, `gst_c_args`); breakage occurs if parent context changes.
- `install: false` means downstream users won’t get this binary unless they build the tree manually.

**Study notes**
- Minimal Meson target; good template for adding small GStreamer example tools in the same directory.

