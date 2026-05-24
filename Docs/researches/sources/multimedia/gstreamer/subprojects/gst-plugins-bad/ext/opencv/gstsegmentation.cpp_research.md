# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/opencv/gstsegmentation.cpp

Source group: `group-024300-0d9f435b0ab6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/opencv/gstdewarp.cpp`
- **Purpose:** `dewarp` element that remaps fisheye RGBA frames into panorama/double/quad layouts.
- **Important symbols/config:** properties for center/radii/remap correction, `display-mode`, `interpolation-method`; `gst_dewarp_update_map()` builds `map_x/map_y`; `gst_dewarp_calculate_dimensions()` drives caps geometry.
- **Dependencies:** `GstOpencvVideoFilter`, `GstBaseTransform` caps negotiation, OpenCV `cv::remap`, `vconcat/hconcat`.
- **Integration role:** registered as `dewarp`; expects/produces `video/x-raw,format=RGBA`; property changes can trigger `gst_base_transform_reconfigure_src()`.
- **Risks:** map rebuild and remap run under object lock (latency contention); heavy per-frame copy/concat in non-panorama modes; behavior assumes fisheye donut geometry tied mostly to input width.
- **Study notes:** passthrough dimension behavior is controlled by `outer-radius <= inner-radius`; frame is dropped when runtime frame sizes no longer match negotiated caps.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/opencv/gstdewarp.h`
- **Purpose:** type/ABI definition for `GstDewarp`.
- **Important symbols/config:** display/interpolation enums; runtime state (`map_x/map_y`, geometry, remap parameters, `need_map_update`).
- **Dependencies:** `gstopencvvideofilter.h`, OpenCV `imgproc`.
- **Integration role:** shared contract between class init/property code and transform path.
- **Risks:** state is mutable across stream and property thread; correctness depends on lock discipline in `.cpp`.
- **Study notes:** `display_mode`/`interpolation_mode` stored as `gint`, so enum value validation relies on GObject property system.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/opencv/gstdisparity.cpp`
- **Purpose:** `disparity` element computing stereo depth/disparity from left/right RGB streams.
- **Important symbols/config:** two sink pads (`sink_left`,`sink_right`), method enum (`sbm`,`sgbm`), `initialise_disparity()`, `run_sbm_iteration()`, `run_sgbm_iteration()`.
- **Dependencies:** raw `GstElement` pad-chain model, `GMutex/GCond` synchronization, OpenCV `StereoBM`/`StereoSGBM`.
- **Integration role:** aggregates two synchronized inputs into one output pushed from right chain.
- **Risks:** buffer-map lifecycle is fragile (left/right mapping/unmapping logic is error-prone); wait logic uses single `if` instead of loop around condition; state-change flushing code duplicated pre/post parent call.
- **Study notes:** caps are effectively fixed after first negotiation and mismatched later caps are rejected.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/opencv/gstdisparity.h`
- **Purpose:** struct definition for dual-input disparity element.
- **Important symbols/config:** pads, caps cache, mutex/cond, left buffer staging, OpenCV working mats, `StereoBM`/`StereoSGBM` handles.
- **Dependencies:** `gst/video/video.h`, OpenCV `core` + `calib3d`.
- **Integration role:** data container used by pad handlers and algorithm routines.
- **Risks:** manual ownership for staged buffer and mat-backed buffer pointers is delicate.
- **Study notes:** `display` field exists but is unused in shown implementation.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/opencv/gstedgedetect.cpp`
- **Purpose:** `edgedetect` element applying Canny edge detection on RGB frames.
- **Important symbols/config:** properties `threshold1`, `threshold2`, `aperture`, `mask`; `gst_edge_detect_transform()` does gray conversion + Canny + optional masking.
- **Dependencies:** `GstOpencvVideoFilter`, OpenCV `cvtColor` and `Canny`.
- **Integration role:** simple single-stream filter; allocates gray/edge mats on caps set.
- **Risks:** aperture property range allows non-odd values (OpenCV expects odd 3/5/7); no explicit runtime validation beyond property bounds.
- **Study notes:** `mask=true` keeps original color only where edges exist; `mask=false` outputs edge map converted to RGB.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/opencv/gstedgedetect.h`
- **Purpose:** type and state definition for edge-detect filter.
- **Important symbols/config:** thresholds/aperture/mask plus `cvEdge`/`cvGray`.
- **Dependencies:** `gstopencvvideofilter.h`, OpenCV core.
- **Integration role:** backing storage for transform path.
- **Risks:** minimal; correctness mostly in `.cpp`.
- **Study notes:** inherits OpenCV video filter base for non-in-place operation.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/opencv/gstfaceblur.cpp`
- **Purpose:** `faceblur` element that detects faces and blurs detected ROIs in-place.
- **Important symbols/config:** profile path property (`haarcascade_frontalface_default.xml` default), detection tuning (`scale-factor`, `min-neighbors`, `flags`, min size).
- **Dependencies:** OpenCV `CascadeClassifier`, `detectMultiScale`, blur ops; GStreamer OpenCV base filter.
- **Integration role:** privacy/anonymization filter in RGB pipelines.
- **Risks:** depends on external cascade file availability; heavy CPU on full-resolution streams; dual blur (`blur` + `GaussianBlur`) increases cost.
- **Study notes:** missing/invalid profile only warns and passes frames unchanged (no hard failure).

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/opencv/gstfaceblur.h`
- **Purpose:** state definition for `faceblur`.
- **Important symbols/config:** profile/config fields, grayscale scratch mat, `CascadeClassifier*`.
- **Dependencies:** OpenCV core/objdetect, `gstopencvvideofilter`.
- **Integration role:** shared mutable state for property updates and transform.
- **Risks:** raw pointer ownership for classifier requires strict finalize/path handling.
- **Study notes:** `sent_profile_load_failed_msg` throttles repeated warning spam.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/opencv/gstfacedetect.cpp`
- **Purpose:** `facedetect` element detecting faces (and optional nose/mouth/eyes), annotating frame, emitting metadata/messages.
- **Important symbols/config:** multiple cascade profile properties; `updates` policy enum; `min-stddev` gate; `gst_face_detect_transform_ip()` and `gst_face_detect_message_new()`.
- **Dependencies:** OpenCV `CascadeClassifier`; GStreamer bus messages + `GstVideoRegionOfInterestMeta`.
- **Integration role:** detection source for downstream consumers (e.g., ROI-aware filters like `grabcut`) and app-level bus monitoring.
- **Risks:** multi-cascade per-face refinement is expensive; cascade files may be absent; message volume can be high with `every_frame`.
- **Study notes:** update policy is explicit (`every_frame`, `on_change`, `on_face`, `none`); always attaches ROI metadata per detected face.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/opencv/gstfacedetect.h`
- **Purpose:** struct/enum definitions for face detector plugin API.
- **Important symbols/config:** `GstFaceDetectUpdates` enum; cascade profile strings; detection thresholds; classifier pointers.
- **Dependencies:** GStreamer OpenCV base + OpenCV objdetect.
- **Integration role:** ABI for property and transform code.
- **Risks:** raw classifier pointers and mutable profile strings require careful lifetime management.
- **Study notes:** `face_detected` state supports `on_change` message throttling.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/opencv/gstgrabcut.cpp`
- **Purpose:** `grabcut` element performing FG/BG segmentation from RGBA alpha seeds or upstream face ROI metadata.
- **Important symbols/config:** properties `test-mode` and `scale`; `compose_matrix_from_image()` clamps alpha labels into GrabCut classes; `run_grabcut_iteration*()`.
- **Dependencies:** OpenCV `grabCut`, GStreamer ROI meta (`gst_buffer_get_video_region_of_interest_meta`), RGBA channel split/merge.
- **Integration role:** segmentation stage that can consume `facedetect` ROI and emit alpha mask result.
- **Risks:** rectangle seeds may go out of bounds if scaled ROI not clamped; code path has suspicious model usage in mask-init helper; behavior sensitive to alpha conventions.
- **Study notes:** normal mode preserves RGB and updates alpha mask; `test-mode` also overwrites RGB to visualize foreground.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/opencv/gstgrabcut.h`
- **Purpose:** state definition for grabcut filter.
- **Important symbols/config:** RGBA channel mats, `grabcut_mask`, bg/fg models, `facepos`, `test_mode`, `scale`.
- **Dependencies:** GStreamer video/opencv headers + OpenCV core.
- **Integration role:** shared state between caps setup and in-place transform.
- **Risks:** width/height fields exist and are semantically important for mask logic; must be kept in sync by implementation.
- **Study notes:** designed as in-place RGBA processor.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/opencv/gsthanddetect.cpp`
- **Purpose:** `handdetect` element detecting fist/palm gestures with Haar cascades, posting gesture bus messages, optional overlay.
- **Important symbols/config:** profiles for fist/palm, ROI gate properties (`ROI-X/Y/WIDTH/HEIGHT`), `display`, navigation interface forwarding.
- **Dependencies:** OpenCV cascades, `GstNavigation` interface, GStreamer message posting.
- **Integration role:** gesture event producer for app control/interaction pipelines.
- **Risks:** pointer ownership/tracking for `prev_r`/`best_r` is fragile (manual `new/delete` and temporary-object assignment patterns); cascade assets are external and often missing.
- **Study notes:** ROI gate controls whether detected gestures emit messages; defaults `(0,0,0,0)` mean “emit everywhere”.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/opencv/gsthanddetect.h`
- **Purpose:** type/state for hand gesture detector.
- **Important symbols/config:** ROI settings, cascade pointers, tracking pointers (`prev_r`, `best_r`), gray buffer.
- **Dependencies:** OpenCV core/objdetect + `gstopencvvideofilter`.
- **Integration role:** backing state for detection and message logic.
- **Risks:** raw pointer lifecycle and initialization order are critical.
- **Study notes:** no explicit per-frame history container beyond two rect pointers.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/opencv/gstmotioncells.cpp`
- **Purpose:** `motioncells` element performing grid-based motion detection, overlays, and rich bus-event reporting.
- **Important symbols/config:** extensive properties (`gridx/y`, `sensitivity`, `threshold`, masks, cell lists, color, datafile, gap/postnomotion/minimum frames, alpha usage, thickness); transform delegates core compute to `perform_detection_motion_cells()`.
- **Dependencies:** `motioncells_wrapper.h` external C API, `GstOpencvVideoFilter`, caps event parsing for width/height/fps.
- **Integration role:** configurable motion analytics stage with optional persistence and application-facing messages (`motion`, `motion_finished`, `no_motion`, error codes).
- **Risks:** large mutable state surface + manual parsing/allocation increases bug risk; property string parsing may fail silently; timing/state transitions are complex.
- **Study notes:** delayed mask coordinate fix-up is handled once caps are known; lock is used heavily to snapshot config before processing.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/opencv/gstmotioncells.h`
- **Purpose:** declaration of motioncells runtime state and property-backed fields.
- **Important symbols/config:** grid/mask/cell config arrays, timestamps, message control flags, wrapper instance id, delayed-mask marker.
- **Dependencies:** OpenCV base filter + `motioncells_wrapper.h`.
- **Integration role:** central state bag for event handling and detection routine.
- **Risks:** many heap pointers (`motionmaskcoords`, `motioncellsidx`, filenames) require strict cleanup discipline.
- **Study notes:** header documents why delayed mask application exists (caps not known at property-set time).

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/opencv/gstopencv.cpp`
- **Purpose:** plugin entrypoint registering all OpenCV-based elements.
- **Important symbols/config:** `plugin_init()` with `GST_ELEMENT_REGISTER(...)` calls; `GST_PLUGIN_DEFINE(...)`.
- **Dependencies:** all element headers in this submodule.
- **Integration role:** single registry hub that exposes `opencv` plugin to GStreamer.
- **Risks:** registration result aggregation uses `ret |= ...` from initial `FALSE` (success means at least one element registered, not necessarily all).
- **Study notes:** this file defines element availability, not algorithm logic.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/opencv/gstretinex.cpp`
- **Purpose:** `retinex` element for color enhancement via basic or multiscale Retinex.
- **Important symbols/config:** properties `method`, `scales`, `sigma`, `gain`, `offset`; methods implemented in `gst_retinex_transform_ip()`.
- **Dependencies:** OpenCV `log`, `GaussianBlur`, matrix arithmetic; GStreamer OpenCV in-place filter.
- **Integration role:** enhancement filter for low-contrast/illumination-variant RGB streams.
- **Risks:** direct `log()` on pixel values can be unstable near zero; per-frame Gaussian passes are expensive; multiscale parameterization is simplistic.
- **Study notes:** output is restored by linear scaling (`gain`,`offset`) after log-domain processing.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/opencv/gstretinex.h`
- **Purpose:** data structure and type macros for retinex filter.
- **Important symbols/config:** selected method/scales, dynamic `weights/sigmas`, working mats `cvA..cvD`.
- **Dependencies:** OpenCV core, GStreamer OpenCV base.
- **Integration role:** supports runtime method switching and scratch-space reuse.
- **Risks:** dynamic arrays must be reallocated/freed correctly when scales change.
- **Study notes:** `current_scales` tracks allocation state to avoid reallocating every frame.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/opencv/gstsegmentation.cpp`
- **Purpose:** `segmentation` element producing FG/BG mask in alpha channel using one of: codebook, MOG, or MOG2.
- **Important symbols/config:** properties `method`, `test-mode`, `learning-rate`; codebook helpers (`update_codebook`, `clear_stale_entries`, `background_diff`, `find_connected_components`); MOG wrappers.
- **Dependencies:** OpenCV video/bgsegm modules; GStreamer OpenCV RGBA in-place transform.
- **Integration role:** foreground extraction stage for compositing/analytics, with optional debug visualization.
- **Risks:** codebook path is CPU/memory heavy and uses custom dynamic structures; `learning-rate` permits `0` at property level but is used in reciprocal computation; long-running memory hygiene depends on codebook entry cleanup.
- **Study notes:** non-test mode preserves RGB and still writes FG mask to alpha; MOG/MOG2 paths are much simpler than codebook path.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/opencv/gstsegmentation.h`
- **Purpose:** declarations for segmentation element and codebook data model.
- **Important symbols/config:** `code_element`, `codeBook`, per-method state (`TcodeBook`, `mog`, `mog2`), `learning_rate`.
- **Dependencies:** OpenCV `video`, `bgsegm`, `core`; GStreamer OpenCV base.
- **Integration role:** shared ABI for algorithm implementations in `.cpp`.
- **Risks:** mixed ownership model (OpenCV smart pointers + manual codebook heap allocations) increases cleanup complexity.
- **Study notes:** `cvFG` is explicitly documented as the alpha-channel mask source.

