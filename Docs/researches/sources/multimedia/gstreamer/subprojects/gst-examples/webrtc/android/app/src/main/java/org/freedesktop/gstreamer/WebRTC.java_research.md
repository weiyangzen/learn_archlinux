# Research: sources/multimedia/gstreamer/subprojects/gst-examples/webrtc/android/app/src/main/java/org/freedesktop/gstreamer/WebRTC.java

Source group: `group-024047-bdfb71ad9009`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-examples/webrtc/android/app/src/main/java/org/freedesktop/gstreamer/WebRTC.java`

**Purpose**
- Java-side Android wrapper for a native GStreamer WebRTC object.
- Exposes a minimal lifecycle and call-control API (`init`, constructor, `close`, surface/signaling/call setup, start/end call) backed by JNI.

**Important symbols / configuration**
- `public static void init(Context context)`: one-time class setup; loads native libs and initializes GStreamer.
  - `System.loadLibrary("gstreamer_android")`
  - `GStreamer.init(context)`
  - `System.loadLibrary("gstwebrtc")`
  - `nativeClassInit()`
- `private long native_webrtc`: native handle slot managed on JNI side.
- Lifecycle JNI:
  - `nativeNew()` called by constructor.
  - `nativeFree()` called by `close()` (`Closeable` contract).
- Media/render setup:
  - `setSurface(Surface)` stores Java field and forwards to `nativeSetSurface`.
- Signaling/session setup:
  - `setSignallingServer(String)` -> `nativeSetSignallingServer`
  - `setCallID(String)` -> `nativeSetCallID`
- Call control:
  - `callOtherParty()` -> `nativeCallOtherParty()`
  - `endCall()` -> `nativeEndCall()`

**Dependencies**
- Android framework: `android.content.Context`, `android.view.Surface`.
- GStreamer Java binding: `org.freedesktop.gstreamer.GStreamer`.
- Native shared libraries: `gstreamer_android`, `gstwebrtc`.
- JNI implementations for all `native*` methods (not shown in this file).

**Integration role**
- Acts as the Java API boundary used by Android UI/app code.
- Bridges app-provided runtime state (surface, signaling server, call ID) into native GStreamer WebRTC pipeline/control logic.
- Keeps a mirrored Java-side copy of state (`surface`, `signallingServer`, `callID`) for getters and local access.

**Risks / caveats**
- No explicit thread-safety; concurrent calls from UI/background threads could race with native state.
- `close()` is manual; no guard against double-close or use-after-close in Java layer.
- No null/format validation for signaling server or call ID before JNI calls.
- Library load/init ordering is critical; using constructor before `init()` likely fails at runtime.
- Java cached fields can diverge from true native state if JNI rejects/overrides values.

**Study notes**
- Confirm JNI side semantics for `native_webrtc` ownership, idempotency of `nativeFree`, and error handling behavior.
- Check where `init(Context)` is invoked in app lifecycle and whether it is guaranteed once-per-process.
- Review native implementations for expected call sequence (`set*` before `callOtherParty`) and required thread affinity.


