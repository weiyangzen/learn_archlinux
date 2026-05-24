# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/examples/dynamic/codec-select.c

Source group: `group-024852-e1f27e7d154c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/examples/dynamic/addstream.c`

- **Purpose**: Demonstrates adding multiple live/non-live sub-pipelines to a running `GstPipeline` and re-aligning timing when resuming streams.
- **Important symbols/config**:
  - `create_stream(descr)`: builds a bin via `gst_parse_launch()` and adds it to global `pipeline`.
  - `pause_play_stream(bin, seconds)`: core timing logic; computes `running_time = clock_now - base_time`, pauses, then for non-live streams “punches in” with adjusted base time before `PLAYING`.
  - `perform_step()`: scripted scenario (bins 1..5) mixing `v4l2src`, `alsasrc`, `audiotestsrc`, `videotestsrc`, and pause/resume cycles.
  - Global `theclock` captured once after pipeline starts.
- **Dependencies**: GStreamer core (`gst/gst.h`), GLib main loop/timers, runtime plugins for v4l2/alsa/ximagesink/xvimagesink/timeoverlay.
- **Integration role**: Dynamic-pipeline timing example under gst-plugins-base tests/examples; useful for validating base-time/latency behavior when elements are inserted at runtime.
- **Risks**:
  - Hardware/backend-specific elements (`v4l2src`, `alsasrc`, X11 sinks) may fail on headless/CI systems.
  - `pause_play_stream` ignores detailed failure recovery beyond early return.
  - `g_usleep` in main-thread path can stall responsiveness.
- **Study notes**: Focus on live vs non-live state-change return (`NO_PREROLL` vs `ASYNC/SUCCESS`) and why base-time rewrite is needed only for non-live bins.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/examples/dynamic/codec-select.c`

- **Purpose**: Shows runtime codec-path switching using `output-selector` + `input-selector` while preserving stream timing/segments.
- **Important symbols/config**:
  - `make_encoder(caps)`: bin of `audioresample ! capsfilter ! identity`, ghosted `sink/src` pads.
  - `make_pipeline()`: `audiotestsrc -> fixed caps -> output-selector -> 3 encoder bins -> input-selector(select-all=true) -> fakesink(sync=true)`.
  - `do_switch()`: randomly picks `src_0..src_2` on output-selector and sets `active-pad`.
  - Source caps fixed at 48k mono; encoder branches target 48k/16k/8k.
- **Dependencies**: GStreamer selectors, capsfilter/resampler, GLib random + timeout.
- **Integration role**: Canonical selector-switching example for dynamic re-routing without renegotiating upstream production format.
- **Risks**:
  - `pad` from `gst_element_get_static_pad(select, name)` is not unreffed in `do_switch()` (potential leak in long runs).
  - Uses fake encoder (`identity`), so behavior differs from real encoders with latency/reorder.
- **Study notes**: Good reference for request-pad linking patterns and selector-based branch switching semantics.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/examples/dynamic/meson.build`

- **Purpose**: Registers/builds dynamic example executables.
- **Important symbols/config**:
  - `dynamic_examples = ['addstream', 'codec-select', 'sprinkle', 'sprinkle2', 'sprinkle3']`.
  - `executable()` loop compiles `@0@.c` with `gst_plugins_base_args`, includes `[configinc, libsinc]`, dependency `[gst_dep]`, `install: false`.
- **Dependencies**: Meson build system, configured GStreamer dependency object `gst_dep`.
- **Integration role**: Build glue connecting example sources into test/example binaries in this subproject.
- **Risks**: Non-installed binaries mean manual/local execution only unless test harness handles paths.
- **Study notes**: Minimal pattern for batch-declaring examples; easy to extend by adding filename stem.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/examples/dynamic/sprinkle.c`

- **Purpose**: Demonstrates dynamic audio mixing by repeatedly adding/removing `audiotestsrc` inputs on `adder`.
- **Important symbols/config**:
  - `SourceInfo`: tracks source element, linked pads, frequency.
  - `add_source(freq)`: creates source, requests `adder` sink pad, links, sets source `PLAYING`.
  - `remove_source(info)`: locks state, sets source `NULL`, unlinks/removes element, releases request pad.
  - `SprinkleState infos[3]`: sliding window of active tones; `do_sprinkle()` updates every 100ms, up to 10 rounds then drains.
  - Fixed downstream chain: `adder -> capsfilter(audio/x-raw S16LE mono 44100) -> audioconvert -> autoaudiosink`.
- **Dependencies**: GStreamer core/audio elements, GLib main loop/timeouts.
- **Integration role**: Baseline dynamic-request-pad lifecycle example around `adder`.
- **Risks**:
  - Frequent add/remove may expose race/blocking issues noted in comments (state changes can block).
  - Source shutdown may emit EOS and potentially affect adder EOS behavior.
- **Study notes**: Teaches safe-ish teardown ordering (lock state, stop, unlink, remove, release request pad).

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/examples/dynamic/sprinkle2.c`

- **Purpose**: Extends `sprinkle.c` with per-source effect stage (`audiopanorama`) for stereo positioning.
- **Important symbols/config**:
  - `SourceInfo` now tracks `src`, `fx`, and extra pads.
  - `add_source(freq, pos)`: `audiotestsrc(volume=0.35) -> audiopanorama(panorama=pos) -> adder`.
  - `remove_source(info)`: locks both elements, shuts down `fx` before `src`, unlinks, removes both, sends EOS to adder sink pad, releases request pad.
  - Caps set to stereo (`channels=2`), 44.1k S16LE.
  - `do_sprinkle()` runs 20 rounds, position cycles across `[-1.0, -0.5, 0.0, 0.5, 1.0]`.
- **Dependencies**: Adds `audiopanorama` plugin requirement.
- **Integration role**: Intermediate complexity example for dynamic multi-element per-source chains and EOS handling.
- **Risks**:
  - Timeout keeps returning `TRUE` indefinitely even after additions stop; relies on external EOS/termination.
  - Same runtime/plugin availability concerns as other examples.
- **Study notes**: Useful for understanding why explicit EOS is sent to adder sink pad when upstream chain is already NULL.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/examples/dynamic/sprinkle3.c`

- **Purpose**: Variant of `sprinkle2` that encapsulates each dynamic source+effect chain inside its own bin with ghost pad.
- **Important symbols/config**:
  - `SourceInfo` includes `bin` and `bin_srcpad`.
  - `add_source(freq,pos)`: build inner bin (`audiotestsrc -> audiopanorama`), ghost `src`, add bin to pipeline, link bin ghost pad to requested `adder` sink pad, set bin `PLAYING`.
  - `remove_source(info)`: lock/NULL whole bin, unlink from adder, remove bin, send EOS to adder sink pad, release request pad.
  - `do_sprinkle()` also emits `GST_DEBUG_BIN_TO_DOT_FILE_WITH_TS(..., GST_DEBUG_GRAPH_SHOW_CAPS_DETAILS | GST_DEBUG_GRAPH_SHOW_STATES, "sprinkle3")`.
- **Dependencies**: Same as `sprinkle2` plus optional debug graph tooling (`GST_DEBUG_*` macros).
- **Integration role**: Demonstrates dynamic bin-level composition and graph introspection during runtime topology changes.
- **Risks**:
  - Frequent DOT graph dumps every 100ms can be heavy and generate many files.
  - Loop does not self-terminate after count limit unless EOS path triggers externally.
- **Study notes**: Best file here for studying ghost pads + dynamic bin insertion/removal as a reusable pattern.

