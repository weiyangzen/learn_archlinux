# Research: sources/multimedia/gstreamer/subprojects/gst-docs/examples/tutorials/android/android-tutorial-3/src/org/freedesktop/gstreamer/tutorials/tutorial_3/GStreamerSurfaceView.java

Source group: `group-023824-701014f54363`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-docs/examples/tutorials/android/android-tutorial-3/src/org/freedesktop/gstreamer/tutorials/tutorial_3/GStreamerSurfaceView.java`

**Purpose**
- Custom `SurfaceView` that enforces sizing behavior for video rendering while preserving media aspect ratio when parent layout permits.

**Important Symbols / Configuration**
- `media_width`, `media_height` (public ints, default `320x240`): external code can set source media dimensions.
- `onMeasure(...)`: core logic handling Android `MeasureSpec` modes:
  - Uses `EXACTLY` constraints directly.
  - Uses `AT_MOST` to fit while preserving ratio when opposite axis is fixed.
  - Uses media defaults for `UNSPECIFIED`.
  - When both axes are `AT_MOST`, computes best fit preserving aspect ratio.
  - Applies `getSuggestedMinimumWidth/Height()` floors before `setMeasuredDimension(...)`.

**Dependencies**
- Android UI classes: `SurfaceView`, `View.MeasureSpec`, `Context`, `AttributeSet`, `Log`.
- No direct GStreamer API dependency here; this is UI-side sizing only.

**Integration Role**
- Intended as the video surface widget in tutorial UI (`R.id.surface_video` likely bound in layout).
- Supports JNI/native video pipeline indirectly by giving a correctly sized rendering surface.

**Risks / Edge Cases**
- Aspect-ratio math uses integer division, so truncation can produce minor sizing drift.
- Public mutable width/height are unsynchronized; if changed off UI thread, behavior is undefined.
- No explicit zero/invalid guard for `media_width/media_height` (potential divide-by-zero if set incorrectly elsewhere).

**Study Notes**
- Good reference for Android `onMeasure` behavior with media content.
- Pairs with native pipeline surface lifecycle in `Tutorial3` for complete render path.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-docs/examples/tutorials/android/android-tutorial-3/src/org/freedesktop/gstreamer/tutorials/tutorial_3/Tutorial3.java`

**Purpose**
- Main Android `Activity` for tutorial 3: initializes GStreamer, bridges Java UI with native pipeline control, and manages surface lifecycle callbacks.

**Important Symbols / Configuration**
- JNI/native bridge methods:
  - Lifecycle: `nativeInit()`, `nativeFinalize()`, `nativeClassInit()`
  - Playback: `nativePlay()`, `nativePause()`
  - Surface: `nativeSurfaceInit(Object surface)`, `nativeSurfaceFinalize()`
- `native_custom_data` (`long`): native-private handle storage.
- `is_playing_desired` (`boolean`): Java-side desired playback state, persisted across config changes via `onSaveInstanceState`.
- Static initializer:
  - `System.loadLibrary("gstreamer_android")`
  - `System.loadLibrary("tutorial-3")`
  - `nativeClassInit()` for cached callback bindings.

**Dependencies**
- Android framework: `Activity`, `Bundle`, `SurfaceHolder.Callback`, UI widgets (`ImageButton`, `TextView`, `Toast`).
- GStreamer Java binding: `org.freedesktop.gstreamer.GStreamer`.
- Native shared libraries providing tutorial pipeline and callbacks.

**Integration Role**
- UI control layer:
  - Play/pause button handlers map to native state changes.
  - Surface callbacks feed `Surface` object to native renderer.
- Startup/shutdown orchestration:
  - `GStreamer.init(this)` for runtime setup.
  - Buttons disabled until native side signals readiness via `onGStreamerInitialized()`.
- Native-to-Java callback interface:
  - `setMessage(...)` updates status text on UI thread.
  - `onGStreamerInitialized()` restores desired play/pause state.

**Risks / Edge Cases**
- Native call timing: button callbacks/surface callbacks rely on native state being valid; ordering is mitigated by disabling buttons pre-init.
- Activity destruction always calls `nativeFinalize()`; correctness depends on native implementation handling repeated/late lifecycle events safely.
- Surface is initialized in `surfaceChanged`, not `surfaceCreated`; behavior depends on Android callback sequence.
- `native_custom_data` lifecycle correctness is opaque from Java side.

**Study Notes**
- Demonstrates standard JNI-driven media app pattern: Java UI thread + native GStreamer loop.
- Key learning point is separation of “desired playback state” (UI intent) from native readiness, then reconciliation in `onGStreamerInitialized()`.

