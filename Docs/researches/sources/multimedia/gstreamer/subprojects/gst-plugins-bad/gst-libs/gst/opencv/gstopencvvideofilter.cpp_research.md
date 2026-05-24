# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/opencv/gstopencvvideofilter.cpp

Source group: `group-024404-bd98fca0ebf1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/opencv/gstopencvutils.cpp`
- **Purpose**: Utility bridge between GStreamer video caps/formats and OpenCV `cv::Mat` type metadata (`width`, `height`, `cv_type`), plus reverse mapping from OpenCV type to possible GStreamer caps.
- **Important symbols/configuration**:
  - `gst_opencv_parse_cv_mat_params_from_caps(...)`: parses `GstCaps` via `gst_video_info_from_caps`.
  - `gst_opencv_cv_mat_params_from_video_info(...)`: derives dimensions + cv type from `GstVideoInfo`.
  - `gst_opencv_cv_image_type_from_video_format(...)`: format switch mapping (e.g., `GRAY8 -> CV_8UC1`, `RGB/BGR -> CV_8UC3`, packed 4-channel formats -> `CV_8UC4`, `GRAY16_* -> CV_16UC1`).
  - `gst_opencv_caps_from_cv_image_type(...)`: builds aggregate caps for each supported OpenCV image type.
- **Dependencies**: GStreamer core/video (`GstCaps`, `GstVideoInfo`, `GError`, logging/error domains), OpenCV core (`cv::Mat` type constants).
- **Integration role**: Shared conversion utility used by OpenCV-backed elements (notably base filter) during caps negotiation and format compatibility checks.
- **Risks**:
  - Limited format coverage; unsupported formats fail negotiation.
  - RGB/BGR layout ambiguity (documented in comments) can produce semantically wrong color behavior for some OpenCV algorithms.
  - `gst_opencv_caps_from_cv_image_type` has no explicit default/error path for unknown `cv_type` (returns empty caps).
- **Study notes**: Comments are key: they explain why many layouts are accepted but BGR assumptions still matter for algorithm correctness.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/opencv/gstopencvutils.h`
- **Purpose**: Public API declaration for OpenCV/GStreamer format conversion helpers.
- **Important symbols/configuration**:
  - Exports via `GST_OPENCV_API`.
  - Declares the four utility functions implemented in `gstopencvutils.cpp`.
  - Uses `G_BEGIN_DECLS`/`G_END_DECLS` for C linkage compatibility.
- **Dependencies**: `<gst/gst.h>`, `<gst/video/video.h>`, local export prelude `<gst/opencv/opencv-prelude.h>`.
- **Integration role**: Contract header consumed by internal library code and downstream OpenCV plugin code.
- **Risks**: API is narrow and format-support assumptions are centralized here; extension requires synchronized updates with implementation and callers.
- **Study notes**: Good place to track public ABI/API surface for gst-opencv helpers.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/opencv/gstopencvvideofilter.cpp`
- **Purpose**: Abstract `GstVideoFilter` base implementation that wraps `GstVideoFrame` data into `cv::Mat` and dispatches to subclass-provided OpenCV transform callbacks.
- **Important symbols/configuration**:
  - Type: `G_DEFINE_ABSTRACT_TYPE (GstOpencvVideoFilter, ..., GST_TYPE_VIDEO_FILTER)`.
  - Virtual hooks expected on class:
    - `cv_trans_func` (out-of-place transform),
    - `cv_trans_ip_func` (in-place transform),
    - `cv_set_caps` (optional caps-dependent init).
  - Core methods:
    - `gst_opencv_video_filter_set_info(...)` negotiates/validates input-output formats using utils and creates `cv::Mat` containers.
    - `transform_frame` / `transform_frame_ip` bind runtime frame buffers to `cv::Mat.data` and call subclass callbacks.
    - `gst_opencv_video_filter_set_in_place(...)` toggles base-transform in-place mode.
- **Dependencies**: GObject/GStreamer video filter base, gst-opencv utilities, OpenCV core.
- **Integration role**: Reusable foundation for concrete gst-opencv filter elements; standardizes negotiation and frame-to-Mat adaptation.
- **Risks**:
  - Assumes single-plane access through `frame->data[0]`; unsuitable for multi-plane formats unless negotiation excludes them.
  - Correctness depends on subclass providing the proper callback for selected in-place mode.
  - Manual assignment of `cv::Mat.data/datastart` ties Mat lifetime/use strictly to frame buffer validity.
- **Study notes**: Focus on data-flow: `set_info` prepares shape/type; per-frame functions only rebind pointers then delegate.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/opencv/gstopencvvideofilter.h`
- **Purpose**: Public/derivation header for the abstract OpenCV video filter base class.
- **Important symbols/configuration**:
  - GObject type macros for `GstOpencvVideoFilter`.
  - Callback typedefs:
    - `GstOpencvVideoFilterTransformIPFunc`,
    - `GstOpencvVideoFilterTransformFunc`,
    - `GstOpencvVideoFilterSetCaps`.
  - Struct fields:
    - instance: `in_place`, `cv::Mat cvImage`, `cv::Mat out_cvImage`;
    - class: function pointers for transform/set_caps hooks.
  - Exported API: `gst_opencv_video_filter_get_type`, `gst_opencv_video_filter_set_in_place`.
- **Dependencies**: `gstvideofilter` base API, OpenCV `cv::Mat`, gst-opencv prelude for symbol visibility.
- **Integration role**: Subclassing interface for concrete plugin elements implementing OpenCV operations.
- **Risks**:
  - Exposes `cv::Mat` in ABI-facing struct; OpenCV C++ ABI compatibility can matter across build environments.
  - Legacy GObject macro style (`G_TYPE_INSTANCE_GET_CLASS`) suggests older compatibility style.
- **Study notes**: Class contract is callback-driven; subclasses should set only relevant callback(s) based on in-place behavior.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/opencv/meson.build`
- **Purpose**: Build definition for gst-opencv support library (`gstreamer-opencv-1.0`).
- **Important symbols/configuration**:
  - Feature gate: Meson option `opencv`; `subdir_done()` when disabled/unavailable.
  - Dependency resolution:
    - prefer `opencv` pkg-config (`>=3.0.0,<3.5.0`),
    - fallback `opencv4` (`>=4.0.0`).
  - Header presence validation (`opencv2/...` list) via `cxx.has_header`.
  - Compile flags:
    - defines `OPENCV_PREFIX`, `OPENCV_PATH_NAME`, `BUILDING_GST_OPENCV`,
    - warning suppressions for known OpenCV/pkg-config issues.
  - Library output: `gstopencv-${api_version}`, C++11 override, installs headers, declares/overrides dependency `gstreamer-opencv-1.0`.
- **Dependencies**: Meson `dependency`, `fs` module, GStreamer base/video deps, OpenCV dev packages.
- **Integration role**: Produces shared utility library used by other gst-plugins-bad OpenCV elements and publishes it as a Meson dependency.
- **Risks**:
  - Strict header/data-dir checks can disable build on nonstandard OpenCV installs.
  - Relies on pkg-config `prefix` and expected `share/{opencv,OpenCV,opencv4}` layout.
  - Hardcoded warning suppressions may hide real issues on some toolchains.
- **Study notes**: This file encodes most portability logic (OpenCV 3 vs 4, broken include paths, data directory detection).

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/opencv/opencv-prelude.h`
- **Purpose**: Central symbol-visibility prelude for gst-opencv public headers.
- **Important symbols/configuration**:
  - Defines `GST_OPENCV_API` as:
    - `GST_API_EXPORT` when `BUILDING_GST_OPENCV`,
    - otherwise `GST_API_IMPORT`.
- **Dependencies**: `<gst/gst.h>` for GStreamer visibility macros.
- **Integration role**: Included by other gst-opencv headers to keep DLL/shared-library import-export behavior consistent.
- **Risks**: Misconfigured `BUILDING_GST_OPENCV` could cause symbol visibility/linkage issues.
- **Study notes**: Tiny but critical for ABI exposure correctness across shared library boundaries.

