# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/svthevcenc/gstsvthevcenc.c

Source group: `group-024338-4eebd4f0fe91`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/svthevcenc/gstsvthevcenc.c`

**Purpose**
Implements `svthevcenc`, a `GstVideoEncoder` element that encodes raw video (`video/x-raw`) to H.265 byte-stream (`video/x-h265`) using SVT-HEVC (`EbApi`).

**Important symbols/configuration**
- Type/registration:
  - `G_DEFINE_TYPE_WITH_CODE(..., GST_TYPE_VIDEO_ENCODER, ...)`
  - `plugin_init()` + `GST_PLUGIN_DEFINE(...)`.
- Pad caps:
  - Sink supports planar 4:2:0/4:2:2/4:4:4, 8/10-bit, endian-dependent formats.
  - Src advertises H.265 byte-stream AU alignment with main/main10/main422-10/main444/main444-10 profiles.
- Property surface (GObject props):
  - Bitstream/control: `insert-vui`, `aud`, `config-interval`.
  - GOP/prediction: `b-pyramid`, `pred-struct`, `key-int-max`, `enable-open-gop`, `baselayer-mode`.
  - Rate control: `rc`, `bitrate`, `qp-i`, `qp-min`, `qp-max`, `vbv-max-rate`, `vbv-buffer-size`.
  - Performance/topology: `speed`, `lookahead`, `cores`, `socket`, `tile-row`, `tile-col`.
- Core lifecycle/data path:
  - Init/teardown: `gst_svthevc_enc_init_encoder`, `gst_svthevc_enc_close_encoder`.
  - Encode flow: `gst_svthevc_enc_handle_frame` -> `send_frame`/`receive_frame`.
  - Drain/flush: `gst_svthevc_enc_drain_encoder`, `finish`, `flush`, `stop`.
- Caps/profile negotiation helpers:
  - `profile_table`, `get_support_format_from_profile`, `get_compatible_profile_from_format`.
  - `gst_svthevc_enc_set_level_tier_and_profile()` parses stream header NAL and may relax peer profile constraint.
- Timestamp/latency handling:
  - Manual DTS offset logic for reordering (`pred_structure` path), `gst_svthevc_enc_set_latency()` heuristic.

**Dependencies**
- GStreamer core/video/base/pbutils/codecparsers:
  - `gst/video/gstvideoencoder.h`, `gst/codecparsers/gsth265parser.h`, `gst_codec_utils_h265_*`, buffer pool/video alignment APIs.
- SVT-HEVC C API:
  - `EbInitHandle`, `EbH265EncSetParameter`, `EbInitEncoder`, `EbH265EncSendPicture`, `EbH265GetPacket`, `EbH265EncStreamHeader`, buffer release/deinit.
- GLib/GObject for type system, properties, arrays, locking.

**Integration role**
Acts as the GStreamer-facing adapter between pipeline negotiation/allocation/timing and SVT-HEVC encoder semantics, including:
- format/profile compatibility mediation,
- frame memory alignment conversion for SVT stride expectations,
- packaging encoded access units + optional header emission.

**Risks / edge cases**
- Reconfiguration is coarse: property changes set `reconfig=TRUE` and force full drain/re-init (no in-place SVT reconfig).
- Manual DTS derivation is heuristic; could misbehave on unusual framerate/timestamp streams.
- Profile negotiation includes explicit “relaxation” due to known SVT profile signaling issues; may hide strict conformance mismatches.
- EOS/drain sequencing is critical (comments note random block if not drained before release).
- Header retrieval is called in multiple places; behavior depends on SVT version quirks (`codeVpsSpsPps` guarded by `SVT_CHECK_VERSION(1,4,1)`).

**Study notes**
- Focus on three coupling points: caps negotiation (`*_set_format`), memory alignment (`internal_pool`/`aligned_info`), and reordering timestamps (`dts_offset` logic).
- Cross-check property-to-`EB_H265_ENC_CONFIGURATION` mapping in `config_enc_params()` when debugging quality/latency/rate issues.
- Read together with SVT API docs for semantics of `intraRefreshType`, `predStructure`, and VBV fields.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/svthevcenc/gstsvthevcenc.h`

**Purpose**
Declares the `GstSvtHevcEnc` final type, plugin-facing enums, and encoder instance state used by `gstsvthevcenc.c`.

**Important symbols/configuration**
- Type macros and declaration:
  - `GST_TYPE_SVTHEVC_ENC`, `G_DECLARE_FINAL_TYPE(...)`.
- Enums mirrored to properties:
  - `SVT_EOS_STATUS`, `GstSvtHevcEncBPyramid`, `...BaseLayerMode`, `...RC`, `...Tune`, `...PredStruct`.
- `struct _GstSvtHevcEnc` fields:
  - SVT runtime state: `enc_params`, `svt_handle`, `in_buf`, `svt_eos_flag`.
  - Timing/output state: `dts_offset`, `first_frame`, `push_header`, `first_buffer`, `update_latency`.
  - Buffer alignment helpers: `internal_pool`, `aligned_info`.
  - Full property backing fields + negotiated `profile/tier/level`.
  - Input/cfg state: `input_state`, `reconfig`.

**Dependencies**
- GStreamer base/video encoder headers and SVT `EbApi.h`.

**Integration role**
Defines the ABI contract between class methods and runtime state: every encode-path function in `.c` mutates this struct, making it the central per-element context.

**Risks / edge cases**
- `svthevc_version` stored as `const gchar *` but heap-allocated/freed; safe in current code path but easy to misuse if future code treats it as static literal.
- Tight coupling between enum values and SVT parameter expectations requires synchronized updates when SVT/GStreamer profiles evolve.

**Study notes**
- Use this header as the field map while tracing lifecycle (`start/set_format/handle_frame/flush/stop`).
- Enumerations here are exported plugin API types (also marked in class init), so changes affect external property compatibility.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/svthevcenc/meson.build`

**Purpose**
Build-system definition for the `svthevcenc` plugin module in `gst-plugins-bad`.

**Important symbols/configuration**
- Source/header lists: `svthevcenc_sources`, `svthevcenc_headers`.
- Docs/plugin-source map: adds `svthevcenc` paths to `plugin_sources`.
- Dependency gate:
  - `dependency('SvtHevcEnc', version: '>= 1.4.1', required: get_option('svthevcenc'))`.
- Library target (only if dep found):
  - `library('gstsvthevcenc', ...)`
  - c args include `-DGST_USE_UNSTABLE_API`
  - links `gstbase`, `gstpbutils`, `gstvideo`, `gstcodecparsers`, and SVT dep
  - installs into GStreamer plugin directory.

**Dependencies**
- Meson option `svthevcenc`, pkg-config/CMake discoverable `SvtHevcEnc >= 1.4.1`, and standard GStreamer bad-plugin dependency variables.

**Integration role**
Controls whether the plugin is built/installed at all, and wires it into the broader `gst-plugins-bad` plugin aggregation and docs metadata pipeline.

**Risks / edge cases**
- Missing or older SVT library silently disables build when option is not hard-required.
- `GST_USE_UNSTABLE_API` indicates reliance on unstable interfaces; future GStreamer updates may require churn.

**Study notes**
- If plugin is absent at runtime, first check Meson configure summary for `svthevcenc_dep.found()`.
- Version floor (`1.4.1`) matches runtime code guards around header behavior, so lowering it would require code audit.

