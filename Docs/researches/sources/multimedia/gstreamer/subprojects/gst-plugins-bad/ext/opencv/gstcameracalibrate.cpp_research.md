# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/opencv/gstcameracalibrate.cpp

Source group: `group-024299-54604edaa855`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/opencv/MotionCells.cpp`
- **Purpose:** Implements grid-based motion detection over video frames, optional on-frame overlays, and optional binary motion log file output.
- **Important symbols/config:** `performDetectionMotionCells()`, `calculateMotionPercentInCell()`, `calculateMotionPercentInMotionCells()`, `initDataFile()`, `saveMotionCells()`, `m_sensitivity = 1 - p_sensitivity`, frame-drop cadence derived from framerate (`sumframecnt`), alpha blending via `m_alpha/m_beta`.
- **Dependencies:** OpenCV (`pyrDown`, `cvtColor`, `absdiff`, `adaptiveThreshold`, `dilate/erode`, drawing ops), GLib endian macros (`GINT32_TO_BE`, etc.), C stdio for datafile I/O.
- **Integration role:** Core algorithm backend likely called by an OpenCV/GStreamer element; returns motion-cell index string, overlays highlights, and persists compact bitfield records.
- **Risks:** Manual memory management (`new[]/delete[]`, repeated reallocs), possible string-buffer fragility (`m_motioncellsidxcstr` sizing), timestamp narrowing (`gint64` to `gint32` in `MotionCellData.timestamp`), expensive pixel-by-pixel scans, minimal bounds validation for mask cell indices.
- **Study notes:** Motion is detected on downsampled grayscale diff image, then mapped back to full-res rectangles by `*2`; masking supports both coordinate rectangles and cell indices.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/opencv/MotionCells.h`
- **Purpose:** Declares `MotionCells` class, motion-data file structs, mask/color/index helper structs, and inline helpers.
- **Important symbols/config:** `MC_HEADER/MC_TYPE/MC_VERSION`, `MotionCellHeader`, `MotionCellData`, `Cell`, `MotionCellsIdx`, getters for error/reporting state, `setMotionCells()` allocator.
- **Dependencies:** OpenCV core types (`cv::Mat`, `cv::Rect`, `cv::Point`), GLib integer types, STL `vector`.
- **Integration role:** API surface for external caller to feed frames and retrieve current detected cell list string/state.
- **Risks:** `using namespace std;` in header, raw pointer ownership (`Cell**`, `char*`, `FILE*`) increases leak/UAF risk, `getIsNonZero()` is O(W*H) per call.
- **Study notes:** Class mixes algorithm state, rendering, and file persistence in one object; refactor opportunities exist for separation of concerns.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/opencv/cameraevent.cpp`
- **Purpose:** Defines custom GStreamer event creation/parsing for camera calibration settings propagation.
- **Important symbols/config:** Event name `GST_CAMERA_EVENT_CALIBRATED_NAME`, field key `"undistort-settings"`, functions `gst_camera_event_new_calibrated()` and `gst_camera_event_parse_calibrated()`.
- **Dependencies:** GStreamer core event/structure APIs, GLib string duplication.
- **Integration role:** Messaging bridge between `cameracalibrate` and `cameraundistort` elements (both upstream and downstream).
- **Risks:** Caller must free parsed `settings`; no schema/versioning beyond event name + field.
- **Study notes:** Uses `GST_EVENT_CUSTOM_BOTH` so same event kind can traverse both directions.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/opencv/cameraevent.hpp`
- **Purpose:** Public declaration of calibration event API and event-name constant.
- **Important symbols/config:** `GST_CAMERA_EVENT_CALIBRATED_NAME`, two API functions.
- **Dependencies:** `<gst/gst.h>`.
- **Integration role:** Shared contract header for calibration producer/consumer elements.
- **Risks:** Minimal typing around payload (opaque string), so malformed payloads are only caught at parse time.
- **Study notes:** Small stable interface; useful anchor when tracing event flow in pipeline code.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/opencv/camerautils.cpp`
- **Purpose:** Serializes/deserializes OpenCV camera matrix/distortion coeffs to/from a string.
- **Important symbols/config:** `camera_serialize_undistort_settings()`, `camera_deserialize_undistort_settings()`, OpenCV `FileStorage` in-memory XML mode.
- **Dependencies:** OpenCV core I/O (`FileStorage`), GLib string allocation.
- **Integration role:** Persistence/transport format used by properties and custom events.
- **Risks:** Deserializer always returns `TRUE` without validating parse success/content presence.
- **Study notes:** Uses opaque text payload; interoperability depends on OpenCV `FileStorage` format stability.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/opencv/camerautils.hpp`
- **Purpose:** Declarations for serialization helpers.
- **Important symbols/config:** Function signatures using `cv::Mat&` and `gchar*`.
- **Dependencies:** GStreamer/GLib headers and OpenCV core.
- **Integration role:** Shared utility API between calibration and undistort elements.
- **Risks:** Ownership contract is implicit (`g_strdup` output must be freed by caller).
- **Study notes:** Keep in sync with any future payload schema/versioning changes.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/opencv/fist.xml`
- **Purpose:** OpenCV Haar cascade classifier data file (`A_gest`) for fist/gesture detection.
- **Important symbols/config:** 24x24 window, staged boosted trees (`<stages>`, `<trees>`, thresholds/rect features).
- **Dependencies:** OpenCV cascade loader/runtime (likely elsewhere in plugin set).
- **Integration role:** Static model asset consumed by a detector element/classifier.
- **Risks:** Legacy Haar model quality/false-positive behavior, opaque training provenance, expensive CPU on high-resolution scans.
- **Study notes:** Not executable code; treat as model artifact with compatibility tied to OpenCV cascade XML parser.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/opencv/gstcameracalibrate.cpp`
- **Purpose:** GStreamer OpenCV filter element `cameracalibrate` that samples pattern points and computes camera intrinsics/distortion.
- **Important symbols/config:** Properties for pattern/board/square size/fisheye/frame-count/delay/show-corners; modes `DETECTION/CAPTURING/CALIBRATED`; event emission with serialized settings; calibration path via `cv::calibrateCamera` or `cv::fisheye::calibrate`.
- **Dependencies:** GStreamer base/opencv filter framework, OpenCV calib3d/imgproc, local `camerautils` + `cameraevent`.
- **Integration role:** Producer of calibration settings for itself (`settings` property) and peer `cameraundistort` elements through custom events.
- **Risks:** CPU-heavy synchronous pattern detection in streaming thread, state transitions partially TODO, property typo (`zero-tangent-distorsion`), potential color-space assumptions around corner refinement.
- **Study notes:** Timing gate uses `clock()` and `delay`; captures only after delay intervals until `nrFrames` reached, then posts upstream and downstream events.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/opencv/gstcameracalibrate.h`
- **Purpose:** Type and state definition for `GstCameraCalibrate`.
- **Important symbols/config:** `_GstCameraCalibrationPattern` enum; settings fields (`boardSize`, flags, fisheye toggle), runtime state (`mode`, `imagePoints`, matrices, `settings` string).
- **Dependencies:** GStreamer OpenCV video filter base, OpenCV core, STL vector.
- **Integration role:** Shared object layout for class/property handlers and frame processing code.
- **Risks:** Contains commented/unused intent fields (`showUndistorsed` typo likely stale), mutable state all on element instance (threading sensitivity if accessed from multiple contexts).
- **Study notes:** Good map for which properties directly influence calibration flags and capture behavior.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/opencv/gstcameraundistort.cpp`
- **Purpose:** GStreamer OpenCV filter `cameraundistort` that applies remap-based lens undistortion from supplied calibration settings.
- **Important symbols/config:** Properties `undistort`, `alpha`, `crop`, `settings`; `settingsChanged` trigger; event handlers on sink/src for calibrated events; map computation via `getOptimalNewCameraMatrix` + `initUndistortRectifyMap`.
- **Dependencies:** GStreamer transform/event APIs, OpenCV imgproc/calib3d, local utils/events.
- **Integration role:** Consumer of calibration settings from property or runtime events; performs correction in frame transform.
- **Risks:** Thread-safety concern is explicitly noted for `settingsChanged`; `crop` is unimplemented (draws ROI only), deserialization lacks strict validation.
- **Study notes:** Supports dynamic recalibration mid-stream by listening both upstream/downstream event paths.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/opencv/gstcameraundistort.h`
- **Purpose:** Type/state definition for `GstCameraUndistort`.
- **Important symbols/config:** User controls (`showUndistorted`, `alpha`, `crop`, `settings`), cached calibration matrices and remap maps, runtime flags (`doUndistort`, `settingsChanged`).
- **Dependencies:** GStreamer OpenCV filter base, OpenCV core.
- **Integration role:** Declares persistent state used by caps setup, event handling, and transform code.
- **Risks:** Mutable shared state around `settings`/maps requires careful sequencing with streaming thread.
- **Study notes:** ROI/map members show design intent for efficient per-frame `remap` after one-time recomputation.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/opencv/gstcvdilate.cpp`
- **Purpose:** Concrete `cvdilate` element implementation.
- **Important symbols/config:** In-place transform callback calls `cv::dilate(..., iterations)` from base class state.
- **Dependencies:** `gstcvdilateerode` base class, OpenCV imgproc.
- **Integration role:** Simple morphological effect filter in plugin suite.
- **Risks:** No kernel customization beyond default structuring element and iterations.
- **Study notes:** Very thin wrapper; most property/caps logic inherited.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/opencv/gstcvdilate.h`
- **Purpose:** Type declarations/macros for `GstCvDilate`.
- **Important symbols/config:** Inherits from `GstCvDilateErode`.
- **Dependencies:** GStreamer and local base header.
- **Integration role:** Registration/type plumbing for `cvdilate` element.
- **Risks:** None beyond inherited behavior.
- **Study notes:** Confirms architecture: one shared base for erode/dilate.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/opencv/gstcvdilateerode.cpp`
- **Purpose:** Abstract shared base class for `cvdilate` and `cverode`.
- **Important symbols/config:** Property `iterations` (`DEFAULT_ITERATIONS=1`), common caps templates, in-place processing setup.
- **Dependencies:** GObject type system, GStreamer OpenCV caps helpers.
- **Integration role:** Consolidates duplicated property/caps logic for morphology pair.
- **Risks:** Limited validation (only min bound), abstract type registration complexity if extended incorrectly.
- **Study notes:** Good reuse point for future shared morphology options (custom kernel shape/size).

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/opencv/gstcvdilateerode.h`
- **Purpose:** Abstract base type declaration for dilate/erode filters.
- **Important symbols/config:** Struct includes `gint iterations`.
- **Dependencies:** `gstopencvvideofilter.h`.
- **Integration role:** ABI/API contract for derived morphology elements.
- **Risks:** Minimal.
- **Study notes:** Directly maps property storage used by both child transforms.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/opencv/gstcvequalizehist.cpp`
- **Purpose:** `cvequalizehist` element for grayscale histogram equalization.
- **Important symbols/config:** GRAY8-only pad templates, non-in-place `cv::equalizeHist(img, outimg)`.
- **Dependencies:** OpenCV imgproc, GStreamer static pad templates.
- **Integration role:** Contrast-enhancement stage for grayscale streams.
- **Risks:** Strict caps (GRAY8 only) may require explicit converter elements in pipeline.
- **Study notes:** Clean single-op element; no properties.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/opencv/gstcvequalizehist.h`
- **Purpose:** Type declarations for `GstCvEqualizeHist`.
- **Important symbols/config:** Standard GObject macros and element registration declare.
- **Dependencies:** GStreamer OpenCV base filter header.
- **Integration role:** Header for plugin type registration/use.
- **Risks:** None notable.
- **Study notes:** Stateless element structure reflects simple transform.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/opencv/gstcverode.cpp`
- **Purpose:** Concrete `cverode` element implementation.
- **Important symbols/config:** In-place transform callback runs `cv::erode(..., iterations)`.
- **Dependencies:** `gstcvdilateerode` base, OpenCV imgproc.
- **Integration role:** Morphological erosion stage in plugin catalog.
- **Risks:** Same as `cvdilate`: fixed kernel shape unless source modified.
- **Study notes:** Symmetric counterpart to `cvdilate`.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/opencv/gstcverode.h`
- **Purpose:** Type declarations for `GstCvErode`.
- **Important symbols/config:** Inherits `GstCvDilateErode`.
- **Dependencies:** GStreamer + shared base header.
- **Integration role:** Element identity/plumbing for registration.
- **Risks:** None notable.
- **Study notes:** Minimal wrapper header.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/opencv/gstcvlaplace.cpp`
- **Purpose:** `cvlaplace` element for Laplacian edge extraction and optional masking against original RGB image.
- **Important symbols/config:** Properties `aperture-size`, `scale`, `shift`, `mask`; preallocated mats in `cv_set_caps`; transform path: RGB→GRAY, `cv::Laplacian`, convert, then either mask-copy original or output grayscale-as-RGB.
- **Dependencies:** OpenCV imgproc/core, GStreamer OpenCV filter/caps.
- **Integration role:** Edge-detection effect with tunable kernel and output style.
- **Risks:** Caps force RGB input/output; aperture validation only checks oddness (range includes unsupported combinations in some backends), extra allocations avoided via persistent mats.
- **Study notes:** Uses signed 16-bit intermediary to preserve derivative range before scaling into 8-bit mask.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/opencv/gstcvlaplace.h`
- **Purpose:** Type/state declaration for `GstCvLaplace`.
- **Important symbols/config:** Processing params plus internal buffers `intermediary_img`, `cvGray`, `Laplace`.
- **Dependencies:** GStreamer OpenCV base + OpenCV `cv::Mat`.
- **Integration role:** Stores mutable runtime buffers for per-frame transform.
- **Risks:** Buffer lifecycle tied to caps; renegotiation paths must keep sizes in sync.
- **Study notes:** Header clarifies why finalize releases OpenCV mats explicitly.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/opencv/gstcvsmooth.cpp`
- **Purpose:** `cvsmooth` element exposing multiple smoothing algorithms and optional region-limited processing.
- **Important symbols/config:** Enum `blur/gaussian/median/bilateral`; properties for kernel size, sigmas, ROI (`position-x/y`, `width/height`); type switch toggles in-place/non-in-place behavior.
- **Dependencies:** OpenCV imgproc, GStreamer property/caps helpers.
- **Integration role:** General-purpose denoise/blur stage with runtime-configurable method.
- **Risks:** `spatialsigma` property is not used in bilateral call (`0.0` hardcoded), odd-kernel enforcement is warning-only, ROI bounds checked but silent no-op possible.
- **Study notes:** ROI slicing via `img = img(mat_rect)` applies effect only to sub-region without extra copy.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/opencv/gstcvsmooth.h`
- **Purpose:** Type/state declaration for `GstCvSmooth`.
- **Important symbols/config:** Smoothing mode, kernel/sigma parameters, ROI rectangle parameters.
- **Dependencies:** GStreamer OpenCV base.
- **Integration role:** Property-backed state container for transform implementation.
- **Risks:** No explicit constraints coupling kernel sizes to method-specific requirements beyond setter checks.
- **Study notes:** Useful for mapping gst-launch property names to internal fields.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/opencv/gstcvsobel.cpp`
- **Purpose:** `cvsobel` element for Sobel derivative edges with optional mask-onto-original output.
- **Important symbols/config:** Properties `x-order`, `y-order`, `aperture-size`, `mask`; transform path RGB→GRAY, `cv::Sobel`, output either masked original RGB or grayscale converted to RGB.
- **Dependencies:** OpenCV imgproc, GStreamer OpenCV filter framework.
- **Integration role:** Directional edge detector effect in pipeline.
- **Risks:** Property bounds allow broad values; invalid derivative combos may defer failure to OpenCV runtime.
- **Study notes:** Uses preallocated `cvGray/cvSobel` via set-caps for stable per-frame performance.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/opencv/gstcvsobel.h`
- **Purpose:** Type/state declaration for `GstCvSobel`.
- **Important symbols/config:** Derivative orders, aperture size, mask toggle, internal mats.
- **Dependencies:** GStreamer OpenCV base and OpenCV core types.
- **Integration role:** Defines persistent Sobel configuration and scratch buffers.
- **Risks:** Same validation caveats as implementation.
- **Study notes:** Straightforward state layout; aligns with Laplace element pattern.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/opencv/gstcvtracker.cpp`
- **Purpose:** `cvtracker` element performing single-ROI object tracking and exporting results as metadata + element messages.
- **Important symbols/config:** Properties for initial ROI, `algorithm` enum (Boosting/CSRT/KCF/MedianFlow/MIL/MOSSE/TLD), `draw-rect`; OpenCV-version compatibility via `legacy::upgradeTrackingAPI`.
- **Dependencies:** OpenCV tracking module, GStreamer message/meta APIs (`gst_buffer_add_video_region_of_interest_meta`), OpenCV version macro from header.
- **Integration role:** Adds analytics metadata to buffers and optional visualization while streaming.
- **Risks:** ROI initialized once then never reinitialized on property changes, tracker loss only logs debug once, algorithm availability depends on OpenCV build/modules.
- **Study notes:** Design explicitly normalizes ROI integer behavior across OpenCV versions to reduce cross-version differences.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/opencv/gstcvtracker.h`
- **Purpose:** Type/enum/macros for tracker element and OpenCV version compatibility helpers.
- **Important symbols/config:** `GST_OPENCV_CHECK_VERSION` macro, conditional ROI type (`Rect` vs `Rect2d`), `GstOpenCVTrackerAlgorithm` enum.
- **Dependencies:** GStreamer video/meta + OpenCV tracking headers (including legacy tracking for >=4.5.1).
- **Integration role:** Compatibility contract enabling one codepath to support multiple OpenCV tracker APIs.
- **Risks:** Compile-time API branching can hide runtime feature gaps if linked OpenCV lacks specific tracker implementations.
- **Study notes:** Header is key for understanding ABI and algorithm enum values exposed to GObject properties.

