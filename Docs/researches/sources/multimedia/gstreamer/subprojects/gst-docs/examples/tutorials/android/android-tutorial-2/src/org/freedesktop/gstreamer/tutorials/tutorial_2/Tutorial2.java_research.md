# Research: sources/multimedia/gstreamer/subprojects/gst-docs/examples/tutorials/android/android-tutorial-2/src/org/freedesktop/gstreamer/tutorials/tutorial_2/Tutorial2.java

Source group: `group-023813-8750737f0aea`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-docs/examples/tutorials/android/android-tutorial-2/src/org/freedesktop/gstreamer/tutorials/tutorial_2/Tutorial2.java`

### Purpose
Android `Activity` that bridges UI controls to a native GStreamer tutorial pipeline via JNI. It initializes GStreamer, manages lifecycle/state restoration, and exposes Java callbacks for native-to-UI updates.

### Important Symbols / Configuration
- `nativeInit()`, `nativeFinalize()`, `nativePlay()`, `nativePause()`: JNI control surface for pipeline lifecycle and playback state.
- `nativeClassInit()`: static JNI class setup (comment indicates caching Java method IDs for native callbacks).
- `native_custom_data` (`long`): opaque native handle owned by native layer.
- `is_playing_desired` (`boolean`): Java-side desired playback state, persisted across config changes.
- UI bindings:
  - `R.id.button_play` => sets `is_playing_desired = true`, calls `nativePlay()`.
  - `R.id.button_stop` => sets `is_playing_desired = false`, calls `nativePause()`.
  - `R.id.textview_message` updated by `setMessage(...)`.
- Native libs loaded in static block:
  - `gstreamer_android`
  - `tutorial-2`
  - then `nativeClassInit()`.

### Dependencies
- Android framework: `Activity`, lifecycle (`onCreate`, `onDestroy`, `onSaveInstanceState`), UI widgets, `runOnUiThread`, logging/toast.
- GStreamer Android Java binding: `org.freedesktop.gstreamer.GStreamer.init(this)`.
- JNI native implementation expected in shared library `tutorial-2` plus runtime `gstreamer_android`.
- Layout/resources (`R.layout.main`, button/text IDs) must match expected UI.

### Integration Role
- Serves as Java entrypoint for tutorial app.
- Establishes startup order:
  1. `GStreamer.init(...)`
  2. Inflate UI, wire controls
  3. Disable controls
  4. `nativeInit()`
  5. Native eventually calls `onGStreamerInitialized()`, which restores desired play/pause and re-enables controls.
- Provides native callbacks:
  - `setMessage(String)` for status text updates.
  - `onGStreamerInitialized()` as readiness signal.

### Risks / Edge Cases
- Lifecycle race risk: user could trigger rapid lifecycle transitions while native init/finalize is in-flight.
- `onDestroy()` always calls `nativeFinalize()`; native side must be idempotent/safe if init failed or partially completed.
- `native_custom_data` is unmanaged here; correctness depends entirely on native ownership discipline.
- UI calls from native are correctly marshaled to UI thread, but `findViewById` assumes views still valid when callback executes.
- No explicit error path from native initialization failure beyond logging/message callback.

### Study Notes
- Pattern demonstrates canonical JNI split: Java handles Android lifecycle/UI; native handles media pipeline/main loop.
- State restoration uses desired-state replay (`is_playing_desired`) rather than serializing pipeline state.
- Static JNI bootstrap (`loadLibrary` + `nativeClassInit`) is a key point for symbol/linking issues when debugging startup failures.

