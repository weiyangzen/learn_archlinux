# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/va/gstjpegdecoder.c

Source group: `group-024605-a6ca9c75274d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: [gstjpegdecoder.c](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/va/gstjpegdecoder.c)
- **Purpose:** Abstract `GstVideoDecoder` base for stateless JPEG decoders; parses JPEG markers/segments and delegates actual decode/output to subclass vfuncs.
- **Important symbols/config:** `GstJpegDecoderPrivate` state bits (`GOT_SOI/SOF/SOS/...`), `decode_frame()`, `decode_scan()`, marker loop in `gst_jpeg_decoder_handle_frame()`, fallback to default Huffman/quant tables, packetized mode enabled.
- **Dependencies:** `gstjpegparser` segment parsers (`gst_jpeg_parse`, parse frame/scan/tables), `GstVideoDecoder` lifecycle, Gst flow/error APIs.
- **Integration role:** Sits between raw JPEG bitstream and VA/backend-specific subclass (`new_picture`, `decode_scan`, `end_picture`, `output_picture`).
- **Risks:** Arithmetic coding (`DAC`) explicitly unsupported; strict state machine drops malformed streams; heavy reliance on `g_assert` for subclass contract; `size` math in scan extraction is fragile if segment sizes are inconsistent.
- **Study notes:** Focus on SOI→SOF→SOS→EOI control flow and how MCU geometry is derived from sampling factors and `lossless` mode.

## FILE: [gstjpegdecoder.h](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/va/gstjpegdecoder.h)
- **Purpose:** Public/protected API for the abstract JPEG decoder base class.
- **Important symbols/config:** `GstJpegDecoderScan` (scan header + tables + restart interval + MCU layout), `GstJpegDecoderClass` vfuncs (`new_picture`, `decode_scan`, `end_picture`, `output_picture`), protected `input_state`.
- **Dependencies:** `gst/video`, `gst/codecparsers/gstjpegparser.h`, codecs prelude macros.
- **Integration role:** Defines the subclassing contract used by VA JPEG implementations.
- **Risks:** `output_picture` ownership contract is strict (“must be consumed by subclass”); misuse can leak or double-unref frames.
- **Study notes:** Treat this as the ABI boundary; map each vfunc to where it is invoked in `gstjpegdecoder.c`.

## FILE: [gstvaav1dec.c](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/va/gstvaav1dec.c)
- **Purpose:** VA-API AV1 decoder element implementation (`vaav1dec`) on top of `GstAV1Decoder` + `GstVaBaseDec`.
- **Important symbols/config:** profile/RT-format selection (`_get_profile`, `_get_rtformat`), negotiation (`gst_va_av1_dec_negotiate`), internal pool for non-output spatial layers, VA pic/slice setup (`gst_va_av1_dec_start_picture`, `gst_va_av1_dec_decode_tile`), aux-surface handling for film grain.
- **Dependencies:** libva decode structs (`VADecPictureParameterBufferAV1`, `VASliceParameterBufferAV1`), GStreamer AV1 parser/decoder base, VA helper wrappers (`gst_va_decoder_*`, `gst_va_buffer_*`).
- **Integration role:** Converts parsed AV1 headers/tile OBUs into VA parameter/slice buffers and drives hardware decode/output.
- **Risks:** Only AV1 profiles 0/1 handled; unsupported combinations fail negotiation; preferred-format consistency check can hard-fail renegotiation; aux/internal pool allocation failures abort decode.
- **Study notes:** Trace lifecycle `new_sequence → new_picture → start_picture → decode_tile → end_picture → output_picture`; this is the critical call chain.

## FILE: [gstvaav1dec.h](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/va/gstvaav1dec.h)
- **Purpose:** Registration interface for AV1 VA decoder element type(s).
- **Important symbols/config:** `gst_va_av1_dec_register(...)`.
- **Dependencies:** `gstvadevice.h`, plugin/device/caps plumbing.
- **Integration role:** Used by plugin init/feature factory logic to expose per-device decoder elements.
- **Risks:** Minimal file; correctness depends on caller-provided caps/device validity.
- **Study notes:** Pair with register implementation in `.c` to understand dynamic type/feature naming.

## FILE: [gstvaav1enc.c](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/va/gstvaav1enc.c)
- **Purpose:** VA-API AV1 encoder element (`vaav1enc` / low-power variant), including GOP/reorder logic, rate control, tiling, header packing, and output assembly.
- **Important symbols/config:**  
  - Property surface: keyframe interval, GF group, refs, hierarchy, RC mode/bitrate/QP, tiles, `mbbrc`, `palette-mode`, `allow-intrabc`.  
  - Core state structs: `GstVaAV1Enc`, `GstVaAV1GFGroup`, `GstVaAV1EncFrame`.  
  - GOP engine: `_av1_start_gf_group`, `_set_multi_layer`, `_av1_gf_group_push/pop`, `_av1_assign_ref_index`.  
  - Reconfig path: `_av1_decide_profile`, `_av1_ensure_rate_control`, `_av1_setup_encoding_features`, `_av1_setup_tile_partition`, `gst_va_av1_enc_reconfig`.  
  - Encode path: sequence/frame param fill, packed OBU headers, tile-group params, TU output composition.
- **Dependencies:** libva encode APIs/attribs, GStreamer VA base encoder, AV1 bit writer (`gstav1bitwriter`), caps/profile helpers.
- **Integration role:** Main hardware AV1 encode backend; translates GStreamer frames/properties into VA encode commands and AV1 bitstream units.
- **Risks:** Very stateful and assert-heavy; disabled/TODO features (segmentation, superres, restoration, warped motion) can diverge from expectations; reordering/repeat-frame logic is complex and regression-prone; runtime property changes may defer until reconfig.
- **Study notes:** Start with `gst_va_av1_enc_reconfig()` and `gst_va_av1_enc_encode_frame()`; then deep-dive GOP reorder and ref-list mutation (hardest correctness area).

## FILE: [gstvaav1enc.h](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/va/gstvaav1enc.h)
- **Purpose:** Registration interface for AV1 VA encoder element types.
- **Important symbols/config:** `gst_va_av1_enc_register(..., VAEntrypoint entrypoint)` supports normal and low-power entrypoints.
- **Dependencies:** `gstvadevice.h`, libva entrypoint type.
- **Integration role:** Plugin factory hook used to create per-device encoder elements.
- **Risks:** Thin wrapper; behavior depends on caller-provided caps/device/entrypoint consistency.
- **Study notes:** Read with `.c` registration code for dynamic naming/rank behavior.

## FILE: [gstvabase.c](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/va/gstvabase.c)
- **Purpose:** Shared VA helpers for buffer import and caps conversion.
- **Important symbols/config:** `GstVaBufferImporter`, global `GST_VA_SHARED_LOCK`, `_try_import_dmabuf_unlocked()`, `gst_va_buffer_importer_import()`, `gst_va_base_convert_caps_to_va()`.
- **Dependencies:** VA surface helpers (`gst_va_dmabuf_memories_setup`, `va_get_surface_usage_hint`), DMA-BUF memory API, `GstVideoFrame` map/copy.
- **Integration role:** Enables zero-copy import of DMA-BUF/VA surfaces into VA pipelines; falls back to copy via sink pool when import fails.
- **Risks:** Global lock may serialize high-concurrency pipelines; only linear DRM modifiers are accepted; strict per-plane memory assumptions can reject valid-but-unexpected layouts; copy fallback adds CPU/memory cost.
- **Study notes:** Distinguish fast path (direct/imported surface) vs fallback path (pool acquire + frame copy + timestamp/flag copy).

## FILE: [gstvabase.h](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/va/gstvabase.h)
- **Purpose:** Declarations for shared VA importer utilities.
- **Important symbols/config:** `GstVaBufferImporter` struct fields (display, entrypoint, in/sink video info, pool callback), `gst_va_buffer_importer_import()`, `gst_va_base_convert_caps_to_va()`.
- **Dependencies:** core GStreamer + `gst/va/gstva.h`.
- **Integration role:** Contract used by VA enc/dec/transforms to normalize input buffers/caps for VA memory workflows.
- **Risks:** Unioned `in_info`/`in_drm_info` requires correct caller discipline; incorrect setup causes subtle import failures.
- **Study notes:** Confirm each caller initializes `in_*` and `get_sinkpad_pool` consistently before import path usage.

