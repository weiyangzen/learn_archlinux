# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/interactive/benchmark-video-conversion.c

Source group: `group-024882-87e25f471cf3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/interactive/audio-trickplay.c`
- **Purpose:** Interactive trick-play experiment (seek, half-speed, reverse) on an audio pipeline, with optional `adder` path and timestamp logging.
- **Important symbols/config:** `check_position()`, `print_buffer_ts()` pad probe, timed control sources (`volume`, `freq`) via `gst_interpolation_control_source_new()`, CLI flags `-a` (adder), `-f` (flush seek), `-q` (fakesink).
- **Dependencies:** Core GStreamer + controller APIs (`gstinterpolationcontrolsource`, `gstdirectcontrolbinding`), elements `audiotestsrc`, `adder`, `autoaudiosink`/`fakesink`.
- **Integration role:** Manual reproducer for seek/rate behavior and sink/clock interactions in interactive test workflows.
- **Risks:** Header comment says “two audiotestsources mixed” but code creates one source (doc drift); seek events sent to `sink` may hide element-specific behavior; known reverse-gap issue noted in file comments.
- **Study notes:** Good reference for timed property automation and explicit clock-driven wait windows around state/rate changes.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/interactive/benchmark-appsink.c`
- **Purpose:** Measures pull-throughput of `appsink` from a `fakesrc` producer.
- **Important symbols/config:** `NUM_BUFFERS=10000000`; loop on `gst_app_sink_pull_sample()` until EOS.
- **Dependencies:** `gst/app/app.h`, elements `fakesrc` and `appsink`.
- **Integration role:** Microbenchmark for app-facing sink API overhead.
- **Risks:** No bus/error handling and no element-creation checks; benchmark is synthetic (not representative of real decode pipelines).
- **Study notes:** Minimal baseline for sink-side API cost.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/interactive/benchmark-appsrc.c`
- **Purpose:** Benchmarks push throughput into `appsrc` toward `fakesink`.
- **Important symbols/config:** `NUM_BUFFERS=40000000`; reuses one empty `GstBuffer` ref in a tight loop; EOS via `gst_app_src_end_of_stream()`.
- **Dependencies:** `gst/app/app.h`, elements `appsrc` and `fakesink`.
- **Integration role:** Microbenchmark for app-source push path.
- **Risks:** Ignores `gst_app_src_push_buffer()` return values; no bus/error checks; extremely synthetic traffic profile.
- **Study notes:** Useful to isolate appsrc API overhead from media processing.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/interactive/benchmark-video-conversion.c`
- **Purpose:** Benchmarks `GstVideoConverter` conversion rates across format pairs.
- **Important symbols/config:** `get_num_formats()`, `do_benchmark_conversions()`, options `--width/--height/--from-format/--to-format/--duration`; warmup + timed conversion loop.
- **Dependencies:** `gst/video/video.h`, `GTimer`, `GOptionContext`.
- **Integration role:** CPU-side conversion performance matrix generator for regression/perf tracking.
- **Risks:** Hardcoded `num_formats` ceiling start at `100` may age poorly if enum space expands; no validation of map/new converter failures.
- **Study notes:** Clean standalone example of direct `GstVideoConverter` use without pipeline overhead.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/interactive/input-selector-test.c`
- **Purpose:** Demonstrates runtime source switching with `input-selector`.
- **Important symbols/config:** `switch_timer()` toggles `active-pad` between `sink_0`/`sink_1`; identities with `sync=TRUE`; `single-segment=TRUE` identity for segment behavior.
- **Dependencies:** Core GStreamer, X11-backed `ximagesink`.
- **Integration role:** Interactive sanity test for selector behavior, synchronization, and bus-message flow.
- **Risks:** `active_pad` from `g_object_get(..., "active-pad")` is not unreffed (leak in timer loop); X11 sink dependency limits portability.
- **Study notes:** Useful to inspect pad-level switching semantics and segment-related debug output (`last-message`).

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/interactive/meson.build`
- **Purpose:** Build/benchmark registration for interactive test binaries.
- **Important symbols/config:** `base_itests` tuple schema `[file, skip?, deps?, is_bench?]`; conditional skipping on `x11`, `gtk_x11`, `pango`; `benchmark('bench_' + itest_name, exe)` for marked tests.
- **Dependencies:** `gst_dep` baseline plus per-test extras (`app_dep`, `video_dep`, `x11_dep`, etc.).
- **Integration role:** Single manifest controlling which interactive tools are compiled and which are benchmark targets.
- **Risks:** Tuple positional schema is compact but brittle/readability-poor; skip logic tied to dep discovery only.
- **Study notes:** Good map from source file to required feature/dependency set.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/interactive/output-selector-test.c`
- **Purpose:** Exercises `output-selector` by toggling active output pad between two video sinks.
- **Important symbols/config:** Global requested pads `osel_src1/osel_src2`; `switch_cb()` flips `active-pad`; `resend-latest=TRUE`; source configured live + timestamped + limited buffers.
- **Dependencies:** Core GStreamer video stack (`videotestsrc`, `timeoverlay`, `videoconvert`, `autovideosink`).
- **Integration role:** Demonstrates request-pad management and runtime output failover/switching.
- **Risks:** Deferred `sync/async` adjustments assume sink bins emit `element-added`; limited error-path cleanup on early returns.
- **Study notes:** Practical reference for linking selector request pads manually.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/interactive/playbin-text.c`
- **Purpose:** Uses `playbin` with custom subtitle sink (`appsink`) to inspect subtitle samples.
- **Important symbols/config:** `App` struct, bus watch handler, `have_subtitle()` pulls samples and dumps payload bytes, caps `"text/x-raw, format={ utf8, pango-markup }"`.
- **Dependencies:** Core GStreamer + `appsink`; `playbin` text stream support.
- **Integration role:** Debug tool for subtitle timing/content extraction from playback.
- **Risks:** Raw memory dump can be noisy/heavy; no explicit text decoding beyond byte dump.
- **Study notes:** Clear pattern for replacing `playbin`’s text sink with app-level callback handling.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/interactive/position-formats.c`
- **Purpose:** Tests position/duration query support across non-time `GstFormat` values.
- **Important symbols/config:** `run_queries()` iterates `GST_FORMAT_DEFAULT..GST_FORMAT_PERCENT`; formatted printer for time/percent/integer outputs.
- **Dependencies:** `playbin`, GLib main loop, bus watch.
- **Integration role:** Compatibility probe for format query behavior in real playback pipeline.
- **Risks:** Warning currently terminates loop (may stop on non-fatal pipeline warnings).
- **Study notes:** Useful quick-check when diagnosing unexpected query failures outside `GST_FORMAT_TIME`.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/interactive/stress-playbin.c`
- **Purpose:** Repeated random short play attempts on file set to stress `playbin`.
- **Important symbols/config:** `TEST_RUNTIME=120.0` seconds hard limit, `--runtime` option controls poll wait window per file (ms), recursive `check_arg()` directory crawl.
- **Dependencies:** `playbin`, GLib random/timer/dir APIs.
- **Integration role:** Long-run robustness smoke test over heterogeneous local media files.
- **Risks:** File filtering is existence-only (not audio-specific); URI construction is simplistic (`file://` + path); does not free `files` array contents.
- **Study notes:** Good skeleton for flaky/rare playback bug hunting via randomized short sessions.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/interactive/stress-videooverlay.c`
- **Purpose:** Stress-tests `GstVideoOverlay` under frequent X11 window resize/move/recreate and event-handling toggles.
- **Important symbols/config:** Xlib globals (`Display`, `Window`, `GC`), bus sync handler `create_window()`, periodic timers for resize/move/cycle/toggle.
- **Dependencies:** GStreamer video overlay API + X11 (`Xlib/Xutil`), parse-launch support.
- **Integration role:** High-churn integration stress for sink window-handle reassignment and overlay event routing.
- **Risks:** X11-only; aggressive timer cadence may mask functional issues with churn-induced artifacts.
- **Study notes:** Strong reproducer for window-handle lifecycle bugs in overlay sinks.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/interactive/test-box.c`
- **Purpose:** Interactive `videobox` test varying crop/border offsets over time.
- **Important symbols/config:** Launch string with fixed I420 caps, `MAX_ROUND=100`, periodic property changes (`left/right/top/bottom`).
- **Dependencies:** `videobox`, `videoscale`, `videoconvert`, `ximagesink`.
- **Integration role:** Visual behavior/regression test for dynamic `videobox` property updates.
- **Risks:** No strict validation besides bus error polling; visual correctness is manual.
- **Study notes:** Handy template for property-sweep tests in live pipelines.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/interactive/test-colorkey.c`
- **Purpose:** GTK/X11 demo for manual colorkey handling with `xvimagesink`.
- **Important symbols/config:** Overlay redraw in `draw/configure` callbacks, `autopaint-colorkey=FALSE`, explicit `colorkey`, `gst_video_overlay_set_window_handle()`.
- **Dependencies:** GTK3/GDK X11 + GStreamer video overlay; deprecated GDK Cairo helper intentionally used.
- **Integration role:** End-to-end GUI integration test for transparent/colorkey region handling.
- **Risks:** Uses deprecated API; Xv/X11 dependency; color channel conversion math is low-level and fragile.
- **Study notes:** Good reference for “application paints non-video region, sink paints video region” split.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/interactive/test-effect-switch.c`
- **Purpose:** Dynamically switches video effects at runtime without stopping pipeline.
- **Important symbols/config:** Effect queue (`GQueue effects`), pad blocking + EOS-drain probe strategy (`pad_probe_cb`, `event_probe_cb`), `--effects` override list.
- **Dependencies:** Core GStreamer video elements (`videotestsrc`, `videoconvert`, `queue`, selected effect plugins).
- **Integration role:** Demonstrates safe hot-swap pattern for in-pipeline transform elements.
- **Risks:** Assumes effects have `sink/src` pads and compatible caps; minimal recovery if queue becomes empty or links fail.
- **Study notes:** High-value sample for dynamic graph mutation sequencing (block, drain, replace, relink, play).

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/interactive/test-header-compile`
- **Purpose:** Shell harness verifying public `gst-plugins-base` headers compile standalone and with reduced include context.
- **Important symbols/config:** Per-library header lists, `pkg-config` CFLAGS + `-DGST_USE_UNSTABLE_API`, three compile modes per header (with gst+glib, without gst, without glib).
- **Dependencies:** Bash, `cc`, `pkg-config`, installed `gstreamer-1.0` and module pkg-config files.
- **Integration role:** API hygiene gate for header self-sufficiency and include-order robustness.
- **Risks:** Not integrated into Meson test graph here; output mode variable (`output`) is unused.
- **Study notes:** Valuable for catching transitive-include regressions in public headers.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/interactive/test-overlay-blending.c`
- **Purpose:** Tests software blending of moving overlay composition onto raw video frames.
- **Important symbols/config:** Embedded gzipped+base64 pixbuf, `create_overlay_buffer()`, pad probe `buffer_cb()` calling `gst_video_overlay_composition_blend()`, sinusoidal logo motion.
- **Dependencies:** GIO zlib decompressor, GStreamer video overlay composition APIs, X11 sink (`ximagesink`).
- **Integration role:** Functional/perf demo for composition blend path and overlay metadata handling.
- **Risks:** Assumes fixed max decompressed size (64 KiB); per-buffer blending in probe can be CPU-heavy.
- **Study notes:** Concrete example of constructing `GstVideoOverlayRectangle` from raw RGBA-like buffer metadata.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/interactive/test-resample.c`
- **Purpose:** Dynamically retargets output sample rate through `audioresample` chain and writes WAV.
- **Important symbols/config:** Pipeline string uses `audioresample ! capsfilter name=filter ! capssetter`, probe `have_probe()` increments rate until >128000 then posts application message.
- **Dependencies:** Audio base elements (`audiotestsrc`, `audioresample`, `capssetter`, `wavenc`, `filesink`).
- **Integration role:** Stress test for rapid downstream caps renegotiation in resampling path.
- **Risks:** Posts application message but polling treats it like generic termination (“got error” text is misleading); frequent caps changes may trigger instability/perf artifacts.
- **Study notes:** Useful renegotiation testbed for audio rate adaptation behavior.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/interactive/test-reverseplay.c`
- **Purpose:** Plays media forward then reverse, collecting per-stream timestamp coverage ranges.
- **Important symbols/config:** `PlayState`, `StreamInfo`, range coalescing in `extend_times()`, probes for segment/event/buffer timing on dynamic decode pads, reverse seek on first EOS.
- **Dependencies:** `uridecodebin`, dynamic pad linking to per-pad `fakesink`, GLib arrays/mutex/mainloop.
- **Integration role:** Deep diagnostic for reverse-play correctness and timeline continuity across streams.
- **Risks:** No final automated assert comparing forward/backward equivalence; buffer-list probes explicitly unsupported.
- **Study notes:** Rich example of stream-time normalization with `gst_segment_clip()` + `gst_segment_to_stream_time()`.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/interactive/test-scale.c`
- **Purpose:** Interactive videoscale/caps renegotiation test across multiple pipeline topologies.
- **Important symbols/config:** `make_pipeline(type 0..5)` variants (with/without `queue`, `videoscale`, `v4l2src`), iterative caps updates over `MAX_ROUND`.
- **Dependencies:** Core video elements and X11 sink.
- **Integration role:** Regression surface for live resize negotiation and queue placement effects.
- **Risks:** Visual/manual validation only; type 5 depends on camera availability.
- **Study notes:** Good comparative harness for topology impact on renegotiation behavior.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/interactive/test-textoverlay.c`
- **Purpose:** Validates `textoverlay` alignment properties across combinations and even/odd frame sizes.
- **Important symbols/config:** `set_enum_property_by_name()`, nested loops over `valignment/halignment/line-alignment`, periodic play for each case.
- **Dependencies:** `textoverlay`, `videotestsrc`, `videoconvert`, `videoscale`, video sink.
- **Integration role:** Functional sweep for enum property parsing and rendered alignment correctness.
- **Risks:** Polls only for error for 1 second per case, so subtle rendering issues are manual.
- **Study notes:** Reusable helper for setting enum properties by name/nick safely.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/interactive/test-videooverlay.c`
- **Purpose:** GTK/X11 demo for `GstVideoOverlay` custom render rectangle animation and expose handling.
- **Important symbols/config:** Global `anim_state`, periodic `animate_render_rect()`, `gst_video_overlay_set_render_rectangle()`, draw callback paints non-video regions then calls `gst_video_overlay_expose()`.
- **Dependencies:** GTK3/GDK X11, `xvimagesink`, GStreamer video overlay APIs.
- **Integration role:** Integration test for subregion rendering, aspect/border flags, and application-managed repaint cycles.
- **Risks:** Uses deprecated double-buffer control API intentionally; X11/Xv-only path.
- **Study notes:** Strong reference for application-driven render-rectangle animation with embedded sink window.

