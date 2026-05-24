# Research: sources/multimedia/gstreamer/subprojects/gst-libav/ext/libav/gstavvidenc.c

Source group: `group-024208-b4ef237ed58b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-libav/ext/libav/gstavviddec.c`
- **Purpose**: Core libav-backed video decoder implementation for `gst-libav`; defines an abstract `GstFFMpegVidDec` type and dynamically registers concrete `avdec_*` elements per FFmpeg decoder.
- **Important symbols/config**:
  - Lifecycle/data path: `gst_ffmpegviddec_set_format()`, `gst_ffmpegviddec_handle_frame()`, `gst_ffmpegviddec_video_frame()`, `gst_ffmpegviddec_drain()/finish()/flush()`.
  - Negotiation/allocation: `gst_ffmpegviddec_negotiate()`, `gst_ffmpegviddec_decide_allocation()`, `gst_ffmpegviddec_get_buffer2()`, DR pool helpers.
  - Properties: `skip-frame`, `lowres`, `direct-rendering`, `max-threads`, `thread-type`, `output-corrupt`, `std-compliance`.
  - Metadata bridges: stereo3D, mastering display metadata, content-light, A53 CC.
- **Dependencies**: GStreamer `GstVideoDecoder` API, libavcodec/libavutil, local caps/context mapping helpers (`gstavcodecmap`, `gstavutils`, `gstav`).
- **Integration role**: Adapts FFmpeg decode model (`send_packet`/`receive_frame`) into GStreamer frame tracking, caps negotiation, pool selection, QoS, and plugin registration/ranking/filtering.
- **Risks**:
  - Lock choreography around `send/receive` and threaded `get_buffer2()` is fragile.
  - Complex frame ownership (`opaque`, `opaque_ref`, custom refcount/user-data) can cause leaks/UAF if changed incorrectly.
  - Direct-rendering stride assumptions use assertions; mismatch may hard-fail debug builds.
  - Many libav-version conditionals increase maintenance/regression risk.
- **Study notes**: Trace one end-to-end flow: `set_format` → `handle_frame` → `get_buffer2` → `negotiate` → `finish_frame`; then separately trace renegotiation triggers (`picture_changed/context_changed`) and pool fallback behavior.

### `sources/multimedia/gstreamer/subprojects/gst-libav/ext/libav/gstavviddec.h`
- **Purpose**: Public/internal type declaration for decoder instance/class state.
- **Important symbols/config**:
  - `GstFFMpegVidDec` stores codec context/frame, negotiated input/output states, stride tracking, interlace/PAR/multiview context, padded input buffer, decode properties, and internal DR pool state.
  - `GstFFMpegVidDecClass` holds selected `AVCodec`.
- **Dependencies**: GStreamer core/video headers + libavcodec types.
- **Integration role**: Shared contract between decoder implementation and dynamic type system/macros.
- **Risks**:
  - State surface is large and mutable; reset paths must stay synchronized with `.c`.
  - Typo-style field naming (`needs_renegotation`) is entrenched API-internal and easy to misuse in future edits.
  - Macro `GST_IS_FFMPEGVIDDEC_CLASS` appears to use `klass` identifier in macro body, likely a latent macro bug.
- **Study notes**: Keep this struct open while reading lifecycle functions; many bugs here are “forgot to reset/unref one field”.

### `sources/multimedia/gstreamer/subprojects/gst-libav/ext/libav/gstavvidenc.c`
- **Purpose**: libav-backed video encoder implementation with dynamic `avenc_*` registration.
- **Important symbols/config**:
  - Setup/format: `gst_ffmpegvidenc_set_format()`, codec-option injection via `gst_ffmpeg_cfg_*`.
  - Encode path: `gst_ffmpegvidenc_send_frame()` + `gst_ffmpegvidenc_receive_packet()`, wrapped by `handle_frame()`.
  - Draining/flush: `gst_ffmpegvidenc_flush_buffers()`, `finish()`, `flush()`, reopen logic when encoder lacks `AV_CODEC_CAP_ENCODER_FLUSH`.
  - Properties: `quantizer`, `pass` (CBR/quant/pass1/pass2), `multipass-cache-file`, plus codec-specific AVOptions.
- **Dependencies**: GStreamer `GstVideoEncoder`, libavcodec/libavutil (`opt`, stereo3d), local cfg/caps/time helpers.
- **Integration role**: Converts GStreamer video buffers/metadata (interlace, multiview, CC) to AVFrame/side-data; maps FFmpeg packets back to `GstVideoCodecFrame` with DTS reconstruction and tags.
- **Risks**:
  - Multipass file I/O error handling is present but operationally brittle.
  - PTS normalization uses running-time offset + monotonic clamp; segment/timestamp edge cases remain sensitive.
  - Reopen-on-flush path depends on preserved `input_state`; failure yields `NOT_NEGOTIATED`.
- **Study notes**: Validate timestamp math and keyframe/packet ordering first; then inspect codec-option propagation (`gstavcfg`) for behavior differences across encoders.

### `sources/multimedia/gstreamer/subprojects/gst-libav/ext/libav/gstavvidenc.h`
- **Purpose**: Encoder state/class declarations.
- **Important symbols/config**:
  - `GstFFMpegVidEnc` fields: codec contexts (`context`, `refcontext`), working `AVFrame`, PTS bookkeeping (`pts_offset`, `last_pts_ff`), multipass settings/file, reopen/discont flags.
  - `GstFFMpegVidEncClass`: selected `AVCodec` plus cached pad templates.
- **Dependencies**: GStreamer core/video + libavcodec.
- **Integration role**: State container used by encoder lifecycle and dynamic per-codec class instantiation.
- **Risks**:
  - Resource lifetimes (stats buffers, file handle, AV contexts/frames) must match start/stop/set_format paths exactly.
  - `working_buf` cache exists in struct but is not used in this file segment, suggesting legacy/unused state to audit.
- **Study notes**: Cross-check each field against init/finalize/start/stop to ensure no stale or dead state.

### `sources/multimedia/gstreamer/subprojects/gst-libav/ext/libav/meson.build`
- **Purpose**: Build definition for the `gstlibav` plugin library and documentation source aggregation.
- **Important symbols/config**:
  - `libav_sources` includes decoder/encoder plus audio/demux/mux helpers.
  - `gstlibav_plugin = library('gstlibav', ...)` with dependencies on FFmpeg libs and GStreamer core/base/video/audio/pbutils.
  - `plugin_sources` map exports source/header paths for docs/introspection tooling.
- **Dependencies**: Meson build system, `libav_deps`, and GStreamer dependency variables from parent build.
- **Integration role**: Single compile/link point that turns `ext/libav/*` into the installed runtime plugin.
- **Risks**:
  - Source list is manual; omissions silently drop functionality.
  - Dependency/version mismatches propagate as compile-time feature guards in C (many `LIBAVCODEC_VERSION_INT` branches).
- **Study notes**: When adding/removing codec modules, update both `libav_sources` and doc source aggregation to keep build + docs consistent.

