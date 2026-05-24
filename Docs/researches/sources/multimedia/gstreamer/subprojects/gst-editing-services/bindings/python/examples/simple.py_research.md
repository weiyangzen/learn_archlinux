# Research: sources/multimedia/gstreamer/subprojects/gst-editing-services/bindings/python/examples/simple.py

Source group: `group-023964-8456cceb66d2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-editing-services/bindings/python/examples/simple.py`

### Purpose
A minimal Python example showing how to use GES (GStreamer Editing Services) to:
1. create an audio/video timeline,
2. asynchronously load a media URI as a `UriClip` asset,
3. insert it into a layer,
4. play through a `GES.Pipeline`,
5. handle EOS/error via the GStreamer bus and exit a GLib main loop.

### Important symbols and configuration
- `Simple.__init__(uri)`
  - `GES.Timeline.new_audio_video()` creates a default AV timeline.
  - `timeline.get_asset()` gives a project-like asset container used for asset management.
  - Connects project signals:
    - `"asset-added"` → `_asset_added_cb`
    - `"error-loading-asset"` → `_error_loading_asset_cb`
  - `project.create_asset(uri, GES.UriClip)` triggers async asset creation.
  - `timeline.append_layer()` creates the target layer.
- `_create_pipeline(timeline)`
  - Builds `GES.Pipeline`, binds timeline, installs bus signal watch, and subscribes to `"message"`.
- `bus_message_cb`
  - Handles `Gst.MessageType.EOS` and `ERROR`; prints and quits main loop.
- `_asset_added_cb`
  - `layer.add_asset(asset, 0, 0, Gst.SECOND * 5, GES.TrackType.UNKNOWN)` inserts first 5 seconds at timeline position 0.
  - Starts playback with `pipeline.set_state(Gst.State.PLAYING)`.
- Main guard
  - Requires exactly one CLI argument (file URI).
  - Calls `Gst.init(None)` and `GES.init()` before use.

### Dependencies
- Python GI bindings: `gi.repository` modules `Gst`, `GES`, `GLib`.
- Runtime requires GStreamer + GES installation with introspection typelibs.
- Uses `os.sys.argv` for CLI parsing.

### Integration role
- Example/demo script within GES Python bindings.
- Demonstrates event-driven asset loading and pipeline playback lifecycle.
- Serves as a starter template for tooling that assembles timelines from URI clips.

### Risks / caveats
- Python 2 style `print` statements indicate legacy syntax; may fail under Python 3 without adaptation.
- Expects a valid URI, not plain filesystem path (error callback handles load failures).
- No explicit state teardown (`NULL`) after playback/error; acceptable for short-lived example but not ideal for long-running apps.
- `GES.TrackType.UNKNOWN` is permissive; explicit track types may be safer in stricter editing scenarios.
- Minimal argument validation and no duration/seek configurability.

### Study notes
- Key pattern: create timeline/project → async `create_asset` → wait for `asset-added` → insert clip → set PLAYING.
- Bus watch + GLib main loop is the central control flow mechanism.
- Good reference for understanding how GES project signals bridge into timeline editing actions.

