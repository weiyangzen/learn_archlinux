# Research: sources/multimedia/gstreamer/subprojects/gst-examples/webrtc/android/app/src/main/AndroidManifest.xml

Source group: `group-024046-8d1ed77167b6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-examples/webrtc/android/app/src/main/AndroidManifest.xml`

### Purpose
Defines the Android app’s runtime contract for the GStreamer WebRTC example: required permissions, device capabilities, and the launchable activity entrypoint.

### Important symbols / configuration
- `<uses-permission>`:
  - `android.permission.INTERNET`: required for signaling/media transport.
  - `android.permission.WAKE_LOCK`: allows keeping device awake during calls/streaming.
  - `android.permission.RECORD_AUDIO`: microphone capture.
  - `android.permission.CAMERA`: camera capture.
- `<uses-feature android:name="android.hardware.camera" android:required="false" />`:
  - Declares camera support as optional, so app can install on devices without camera.
- `<uses-feature android:glEsVersion="0x00020000"/>`:
  - Requires OpenGL ES 2.0 compatibility (likely needed for rendering pipeline).
- `<application android:label="@string/app_name">`:
  - App label sourced from resources.
- `<activity android:name=".WebRTC" android:exported="true">`:
  - Main activity class is `WebRTC` in app package.
  - `exported="true"` required for launcher activity on modern Android.
- `<intent-filter>`:
  - `MAIN` + `LAUNCHER` makes it launcher entrypoint.
  - `DEFAULT`/`BROWSABLE` broadens intent handling category set.

### Dependencies
- Android framework manifest schema.
- Resource dependency on `@string/app_name`.
- Java/Kotlin class dependency on activity `.WebRTC`.
- Runtime behavior depends on platform permission model (runtime prompts for camera/mic on newer Android).

### Integration role
Acts as the binding layer between Android OS and the WebRTC example app code:
- Enables media/network capabilities needed by GStreamer/WebRTC pipeline.
- Declares activity used to bootstrap UI/session logic.
- Controls install-time device compatibility (camera optional, GLES2 required).

### Risks / caveats
- `BROWSABLE` on launcher activity may unintentionally widen external invocation surface if deep-link handling is not hardened.
- Permissions are declared, but runtime-request flow must exist in app code; otherwise capture features fail at runtime.
- GLES2 requirement can exclude very old/limited devices.
- `WAKE_LOCK` usage should be scoped to active call states to avoid battery drain.

### Study notes
- Verify `.WebRTC` activity implementation for:
  - runtime permission requests/results,
  - intent validation/sanitization (especially if browsable launch paths exist),
  - wake-lock acquisition/release lifecycle.
- Check whether `BROWSABLE` is truly needed for this sample; if not, removing it reduces exposure.
- Cross-check manifest with Gradle `applicationId` and package structure to ensure activity resolution is correct.

