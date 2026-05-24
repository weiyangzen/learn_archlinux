# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/svtjpegxs/gstsvtjpegxsdec.h

Source group: `group-024339-8760056f0b4e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/svtjpegxs/gstsvtjpegxs.c`
- **Purpose**: Plugin entrypoint for `svtjpegxs`; registers decoder (`svtjpegxsdec`) and encoder (`svtjpegxsenc`) elements.
- **Important symbols/config**: `plugin_init()`, `GST_ELEMENT_REGISTER(...)`, `GST_PLUGIN_DEFINE(...)`.
- **Dependencies**: GStreamer core (`gst/gst.h`) plus local element headers.
- **Integration role**: Minimal glue layer so the shared object is discoverable and exposes both elements to pipelines.
- **Risks**: No fallback paths if element registration fails beyond macro behavior; otherwise intentionally thin.
- **Study notes**: This file is lifecycle metadata/registration only; behavior lives entirely in `dec/enc` source files.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/svtjpegxs/gstsvtjpegxsdec.c`
- **Purpose**: Implements `GstVideoDecoder` for JPEG XS via SVT-JPEG-XS decoder API.
- **Important symbols/config**:
  - Type/registration: `G_DEFINE_TYPE_WITH_CODE`, `GST_ELEMENT_REGISTER_DEFINE`.
  - Pads/caps: sink `image/x-jxsc` (frame-aligned, progressive/fields, 4:4:4/4:2:2/4:2:0, depth 8/10/12); src `video/x-raw` planar formats (8/10/12-bit, endian-aware).
  - Property: `threads` (`0` = auto), locked with `GST_OBJECT_LOCK`.
  - Core methods: `start`, `stop`, `set_format`, `handle_frame`, plus helpers `gst_svt_jpeg_xs_dec_init_decoder()` and `_decode_codestream()`.
  - Decode mode constants: `BLOCKING=1`, `FRAME_BASED=0`, `FAST_SEARCH=1`.
- **Dependencies**: GStreamer video decoder base class and SVT decoder API (`SvtJpegxsDec.h` via header).
- **Integration role**:
  - Delays decoder init until first input frame (needs codestream/header to determine output format).
  - Negotiates output state dynamically from probed `svt_jpeg_xs_image_config_t`.
  - Handles progressive and interlaced (`fields` in, `interleaved` out for raw video).
- **Risks**:
  - Blocking SVT calls (`send_frame/get_frame`) can stall streaming threads under slow/blocked decoder.
  - Interlaced 2nd-field offset fallback is heuristic; on parse failure it may duplicate field 1 into field 2.
  - Packed 4:2:2/4:4:4 output not implemented (explicit FIXME).
  - Runtime property changes are rejected after decoder init.
- **Study notes**:
  - Good reference for GStreamer codec-state handling (`input_state`/`output_state`) and frame map/unmap cleanup paths.
  - Format mapping logic is centralized around SVT `ColourFormat_t` + `bit_depth`.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/svtjpegxs/gstsvtjpegxsdec.h`
- **Purpose**: Public/internal type declaration header for decoder element.
- **Important symbols/config**: `GST_TYPE_SVT_JPEG_XS_DEC`, `G_DECLARE_FINAL_TYPE(...)`, `GST_ELEMENT_REGISTER_DECLARE(svtjpegxsdec)`.
- **Dependencies**: SVT decoder header `<SvtJpegxsDec.h>` and GStreamer video headers.
- **Integration role**: Enables type registration and cross-file linkage for plugin registration/build.
- **Risks**: Tight compile-time dependency on SVT headers/API availability.
- **Study notes**: Standard modern GObject header pattern; no runtime logic.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/svtjpegxs/gstsvtjpegxsenc.c`
- **Purpose**: Implements `GstVideoEncoder` for JPEG XS via SVT-JPEG-XS encoder API.
- **Important symbols/config**:
  - Type/registration: `G_DEFINE_TYPE_WITH_CODE`, `GST_ELEMENT_REGISTER_DEFINE`.
  - Custom enum GTypes exposed as plugin API:
    - `quant-mode` (`deadzone`, `uniform`)
    - `rate-control-mode` (`cbr-precinct`, `cbr-precinct-move-padding`, `cbr-slice`)
    - `coding-signs` (`disable`, `fast`, `full`)
  - Main properties: `bits-per-pixel`, `decomp-h`, `decomp-v`, `slice-height`, `threads`, plus enums above.
  - Caps:
    - Sink `video/x-raw` planar formats (8/10/12-bit), progressive or interleaved.
    - Src `image/x-jxsc` with `alignment=frame`, `sampling`, `depth`, `codestream-length`.
  - Core methods: `start`, `stop`, `set_format`, `handle_frame`, `propose_allocation`, helper `_encode_codestream()`.
- **Dependencies**: GStreamer video encoder base class and SVT encoder API (`SvtJpegxsEnc.h` via header).
- **Integration role**:
  - Loads SVT defaults, applies user properties, initializes encoder on format set.
  - Encodes frame or two fields (interlaced input), concatenates field codestreams in output buffer.
  - Marks all output as sync points (intra-coded behavior).
- **Risks**:
  - Uses blocking encode calls (`send_picture/get_packet`), potential latency/backpressure impact.
  - Unexpected input format path uses `g_error(...)` (process-aborting), not graceful error propagation.
  - Includes workaround for SVT alloc-size bug (comment references upstream PR); behavior may need revisiting after library updates.
  - No live reconfiguration after encoder creation.
- **Study notes**:
  - `set_format` is the key control point: property transfer, SVT init, output-size query, caps negotiation.
  - `bytes_per_frame` is derived from SVT config and drives deterministic output allocation.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/svtjpegxs/gstsvtjpegxsenc.h`
- **Purpose**: Public/internal type declaration header for encoder element.
- **Important symbols/config**: `GST_TYPE_SVT_JPEG_XS_ENC`, `G_DECLARE_FINAL_TYPE(...)`, `GST_ELEMENT_REGISTER_DECLARE(svtjpegxsenc)`.
- **Dependencies**: SVT encoder header `<SvtJpegxsEnc.h>` and GStreamer video headers.
- **Integration role**: Declares encoder type for registration and compilation unit boundaries.
- **Risks**: Compile-time coupling to SVT encoder API.
- **Study notes**: Mirrors decoder header structure; intentionally minimal.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/svtjpegxs/meson.build`
- **Purpose**: Build-system wiring for the `gstsvtjpegxs` plugin.
- **Important symbols/config**:
  - Source/header lists and doc source export (`plugin_sources += {'svtjpegxs': ...}`).
  - Dependency gate: `dependency('SvtJpegxs', version: '>= 0.9', required: get_option('svtjpegxs'))`.
  - Conditional library build/install when dependency is found.
- **Dependencies**: `gstbase_dep`, `gstvideo_dep`, and external `SvtJpegxs`.
- **Integration role**: Optional plugin in `gst-plugins-bad`; build is feature-flag + dependency controlled.
- **Risks**:
  - If `SvtJpegxs` is missing or version < 0.9, plugin is skipped (feature absence at runtime).
  - Commented FIXME around `c_args` hints potential technical debt (`GST_USE_UNSTABLE_API` consideration).
- **Study notes**: Good example of Meson optional-plugin pattern with capability-driven inclusion.

