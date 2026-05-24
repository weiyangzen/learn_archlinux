# Research: sources/multimedia/gstreamer/subprojects/gst-docs/examples/tutorials/playback-tutorial-5.c

Source group: `group-023790-2e63aeaa81cc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `basic-tutorial-1.c`
- **Purpose:** Smallest `playbin` playback example: init, play remote URI, block until `ERROR`/`EOS`, teardown.
- **Important symbols/config:** `gst_parse_launch("playbin uri=...")`, `gst_bus_timed_pop_filtered(...ERROR|EOS)`, minimal error branch.
- **Dependencies:** Core GStreamer (`gst/gst.h`), GLib main-thread blocking bus API, optional `gst_macos_main` on macOS.
- **Integration role:** Baseline reference for lifecycle/state transitions and resource unref order.
- **Risks:** No detailed error parsing; hardcoded network URI; synchronous wait blocks thread.
- **Study notes:** Compare with later tutorials for async bus handling and richer diagnostics.

### `basic-tutorial-12.c`
- **Purpose:** Demonstrates robust bus-message handling for buffering/live streams with a `GMainLoop`.
- **Important symbols/config:** `CustomData {is_live,pipeline,loop}`, `cb_message()` handles `ERROR/EOS/BUFFERING/CLOCK_LOST`, state toggles `PAUSED<->PLAYING`.
- **Dependencies:** GStreamer bus signal watch (`gst_bus_add_signal_watch`), GLib main loop/signals.
- **Integration role:** Canonical pattern for progressive download buffering control.
- **Risks:** Buffering logic assumes `BUFFERING` semantics from source/demux; forced `READY` on EOS/error resets playback state.
- **Study notes:** `GST_STATE_CHANGE_NO_PREROLL` as live-source detection is key.

### `basic-tutorial-13.c`
- **Purpose:** Interactive trick-play control (pause/play, speed change, reverse, frame step) via keyboard.
- **Important symbols/config:** `send_seek_event()` with positive/negative rate seek event construction; `gst_event_new_step`; lazy fetch of `"video-sink"`.
- **Dependencies:** GStreamer seek/step event model, GLib `GIOChannel` stdin watch.
- **Integration role:** Shows application-driven playback control beyond simple state changes.
- **Risks:** Seeks/events sent to `video_sink` may not be supported by all sinks/pipelines; limited error feedback for failed events.
- **Study notes:** Negative-rate seek uses swapped start/stop semantics; this is central to reverse playback.

### `basic-tutorial-15.c`
- **Purpose:** Integrates GStreamer video playback with Clutter scene graph and animation.
- **Important symbols/config:** `clutter_gst_init`, `autocluttersink` fallback to `cluttersink`, `"texture"` property, `size_change` aspect-fit + Y-rotation animation.
- **Dependencies:** `clutter-gst`, Clutter actors/timeline APIs, GStreamer `playbin`.
- **Integration role:** Example of embedding video as a texture in a UI/graphics stack.
- **Risks:** Uses older Clutter APIs (legacy/deprecation risk); assumes sink plugins exist.
- **Study notes:** Good reference for sink substitution and external-render-surface wiring.

### `basic-tutorial-2.c`
- **Purpose:** Manual element creation/linking (`videotestsrc -> autovideosink`) and explicit bus message parsing.
- **Important symbols/config:** `gst_element_factory_make`, `gst_pipeline_new`, `gst_element_link`, source `"pattern"` property.
- **Dependencies:** Core element factory/linking APIs.
- **Integration role:** Foundation for understanding explicit pipeline assembly before dynamic pads.
- **Risks:** Minimal recovery path on creation/link failures; synchronous wait model.
- **Study notes:** Use as contrast with `gst_parse_launch` convenience.

### `basic-tutorial-3.c`
- **Purpose:** Demonstrates dynamic-pad linking with `uridecodebin` for audio playback.
- **Important symbols/config:** `pad_added_handler`, caps/type check (`audio/x-raw`), runtime link to converter sink pad.
- **Dependencies:** Decodebin/uridecodebin dynamic pads, caps inspection APIs.
- **Integration role:** Core pattern for adaptive pipelines where pads appear at runtime.
- **Risks:** Only handles first suitable pad; ignores non-audio streams by design.
- **Study notes:** `gst_pad_get_current_caps` + structure name gate is the key compatibility filter.

### `basic-tutorial-4.c`
- **Purpose:** Time queries, duration tracking, and conditional seek during playback.
- **Important symbols/config:** periodic `gst_bus_timed_pop_filtered(..., 100ms)`, `gst_element_query_position/duration`, `gst_query_new_seeking`, one-time seek at 10s.
- **Dependencies:** Bus polling + query API (`GST_FORMAT_TIME`), seek flags (`FLUSH|KEY_UNIT`).
- **Integration role:** Shows hybrid loop: handle bus messages and perform periodic playback logic.
- **Risks:** Query failures common on some live/non-seekable sources; output loop is polling-based.
- **Study notes:** `GST_MESSAGE_DURATION` invalidates cached duration and must trigger re-query.

### `basic-tutorial-5.c`
- **Purpose:** GTK player UI with play/pause/stop, seek slider, stream metadata panel, and embedded video sink widget.
- **Important symbols/config:** `CustomData` UI+pipeline state, `gtkglsink/glsinkbin` fallback to `gtksink`, bus signal callbacks, `tags-changed` app message bridge, `refresh_ui`.
- **Dependencies:** GTK, GDK, GStreamer video sinks (`gtkglsink`/`gtksink`), GLib timers/signals.
- **Integration role:** Full app-style integration pattern for GStreamer + desktop UI.
- **Risks:** Threading must stay message-driven (avoids direct UI calls from streaming threads); sink plugin availability varies.
- **Study notes:** Blocking slider callback during UI updates avoids accidental seek feedback loop.

### `basic-tutorial-6.c`
- **Purpose:** Introspects element pad templates and negotiated/current caps.
- **Important symbols/config:** `print_pad_templates_information`, `print_caps`, `print_pad_capabilities`, factory-level and runtime caps examination.
- **Dependencies:** GStreamer registry/factory metadata and caps serialization APIs.
- **Integration role:** Diagnostic/learning tool for negotiation and pad capability understanding.
- **Risks:** Output-heavy and mostly educational; not a runtime media app pattern.
- **Study notes:** Compare caps in `NULL` vs post-state-change to see negotiation effects.

### `basic-tutorial-7.c`
- **Purpose:** Branching pipeline with `tee` to audio playback and audio visualization video branch.
- **Important symbols/config:** request pads (`gst_element_request_pad_simple("src_%u")`), per-branch `queue`, manual pad linking/release.
- **Dependencies:** `tee`, `queue`, audio/video convert/sink elements, wavescope visualizer.
- **Integration role:** Canonical fan-out topology pattern in GStreamer.
- **Risks:** Must release request pads; omission can leak/request-pad exhaustion in long-lived apps.
- **Study notes:** Separate queues per branch are essential to avoid cross-branch blocking.

### `basic-tutorial-8.c`
- **Purpose:** Demonstrates `appsrc` producer + `tee` fan-out to audio output, visualization, and `appsink` consumer.
- **Important symbols/config:** waveform generation in `push_data`, timestamp/duration stamping, `need-data`/`enough-data`, `new-sample` callback.
- **Dependencies:** `gst/app` model via element signals, `gst/audio/audio.h` (`GstAudioInfo`/caps), tee/request pads.
- **Integration role:** End-to-end example of app-driven media injection and extraction.
- **Risks:** Timing/backpressure sensitivity; idle-source pushing can overrun if flow control mishandled.
- **Study notes:** Matching `appsrc` and `appsink` caps keeps downstream negotiation predictable.

### `basic-tutorial-9.c`
- **Purpose:** Async media discovery/inspection using `GstDiscoverer`.
- **Important symbols/config:** `gst_discoverer_new`, async `discover_uri_async`, `discovered`/`finished` signals, recursive stream topology/tag printing.
- **Dependencies:** `gst/pbutils/pbutils.h` discoverer APIs, GLib main loop.
- **Integration role:** Pre-playback analysis tool for metadata/capability checks.
- **Risks:** Network/timeout/plugin-missing paths common; caller must handle non-`OK` results.
- **Study notes:** Distinguishes container children vs linked `next` stream chain.

### `playback-tutorial-1.c`
- **Purpose:** `playbin` playback with stream enumeration and runtime audio-track switching via keyboard.
- **Important symbols/config:** play flags (`VIDEO|AUDIO`, disable `TEXT`), `analyze_streams`, set `"current-audio"` property.
- **Dependencies:** `playbin` stream/tag properties/signals, GLib bus + stdin watches.
- **Integration role:** Demonstrates higher-level track management without manual demux/decode.
- **Risks:** Input parsing uses `g_ascii_strtoull` then `int`; malformed/large input handling is weak.
- **Study notes:** Stream metadata is queried after entering `PLAYING` when pads/tags are available.

### `playback-tutorial-2.c`
- **Purpose:** Extends playback tutorial to subtitle handling (`suburi`, subtitle stream selection).
- **Important symbols/config:** set `"suburi"` and `"subtitle-font-desc"`, enable `GST_PLAY_FLAG_TEXT`, keyboard sets `"current-text"`.
- **Dependencies:** `playbin` subtitle support and text stream tags.
- **Integration role:** Pattern for external subtitle attachment and runtime subtitle track switching.
- **Risks:** External subtitle URI availability/format compatibility; same input parsing caveat as tutorial 1.
- **Study notes:** Useful distinction between embedded text streams and explicitly supplied subtitle URI.

### `playback-tutorial-3.c`
- **Purpose:** Uses `playbin uri=appsrc://` with `source-setup` hook to configure generated audio source.
- **Important symbols/config:** `source_setup` callback sets appsrc caps/format and feed signals; waveform generator same pattern as basic-8.
- **Dependencies:** `playbin` `"source-setup"` signal, appsrc behavior, `gst/audio`.
- **Integration role:** Shows how to keep `playbin` convenience while controlling source creation/config.
- **Risks:** Relies on `appsrc://` handling and proper caps/timestamps; flow failures stop feed.
- **Study notes:** Good bridge between high-level `playbin` and low-level custom data production.

### `playback-tutorial-4.c`
- **Purpose:** Progressive download demo with buffering graph and temp-file notification.
- **Important symbols/config:** download flag bit `(1<<7)`, `GST_MESSAGE_BUFFERING` handling, periodic `gst_query_new_buffering`, `deep-notify::temp-location`.
- **Dependencies:** `playbin` buffering/download features, bus messages, query API, GLib timer loop.
- **Integration role:** Model for network playback UX feedback and buffering-aware state control.
- **Risks:** Buffer range graph math appears fragile (`start/stop` scaling uses `(stop-start)` denominator repeatedly); may mis-render ranges.
- **Study notes:** For non-live sources, pausing during buffering is mandatory to avoid underruns.

### `playback-tutorial-5.c`
- **Purpose:** Interactive color control via `GstColorBalance` interface on playback pipeline.
- **Important symbols/config:** `update_color_channel` by label match (`CONTRAST/BRIGHTNESS/HUE/SATURATION`), 10% step scaling, keyboard commands.
- **Dependencies:** `gst/video/colorbalance.h`, sink/element chain exposing color-balance channels.
- **Integration role:** Demonstrates runtime video post-processing control through standardized interface.
- **Risks:** Assumes pipeline implements `GstColorBalance`; label matching via substring is backend-dependent.
- **Study notes:** Channel min/max normalization is required; absolute values vary by implementation.

### `playback-tutorial-6.c`
- **Purpose:** Enumerates visualization plugins and injects selected vis plugin into `playbin` for audio-only stream.
- **Important symbols/config:** registry filter by klass contains `"Visualization"`, set play flag `VIS`, set `"vis-plugin"`.
- **Dependencies:** GStreamer registry/plugin feature APIs, compatible visualization elements.
- **Integration role:** Example of dynamic plugin discovery and selection at runtime.
- **Risks:** Hardcoded radio URL (`http`) and plugin availability variability; no fallback if chosen factory create fails beyond exit.
- **Study notes:** Selection prefers names starting with `"GOOM"` when present.

### `playback-tutorial-7.c`
- **Purpose:** Replaces `playbin` audio sink with custom bin containing equalizer and sink.
- **Important symbols/config:** custom bin + ghost pad (`"sink"`), `equalizer-3bands` properties (`band1`, `band2`), set playbin `"audio-sink"`.
- **Dependencies:** `equalizer-3bands`, `audioconvert`, output sink, ghost-pad bin composition APIs.
- **Integration role:** Key pattern for inserting custom DSP/effects into high-level playback pipelines.
- **Risks:** Missing element plugins causes early failure; only two bands configured (partial EQ control).
- **Study notes:** Ghost pads are the interoperability boundary when swapping composite bins into playbin.

