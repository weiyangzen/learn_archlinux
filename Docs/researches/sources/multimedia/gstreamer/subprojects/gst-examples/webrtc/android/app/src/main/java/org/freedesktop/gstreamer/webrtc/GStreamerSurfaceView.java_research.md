# Research: sources/multimedia/gstreamer/subprojects/gst-examples/webrtc/android/app/src/main/java/org/freedesktop/gstreamer/webrtc/GStreamerSurfaceView.java

Source group: `group-024048-4f582853ce1b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-examples/webrtc/android/app/src/main/java/org/freedesktop/gstreamer/webrtc/GStreamerSurfaceView.java`

**Purpose**
- Custom `SurfaceView` that preserves video aspect ratio during layout by using externally supplied media dimensions (`media_width`, `media_height`).

**Important symbols / configuration**
- `media_width`, `media_height`: public fields defaulting to `320x240`; expected to be updated by caller when stream dimensions are known.
- `onMeasure(...)`: core logic handling `EXACTLY`, `AT_MOST`, `UNSPECIFIED` for width/height and computing best-fit size while preserving aspect ratio.
- Fallback behavior: if either media dimension is `0`, delegates to `super.onMeasure(...)`.

**Dependencies**
- Android UI framework: `SurfaceView`, `View.MeasureSpec`, `AttributeSet`, `Log`.
- No direct GStreamer API usage here.

**Integration role**
- Used as the rendering target view in the WebRTC activity.
- Works with `SurfaceHolder`/`Surface` consumed by native or wrapper WebRTC/GStreamer layer.
- Designed to react to dynamic media size updates (the activity contains commented-out hookup for that).

**Risks / caveats**
- `media_width`/`media_height` are mutable public fields with no synchronization; correctness depends on UI-thread usage.
- Integer arithmetic in aspect-ratio math may introduce rounding truncation.
- Layout adaptation depends on caller actually updating dimensions and triggering `requestLayout()`.

**Study notes**
- The `switch` structure intentionally falls through in some branches; this is part of its sizing strategy.
- Good candidate to compare with modern `TextureView`-based rendering patterns if evolving Android video UI.

---

### `sources/multimedia/gstreamer/subprojects/gst-examples/webrtc/android/app/src/main/java/org/freedesktop/gstreamer/webrtc/WebRTC.java`

**Purpose**
- Android `Activity` that wires UI controls to a GStreamer-backed WebRTC session: initialize stack, configure signaling/call ID, bind video surface, start/end calls.

**Important symbols / configuration**
- `org.freedesktop.gstreamer.WebRTC.init(this)`: one-time initialization guard; failure shows toast and exits.
- `webRTC` instance methods used:
  - `setSignallingServer(...)`
  - `setCallID(...)`
  - `setSurface(...)`
  - `callOtherParty()`
  - `endCall()`
  - `close()`
- Wake lock:
  - `PowerManager.FULL_WAKE_LOCK` with tag `"GStreamer WebRTC"`.
  - Acquired on Play button, released on Pause button.
- UI IDs expected in `R.layout.main`: `URLText`, `IDText`, `surface_video`, `button_play`, `button_pause`.
- `SurfaceHolder.Callback` implementation updates rendering surface lifecycle (`created/changed/destroyed`).

**Dependencies**
- Android app framework: `Activity`, `SurfaceHolder`, `PowerManager`, widgets, toast/logging.
- Project wrapper class: `org.freedesktop.gstreamer.WebRTC` (likely JNI bridge to native pipeline/signaling logic).

**Integration role**
- Main Android entry point for example app behavior.
- Bridges user input and surface lifecycle events to the GStreamer/WebRTC backend.
- Intended to cooperate with `GStreamerSurfaceView`; commented listener suggests planned dynamic resize feedback loop.

**Risks / caveats**
- Wake lock lifecycle is fragile: no release in `onDestroy()`/`onPause()` safeguards; potential leak if activity exits while lock held.
- `FULL_WAKE_LOCK` is legacy/deprecated behavior on modern Android; compatibility/policy risk.
- No validation/error handling for URL/call ID before starting call.
- Commented-out video-dimension listener means aspect-ratio view updates may not track real stream size.
- `wake_lock.release()` on Pause assumes lock held; repeated taps could cause runtime issues depending on lock state handling.

**Study notes**
- The activity demonstrates minimal control flow and is likely sample/demo code rather than production-hardened.
- Review companion JNI/native implementation of `org.freedesktop.gstreamer.WebRTC` to understand signaling protocol and threading expectations.

