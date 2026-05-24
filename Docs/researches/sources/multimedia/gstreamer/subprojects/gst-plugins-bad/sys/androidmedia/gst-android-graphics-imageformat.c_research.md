# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/androidmedia/gst-android-graphics-imageformat.c

Source group: `group-024525-2c0695c4c34f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/androidmedia/gst-android-graphics-imageformat.c`
- **Purpose:** JNI bridge for `android.graphics.ImageFormat`; caches format constants and exposes `getBitsPerPixel()` to native GStreamer code.
- **Important symbols/config:** global exported ints (`ImageFormat_JPEG`, `ImageFormat_NV21`, etc.); init/deinit pair `gst_android_graphics_imageformat_init/deinit`; wrapper `gst_ag_imageformat_get_bits_per_pixel`.
- **Dependencies:** `gstjniutils.h` JNI helper layer, GLib/GStreamer logging (`GST_ERROR`), Android framework class `android/graphics/ImageFormat`.
- **Integration role:** provides canonical Android pixel-format IDs to other androidmedia components (notably camera parameter handling).
- **Risks:** init failure leaves globals unset; `gst_ag_imageformat_get_bits_per_pixel` assumes class/method init already succeeded; no thread-safety guards around init/deinit sequencing.
- **Study notes:** simple “cache static Java constants into C globals” pattern; good reference for minimal JNI class bootstrap in this subsystem.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/androidmedia/gst-android-graphics-imageformat.h`
- **Purpose:** public API for image-format bridge.
- **Important symbols/config:** `extern gint ImageFormat_*` constants; init/deinit declarations; `gst_ag_imageformat_get_bits_per_pixel`.
- **Dependencies:** GStreamer core headers only (`gst/gst.h`).
- **Integration role:** shared header for camera/surface code that needs Android image format constants from native side.
- **Risks:** exposed globals are mutable `gint`; callers can accidentally overwrite them.
- **Study notes:** lifecycle contract is implicit: consumers should treat constants as valid only after module init.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/androidmedia/gst-android-hardware-camera.c`
- **Purpose:** large JNI wrapper around legacy `android.hardware.Camera` and nested `Camera.Parameters`, with callback plumbing back into native.
- **Important symbols/config:**  
  - Class/method caches: `android_hardware_camera`, `android_hardware_camera_parameters`, `android_hardware_camera_size`, `android_hardware_camera_camerainfo`.  
  - Native callback registration via `GstAhcCallback` and `RegisterNatives` (`gst_ah_camera_on_preview_frame`, `...on_error`, `...on_auto_focus`).  
  - Exported parameter string constants (`Parameters_*`) and camera-facing constants (`CameraInfo_CAMERA_FACING_*`).  
  - Broad getter/setter API for camera state and parameter capabilities.
- **Dependencies:** JNI + `gstjniutils`, GLib slices/lists, GStreamer logging, app-side Java class `org.freedesktop.gstreamer.androidmedia.GstAhcCallback`, surface texture JNI wrapper.
- **Integration role:** core compatibility layer letting GStreamer androidmedia elements use Camera1 API with native callbacks and parameter negotiation.
- **Risks (notable code-level):**  
  - `stopSmoothZoom` method ID is never initialized; `stopPreview` is assigned twice. `gst_ah_camera_stop_smooth_zoom()` may call an unset method ID.  
  - `gst_ahc_parameters_get_preview_fps_range()` checks `if (!fps)` right after `NewIntArray`; should check `range`, so function can fail incorrectly.  
  - `gst_ahc_parameters_unflatten()` local-unrefs `self->object` instead of `v_str` (likely wrong ref handling).  
  - Callback pointer-to-`jlong` casting via pointer aliasing (`*((jlong *)&cb)`) is fragile; sensor code uses safer `UNION_CAST`.  
  - Supported-* list builders append mapped values even if mapping returns `NULL`; downstream code must handle null entries.
- **Study notes:** this file is the main behavior surface for camera tuning/capability discovery; audit all JNI ref ownership and optional vendor field handling before modifying.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/androidmedia/gst-android-hardware-camera.h`
- **Purpose:** public native API/types for Camera1 bridge.
- **Important symbols/config:** opaque wrappers (`GstAHCamera`, `GstAHCParameters`), callback typedefs, full parameter get/set function matrix, `Parameters_*` exported strings.
- **Dependencies:** JNI headers, GStreamer, image-format header, surface-texture JNI header.
- **Integration role:** contract used by higher-level androidmedia elements to open cameras, set preview pipeline, and negotiate camera parameters.
- **Risks:** API exposes many borrowed/static string pointers and raw `GList` payload conventions; misuse can cause lifetime or type errors.
- **Study notes:** comments document vendor/non-standard modes (Qualcomm extras, HDR API-level caveat), which explain optional-field handling in `.c`.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/androidmedia/gst-android-hardware-sensor.c`
- **Purpose:** JNI bridge for Android sensor manager/listener flow, including native callbacks and sensor-event extraction.
- **Important symbols/config:**  
  - Dynamic lookup of `gst_android_get_application_context` via `g_module_symbol`.  
  - JNI caches for `Context`, `SensorEvent`, `SensorManager`, and callback class `GstAhsCallback`.  
  - `sensor_sizes` hash table mapping sensor type enum -> native struct size.  
  - Native callbacks `gst_ah_sensor_on_sensor_changed` / `...on_accuracy_changed`.
- **Dependencies:** GLib (`GHashTable`, `GModule`), JNI helper layer, GStreamer logging, app-side Java callback class.
- **Integration role:** feeds Android sensor events into GStreamer components using registered listeners and native callback trampolines.
- **Risks:**  
  - `gst_ah_sensor_get_sensor_data_size()` dereferences hash lookup result without null-check; unknown sensor type can crash.  
  - `gst_ah_sensor_get_manager()` doesn’t local-unref intermediate context/object locals in this code path (possible local-ref pressure depending on helper behavior).  
  - Heavy runtime assertions that Android constant values match hardcoded enums can fail on API drift/device variance.
- **Study notes:** good example of defensive API parity checks; callback pointer casting uses `UNION_CAST`, safer than camera file’s aliasing approach.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/androidmedia/gst-android-hardware-sensor.h`
- **Purpose:** public API/types for sensor bridge.
- **Important symbols/config:** sensor/listener/event structs; callback typedefs; hardcoded `AHS_SENSOR_DELAY_*` and `AHS_SENSOR_TYPE_*` enums; event population/free helpers.
- **Dependencies:** JNI, GStreamer, local `gstsensors.h`.
- **Integration role:** defines native-facing sensor contract used by sensor source elements and parser code.
- **Risks:** enum values are hardcoded and must stay aligned with Android constants; API expects callers to manage listener registration lifecycle carefully.
- **Study notes:** header explicitly documents rationale for runtime constant verification and non-use of Android event timestamp (known reliability concern).

