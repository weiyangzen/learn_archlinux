# Research: sources/multimedia/gstreamer/subprojects/gst-examples/vulkan/android/res/layout/main.xml

Source group: `group-024040-5f2cbbc60229`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-examples/vulkan/android/res/layout/main.xml`

### Purpose
Defines the Android UI layout for a GStreamer Vulkan example activity: status text, playback controls, and a custom video rendering surface.

### Important Symbols / Configuration
- Root: `LinearLayout` (vertical, full-screen, `center_vertical` gravity).
- `TextView`:
  - `@+id/textview_message`
  - Used for runtime status/message display.
- Control row (`LinearLayout`, horizontal, centered):
  - `ImageButton @+id/button_play`
    - `contentDescription` and `text` from `@string/button_play`
    - icon: `@android:drawable/ic_media_play`
  - `ImageButton @+id/button_stop`
    - `contentDescription` and `text` from `@string/button_stop`
    - icon: `@android:drawable/ic_media_pause` (note: stop action paired with pause icon)
- Custom surface:
  - `org.freedesktop.gstreamer.vulkan.GStreamerSurfaceView @+id/surface_video`
  - Intended render target for Vulkan/GStreamer output.
- Layout details:
  - Uses legacy `dip` unit (`16dip`) for spacing.
  - Video surface is `wrap_content` x `wrap_content`, centered.

### Dependencies
- Android framework widgets/layout engine.
- String resources: `button_play`, `button_stop`.
- Custom Java/Kotlin view class: `org.freedesktop.gstreamer.vulkan.GStreamerSurfaceView`.
- Activity/fragment code expected to bind these IDs and wire controls to media pipeline actions.

### Integration Role
This XML is the UI contract for the Vulkan Android sample:
- Control IDs are likely referenced in activity code for click listeners (`play`/`stop`).
- `surface_video` is the bridge point where native/GL/Vulkan-backed rendering is attached.
- `textview_message` provides user-visible state or error feedback from pipeline/init code.

### Risks / Observations
- `button_stop` uses a pause icon, which may confuse UX intent.
- `text` on `ImageButton` is generally not shown; accessibility relies on `contentDescription` (present, good).
- `wrap_content` for render surface may produce unexpected size if not explicitly resized at runtime.
- `dip` still valid but older style; modern convention is `dp`.

### Study Notes
- Confirm where `R.id.surface_video` is connected to GStreamer/Vulkan initialization.
- Check if `GStreamerSurfaceView` handles surface lifecycle callbacks (`SurfaceHolder`/`TextureView` style).
- Validate string resource localization and whether status text is updated from JNI/native callbacks.
- Compare with non-Vulkan GStreamer Android examples to understand shared control wiring patterns.

