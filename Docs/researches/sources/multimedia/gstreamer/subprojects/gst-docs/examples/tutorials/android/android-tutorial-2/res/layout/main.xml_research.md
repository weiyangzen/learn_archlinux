# Research: sources/multimedia/gstreamer/subprojects/gst-docs/examples/tutorials/android/android-tutorial-2/res/layout/main.xml

Source group: `group-023811-1fdd3266b95c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-docs/examples/tutorials/android/android-tutorial-2/res/layout/main.xml`

**Purpose**
- Defines the Android tutorial app’s main UI for basic media control: a status/message area plus Play/Stop buttons.
- Pure layout resource (no behavior), intended to be inflated by an `Activity`/`Fragment`.

**Important Symbols / Configuration**
- Root `LinearLayout`:
  - `layout_width/height="match_parent"` fills screen.
  - `orientation="vertical"` stacks message row above control row.
  - `gravity="center_vertical"` vertically centers child block within screen.
- `TextView` `@+id/textview_message`:
  - Full-width status text area.
  - `layout_marginBottom="16dip"` separates from controls.
  - `gravity="center_horizontal"` centers displayed text.
- Control row `LinearLayout`:
  - Horizontal arrangement with centered children.
- `ImageButton` IDs:
  - `@+id/button_play` with `@android:drawable/ic_media_play`.
  - `@+id/button_stop` with `@android:drawable/ic_media_pause` (icon suggests “pause” despite id/name “stop”).
- Accessibility/localization hooks:
  - `contentDescription` references `@string/button_play` and `@string/button_stop`.

**Dependencies**
- Android resource system:
  - String resources: `@string/button_play`, `@string/button_stop`.
  - Framework drawables: `@android:drawable/ic_media_play`, `@android:drawable/ic_media_pause`.
- Runtime code dependency:
  - Controller code must bind handlers using IDs `textview_message`, `button_play`, `button_stop`.

**Integration Role**
- Acts as view layer for tutorial control flow:
  - UI events from play/stop buttons likely trigger GStreamer pipeline actions in Java/JNI/native layer.
  - `textview_message` likely displays pipeline state/errors or tutorial prompts.

**Risks / Observations**
- Semantic mismatch: stop button uses pause icon (`ic_media_pause`), may confuse users.
- `android:text` on `ImageButton` is usually not visible/used; mostly redundant unless style renders it.
- Uses legacy `dip` spelling (valid alias of `dp`), but modern style prefers `dp`.
- Basic layout only; no explicit spacing/padding for different screen sizes beyond one margin.

**Study Notes**
- Useful minimal example of Android resource-driven wiring for multimedia tutorials.
- Key follow-up: inspect corresponding Java/Kotlin/native glue to map button callbacks to GStreamer state transitions and message updates.

