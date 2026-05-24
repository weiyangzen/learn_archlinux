# Research: sources/multimedia/gstreamer/subprojects/gst-docs/examples/tutorials/android/android-tutorial-4/res/layout/main.xml

Source group: `group-023833-610f9d39d47e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-docs/examples/tutorials/android/android-tutorial-4/res/layout/main.xml`

**Purpose**
- Defines the main Android UI for tutorial 4: playback controls, progress/time display, status message, and a custom video rendering surface.

**Important symbols / configuration**
- Root `LinearLayout`:
  - Vertical stack, full-screen (`match_parent` x `match_parent`), vertically centered content.
- Status/message text:
  - `TextView` id: `@+id/textview_message`, centered horizontally.
- Playback controls row:
  - `ImageButton` ids: `@+id/button_play`, `@+id/button_stop`.
  - Uses platform drawables: `@android:drawable/ic_media_play`, `@android:drawable/ic_media_pause`.
  - Accessibility labels via `android:contentDescription` from app strings.
- Timeline row:
  - `TextView` id: `@+id/textview_time` (likely elapsed/position text).
  - `SeekBar` id: `@+id/seek_bar`, weighted to fill remaining width.
- Video output widget:
  - Custom class `org.freedesktop.gstreamer.tutorials.tutorial_4.GStreamerSurfaceView`
  - id: `@+id/surface_video`.

**Dependencies**
- Android framework UI widgets (`LinearLayout`, `TextView`, `ImageButton`, `SeekBar`).
- App resources:
  - `@string/button_play`, `@string/button_stop`.
- Project-local custom view class:
  - `GStreamerSurfaceView` in package `org.freedesktop.gstreamer.tutorials.tutorial_4`.

**Integration role**
- Serves as the Activity/Fragment view contract:
  - Code is expected to bind to listed IDs for play/stop actions, seek updates, and message/time text updates.
  - `GStreamerSurfaceView` is the bridge point for rendering GStreamer video frames onto Android UI.

**Risks / caveats**
- Uses `dip` and left/right margin attrs (`layout_marginLeft/Right`), which are older style; `dp` and start/end margins are preferred for modern RTL support.
- `ImageButton` includes `android:text`, which is typically ignored for image buttons and may create maintenance confusion.
- `surface_video` is `wrap_content`; if custom view does not report size robustly, layout behavior may be inconsistent across devices/orientations.

**Study notes**
- Cross-check controller code for exact ID bindings and seek semantics (user scrub vs pipeline position updates).
- Inspect `GStreamerSurfaceView` measurement/surface lifecycle to understand how native/video pipeline attaches.
- Verify string resources and accessibility behavior for control buttons.

