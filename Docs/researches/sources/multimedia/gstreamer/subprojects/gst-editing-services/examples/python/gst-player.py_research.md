# Research: sources/multimedia/gstreamer/subprojects/gst-editing-services/examples/python/gst-player.py

Source group: `group-023975-3087d9312aed`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-editing-services/examples/python/gst-player.py`

**Purpose**
Demonstrates playing one or more input media items as a single GES timeline via `GstPlayer`, including timeline injection into a `ges://` source.

**Important symbols / configuration**
- `Gst.init(None)`, `GES.init()`: initialize GStreamer + GES.
- `GES.Timeline.new_audio_video()` + `append_layer()`: creates editable AV timeline.
- `GES.UriClip.new(uri)`: creates clips from CLI URIs/paths.
- `clip.props.start = start`: places clips sequentially.
- `start += clip.props.duration`: computes next clip start offset.
- `GstPlayer.Player.new(...PlayerGMainContextSignalDispatcher...)`: player with GLib signal dispatch.
- `player.set_uri("ges://")` + `source-setup` callback setting `timeline`: key integration trick.
- `GLib.MainLoop()` with `end-of-stream` and `error` handlers.

**Dependencies**
- PyGObject (`gi`) with typelibs: `Gst 1.0`, `GES 1.0`, `GstPlayer 1.0`, `GLib 2.0`.
- Runtime GStreamer/GES plugins needed for media decode/playback.

**Integration role**
A compact reference for embedding a GES timeline into `GstPlayer` rather than manually driving `GES.Pipeline`.

**Risks / caveats**
- Assumes `clip.props.duration` is usable immediately; if duration is not resolved yet, clip placement could be wrong.
- `Gst.filename_to_uri` is used for non-URI args; unusual paths may still fail if conversion/input is invalid.
- Minimal error reporting (`print` + exit), no detailed diagnostics or recovery.

**Study notes**
- The `ges://` + `source-setup` pattern is the core concept here.
- `player = GstPlayer` assignment is redundant (immediately overwritten).

---

## `sources/multimedia/gstreamer/subprojects/gst-editing-services/examples/python/keyframes.py`

**Purpose**
Shows how to animate a GES track element property (`alpha`) over time using `GstController.InterpolationControlSource` keyframes.

**Important symbols / configuration**
- `play_timeline(timeline)`: helper that builds `GES.Pipeline`, runs bus watch, and plays.
- `bus_message_cb(...)`: handles `EOS`/`ERROR`, sets pipeline to `NULL`, quits loop.
- `control_source = GstController.InterpolationControlSource.new()`
- `control_source.props.mode = GstController.InterpolationMode.LINEAR`
- Keyframes:
- `control_source.set(0, 0.0)` (transparent at 0s)
- `control_source.set(Gst.SECOND, 1.0)` (opaque at 1s)
- `video_source = clip.find_track_element(None, GES.VideoSource)`
- `video_source.set_control_source(control_source, "alpha", "direct")`

**Dependencies**
- `Gst`, `GES`, `GLib`, `GstController` via GI.
- Video clip input expected for `GES.VideoSource`.

**Integration role**
Canonical example of per-property timeline automation in GES (useful for fades and other parameter animations).

**Risks / caveats**
- `assert(video_source)` will crash on audio-only inputs.
- Hardcoded one-second fade and linear mode; no parameterization.
- Error handling is basic console output.

**Study notes**
- Important ordering: add clip first so track elements exist before `find_track_element`.
- Binding mode `"direct"` is chosen because `alpha` already matches normalized range.

---

## `sources/multimedia/gstreamer/subprojects/gst-editing-services/examples/python/simple.py`

**Purpose**
Minimal class-based example of creating a timeline with one URI clip and playing it with `GES.Pipeline`.

**Important symbols / configuration**
- `Simple.__init__(uri)`:
- `GES.Timeline.new_audio_video()`, `append_layer()`, `layer.add_clip(...)`
- `self.pipeline = GES.Pipeline(); pipeline.set_timeline(timeline); pipeline.set_state(PLAYING)`
- Bus watch to `self.bus_message_cb`
- `self.loop = GLib.MainLoop()`
- `bus_message_cb`: handles `EOS` and `ERROR` by quitting main loop.
- `start()`: runs `GLib` loop.
- Main guard enforces single URI argument, calls `Gst.init` and `GES.init`.

**Dependencies**
- GI typelibs: `Gst`, `GES`, `GLib`.

**Integration role**
Baseline “hello world” GES playback flow; easiest starting point for extending pipeline/timeline behavior.

**Risks / caveats**
- On `EOS`/`ERROR`, it quits loop but does not explicitly set pipeline state back to `NULL`.
- Assumes URI input; unlike other example, it does not auto-convert file paths.

**Study notes**
- Good reference for object-structured app flow (constructor wires pipeline + bus, `start()` only runs loop).
- Useful contrast with `gst-player.py`: here playback is direct via `GES.Pipeline`, not `GstPlayer`.

