# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/dc1394/gstdc1394src.c

Source group: `group-024262-929a93a4a3b8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/dc1394/gstdc1394src.c`

**Purpose**
- Implements `dc1394src`, a live `GstPushSrc` for IIDC/FireWire cameras via `libdc1394`.
- Handles camera selection (`guid`, `unit`), capability exposure/negotiation, camera start/stop, and frame delivery.

**Important symbols/configuration**
- Type/registration: `G_DEFINE_TYPE_WITH_CODE(...)`, `GST_ELEMENT_REGISTER_DEFINE(dc1394src, ...)`, `plugin_init`.
- Properties:
  - `guid` (hex string camera GUID),
  - `unit` (camera unit id),
  - `iso` (enum 100..3200 Mbps),
  - `dma` (capture ring-buffer frame count).
- Lifecycle hooks: `start`, `stop`, `get_caps`, `set_caps`, `create`.
- Caps helpers:
  - `gst_dc1394_src_get_all_caps()` for generic pad template,
  - `gst_dc1394_src_get_cam_caps()` for real camera-specific caps,
  - `gst_dc1394_src_build_caps()` and `gst_dc1394_src_parse_caps()` for mapping dc1394 <-> GStreamer formats/rates.

**Dependencies**
- GStreamer core/base/video APIs (`GstBaseSrc`, `GstPushSrc`, caps/value handling, `GstVideoFormat`).
- `libdc1394` camera/control/capture API.

**Integration role**
- Plugin source element in gst-plugins-bad; upstream of `videoconvert`, `bayer2rgb`, sinks, etc.
- Exposes both `video/x-raw` and `video/x-bayer` where mono/raw modes may represent Bayer sensor data.

**Risks / edge cases**
- `open_cam` camera match loop does not break; if multiple entries match, last match wins.
- `create()` copies every frame into a new `GstBuffer` (explicit TODO notes possible zero-copy optimization).
- Timestamping uses base source timestamping; camera frame timestamp is intentionally not used (portability/clock uncertainty).
- `parse_caps()` only reads first structure (`caps[0]`); multi-structure caps rely on prior negotiation/intersection.
- Bayer handling is intentionally approximate: `video/x-bayer` maps to possible codings `{RAW8, MONO8}`.
- Fixed framerate mapping quantizes to nearest dc1394 bucket (1.875..240), may differ from requested exact fraction.
- Format7 packet size computed from `total_bytes * rate_decimal * 0.000125`; sensitive to mode/rate limits.

**Study notes**
- Start path: `start -> open_cam`; stream config path: `set_caps -> stop_cam -> set_cam_caps -> start_cam`; frame path: `create`.
- Good place to inspect behavior changes: format7 setup, caps parse/build symmetry, and transmission retry logic (already marked as legacy in comments).

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/dc1394/gstdc1394src.h`

**Purpose**
- Public/internal header defining `GstDC1394Src` type, class, fields, and registration declaration.

**Important symbols/configuration**
- GObject/GStreamer type macros (`GST_TYPE_DC1394_SRC`, cast/check macros).
- `struct _GstDC1394Src` fields:
  - runtime camera state: `dc1394_t *dc1394`, `dc1394camera_t *camera`,
  - negotiated cache: `GstCaps *caps`,
  - user/config state: `guid`, `unit`, `iso_speed`, `dma_buffer_size`.
- `GST_ELEMENT_REGISTER_DECLARE(dc1394src)` for plugin registration linkage.

**Dependencies**
- `<gst/gst.h>`, `<gst/base/gstpushsrc.h>`, `<dc1394/control.h>`.

**Integration role**
- Contract between implementation and build/plugin system; defines object layout used by `gstdc1394src.c`.

**Risks / study notes**
- State fields are mutable across lifecycle transitions; correctness depends on strict init/cleanup discipline in `.c`.
- `guid` uses `uint64_t` with `-1` sentinel in implementation (works via wrap, but worth noticing).

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/dc1394/meson.build`

**Purpose**
- Build integration for the `dc1394` GStreamer plugin.

**Important symbols/configuration**
- Dependency gate: `dependency('libdc1394-2', version: '>= 2.2.5', required: get_option('dc1394'))`.
- Source/header lists: `gstdc1394src.c`, `gstdc1394src.h`.
- Documentation/source indexing: appends paths into `plugin_sources['dc1394']`.
- Library target when dep is found:
  - `library('gstdc1394', ...)`,
  - links `gstvideo_dep` + `dc1394_dep`,
  - installs to `plugins_install_dir`.

**Dependencies**
- Meson options/environment, GStreamer plugin build variables (`gst_plugins_bad_args`, `configinc`, `plugins`).

**Integration role**
- Conditionally compiles and installs the plugin only when `libdc1394` is available (or required by option policy).

**Risks / study notes**
- Feature presence is build-time conditional; runtime availability depends on this target being built/installed.
- `required: get_option('dc1394')` means project option semantics control hard-fail vs optional skip.

