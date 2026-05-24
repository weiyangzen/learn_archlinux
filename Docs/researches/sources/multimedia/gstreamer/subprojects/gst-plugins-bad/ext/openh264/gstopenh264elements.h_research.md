# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/openh264/gstopenh264elements.h

Source group: `group-024303-1fa221808522`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/openh264/gstopenh264dec.cpp`
- **Purpose**: Implements `openh264dec`, a `GstVideoDecoder` element that accepts H.264 byte-stream AU input and outputs I420 raw video via Cisco OpenH264.
- **Important symbols/config**:
  - `OPENH264_VERSION_CHECK` and `HAVE_OPENH264_MAIN_PROFILE` gate profile caps and EOS drain behavior.
  - Sink caps restrict to `video/x-h264`, `stream-format=byte-stream`, `alignment=au`; source caps fixed to `I420`.
  - Core virtuals: `start`, `stop`, `set_format`, `reset`, `finish`, `handle_frame`, `decide_allocation`.
  - Decoder init uses `SDecodingParam` (`ERROR_CON_FRAME_COPY`, AVC bitstream type).
- **Dependencies**: GStreamer core/video (`GstVideoDecoder`, `GstVideoFrame`, allocation query APIs) plus OpenH264 decoder API (`ISVCDecoder`, `WelsCreateDecoder`, `DecodeFrameNoDelay`, `FlushFrame`).
- **Integration role**:
  - Stores input state from upstream caps.
  - Uses `system_frame_number` tunneled through OpenH264 timestamps for frame reordering lookup.
  - Renegotiates output caps on runtime resolution changes.
  - Copies decoded planar YUV into downstream-allocated buffers and finishes frames through base class.
- **Risks**:
  - Debug callback context sets `DECODER_OPTION_TRACE_CALLBACK_CONTEXT` to `&decoder` (address of local variable), which is lifetime-unsafe.
  - `reset()` is effectively a no-op; unexpected state recovery depends on higher layers.
  - Manual plane copy path is CPU-bound and assumes OpenH264 stride conventions remain compatible.
- **Study notes**:
  - EOS drain path only active for OpenH264 `>=1.9`.
  - Error decode path requests upstream key unit and drops tracked errored frame if found.
  - Allocation path ensures video-meta-capable pools when downstream requests video meta.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/openh264/gstopenh264dec.h`
- **Purpose**: Declares `GstOpenh264Dec` type and private instance state.
- **Important symbols/config**:
  - GObject/GStreamer type macros for `GST_TYPE_OPENH264DEC`.
  - Instance fields: `ISVCDecoder *decoder`, `GstVideoCodecState *input_state`, cached `width/height`.
- **Dependencies**: GStreamer video decoder headers and OpenH264 headers (`codec_api.h`, `codec_app_def.h`, `codec_def.h`).
- **Integration role**: Shared ABI between decoder implementation and plugin registration/type system.
- **Risks**:
  - Macro `GST_IS_OPENH264DEC_CLASS(obj)` uses `klass` identifier in expansion (likely typo), potentially breaking call sites that use it.
- **Study notes**:
  - Struct layout is minimal; most behavior is lifecycle + frame-path in `.cpp`.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/openh264/gstopenh264elements.h`
- **Purpose**: Central declaration header for OpenH264 element registration symbols.
- **Important symbols/config**:
  - `GST_ELEMENT_REGISTER_DECLARE(openh264dec)` and `GST_ELEMENT_REGISTER_DECLARE(openh264enc)`.
- **Dependencies**: `config.h` and `gst/gst.h`.
- **Integration role**: Lets plugin init call generated registration entrypoints without directly including both element headers.
- **Risks**:
  - Direct `#include <config.h>` in shared header can be fragile outside build-generated include contexts.
- **Study notes**:
  - This is a thin glue header; no runtime logic.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/openh264/gstopenh264enc.cpp`
- **Purpose**: Implements `openh264enc`, a `GstVideoEncoder` producing H.264 byte-stream AU output from I420 input.
- **Important symbols/config**:
  - Property-backed configuration: bitrate, max-bitrate, GOP, RC mode, threading, denoise, frame-skip, deblocking, AQ, scene detection, slice mode/count, complexity, QP bounds.
  - Enum exposure via `GType` registration and `gst_type_mark_as_plugin_api`.
  - `set_format` builds `SEncParamExt`, applies caps-driven profile/level, initializes OpenH264 encoder.
  - `handle_frame` supports runtime bitrate/max-bitrate changes via `SetOption`, force-keyframe events, layer/NAL packing into output buffer.
- **Dependencies**: GStreamer video encoder/pbutils (`gst_codec_utils_h264_get_level_idc`) and OpenH264 encoder APIs (`ISVCEncoder`, `SEncParamExt`, `EncodeFrame`).
- **Integration role**:
  - Negotiates output caps with downstream allowed caps (profile/level propagation).
  - Uses encoder frame API to generate Annex B payloads and marks sync points for IDR.
  - Adds `GST_VIDEO_META_API_TYPE` in allocation proposal.
- **Risks**:
  - `max-slice-size` property exists but is not applied in encoder parameter setup (potentially misleading/no-op behavior).
  - `framerate` assignment `1 + fps_n / fps_d` is integer-based and offset by 1, likely inaccurate.
  - `gst_video_frame_map()` return value is not checked before dereference.
  - Unknown profile in caps reaches `g_assert_not_reached()`, causing hard failure in debug/assert builds.
- **Study notes**:
  - Slice-mode handling contains OpenH264-version branches (`<1.6` vs newer API layout).
  - Runtime bitrate mutation is lock-protected and deferred to frame path.
  - Output caps template advertises baseline/main/high variants; actual profile chosen from downstream allowed caps.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/openh264/gstopenh264enc.h`
- **Purpose**: Declares `GstOpenh264Enc` type, custom enums, and encoder instance state.
- **Important symbols/config**:
  - Custom enums: `GstOpenh264encDeblockingMode`, `GstOpenh264EncSliceMode`.
  - Instance fields mirror almost all tunable properties plus mutable runtime flags (`bitrate_changed`, `max_bitrate_changed`), timing stats, and chosen `EProfileIdc`.
- **Dependencies**: GStreamer video encoder headers and OpenH264 API/version headers.
- **Integration role**: State contract used by property setters, format setup, and frame encode loop.
- **Risks**:
  - Macro `GST_IS_OPENH264ENC_CLASS(obj)` also uses `klass` identifier mismatch (same typo pattern as decoder header).
- **Study notes**:
  - Includes explicit OpenH264 version header, matching version-conditional logic in implementation.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/openh264/gstopenh264plugin.c`
- **Purpose**: Plugin entrypoint registering encoder/decoder elements under plugin name `openh264`.
- **Important symbols/config**:
  - `plugin_init()` calls `GST_ELEMENT_REGISTER(openh264dec, plugin)` and `GST_ELEMENT_REGISTER(openh264enc, plugin)`.
  - `GST_PLUGIN_DEFINE(...)` metadata wires version/license/package/origin.
- **Dependencies**: GStreamer plugin macros and `gstopenh264elements.h` registration declarations.
- **Integration role**: Connects built shared object to GStreamer registry and makes element factories visible.
- **Risks**:
  - `ret |= ...` means success if either registration succeeds; partial registration may still report plugin init success.
- **Study notes**:
  - Behavior is intentionally minimal; all functional logic is in element source files.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/openh264/meson.build`
- **Purpose**: Build definition for `gstopenh264` plugin library in gst-plugins-bad.
- **Important symbols/config**:
  - Source/header lists feed doc/source indexing (`plugin_sources` map entry for `openh264`).
  - Dependency: `dependency('openh264', version: '>= 1.3.0', required: get_option('openh264'), allow_fallback: true, default_options: ['tests=disabled'])`.
  - Library target `gstopenh264` linked with `gstvideo_dep`, `openh264_dep`, `gstpbutils_dep`.
- **Dependencies**: Meson options/environment plus GStreamer bad plugin common args and install dirs.
- **Integration role**:
  - Conditionally builds/installs plugin only when OpenH264 dependency is found (or provided via fallback).
- **Risks**:
  - Feature availability is build-option and dependency resolution sensitive; plugin may be silently absent if option/dependency unmet.
- **Study notes**:
  - `allow_fallback: true` indicates subproject/wrap-based resolution is acceptable, helping reproducible builds without system OpenH264.

