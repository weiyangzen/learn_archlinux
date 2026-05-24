# Research: sources/multimedia/gstreamer/subprojects/gst-docs/examples/tutorials/android/android-tutorial-3/res/layout/main.xml

Source group: `group-023822-9ad7f46bc798`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-docs/examples/tutorials/android/android-tutorial-3/res/layout/main.xml`

**Purpose**
Defines the main Android UI for tutorial 3: status text, playback controls, and a video render surface.

**Important symbols / configuration**
- Root `LinearLayout`:
  - `orientation="vertical"`, full-screen (`match_parent` both axes), vertically centered content (`gravity="center_vertical"`).
- `TextView` `@+id/textview_message`:
  - Full width, centered text, bottom margin `16dip`.
  - Likely used for runtime pipeline/player state messages.
- Control row `LinearLayout`:
  - Horizontal, centered, bottom margin `16dip`.
- `ImageButton` `@+id/button_play`:
  - Uses system icon `@android:drawable/ic_media_play`.
  - Accessibility label via `contentDescription="@string/button_play"`.
- `ImageButton` `@+id/button_stop`:
  - Uses `@android:drawable/ic_media_pause` (despite id/name “stop”).
  - Accessibility label via `contentDescription="@string/button_stop"`.
- Custom view `org.freedesktop.gstreamer.tutorials.tutorial_3.GStreamerSurfaceView` with id `@+id/surface_video`:
  - Video output target, centered by `layout_gravity`.

**Dependencies**
- Android resource strings: `@string/button_play`, `@string/button_stop`.
- Android framework drawables: `ic_media_play`, `ic_media_pause`.
- Custom class dependency: `GStreamerSurfaceView` in package `org.freedesktop.gstreamer.tutorials.tutorial_3`.

**Integration role**
This layout is the UI contract for the activity/fragment code: logic must bind to `textview_message`, play/stop buttons, and attach GStreamer video sink/rendering to `surface_video`.

**Risks / caveats**
- Semantic mismatch: `button_stop` uses pause icon; may confuse users or indicate behavior mismatch.
- `android:text` on `ImageButton` is typically not shown and may be redundant.
- `surface_video` uses `wrap_content`; without explicit sizing from the custom view or runtime layout updates, rendering area may be unintuitive.
- Uses `dip` unit spelling (valid alias of `dp`, but older style).

**Study notes**
- Cross-check activity code for click handlers on `button_play`/`button_stop` and mapping to actual GStreamer state transitions.
- Inspect `GStreamerSurfaceView` implementation to see how size negotiation and Surface lifecycle are handled.
- Verify accessibility/localization coverage via the referenced string resources.

