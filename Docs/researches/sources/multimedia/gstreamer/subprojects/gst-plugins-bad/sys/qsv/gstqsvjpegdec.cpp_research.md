# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/qsv/gstqsvjpegdec.cpp

Source group: `group-024590-596645180eeb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/qsv/gstqsvh264enc.cpp`
- **Purpose:** QSV-backed H.264 encoder element implementation (`qsvh264enc`), including class registration, caps negotiation, property handling, runtime reconfigure, SEI caption insertion, and output framing (`avc` vs `byte-stream`).
- **Important symbols/config:** `GstQsvH264Enc`, `GstQsvH264EncClassData`, enum GTypes for `rate-control`/`sei-insert`/`trellis`; key vfuncs: `set_format`, `set_output_state`, `attach_payload`, `create_output_buffer`, `check_reconfigure`; defaults via `DEFAULT_*`.
- **Dependencies:** GStreamer video encoder base + codecparser (`gsth264parser`), libmfx (QSV/oneVPL), platform memory features (D3D11/D3D12/VA), shared qsv helpers (`gst_qsv_frame_info_set_format`, `gst_qsv_resolutions`).
- **Integration role:** Specialized subclass of `GstQsvEncoder`; plugin init calls `gst_qsv_h264_enc_register()` per discovered implementation/device and dynamic caps are built from hardware Query results.
- **Risks/issues noticed:** likely typo bug in init (`self->max_qp_p` assigned twice; `max_qp_b` not initialized there), `PROP_NUM_SLICE_I` setter writes `self->num_slice` instead of `num_slice_i`, and property/update logic tightly coupled to reset decisions.
- **Study notes:** Strong example of QSV extended buffer wiring (`mfxExtCodingOption*`), downstream-profile-driven input filtering, and mid-stream reset policy (bitrate-only vs full sequence restart).

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/qsv/gstqsvh264enc.h`
- **Purpose:** Public declaration for H.264 encoder registration entrypoint.
- **Important symbols/config:** `gst_qsv_h264_enc_register(...)` with rank, impl index, device object, `mfxSession`, and D3D12 interop flag.
- **Dependencies:** `gstqsvencoder.h`, GStreamer core/video headers.
- **Integration role:** Used by `plugin.cpp` to instantiate/register per-device element type.
- **Risks/issues:** Minimal; ABI surface is tiny and stable.
- **Study notes:** Header confirms encoder is device/session-bound at registration time, not globally static.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/qsv/gstqsvh265dec.cpp`
- **Purpose:** QSV H.265 decoder (`qsvh265dec`) with packetized (`hvc1/hev1`) to Annex-B normalization and VPS/SPS/PPS injection handling.
- **Important symbols/config:** `GstQsvH265Dec`, parser path (`gst_h265_parser_*`), codec-data caches (`vps_nals/sps_nals/pps_nals`), `process_input` and `set_format` overrides.
- **Dependencies:** `gstqsvdecoder` base, H.265 parser API, libmfx decode Query, D3D11/VA memory caps.
- **Integration role:** Registers sink/src caps from queried hardware support; acts as transport-normalizing front-end to generic QSV decode base.
- **Risks/issues noticed:** `nal_length_size` typed as `gboolean` but used numerically (semantic mismatch), parser allocation is visible in `start()` but explicit free is not visible in this file, and doc block title has typo (`qsvh264dec`).
- **Study notes:** Good reference for converting length-prefixed HEVC samples to start-code stream and prepending cached parameter sets when decoder needs codec data.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/qsv/gstqsvh265dec.h`
- **Purpose:** Declares H.265 decoder registration function.
- **Important symbols/config:** `gst_qsv_h265_dec_register(...)`.
- **Dependencies:** `gstqsvdecoder.h`, GStreamer headers.
- **Integration role:** Imported by plugin bootstrap.
- **Risks/issues:** None beyond shared session/device lifecycle assumptions.
- **Study notes:** Mirrors other decoder headers for consistent plugin wiring.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/qsv/gstqsvh265enc.cpp`
- **Purpose:** QSV H.265 encoder (`qsvh265enc`) with rate control, HDR10 metadata SEI support, caption SEI insertion, and dynamic caps.
- **Important symbols/config:** `GstQsvH265Enc`, `GstQsvH265EncClass` (`hdr10_aware`), `mfxExtContentLightLevelInfo`, `mfxExtMasteringDisplayColourVolume`, rate-control enum GType and properties.
- **Dependencies:** `gstqsvencoder` base, libmfx encode APIs/ext buffers, Gst video metadata/colorimetry APIs, D3D11/D3D12/VA.
- **Integration role:** Device-specific encoder type registration from `gst_qsv_h265_enc_register`, with runtime profile selection from input format (`NV12`/`P010_10LE`).
- **Risks/issues noticed:** `qsvenc_class->codec_id` set to `MFX_CODEC_AVC` in class init (looks incorrect for HEVC), duplicated init assignment (`max_qp_p` twice), and typo in docs/comments can obscure behavior.
- **Study notes:** Useful pattern for optional capability-gated metadata insertion (`hdr10_aware`) detected by `MFXVideoENCODE_Query` with ext buffers.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/qsv/gstqsvh265enc.h`
- **Purpose:** H.265 encoder registration declaration.
- **Important symbols/config:** `gst_qsv_h265_enc_register(...)` includes D3D12 interop flag.
- **Dependencies:** `gstqsvencoder.h`.
- **Integration role:** Called from plugin init for each session/device.
- **Risks/issues:** None local.
- **Study notes:** Same pattern as H.264/VP9/JPEG encoder headers.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/qsv/gstqsvjpegdec.cpp`
- **Purpose:** QSV JPEG decoder (`qsvjpegdec`) that exposes supported output formats and max resolution via runtime Query.
- **Important symbols/config:** `gst_qsv_jpeg_dec_register`, `MFX_CODEC_JPEG`, probing `NV12`/`YUY2`/`BGRA`.
- **Dependencies:** `gstqsvdecoder` base, libmfx decode Query, D3D11/VA.
- **Integration role:** Lightweight decoder (no custom input parsing) relying on base decoder flow after caps/type registration.
- **Risks/issues:** Linux path includes VA headers but TODO notes VA-specific memory/cap feature support gaps in some elements.
- **Study notes:** Straightforward example of capability-to-caps conversion for still-image decode.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/qsv/gstqsvjpegdec.h`
- **Purpose:** JPEG decoder register declaration.
- **Important symbols/config:** `gst_qsv_jpeg_dec_register(...)`.
- **Dependencies:** `gstqsvdecoder.h`.
- **Integration role:** Plugin bootstrap declaration.
- **Risks/issues:** None local.
- **Study notes:** Minimal ABI surface.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/qsv/gstqsvjpegenc.cpp`
- **Purpose:** QSV JPEG encoder (`qsvjpegenc`) with `quality` property and per-device interleaved capability handling.
- **Important symbols/config:** `GstQsvJpegEnc`, property `quality` (1–100), class flag `interlaved`, reconfigure decision on property updates.
- **Dependencies:** `gstqsvencoder` base, libmfx encode Query, platform memory features.
- **Integration role:** Registers sink/raw format caps by probing supported chroma/fourcc paths; output is `image/jpeg`.
- **Risks/issues noticed:** doc section title typo (`@title: qsvvp9enc`), and behavior depends on partial-acceleration fallback (`Interleaved=0`) that may vary by driver.
- **Study notes:** Good template for simple encoder elements with one mutable property and full-reset-on-change policy.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/qsv/gstqsvjpegenc.h`
- **Purpose:** JPEG encoder registration declaration.
- **Important symbols/config:** `gst_qsv_jpeg_enc_register(...)` includes D3D12 interop.
- **Dependencies:** `gstqsvencoder.h`.
- **Integration role:** Exposed to plugin init.
- **Risks/issues:** None local.
- **Study notes:** Matches architecture of other encoder headers.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/qsv/gstqsvutils.cpp`
- **Purpose:** Shared QSV utilities: loader lifecycle, platform device discovery, status-string mapping, and format conversion helpers.
- **Important symbols/config:** `gst_qsv_get_loader`, `gst_qsv_deinit`, `gst_qsv_get_platform_devices`, `gst_qsv_status_to_string`, `gst_qsv_frame_info_{set_format,format_to_gst}`.
- **Dependencies:** oneVPL/libmfx loader API, GStreamer D3D11 (Windows) or VA (Linux), Windows COM/DXGI on Win path.
- **Integration role:** Central infra used by plugin bootstrap and codec elements for probing, logging, and `mfxFrameInfo` mapping.
- **Risks/issues noticed:** duplicate `break` in `format_to_gst` Y216 case, possible typo mappings using `RBGA` string, and platform discovery heuristics are coarse (Linux scans `/dev/dri/renderD128..135` only).
- **Study notes:** Device enumeration shows Intel-vendor filtering on Windows and Intel VA implementation filtering on Linux.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/qsv/gstqsvutils.h`
- **Purpose:** Utility API declarations/macros and shared constants for QSV submodule.
- **Important symbols/config:** `QSV_STATUS_ARGS`, `QSV_CHECK_STATUS`, timestamp converters, `gst_qsv_resolutions`, `GST_QSV_CALL_ONCE_*` C++ helper macro.
- **Dependencies:** GStreamer video/core, `mfx.h`, C++ `<mutex>` when compiled as C++.
- **Integration role:** Common include for all QSV codecs/plugin and base classes.
- **Risks/issues noticed:** `QSV_CHECK_STATUS` macro compares `status` in warning branch instead of macro arg `s` (probable bug and variable-capture hazard).
- **Study notes:** `gst_qsv_resolutions` defines probing ladder up to 16K-ish dimensions for runtime capability detection.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/qsv/gstqsvvp9dec.cpp`
- **Purpose:** QSV VP9 decoder (`qsvvp9dec`) registration and capability probing (profiles 0/2 and bit depth dependent variants).
- **Important symbols/config:** probing flags `have_profile_2`, `have_profile_2_12bits`; sink caps specialization for profile/bit-depth combinations.
- **Dependencies:** `gstqsvdecoder` base, libmfx decode Query, D3D11/VA.
- **Integration role:** Registers decode element with caps matching actual profile/format support discovered at runtime.
- **Risks/issues:** Uses caps string composition with profile-specific branches; subtle caps mistakes could affect negotiation for 10-bit-only devices.
- **Study notes:** No custom parsing path; decode payload assumed frame-aligned VP9 stream.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/qsv/gstqsvvp9dec.h`
- **Purpose:** VP9 decoder registration declaration.
- **Important symbols/config:** `gst_qsv_vp9_dec_register(...)`.
- **Dependencies:** `gstqsvdecoder.h`.
- **Integration role:** Plugin init entrypoint declaration.
- **Risks/issues:** None local.
- **Study notes:** Consistent with other decoder headers.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/qsv/gstqsvvp9enc.cpp`
- **Purpose:** QSV VP9 encoder (`qsvvp9enc`) with profile-aware format negotiation and VP9 ext parameter configuration.
- **Important symbols/config:** `mfxExtVP9Param`, profile map (0/2/1/3 with preferred order), properties for QP/GOP/ref/bitrate/rate-control/icq, `getcaps` profile-to-raw filtering.
- **Dependencies:** `gstqsvencoder` base, libmfx encode APIs, shared frame-info helpers, D3D11/D3D12/VA.
- **Integration role:** Handles VP9-specific encode setup (`FrameWidth/FrameHeight`, no IVF headers) and exposes supported profile set from runtime probe.
- **Risks/issues:** bitrate reconfigure path skips Query reset-option (by design) and relies on base class to catch failures; profile negotiation correctness depends on downstream `profile` field quality.
- **Study notes:** Good model for codec-specific ext buffer use where coded frame size differs from aligned surface size.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/qsv/gstqsvvp9enc.h`
- **Purpose:** VP9 encoder register declaration.
- **Important symbols/config:** `gst_qsv_vp9_enc_register(...)` with D3D12 interop flag.
- **Dependencies:** `gstqsvencoder.h`.
- **Integration role:** Hook for plugin startup.
- **Risks/issues:** None local.
- **Study notes:** Standard encoder header shape.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/qsv/meson.build`
- **Purpose:** Build manifest and platform gating for the `gstqsv` plugin library.
- **Important symbols/config:** source/header lists, optional platform sources (`gstqsvallocator_d3d11.cpp` / `gstqsvallocator_va.cpp`), `qsv` option handling, `HAVE_GST_D3D12` define, dependency wiring.
- **Dependencies:** GStreamer base/video/codecparsers deps, local `libmfx` subdir (`libmfx_internal_dep`), platform deps (`gstd3d11`, `gstd3d12`, `gstva`).
- **Integration role:** Controls whether plugin is built at all and which backends are compiled per OS; registers plugin docs sources map.
- **Risks/issues:** Linux/Windows-only gating is strict; missing deps silently `subdir_done()` when option not explicitly enabled can hide accidental feature drops.
- **Study notes:** Compiler warning suppression indicates compatibility handling for legacy/deprecated symbols in bundled `mfxvideo++.h`.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/qsv/plugin.cpp`
- **Purpose:** Main plugin entrypoint; discovers oneVPL implementations/devices, creates sessions, and registers all QSV codec elements per implementation.
- **Important symbols/config:** `plugin_init`, `create_session_with_platform_device` (Win/Linux variants), `MFX_ACCEL_MODE` platform macro, looped `MFXEnumImplementations`, per-codec register calls.
- **Dependencies:** all codec register headers, `gstqsvutils`, libmfx loader/session APIs, D3D11(+optional D3D12) or VA display APIs.
- **Integration role:** Orchestrator tying device discovery + session binding + dynamic type naming; installs plugin shutdown hook to call `gst_qsv_deinit`.
- **Risks/issues noticed:** Linux mapping between implementation index and VA display is explicitly unresolved (`TODO`, picks first), loop cap (`i < 16`) may miss unusual impl counts, and one-device-per-impl consumption logic may skip alternate mappings.
- **Study notes:** Ranking policy differs by platform (encoders promoted on Windows), and elements are conditionally absent if per-session registration probes fail.

