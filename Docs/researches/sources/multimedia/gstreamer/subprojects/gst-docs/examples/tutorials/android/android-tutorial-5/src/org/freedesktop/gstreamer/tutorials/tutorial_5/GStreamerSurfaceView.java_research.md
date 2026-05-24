# Research: sources/multimedia/gstreamer/subprojects/gst-docs/examples/tutorials/android/android-tutorial-5/src/org/freedesktop/gstreamer/tutorials/tutorial_5/GStreamerSurfaceView.java

Source group: `group-023846-a02ae6dd6bff`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-docs/examples/tutorials/android/android-tutorial-5/src/org/freedesktop/gstreamer/tutorials/tutorial_5/GStreamerSurfaceView.java`

- **Purpose**
  - Custom `SurfaceView` that enforces video aspect-ratio-aware sizing during Android layout measurement.
  - Lets external code set media dimensions via public fields (`media_width`, `media_height`), then recomputes measured size.

- **Important symbols / configuration**
  - `media_width = 320`, `media_height = 240`: fallback/default media dimensions before real metadata arrives.
  - `onMeasure(int widthMeasureSpec, int heightMeasureSpec)`:
    - Handles `EXACTLY`, `AT_MOST`, `UNSPECIFIED` per axis.
    - Preserves aspect ratio when both axes are constrained loosely (`AT_MOST` / `AT_MOST`).
    - Applies minimums via `getSuggestedMinimumWidth/Height()`.
  - Logging tag is hardcoded `"GStreamer"`.

- **Dependencies**
  - Android UI primitives: `SurfaceView`, `View.MeasureSpec`, `Context`, `AttributeSet`, `Log`.
  - No direct GStreamer API usage here; it is purely a layout helper class.

- **Integration role**
  - Works with `Tutorial5.onMediaSizeChanged(...)`, which updates `media_width/media_height` and calls `requestLayout()`.
  - Ensures rendering surface shape tracks stream/video resolution changes from native pipeline callbacks.

- **Risks / caveats**
  - Uses public mutable fields instead of setters; no validation (e.g., zero/negative sizes can cause divide-by-zero or bad math).
  - Integer math truncation can slightly distort sizing at some ratios.
  - Switch fallthrough is intentional but subtle; readability/maintenance risk.

- **Study notes**
  - Key behavior to verify: aspect-ratio logic under all `MeasureSpec` combinations.
  - Worth testing media size updates where width/height changes mid-playback and during orientation changes.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-docs/examples/tutorials/android/android-tutorial-5/src/org/freedesktop/gstreamer/tutorials/tutorial_5/Tutorial5.java`

- **Purpose**
  - Main Android `Activity` for tutorial player UI that bridges Java UI lifecycle/events with native GStreamer playback pipeline.
  - Handles play/pause, seek, file selection, surface lifecycle, state restore, and time display.

- **Important symbols / configuration**
  - Native bridge methods:
    - Init/lifecycle: `nativeInit`, `nativeFinalize`, `nativeClassInit`
    - Playback control: `nativePlay`, `nativePause`, `nativeSetUri`, `nativeSetPosition`
    - Video surface: `nativeSurfaceInit`, `nativeSurfaceFinalize`
  - Native state handle: `long native_custom_data`.
  - Startup default URI: `defaultMediaUri = https://gstreamer.freedesktop.org/data/media/sintel_trailer-480p.mp4`.
  - File chooser request code: `PICK_FILE_CODE = 1`.
  - Wake lock: `PowerManager.FULL_WAKE_LOCK` with tag `"GStreamer tutorial 5"`; ref counting disabled.
  - Static library load:
    - `System.loadLibrary("gstreamer_android")`
    - `System.loadLibrary("tutorial-5")`
    - then `nativeClassInit()`.

- **Dependencies**
  - Android framework: `Activity`, `SurfaceHolder.Callback`, `SeekBar` listener, `WakeLock`, lifecycle callbacks.
  - GStreamer Android Java binding: `org.freedesktop.gstreamer.GStreamer`.
  - External file picker: `com.lamerman.FileDialog`.
  - Content resolver path extraction from `MediaStore.Video.Media.DATA`.

- **Integration role**
  - UI-to-native command path:
    - Buttons/seek events invoke native play/pause/seek.
    - `surfaceChanged` passes `Surface` to native for video sink binding.
  - Native-to-UI callback path:
    - `onGStreamerInitialized` restores media URI, position, and desired play state.
    - `setCurrentPosition` updates seek bar/time widget.
    - `onMediaSizeChanged` updates `GStreamerSurfaceView` dimensions and relayout.
    - `setMessage` updates status text safely on UI thread.

- **Risks / caveats**
  - `FULL_WAKE_LOCK` is legacy/deprecated and high power-impact.
  - Wake lock release calls occur in multiple paths; correctness depends on `isHeld()` checks and callback order.
  - Potential null/error handling gaps:
    - `Cursor` from `ContentResolver.query(...)` not null-checked.
    - Uses `MediaStore.Video.Media.DATA`, which is problematic on modern scoped-storage Android versions.
  - URI/local detection uses `startsWith("file://")`; simplistic for mixed URI schemes.
  - Threading assumes native callbacks may be off UI thread; some UI updates are wrapped in `runOnUiThread`, but not all state writes are synchronized.

- **Study notes**
  - Map Java native method signatures to corresponding JNI/C implementations for full behavior.
  - Verify lifecycle ordering: `nativeInit` vs surface availability vs `onGStreamerInitialized`.
  - Check seek behavior split for local vs remote media (`scrub` only local; deferred seek remote).
  - Validate modern Android compatibility around storage access and wake lock policy.

