# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/ivfparse/gstivfparse.h

Source group: `group-024463-7dd0801cd047`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/ivfparse/gstivfparse.c`
- **Purpose:** Implements a `GstBaseParse`-based IVF container parser (`ivfparse`) that strips IVF framing and outputs codec elementary frames (VP8/VP9/AV1) with negotiated caps.
- **Important symbols/config:**
  - `IVF_FILE_HEADER_SIZE=32`, `IVF_FRAME_HEADER_SIZE=12`.
  - State machine: `GST_IVF_PARSE_START` (file header) -> `GST_IVF_PARSE_DATA` (frame loop).
  - Pad templates: sink `video/x-ivf`, src `ANY` (actual src caps set dynamically).
  - `fourcc_to_media_type()` maps `VP80`/`VP90`/`AV01` to `video/x-vp8`/`video/x-vp9`/`video/x-av1`.
  - Caps updates via `gst_ivf_parse_update_src_caps()`; AV1 sets `alignment=tu`.
  - Registration: `GST_ELEMENT_REGISTER_DEFINE(..., GST_RANK_PRIMARY, ...)` and `GST_PLUGIN_DEFINE(...)`.
- **Dependencies:** GStreamer core/base APIs (`gst/gst.h`, `gst/base/gstbaseparse.h`), buffer mapping/read macros (`GST_READ_UINT*`), caps/pad APIs, parse timing helpers.
- **Integration role:** Sits between IVF byte-stream source and codec downstream (decoder/parser), validates IVF header, emits framed payload buffers, propagates size/framerate into src caps, and provides timestamps from IVF per-frame timestamp scaled by header fps.
- **Risks/limitations:**
  - Strict header acceptance (`version==0`, `header_size==32`, known FOURCC) rejects non-conforming variants.
  - Dynamic resolution parsing is implemented only for VP8 keyframes; VP9/AV1 dynamic size handling is marked TODO.
  - Timestamp derivation depends on header fps fields; malformed/odd fps values may produce questionable timing.
  - Src pad template is `ANY`; correctness relies on runtime caps update logic.
- **Study notes:** Good reference for `GstBaseParse` minimal parser pattern: set `min_frame_size`, parse header once, then per-frame length-prefixed extraction with `gst_base_parse_finish_frame()` and conditional caps renegotiation.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/ivfparse/gstivfparse.h`
- **Purpose:** Declares the `GstIvfParse` type, state enum, instance/class structs, and element registration symbols.
- **Important symbols/config:**
  - GObject type macros (`GST_TYPE_IVF_PARSE`, casts/checks).
  - `GstIvfParseState` enum: `START`, `DATA`.
  - Instance fields: `width`, `height`, `fps_n`, `fps_d`, `fourcc`, `update_caps` plus base class `GstBaseParse`.
  - `GST_ELEMENT_REGISTER_DECLARE(ivfparse)` for plugin linkage.
- **Dependencies:** GStreamer core/base headers and GLib type system.
- **Integration role:** Shared ABI contract between implementation and plugin loader/type system; stores parser runtime state used for negotiation and frame handling.
- **Risks/limitations:** Minimal encapsulation (state fields public within C translation unit scope by convention), so behavior consistency depends on `.c` discipline rather than strong hiding.
- **Study notes:** Struct clearly mirrors IVF metadata and renegotiation triggers, which makes runtime behavior easy to trace from header to parser functions.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/ivfparse/meson.build`
- **Purpose:** Build definition for the `gstivfparse` plugin library and plugin-doc source aggregation.
- **Important symbols/config:**
  - Source/header lists: `gstivfparse.c`, `gstivfparse.h`.
  - `plugin_sources += { 'ivfparse': ... }` for documentation/metadata tooling.
  - Feature gate: `if get_option('ivfparse').disabled() subdir_done()`.
  - Library target: `library('gstivfparse', ..., dependencies: [gstbase_dep], install_dir: plugins_install_dir)`.
- **Dependencies:** Meson build system, project-level vars (`gst_plugins_bad_args`, `configinc`, `gstbase_dep`, `plugins_install_dir`).
- **Integration role:** Controls whether the plugin is compiled/installed and links it into the gst-plugins-bad plugin set.
- **Risks/limitations:** Build inclusion is option-dependent; disabling `ivfparse` removes runtime availability entirely.
- **Study notes:** Straightforward plugin stanza; useful as a template for other small `GstBaseParse` plugin build files in this tree.

