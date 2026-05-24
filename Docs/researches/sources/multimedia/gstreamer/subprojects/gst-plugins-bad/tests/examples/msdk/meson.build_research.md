# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/examples/msdk/meson.build

Source group: `group-024661-6735bc1d700f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/examples/msdk/meson.build`

**Purpose**
- Conditionally builds a non-installed test executable (`test-roi`) for MSDK ROI behavior when `have_msdk` is true.

**Important symbols/configuration**
- `if have_msdk`: hard gate; test only exists in MSDK-enabled builds.
- `executable('test-roi', 'test-roi.c', ...)`: defines the sample test app target.
- `include_directories: [configinc]`, `dependencies: [gst_dep, gstvideo_dep]`, `c_args: gst_plugins_bad_args`: inherits project-wide GStreamer bad plugin compile setup.
- `install: false`: explicitly test/example-only artifact.

**Dependencies**
- Build-time: Meson, GStreamer core/video dev deps exposed as `gst_dep`, `gstvideo_dep`.
- Feature dependency: Intel Media SDK path (`have_msdk`).

**Integration role**
- Hooks this ROI sample into the gst-plugins-bad test/examples build graph without shipping it as an installed binary.

**Risks**
- If `have_msdk` detection is wrong, this sample silently disappears or fails to compile in unexpected environments.
- Implicit reliance on shared compiler args (`gst_plugins_bad_args`) can hide local compile assumptions.

**Study notes**
- This file is purely build wiring; all runtime semantics are in `test-roi.c`.


### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/examples/msdk/test-roi.c`

**Purpose**
- Interactive demo/test for Region of Interest metadata in an MSDK H.265 encode/decode pipeline.
- Compares non-ROI vs ROI stream side-by-side to visualize quality/bit allocation impact.

**Important symbols/configuration**
- `AppData`: central runtime state (`pipeline`, `loop`, `roi_enabled`, `is_delta_qp`).
- Key handlers:
  - `r`: toggle ROI metadata insertion.
  - `d`: switch ROI mode between `"delta-qp"` and `"priority"`.
  - `q`: send EOS.
- `cb_add_roi` pad probe:
  - Runs on `roi` queue `src` pad buffers.
  - Adds `GstVideoRegionOfInterestMeta` rectangle `(0,0,320,240)`.
  - Adds param struct `"roi/msdk"` with either `delta-qp=20` or `priority=-3`.
- Pipeline macros:
  - `SRC`: `videotestsrc pattern=snow` at NV12, 320 width, 5 fps.
  - `ENCDEC`: `msdkh265enc rate-control=cqp ! msdkh265dec ! msdkvpp ! video/x-raw, width=640`.
  - Two tee branches labeled `non-ROI` and `ROI`; mixed via `videomixer`; displayed with `glimagesink`.

**Dependencies**
- GStreamer core/video/navigation APIs (`gst/gst.h`, `gst/video/navigation.h`, `gst/video/gstvideometa.h`).
- Elements expected at runtime: `videotestsrc`, `tee`, `queue`, `textoverlay`, `msdkh265enc`, `msdkh265dec`, `msdkvpp`, `videobox`, `videomixer`, `glimagesink`.
- GLib main loop and stdin I/O channel for interactivity.

**Integration role**
- Lives as a manual/interactive example under gst-plugins-bad MSDK tests.
- Validates ROI metadata injection path and MSDK encoder interpretation (`roi/msdk` params) in a full pipeline context.

**Risks**
- Runtime fragility if MSDK/OpenGL/video elements are unavailable or incompatible.
- ROI rectangle is hardcoded; not adaptive to source caps changes.
- `gst_buffer_make_writable` in pad probe adds per-buffer overhead.
- Keyboard navigation via element bus messages depends on sink/event routing; behavior can vary by environment/focus.
- Uses older `videomixer` path; behavior/perf may differ from newer compositor-based setups.

**Study notes**
- Good reference for how ROI metadata is attached (`gst_buffer_add_video_region_of_interest_meta` + `gst_video_region_of_interest_meta_add_param`).
- Demonstrates dual control paths: stdin keystrokes and navigation key events.
- Useful for tracing metadata flow at pad-probe boundary before encode stage.

