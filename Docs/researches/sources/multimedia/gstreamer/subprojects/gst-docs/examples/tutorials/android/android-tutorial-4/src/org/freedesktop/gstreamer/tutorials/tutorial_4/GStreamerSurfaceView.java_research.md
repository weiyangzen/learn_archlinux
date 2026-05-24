# Research: sources/multimedia/gstreamer/subprojects/gst-docs/examples/tutorials/android/android-tutorial-4/src/org/freedesktop/gstreamer/tutorials/tutorial_4/GStreamerSurfaceView.java

Source group: `group-023835-13e382e4bd11`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-docs/examples/tutorials/android/android-tutorial-4/src/org/freedesktop/gstreamer/tutorials/tutorial_4/GStreamerSurfaceView.java`

- **Purpose**: Custom `SurfaceView` that enforces video aspect ratio during Android layout measurement, using externally provided media dimensions.
- **Important symbols/configuration**:
  - `media_width`, `media_height`: public sizing inputs (default `320x240`), updated by activity when stream caps/media size are known.
  - `onMeasure(...)`: core logic handling `EXACTLY`, `AT_MOST`, `UNSPECIFIED` constraints and preserving aspect ratio when both axes are flexible.
- **Dependencies**:
  - Android UI classes: `SurfaceView`, `View.MeasureSpec`, `Context`, `AttributeSet`, `Log`.
  - No direct GStreamer dependency; integration is indirect via `Tutorial4` updates.
- **Integration role**:
  - Used as `R.id.surface_video` target; `Tutorial4.onMediaSizeChanged()` mutates `media_width/media_height` then calls `requestLayout()`.
  - Ensures render surface geometry tracks media dimensions while respecting parent layout constraints.
- **Risks / edge cases**:
  - Aspect-ratio math divides by `media_width`/`media_height`; invalid zero values from upstream would crash (`ArithmeticException`).
  - `switch` fallthrough in measure logic is intentional but non-obvious; future edits could break behavior if fallthrough assumptions are missed.
  - Public mutable fields are simple but weakly encapsulated.
- **Study notes**:
  - Compare this with Android `TextureView`/`AspectRatioFrameLayout` patterns for modern equivalents.
  - Validate how layout XML sizes (`wrap_content` vs fixed) interact with this `onMeasure` behavior.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-docs/examples/tutorials/android/android-tutorial-4/src/org/freedesktop/gstreamer/tutorials/tutorial_4/Tutorial4.java`

- **Purpose**: Main Android activity for tutorial playback control; bridges Java UI lifecycle/events with native GStreamer pipeline via JNI.
- **Important symbols/configuration**:
  - JNI lifecycle/control methods: `nativeInit`, `nativeFinalize`, `nativePlay`, `nativePause`, `nativeSetUri`, `nativeSetPosition`, `nativeSurfaceInit`, `nativeSurfaceFinalize`, `nativeClassInit`.
  - State fields: `is_playing_desired`, `position`, `duration`, `is_local_media`, `desired_position`, `mediaUri`.
  - `defaultMediaUri`: remote MP4 sample (`sintel_trailer-480p.mp4`).
  - Static library load: `gstreamer_android` and `tutorial-4`.
- **Dependencies**:
  - Android framework: `Activity`, `SurfaceHolder.Callback`, `SeekBar` listeners, `Toast`, UI widgets.
  - GStreamer Android Java binding: `org.freedesktop.gstreamer.GStreamer`.
  - Native companion library (`tutorial-4`) for pipeline and callbacks.
- **Integration role**:
  - Initializes GStreamer runtime, disables controls until native pipeline callback (`onGStreamerInitialized`) confirms readiness.
  - Passes `Surface` lifecycle events to native pipeline for video sink binding.
  - Synchronizes playback position/time UI with native-reported position; handles seeking policy (scrub for local files, deferred seek for remote).
  - Receives native callbacks for message display and media-size changes (`onMediaSizeChanged`) to drive `GStreamerSurfaceView` layout.
- **Risks / edge cases**:
  - JNI contract is strict; mismatched native signatures/callback names break runtime.
  - Threading assumptions: some UI updates are correctly marshaled via `runOnUiThread`, but `updateTimeWidget()` is called from multiple paths and must stay on UI thread.
  - Remote/local detection is string-prefix based (`file://`) and may miss other local URI forms.
  - `nativeFinalize()` is called in `onDestroy`; lifecycle races are possible if native side still emits callbacks.
  - Uses legacy `Date`/`SimpleDateFormat` for elapsed time formatting; works but semantically represents duration as epoch offset.
- **Study notes**:
  - Read native `tutorial-4` JNI/C code to map exact callback flow (`onGStreamerInitialized`, `setCurrentPosition`, `onMediaSizeChanged`, `setMessage`).
  - Inspect layout resource `R.layout.main` to confirm `surface_video` type is `GStreamerSurfaceView` and seek/time widgets wiring.
  - Check how `savedInstanceState` restoration interacts with pipeline re-init after configuration changes.

