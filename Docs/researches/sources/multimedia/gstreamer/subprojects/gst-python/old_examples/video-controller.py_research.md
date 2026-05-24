# Research: sources/multimedia/gstreamer/subprojects/gst-python/old_examples/video-controller.py

Source group: `group-025133-848eaafdc60f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-python/old_examples/audio-controller.py`
- **Purpose:** Minimal demo of `gst.Controller` automating audio source frequency/volume over time.
- **Important symbols/config:** `gst.Pipeline("audiocontroller")`, `audiotestsrc -> alsasink`, controller keys on `freq`/`volume`, linear interpolation, timestamped control points (`gst.SECOND` scale).
- **Dependencies:** `pygst 0.10`, `gst`, ALSA sink availability.
- **Integration role:** Standalone controller example; useful reference for timed property automation.
- **Risks:** Hardcoded `time.sleep(7)` instead of bus/mainloop handling; no error handling; backend-specific sink.
- **Study notes:** Good first read for controller syntax and interpolation API shape in 0.10.

### `sources/multimedia/gstreamer/subprojects/gst-python/old_examples/audioconcat.py`
- **Purpose:** Concatenate multiple audio inputs into one Ogg/Vorbis output using GNonLin (`gnlcomposition`/`gnlsource`).
- **Important symbols/config:** `AudioDec` bin (`filesrc ! decodebin ! audioconvert ! audioresample ! identity`), fixed float caps (`44.1kHz`, stereo, 32-bit float), `Discoverer`-driven durations, timeline accumulation via `self.start`.
- **Dependencies:** `gobject`, `pygst 0.10`, `gst.extend.discoverer`, `gnonlin`, Vorbis/Ogg elements.
- **Integration role:** More advanced pipeline composition sample (dynamic pads + timeline editing).
- **Risks:** Old GNonLin APIs; assumes discoverer reports valid `audiolength`; limited format handling and no robust recovery on per-file failures.
- **Study notes:** Strong example for dynamic pad callbacks and building reusable decode bins.

### `sources/multimedia/gstreamer/subprojects/gst-python/old_examples/bps.py`
- **Purpose:** Micro-benchmark for buffer throughput (`fakesrc ! fakesink`).
- **Important symbols/config:** `BPS.done()` computes buffers/sec and sec/buffer; source configured with `num_buffers`.
- **Dependencies:** `pygst 0.10`, `gst`, wall-clock timing.
- **Integration role:** Diagnostic/perf sanity script, isolated from media complexity.
- **Risks:** Results include Python/event overhead and not representative of real decode/encode workloads.
- **Study notes:** Useful baseline script for state transitions + EOS polling.

### `sources/multimedia/gstreamer/subprojects/gst-python/old_examples/buffer-draw.py`
- **Purpose:** Custom Python element that modifies video buffers with Cairo drawing.
- **Important symbols/config:** `PyGstBufferDraw(gst.Element)` with custom sink/src pad templates for ARGB raw video; `chainfunc` copies buffer and overlays “Hello World” circle/text.
- **Dependencies:** `pygtk`, `gobject`, `pygst 0.10`, `gst`, `cairo`, downstream color conversion/sink.
- **Integration role:** Demonstrates implementing processing elements in Python with direct buffer memory access.
- **Risks:** Broad `except`; returns `GST_FLOW_ERROR` symbol not defined in script; tight coupling to raw RGB caps/stride assumptions.
- **Study notes:** Good for understanding pad function hooks (`chain`, event/query forwarding) and in-place graphics overlays.

### `sources/multimedia/gstreamer/subprojects/gst-python/old_examples/cp.py`
- **Purpose:** GStreamer-based file copy with progress reporting.
- **Important symbols/config:** `gst.parse_launch('filesrc ! progressreport ! filesink')`, bus EOS-driven shutdown.
- **Dependencies:** `gobject`, `pygst 0.10`, `gst`, `progressreport` element.
- **Integration role:** Simple “pipeline as utility command” example.
- **Risks:** No explicit error bus handler; function name `filter` shadows built-in; progress element availability may vary.
- **Study notes:** Good reference for minimal parse-launch + mainloop pattern.

### `sources/multimedia/gstreamer/subprojects/gst-python/old_examples/cutter.py`
- **Purpose:** Demonstrates `cutter` element threshold events with controlled signal amplitude.
- **Important symbols/config:** `sinesrc -> cutter(threshold=0.5) -> fakesink`, `gst.Controller` modulates `volume`; listens to `message::element`.
- **Dependencies:** `gst` 0.10 with `cutter` plugin.
- **Integration role:** Event-message parsing example (`message.structure['above']`, timestamp reporting).
- **Risks:** Global mutable `count`; no error/EOS handling; element names/API are legacy.
- **Study notes:** Useful when studying analysis elements that emit structured bus messages.

### `sources/multimedia/gstreamer/subprojects/gst-python/old_examples/debugslider.py`
- **Purpose:** GTK slider to adjust global GStreamer debug threshold at runtime.
- **Important symbols/config:** `DebugSlider(gtk.HScale)` initialized from `gst.debug_get_default_threshold()`, writes via `gst.debug_set_default_threshold()`.
- **Dependencies:** `gtk`, `gobject`, `pygst 0.10`, `gst`.
- **Integration role:** Reused by `pipeline-tester` to tune logging interactively.
- **Risks:** Global debug level affects entire process; coarse range `0..5`.
- **Study notes:** Tiny example of linking GTK control directly to gst runtime diagnostics.

### `sources/multimedia/gstreamer/subprojects/gst-python/old_examples/decodebin.py`
- **Purpose:** Audio playback via `decodebin` autoplugging and dynamic pad linking.
- **Important symbols/config:** `filesrc -> decodebin` dynamic pad to `audioconvert -> audioresample -> alsasink`; bus handlers for EOS/tag/error.
- **Dependencies:** `gobject`, `pygst 0.10`, `gst`, ALSA sink.
- **Integration role:** Canonical decodebin dynamic-pad example with metadata printing.
- **Risks:** Audio caps check limited to `audio/x-raw-float|int`; no fallback sink selection.
- **Study notes:** Solid starter for understanding `new-decoded-pad` workflow.

### `sources/multimedia/gstreamer/subprojects/gst-python/old_examples/f2f.py`
- **Purpose:** Inspects handoff/data callbacks between `fakesrc` and `fakesink`.
- **Important symbols/config:** `signal-handoffs=true`; connects element `handoff` and pad `"have-data"` callbacks.
- **Dependencies:** `pygst 0.10`, `gst`.
- **Integration role:** Debug/event-tracing script for buffer flow observation.
- **Risks:** Poll loop with fixed timeout; signal names/pad signals may differ across versions.
- **Study notes:** Useful for learning where to hook diagnostics at element vs pad level.

### `sources/multimedia/gstreamer/subprojects/gst-python/old_examples/fvumeter.py`
- **Purpose:** Custom GTK drawing widget implementing IEC-style VU meter.
- **Important symbols/config:** `FVUMeter(gtk.DrawingArea)`, GObject properties `peak/decay/orange-threshold/red-threshold`, `iec_scale()` transfer curve, manual expose drawing.
- **Dependencies:** `gtk/gdk`, `gobject`, Pango layout usage.
- **Integration role:** UI component consumed by `vumeter.py`.
- **Risks:** Old GTK2 drawing model; manual GC/window handling; no double buffering sophistication.
- **Study notes:** Good for studying custom widget properties + paint lifecycle overrides.

### `sources/multimedia/gstreamer/subprojects/gst-python/old_examples/gstfile.py`
- **Purpose:** Batch media discovery/info printing for provided files.
- **Important symbols/config:** `GstFile` class, idle-driven sequential discovery, `Discoverer` callback prints stream metadata.
- **Dependencies:** `gobject`, `pygst 0.10`, `gst.extend.discoverer`.
- **Integration role:** CLI utility around discoverer extension.
- **Risks:** Minimal error reporting for invalid/non-media files; serial processing only.
- **Study notes:** Clean example of asynchronous sequencing with `gobject.idle_add`.

### `sources/multimedia/gstreamer/subprojects/gst-python/old_examples/maemogst.py`
- **Purpose:** Maemo/Hildon demo app embedding GStreamer video with play/pause button.
- **Important symbols/config:** `VideoWidget` XID handoff, `videotestsrc ! videoscale ! ximagesink`, sync-message handling for `prepare-xwindow-id`.
- **Dependencies:** `hildon`, `gtk`, `gobject`, `gst`; Maemo-era platform stack.
- **Integration role:** Mobile UI embedding reference for legacy Nokia/GTK environments.
- **Risks:** Platform-specific and obsolete dependencies; threading calls (`threads_enter/leave`) are legacy patterns.
- **Study notes:** Useful historically for sink embedding timing via sync bus messages.

### `sources/multimedia/gstreamer/subprojects/gst-python/old_examples/mixer.py`
- **Purpose:** Inspects mixer tracks/volumes from an element (default `alsasrc`).
- **Important symbols/config:** `gst.interfaces` mixer track flags (`INPUT`, `RECORD`), `list_tracks()`, `get_volume()/set_volume()`.
- **Dependencies:** `gst.interfaces` in 0.10, ALSA/source supporting mixer interface.
- **Integration role:** Hardware/control-plane introspection utility.
- **Risks:** Uses `element_factory_make` with full CLI string if args passed (likely invalid for complex pipelines); assumes mixer-capable element.
- **Study notes:** Shows 0.10 mixer interface usage and per-track volume metadata.

### `sources/multimedia/gstreamer/subprojects/gst-python/old_examples/option-parser.py`
- **Purpose:** Demonstrates combining app options with GStreamer’s standard option group.
- **Important symbols/config:** `OptionParser`, custom `OptionGroup('flumotion')`, `gstoption.get_group()`, `--verbose`, `--version`.
- **Dependencies:** `pygtk`/GObject option parser, `pygst 0.10`, `gstoption`.
- **Integration role:** CLI bootstrap template for gst-python tools.
- **Risks:** `gstoption` module availability may vary; Python2/GObject option APIs are legacy.
- **Study notes:** Practical pattern for integrating gst debug/registry CLI flags into apps.

### `sources/multimedia/gstreamer/subprojects/gst-python/old_examples/pipeline-tester`
- **Purpose:** GTK UI to launch/test a catalog of predefined GStreamer pipelines.
- **Important symbols/config:** `data` tuple of pipeline strings, `Window` class with list selection, parse-launch/play-stop lifecycle, bus message logging, embedded `DebugSlider`.
- **Dependencies:** `pygtk/gtk/pango`, `gobject`, `pygst 0.10`, many gst plugins.
- **Integration role:** Interactive plugin/system validation harness.
- **Risks:** Pipelines depend on hardware/network/plugins (`v4l`, `dv1394`, remote URL); limited state-guarding around repeated start/stop.
- **Study notes:** Good operational tool for quickly reproducing plugin/path issues.

### `sources/multimedia/gstreamer/subprojects/gst-python/old_examples/play.py`
- **Purpose:** Basic GUI media player using `playbin` with seek slider and embedded video.
- **Important symbols/config:** `GstPlayer` wrapper (`play/pause/seek/query_position`), `VideoWidget` XID assignment, `PlayerWindow` with periodic UI update timer and slider-driven seeking.
- **Dependencies:** `pygtk`, `gobject`, `pygst 0.10`, `gst.interfaces`, `gtk`.
- **Integration role:** Reusable reference architecture for GTK + playbin app.
- **Risks:** Broad `except` on query calls; legacy threading primitives; URI-only input requirement.
- **Study notes:** Core example for integrating playback state, bus events, and transport controls.

### `sources/multimedia/gstreamer/subprojects/gst-python/old_examples/remuxer.py`
- **Purpose:** GUI tool to select in/out times and remux an Ogg segment to a new file.
- **Important symbols/config:** `Remuxer(gst.Pipeline)`, `RemuxBin` (`oggdemux -> parser(s) -> oggmux`), async pad blocking helper, `TimeControl`, progress dialog, seek-based trim (`start_time`, `stop_time`).
- **Dependencies:** `pygtk/gtk`, `gobject`, `pygst 0.10`, Ogg demux/mux + parser plugins.
- **Integration role:** Advanced editing/remux workflow combining preview player + export pipeline.
- **Risks:** Ogg-centric assumptions (filename slicing `[:-4]`, demux choice), parser discovery heuristics, potential race complexity in pad block/unblock flow.
- **Study notes:** Valuable for understanding custom bins, registry introspection, and controlled re-link/reseek flows.

### `sources/multimedia/gstreamer/subprojects/gst-python/old_examples/segments.py`
- **Purpose:** Demonstrates segment seek looping in `playbin`.
- **Important symbols/config:** `Looper(gobject.GObject)` properties (`loop`, `start-pos`, `stop-pos`), segment seek flags (`SEGMENT|ACCURATE|FLUSH`), handling `MESSAGE_SEGMENT_DONE` for loop/non-loop behavior.
- **Dependencies:** `pygst 0.10`, `gst`, `pygtk`/`gobject`.
- **Integration role:** Focused reference for segment-based playback control semantics.
- **Risks:** Attribute inconsistencies (`__start_position`/`__stop_position` vs `__start_pos`/`__stop_pos`) likely bug-prone; manual EOS push through source pad is fragile.
- **Study notes:** Read for bus-driven segment loop logic, but treat as concept sample, not production-ready.

### `sources/multimedia/gstreamer/subprojects/gst-python/old_examples/switch.py`
- **Purpose:** Demonstrates runtime input switching with `input-selector`.
- **Important symbols/config:** Two `videotestsrc` branches into `input-selector name=s`; `switch()` uses selector `block` and `switch` signals with running-time alignment.
- **Dependencies:** `pygtk`, `gobject`, `pygst 0.10`, `gtk`.
- **Integration role:** Live-switching example for multi-source compositing/switching.
- **Risks:** Active-pad comparison in combo init may be type-mismatched (pad object vs string); relies on selector signal semantics from old plugin versions.
- **Study notes:** Useful timing-aware switching sample beyond simple property toggles.

### `sources/multimedia/gstreamer/subprojects/gst-python/old_examples/synchronizer.py`
- **Purpose:** GUI-assisted A/V re-synchronization by defining sync point pairs, then remuxing with parser sync metadata.
- **Important symbols/config:** `SyncPoints` editor (audio/video timestamp pairs), `Resynchronizer` pipeline (`ResyncBin` with queues/parsers/oggmux), video parser `synchronization-points` property.
- **Dependencies:** `pygtk/gtk`, `gobject`, `pygst 0.10`, Ogg/parsers supporting sync-point property.
- **Integration role:** Specialized tooling built on remuxer-like architecture for offset correction.
- **Risks:** `_start_queries` uses undefined variable `duration` (likely bug); highly format/plugin-specific; many legacy assumptions.
- **Study notes:** Strong conceptual sample for user-authored sync mapping, but code quality is experimental.

### `sources/multimedia/gstreamer/subprojects/gst-python/old_examples/tagsetter.py`
- **Purpose:** Tests metadata tagging on muxer output.
- **Important symbols/config:** `audiotestsrc ! lame ! avimux name=mux ! filesink`, creates `gst.TagList`, sets `TAG_ARTIST/TAG_TITLE`, merges via `mux.merge_tags(...)` before PLAYING.
- **Dependencies:** `pygst 0.10`, `gst`, encoder/mux plugins.
- **Integration role:** Small reference for tag injection lifecycle (READY -> set tags -> PLAYING).
- **Risks:** Container/codec combination is unusual (`lame` into AVI); tag support depends on muxer behavior.
- **Study notes:** Useful for timing of tag operations and tag list manipulation API.

### `sources/multimedia/gstreamer/subprojects/gst-python/old_examples/video-controller.py`
- **Purpose:** Uses `gst.Controller` to animate video position in `videomixer`.
- **Important symbols/config:** `videotestsrc` linked to `videomixer` request sink pad; controller attached to pad properties `xpos`/`ypos` with linear interpolation over 5s.
- **Dependencies:** `pygst 0.10`, `gst`, `videomixer`, `ffmpegcolorspace`, video sink.
- **Integration role:** Companion to audio-controller showing controller use on pad properties.
- **Risks:** Sleep-based runtime control; no bus/error handling; legacy element names.
- **Study notes:** Good snippet for request-pad acquisition and pad-level property automation.

### `sources/multimedia/gstreamer/subprojects/gst-python/old_examples/vumeter.py`
- **Purpose:** GTK dialog displaying live audio levels via custom `FVUMeter` widgets.
- **Important symbols/config:** Pipeline `alsasrc ! level message=true ! fakesink`; bus `message::element` parses `level` structure, updates `peak`/`decay`.
- **Dependencies:** `pygtk`, `gobject`, `pygst 0.10`, local `fvumeter` module.
- **Integration role:** End-to-end example tying analyzer element output to custom UI meters.
- **Risks:** Assumes two channels (`self.vus[0/1]`); ALSA-specific source; limited error handling.
- **Study notes:** Useful practical reference for consuming periodic level messages in UI thread.

