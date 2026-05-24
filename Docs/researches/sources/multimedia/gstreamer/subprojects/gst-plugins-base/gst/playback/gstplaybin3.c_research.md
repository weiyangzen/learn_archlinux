# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst/playback/gstplaybin3.c

Source group: `group-024806-c257f17686a1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst/playback/gstplaybin3.c`

### Purpose
`playbin3` is a high-level `GstPipeline` player element that wraps URI decoding, stream selection, sink management, and playback controls into one API. Its major differentiator vs older `playbin2` is stream collection/selection via `GST_MESSAGE_STREAM_COLLECTION` and `GST_EVENT_SELECT_STREAMS`.

### Important symbols and configuration
- Core type and class:
  - `GstPlayBin3` (`G_DEFINE_TYPE_WITH_CODE(..., GST_TYPE_PIPELINE, ...)`)
  - `GstPlayBin3Class` signals: `about_to_finish`, `convert_sample`
- Internal stream routing:
  - `GstSourceCombine` per media type (`audio`, `video`, `text`)
  - `SourcePad` tracking decodebin pad, combiner sinkpad, probe id
  - `combiner[]` indexed by `PLAYBIN_STREAM_AUDIO/VIDEO/TEXT`
- Key properties:
  - URI/subtitle: `uri`, `suburi`, `current-uri`, `current-suburi`, `instant-uri`
  - Playback behavior: `flags`, `buffer-size`, `buffer-duration`, `connection-speed`, `ring-buffer-max-size`
  - Output plumbing: `audio-sink`, `video-sink`, `text-sink`, `*-stream-combiner`, `audio-filter`, `video-filter`
  - A/V control: `volume`, `mute`, `av-offset`, `text-offset`, `force-aspect-ratio`
  - Video 3D override: `video-multiview-mode`, `video-multiview-flags`
- Threading/locking:
  - `GRecMutex lock` with `GST_PLAY_BIN3_LOCK/UNLOCK`
  - async state signaling managed by `do_async_start()` / `do_async_done()`

### Dependencies
- GStreamer core: `gst/gst.h`, pipeline/bin/element/message/event APIs
- GStreamer helper subsystems:
  - `pbutils`, `audio/streamvolume`, `videooverlay`, `navigation`, `colorbalance`, `video-multiview`
- Local playback modules:
  - `gstplaysink.h` (output and conversion backend)
  - `gstsubtitleoverlay.h` (subtitle caps merging)
  - `gstplaybackelements.h`, `gstplaybackutils.h`, `gstplay-enum.h`
- Runtime hard dependency on child elements:
  - `uridecodebin3` and `playsink`

### Integration role
- Acts as orchestration layer between decode (`uridecodebin3`) and render (`playsink`).
- Consumes decodebin signals (`pad-added`, `pad-removed`, `select-stream`, `source-setup`, `about-to-finish`) and translates them to:
  - stream activation/deactivation (`reconfigure_output`)
  - app-facing signals (`source-setup`, `element-setup`, `about-to-finish`)
  - compatibility behavior for legacy `current-*` stream indices.
- Intercepts outgoing events in `gst_play_bin3_send_event()`:
  - special handling for `SELECT_STREAMS`
  - forwards upstream events directly to `playsink` to avoid duplicate send during dynamic reconfigure.
- Implements interface forwarding:
  - `GstVideoOverlay`, `GstNavigation`, `GstColorBalance`, `GstStreamVolume`.

### Risks and edge cases
- Concurrency sensitivity:
  - mixed use of `GRecMutex` and `GST_OBJECT_LOCK`; correctness depends on lock discipline across callbacks/message paths.
- Dynamic graph reconfiguration:
  - races possible around pad add/remove and streams-selected transitions; code tries to reconcile with `selected_stream_types` vs `active_stream_types`.
- Combiner assumptions:
  - custom combiner expected to expose `src` and optionally `active-pad`; missing/invalid pads or properties degrade behavior.
- URI validation is permissive:
  - warns for malformed/space-containing URIs but still sets URI; callers can still pass problematic inputs.
- Flush marker/event protocol:
  - custom OOB events (`playsink-custom-*-flush`) are string-based contracts; brittle if downstream expectations change.
- Memory/lifecycle complexity:
  - multiple manual ref/unref paths on pads/elements/collections; regressions likely when modifying combiner or stream-selection logic.

### Study notes
- Read flow in this order for understanding:
  1. `gst_play_bin3_init` (wiring child elements/signals)
  2. `gst_play_bin3_set_property/get_property` (public API surface)
  3. `do_stream_selection` + `update_select_streams_event` (selection policy)
  4. `reconfigure_output` (actual graph activation/deactivation)
  5. `gst_play_bin3_handle_message` + `gst_play_bin3_change_state` (runtime/state behavior)
- Key mental model: `collection` defines available streams, `selected_stream_types` tracks desired types, `active_stream_types` tracks configured output; `reconfigure_output` converges the two.

