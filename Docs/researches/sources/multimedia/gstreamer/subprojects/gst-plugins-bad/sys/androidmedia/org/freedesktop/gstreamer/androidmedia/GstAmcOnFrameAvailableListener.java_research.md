# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/androidmedia/org/freedesktop/gstreamer/androidmedia/GstAmcOnFrameAvailableListener.java

Source group: `group-024530-accedaeadb8d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `GstAhcCallback.java`
**Purpose**  
JNI bridge class that adapts legacy Android `Camera` callbacks (`PreviewCallback`, `ErrorCallback`, `AutoFocusCallback`) into native GStreamer-side handlers.

**Important symbols/configuration**  
- `mCallback`, `mUserData` (`long`): opaque native-side handles/user context passed back on each callback.
- Native entrypoints:
  - `gst_ah_camera_on_preview_frame(byte[], Camera, long, long)`
  - `gst_ah_camera_on_error(int, Camera, long, long)`
  - `gst_ah_camera_on_auto_focus(boolean, Camera, long, long)`
- Constructor stores callback/user-data pointers once; callback methods forward immediately.

**Dependencies**  
- Android API: `android.hardware.Camera` (old Camera1 API).
- Native library must export the declared JNI methods with matching signatures.

**Integration role**  
Sits at Java/native boundary for camera capture in `gst-plugins-bad` Android media path. Java receives platform events, native side likely injects frames/events into GStreamer elements/pipeline state.

**Risks**  
- Uses deprecated `Camera` API (platform compatibility/behavior drift risk on newer Android).
- Raw `long` pointer-like state has lifecycle/thread-safety hazards if native object is freed while callbacks still arrive.
- High-frequency `onPreviewFrame` can create JNI overhead and GC pressure if buffer strategy is not controlled native-side.

**Study notes**  
- Verify where `mCallback`/`mUserData` originate and when invalidated.
- Inspect native implementations for buffer ownership, thread handoff, and teardown ordering.
- Check whether callback unregistration is guaranteed before native context destruction.

---

## `GstAhsCallback.java`
**Purpose**  
JNI bridge for Android sensor events, forwarding `SensorEventListener` callbacks to native GStreamer Android sensor handlers.

**Important symbols/configuration**  
- `mSensorCallback`, `mAccuracyCallback`, `mUserData` (`long`): opaque native callback/context handles.
- Native entrypoints:
  - `gst_ah_sensor_on_sensor_changed(SensorEvent, long, long)`
  - `gst_ah_sensor_on_accuracy_changed(Sensor, int, long, long)`
- Constructor separates sensor-data vs accuracy callback handles.

**Dependencies**  
- Android sensor APIs: `Sensor`, `SensorEvent`, `SensorEventListener`.
- JNI native symbols must be present and correctly mapped.

**Integration role**  
Provides Java-to-native event relay for sensor-driven features in Android media/plugin stack (e.g., motion/orientation-informed behavior in pipelines or device integration logic).

**Risks**  
- Same opaque-handle lifecycle risks as other bridge classes.
- Sensor callbacks can be frequent; JNI crossing can become hot-path overhead.
- No local validation/null checks; assumes registration and native state are always valid.

**Study notes**  
- Track registration/unregistration flow to confirm listener removal before native teardown.
- Review native-side throttling/filtering strategy for high-rate sensors.
- Confirm thread assumptions (callbacks may arrive on looper thread tied to sensor manager registration context).

---

## `GstAmcOnFrameAvailableListener.java`
**Purpose**  
Listener wrapper for `SurfaceTexture.OnFrameAvailableListener` that forwards frame-available notifications to native code using a mutable native context handle.

**Important symbols/configuration**  
- `private long context`: native context pointer/handle.
- Synchronized methods:
  - `onFrameAvailable(SurfaceTexture)` → `native_onFrameAvailable(context, surfaceTexture)`
  - `getContext()`, `setContext(long)`
- Native method: `native_onFrameAvailable(long, SurfaceTexture)`.

**Dependencies**  
- Android graphics: `SurfaceTexture` and `OnFrameAvailableListener`.
- JNI binding for `native_onFrameAvailable`.

**Integration role**  
Bridges decoded/produced texture-frame availability (likely MediaCodec/SurfaceTexture path) into native GStreamer processing, probably to trigger texture update/sample extraction downstream.

**Risks**  
- If `context` is `0` or stale, callback may hit invalid native state.
- Synchronization protects `context` access but does not by itself solve native object lifetime races across threads.
- Callback frequency can be high; native handling latency may impact rendering/throughput.

**Study notes**  
- Identify where `setContext` is called and whether `context` is cleared before listener detachment.
- Verify native side guards `context == 0` and handles teardown safely.
- Check if callback thread affinity aligns with GL/SurfaceTexture consumption requirements.

