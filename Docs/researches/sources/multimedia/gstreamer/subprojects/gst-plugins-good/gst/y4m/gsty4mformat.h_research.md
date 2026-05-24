# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/y4m/gsty4mformat.h

Source group: `group-025033-c841377e0ab6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/y4m/gsty4mdec.c`
- **Purpose**: Implements `y4mdec` as a `GstBaseParse`-based YUV4MPEG2 demux/decode path: parse stream header, parse per-frame headers, negotiate raw-video caps, and output frame buffers.
- **Important symbols/config**: `MAX_STREAM_HEADER_LENGTH`, `PARSER_STATE_*`, `gst_y4m_dec_parse_header()`, `gst_y4m_dec_negotiate_pool()`, `gst_y4m_dec_handle_frame()`, `Y4M_STREAM_MAGIC` / `Y4M_FRAME_MAGIC`.
- **Dependencies**: GStreamer baseparse/video APIs (`GstBaseParse`, allocation query/pool, `GstVideoInfo`, `GstVideoFrame`), and local format helpers in `gsty4mformat.h` (`gst_y4m_video_get_format_from_chroma_tag`, `gst_y4m_video_unpadded_info`).
- **Integration role**: Receives `application/x-yuv4mpeg` on sink, emits `video/x-raw` on src; can pass through aligned buffers, attach `GstVideoMeta`, or copy into negotiated pool when needed.
- **Risks**:
  - `gst_y4m_dec_frame_hdr_len()` returns `FALSE` on map failure though return type is `gint` (collides with `FRAME_NOT_FOUND` semantics).
  - `gst_y4m_dec_parse_magic()` reads up to `MAX_STREAM_HEADER_LENGTH` bytes unchecked; safety depends on baseparse min-frame-size assumptions.
  - Reverse playback explicitly rejected (`SEEK rate < 0`), so pipelines expecting trick-play will fail.
- **Study notes**: Good example of baseparse state-machine + allocation negotiation; pay attention to when it chooses zero-copy passthrough vs metadata-assisted vs memcpy fallback.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/y4m/gsty4mdec.h`
- **Purpose**: Declares `GstY4mDec` type and parser state payload.
- **Important symbols/config**: `GstY4mDec` fields (`state`, `info`, `out_info`, `has_video_meta`, `pool`, `passthrough`), `GST_ELEMENT_REGISTER_DECLARE(y4mdec)`.
- **Dependencies**: `gstbaseparse` + `gstvideo`.
- **Integration role**: Shared ABI contract for `gsty4mdec.c` and plugin registration.
- **Risks**: Macro typo bug: `GST_IS_Y4M_DEC_CLASS(obj)` uses `klass` in body, likely compile-time issue if macro is used.
- **Study notes**: Struct separates input layout (`info`) from output negotiated layout (`out_info`), which is central to padding/copy decisions.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/y4m/gsty4menc.c`
- **Purpose**: Implements `y4menc` as `GstVideoEncoder`; writes YUV4MPEG2 stream header once, then `FRAME\n` + payload per frame.
- **Important symbols/config**: `gst_y4m_encode_set_format()`, `gst_y4m_encode_get_stream_header()`, `gst_y4m_encode_buffer_has_padding()`, `gst_y4m_encode_handle_frame()`, `filter->header`, `filter->padded`.
- **Dependencies**: GStreamer video encoder API and local format helpers (`gst_y4m_video_get_chroma_tag_from_format`, `gst_y4m_video_unpadded_info`).
- **Integration role**: Converts raw video caps (`Y4M_VIDEO_FORMATS`) into serialized `application/x-yuv4mpeg` stream.
- **Risks**:
  - No buffer pool in copy path (`TODO`), so padded-input cases may allocate per-frame and hurt performance.
  - Header omits extra metadata (`X` tags/YSCSS/range TODO), reducing fidelity for some producers/consumers.
- **Study notes**: Negotiation computes both original `info` and canonical unpadded `out_info`; encoder uses that to decide if copy/repacks are necessary.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/y4m/gsty4menc.h`
- **Purpose**: Declares `GstY4mEncode` and class for encoder element.
- **Important symbols/config**: State fields `info`, `out_info`, `colorspace`, `header`, `padded`; `GST_ELEMENT_REGISTER_DECLARE(y4menc)`.
- **Dependencies**: `gst/video/video.h` and core GObject type macros.
- **Integration role**: Public/internal header consumed by encoder impl and plugin entrypoint.
- **Risks**: Mostly minimal; legacy macro style (`GET_CLASS`) but normal in older GStreamer code.
- **Study notes**: `colorspace` is a string tag pointer from mapping table, so format-map lifetime assumptions matter (static table in format module makes this safe).

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/y4m/gsty4mformat.c`
- **Purpose**: Shared Y4M format utilities: compute unpadded plane layout and map between Y4M tags and `GstVideoFormat`/chroma/range.
- **Important symbols/config**: `gst_y4m_video_unpadded_info()`, `ChromaSubsamplingMap[]`, `ColorRangeMap[]`, `gst_y4m_video_get_*` conversion helpers.
- **Dependencies**: GStreamer video format/stride macros and enum types.
- **Integration role**: Central compatibility layer used by both encoder and decoder for caps/tag translation and exact byte layout math.
- **Risks**:
  - Likely bug in `gst_y4m_video_get_format_from_yscss_tag()`: compares against `chroma_tag` field instead of `yscss_tag`, so YSCSS parsing can fail.
  - Many higher-bit-depth tags are commented out; format support is intentionally partial.
  - Manual stride/offset math is easy to regress for interlaced/chroma edge cases.
- **Study notes**: This file is the key to FFmpeg-style nonstandard Y4M interoperability and should be first stop for format-extension work.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/y4m/gsty4mformat.h`
- **Purpose**: Declares shared format helper API and supported caps format list.
- **Important symbols/config**: `Y4M_VIDEO_FORMATS` macro (caps whitelist), helper prototypes for chroma/YSCSS/range mapping, unpadded layout function.
- **Dependencies**: GStreamer core/video headers.
- **Integration role**: Single include used by encoder/decoder to keep supported-format surface and mapping API synchronized.
- **Risks**: Any mismatch between `Y4M_VIDEO_FORMATS` and mapping tables can create negotiate-then-fail behavior at runtime.
- **Study notes**: Treat this as the authoritative supported raw-format set for y4m elements.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/y4m/meson.build`
- **Purpose**: Build wiring for the `y4m` plugin library.
- **Important symbols/config**: `y4m_sources`, `y4m_headers`, `plugin_sources += {'y4m': ...}`, `get_option('y4m').disabled()`, `library('gsty4m', ...)`.
- **Dependencies**: `gstbase_dep`, `gstvideo_dep`, shared plugin install variables from parent build.
- **Integration role**: Controls compilation, docs source listing, feature-option gating, and plugin installation into GStreamer plugin dir.
- **Risks**: If option `y4m` is disabled, whole subdir exits (`subdir_done()`), so runtime availability depends on Meson feature config.
- **Study notes**: Straightforward meson stanza; useful for tracing why element is missing in a build.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/y4m/plugin.c`
- **Purpose**: Plugin entrypoint registering `y4mdec` and `y4menc`.
- **Important symbols/config**: `plugin_init()`, `GST_ELEMENT_REGISTER(y4mdec/y4menc)`, `GST_PLUGIN_DEFINE(...)`.
- **Dependencies**: Element headers and GStreamer plugin macros.
- **Integration role**: Runtime bridge that exposes both elements under plugin name `y4m`.
- **Risks**: Registration combines results with bitwise `|=`; works with gboolean but is less explicit than logical `&&` for failure semantics.
- **Study notes**: Metadata indicates plugin scope (“Encodes and demuxes/decodes YUV4MPEG streams”), and `Since: 2.28` marks its newer integration point.

