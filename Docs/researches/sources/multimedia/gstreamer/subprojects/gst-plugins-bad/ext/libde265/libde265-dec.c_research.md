# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/libde265/libde265-dec.c

Source group: `group-024283-b3bd0f40444b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/libde265/gstlibde265.c`
- **Purpose**: Minimal plugin entrypoint for the `de265` GStreamer plugin.
- **Important symbols/config**:
  - `plugin_init()` registers one element: `libde265dec`.
  - `GST_PLUGIN_DEFINE(...)` publishes metadata (`name=de265`, description, version/license/package fields from build macros).
- **Dependencies**: GStreamer plugin API and local decoder declaration (`libde265-dec.h`).
- **Integration role**: Bridges shared library load to element registration so pipelines can instantiate `libde265dec`.
- **Risks**: Very low; failure mode is just unsuccessful element registration.
- **Study notes**: All decode behavior lives in `libde265-dec.c`; this file is lifecycle glue only.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/libde265/libde265-dec.c`
- **Purpose**: Full `GstVideoDecoder` implementation for HEVC/H.265 decode via libde265.
- **Important symbols/config**:
  - Type/registration: `G_DEFINE_TYPE`, `GST_ELEMENT_REGISTER_DEFINE(libde265dec, ...)`.
  - Pads/caps:
    - Sink: `video/x-h265`, `stream-format={hvc1,hev1,byte-stream}`, `alignment={au,nal}`, `profile=main`.
    - Src: fixed `I420`.
  - Property: `max-threads` (`0=auto`).
  - Core vfuncs: `start/stop/set_format/flush/finish/handle_frame`.
  - Input format handling:
    - Packetized (`hvcC`-style, length-prefixed NALs) vs bytestream.
    - Parses `codec_data`, extracts parameter-set NALs, pushes into decoder.
  - Output path:
    - Attempts direct rendering via libde265 image allocation callbacks (`get_buffer/release_buffer`) using GStreamer output buffers.
    - Fallback path copies YUV planes from libde265 image to mapped output frame.
  - Negotiation: `_gst_libde265_image_available()` updates output state when resolution changes.
- **Dependencies**:
  - GStreamer core/video decoder APIs.
  - libde265 decoder API (`de265_new_decoder`, push/decode/get picture/threads/allocation callbacks).
  - GLib/GObject memory/property/runtime utilities.
- **Integration role**:
  - Accepts encoded HEVC access units/NAL data from upstream parsers/demuxers.
  - Manages codec-data priming, decode loop, frame association (`system_frame_number` via user_data), and downstream raw video delivery.
- **Risks**:
  - `gst_libde265_dec_finish()` returns `FALSE` in an error branch although return type is `GstFlowReturn`; `FALSE` maps to `GST_FLOW_OK` (error masking risk).
  - `DEFAULT_THREAD_COUNT` is defined but unused; auto-thread behavior depends on `g_get_num_processors()`.
  - Format detection heuristic (`size > 3 && (data[0] || data[1] || data[2] > 1)`) is brittle and may misclassify edge codec_data.
  - Clipping/cropping unsupported in direct-render path (`visible_width/height` mismatch forces fallback allocator path).
  - Uses `g_assert` on allocations in runtime paths, which can abort process on OOM.
- **Study notes**:
  - Two output modes are key: zero-copy-ish direct rendering vs copy fallback.
  - Frame tracking relies on writing `frame->system_frame_number + 1` into libde265 user_data and reading it back.
  - Debug warnings/errors are extensive and useful for stream-format troubleshooting.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/libde265/libde265-dec.h`
- **Purpose**: Public/private interface declaration for the decoder element type.
- **Important symbols/config**:
  - Type macros: `GST_TYPE_LIBDE265_DEC`, cast/class macros.
  - `GstLibde265DecFormat` enum: `PACKETIZED` vs `BYTESTREAM`.
  - `GstLibde265Dec` struct fields include decoder context, format state, threading, codec_data, input/output codec states.
  - `GST_ELEMENT_REGISTER_DECLARE(libde265dec)` for registration linkage.
- **Dependencies**: GStreamer (`gst.h`, `gstvideodecoder.h`) and libde265 headers.
- **Integration role**: Shared contract between plugin entry and implementation; defines element instance layout used across compilation units.
- **Risks**:
  - “Private” fields are in header (not opaque), so ABI-sensitive changes require care.
  - Enum naming prefix (`GST_TYPE_LIBDE265_FORMAT_*`) is unconventional and could confuse with GType naming style.
- **Study notes**: Header is intentionally small; most behavior and invariants are enforced in `.c`.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/libde265/meson.build`
- **Purpose**: Build definition for the `gstde265` plugin module.
- **Important symbols/config**:
  - Sources: `gstlibde265.c`, `libde265-dec.c`; header list for docs metadata.
  - Dependency gate: `dependency('libde265', version: '>= 0.9', required: get_option('libde265'))`.
  - If found, builds shared plugin library `gstde265` with `gstvideo_dep` + `de265_dep`, installs into GStreamer plugins dir.
  - Registers doc source mapping into `plugin_sources` under key `'de265'`.
- **Dependencies**: Meson, GStreamer build vars (`gstvideo_dep`, `gst_plugins_bad_args`, install dirs), libde265.
- **Integration role**: Conditionally includes the decoder plugin in gst-plugins-bad build based on libde265 availability/optioning.
- **Risks**:
  - Feature silently absent if dependency is unavailable and option not forced.
  - Minimum libde265 version fixed at `>=0.9`; ABI/API assumptions tied to that floor.
- **Study notes**: Good entry point to confirm whether target build actually produced `gstde265` before runtime debugging.

