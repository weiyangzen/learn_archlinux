# Research: sources/multimedia/gstreamer/subprojects/gst-examples/playback/player/android/app/src/main/res/layout/main.xml

Source group: `group-024022-bcabb08f7b93`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-examples/playback/player/android/app/src/main/res/layout/main.xml`

**Purpose**
- Defines the main Android UI layout for the GStreamer playback example app.
- Provides basic playback controls (play/pause), timeline controls (time label + seek bar), and a custom video render surface.

**Important symbols / configuration**
- Root: vertical `LinearLayout`, full-screen (`match_parent` width/height), vertically centered content.
- Control row 1:
  - `@+id/button_play` (`ImageButton`) with `@android:drawable/ic_media_play`
  - `@+id/button_pause` (`ImageButton`) with `@android:drawable/ic_media_pause`
  - Both include `contentDescription` and `text` from string resources.
- Control row 2:
  - `@+id/textview_time` (`TextView`) for playback time display.
  - `@+id/seek_bar` (`SeekBar`) with `layout_weight="1"` and width `0dip` to fill remaining horizontal space.
- Video output:
  - `org.freedesktop.gstreamer.play.GStreamerSurfaceView` with id `@+id/surface_video`.

**Dependencies**
- Android framework widgets (`LinearLayout`, `ImageButton`, `TextView`, `SeekBar`).
- Android system media icons (`@android:drawable/ic_media_play`, `ic_media_pause`).
- App string resources (`@string/button_play`, `@string/button_pause`).
- Custom class `org.freedesktop.gstreamer.play.GStreamerSurfaceView` (must exist and be loadable at runtime).

**Integration role**
- Serves as the view layer that the activity/controller code binds to via view IDs for event handling and playback state updates.
- `GStreamerSurfaceView` is the UI anchor where the GStreamer pipeline’s video output is expected to render.

**Risks / caveats**
- Uses legacy units/attrs (`dip`, `layout_marginLeft/right`) that are older style; modern code usually prefers `dp` and start/end margins.
- `surface_video` uses `wrap_content` dimensions; sizing depends on custom view behavior and may produce inconsistent rendering area across devices/orientations.
- `ImageButton` `text` attribute is not typically visible for icon buttons; accessibility relies mainly on `contentDescription`.
- No explicit responsiveness constraints (e.g., no `ConstraintLayout`), so complex screen-size adaptation is limited.

**Study notes**
- This is a minimal example layout intended for demo clarity rather than production UI architecture.
- Key coupling point for source exploration: find where these IDs are referenced in Java/Kotlin and where `GStreamerSurfaceView` links to native/GStreamer video sink setup.

