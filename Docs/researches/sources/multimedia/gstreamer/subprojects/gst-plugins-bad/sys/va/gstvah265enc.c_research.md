# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/va/gstvah265enc.c

Source group: `group-024609-d8711cbfda52`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/va/gstvah265enc.c`

- **Purpose**: Implements VA-API H.265 encoders (`vah265enc`, `vah265lpenc`) as `GstVaBaseEnc` subclasses, including profile negotiation, rate control, GOP/reorder logic, VA parameter construction, packed headers, and plugin registration.
- **Important symbols/configuration**:
  - Core types: `GstVaH265Enc`, `GstVaH265EncFrame`, `GstVaH265LevelLimits`.
  - Property set (`PROP_*`): GOP (`key-int-max`, `b-frames`, `i-frames`, `ref-frames`, `b-pyramid`), RC (`bitrate`, `rate-control`, `target-percentage`, `target-usage`, `cpb-size`, QPs, `mbbrc`), partitioning (`num-slices`, `num-tile-cols`, `num-tile-rows`), tools (`trellis`, `aud`).
  - Level/tier limits table `_va_h265_level_limits` drives `level_idc`, tier choice, tile/slice bounds.
  - Encapsulation helpers: `_h265_fill_*` for VA/SPS/PPS/slice structs; `_h265_add_*` for packed headers/VA buffers.
  - Reorder/GOP core: `_h265_push_one_frame`, `_h265_pop_one_frame`, `_h265_generate_gop_structure`, `_h265_create_gop_frame_types`.
  - Runtime reconfiguration pipeline: `gst_va_h265_enc_reconfig`.
- **Dependencies**:
  - GStreamer VA base stack: `gstvabaseenc.h`, `gstvaencoder.h`, display/profile helpers.
  - H.265 bit writer/parser APIs: `gsth265bitwriter.h` and `GstH265*` structures.
  - libva HEVC encode structs/enums (`VAEncSequenceParameterBufferHEVC`, `VAEncPictureParameterBufferHEVC`, `VAEncSliceParameterBufferHEVC`).
- **Integration role**:
  - Binds upstream raw video (including VA memory) to VA hardware encode.
  - Negotiates downstream `video/x-h265` caps (`alignment=au`, `stream-format=byte-stream`, optional `level`).
  - Serves as codec-specific policy layer on top of generic `GstVaBaseEnc` lifecycle hooks (`reset_state`, `reconfig`, `new_frame`, `reorder_frame`, `encode_frame`, `prepare_output`).
- **Risks / edge cases**:
  - Heavy driver-conditional behavior (profile/RC/features/tile constraints); fallback paths may alter user-requested properties.
  - Complex GOP/reorder/force-keyframe handling; correctness depends on tight invariants around `reorder_list`, `ref_list`, and POC math.
  - Tile/slice partitioning code is intricate and easy to regress (scan-order mapping, Intel iHD “slice cannot span tiles” rule).
  - Multiple hard limits (15 refs, max GOP 1024, tile bounds, level bounds) can silently clamp requested settings.
  - HRD in SPS VUI is mostly disabled/commented while VA HRD params are still configured, so bitstream/metadata expectations need verification.
- **Study notes**:
  - Best reading order: `reconfig` -> RC (`_h265_ensure_rate_control`) -> GOP (`_h265_generate_gop_structure`) -> per-frame encode (`_h265_encode_one_frame`) -> reorder push/pop logic.
  - Compare SCC and non-SCC paths (`_is_scc_enabled`) since they affect profile tier flags and slice ref semantics.
  - Property update macros (`update_property_*`) are important for reflecting post-clamp runtime values back to users.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/va/gstvah265enc.h`

- **Purpose**: Public declaration for H.265 VA encoder registration entrypoint.
- **Important symbols/configuration**:
  - `gst_va_h265_enc_register(...)` with `VAEntrypoint` argument to register either normal slice encode or low-power variant.
- **Dependencies**:
  - `gstvadevice.h` for `GstVaDevice` and VA integration types.
- **Integration role**:
  - Called by plugin/device enumeration code to create device-specific encoder element types and features.
- **Risks**:
  - Minimal header; correctness risk is mostly ABI/signature drift versus implementation.
- **Study notes**:
  - Pairs directly with registration logic at end of `gstvah265enc.c`.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/va/gstvah266dec.c`

- **Purpose**: Implements VA-API H.266/VVC decoder element (`vah266dec`) as a `GstH266Decoder` subclass backed by `GstVaBaseDec`.
- **Important symbols/configuration**:
  - Core type: `GstVaH266Dec` with cached `VAPictureParameterBufferVVC pic_param` and `dpb_size`.
  - Profile mapping table `profile_map[]` maps H.266 profile IDs to VA VVC profiles.
  - Sequence/picture flow hooks: `new_sequence`, `new_picture`, `start_picture`, `decode_slice`, `end_picture`, `output_picture`.
  - Parameter conversion helpers: `_fill_vaapi_subpicture`, `_fill_vaapi_alf_aps`, `_fill_vaapi_lmcs_aps`, `_fill_vaapi_scaling_list_aps`, `_fill_ref_pic_index`.
  - Sink caps completion allows `alignment=au` and stream formats `vvc1`, `vvi1`, `byte-stream`.
- **Dependencies**:
  - `GstH266Decoder` parser/DPB/slice header state.
  - VA VVC decode structs/buffer types (`VAPictureParameterBufferVVC`, `VASliceParameterBufferVVC`, APS/tile/slice-struct buffers).
  - `GstVaBaseDec`/`GstVaDecoder` for allocation, negotiation, and submit/decode.
- **Integration role**:
  - Translates parsed VVC syntax state (SPS/PPS/PH/slice/APS/DPB) into VA parameter buffers and submits slices to hardware.
  - Handles dynamic resolution/crop/padding changes and updates `base->need_negotiation`.
- **Risks / edge cases**:
  - High complexity in VVC field mapping; spec/driver mismatches can be subtle.
  - Reference index resolution relies on POC matching into fixed 15-entry VA ref array; missing refs degrade decode robustness.
  - Frequent renegotiation triggers (SPS/PPS cropping/size changes) can stress pipeline behavior.
  - APS/tile/slice-structure loops assume parser state consistency; malformed streams may surface as VA buffer submission failures.
- **Study notes**:
  - Validate field-by-field mapping against VA VVC headers when debugging bitstream issues.
  - Track `base->need_valign` and crop rectangle updates; output dimension vs padded decode surface is a key integration detail.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/va/gstvah266dec.h`

- **Purpose**: Public declaration for H.266 VA decoder registration.
- **Important symbols/configuration**:
  - `gst_va_h266_dec_register(...)`.
- **Dependencies**:
  - `gstvadevice.h`.
- **Integration role**:
  - Device/plugin bootstrap hook for registering `vah266dec` feature.
- **Risks**:
  - Minimal; mostly interface consistency with implementation.
- **Study notes**:
  - Straight counterpart of `gst_va_h266_dec_register` implementation.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/va/gstvajpegdec.c`

- **Purpose**: Implements VA-API JPEG decoder (`vajpegdec`) as a `GstJpegDecoder` subclass with VA-backed output.
- **Important symbols/configuration**:
  - Core type: `GstVaJpegDec` with active `GstVaDecodePicture *pic`.
  - Profile/format helpers: `_get_profile` (SOF0 baseline only), `_get_rt_format` (sampling -> VA RT format map).
  - Decode flow: `new_picture` builds `VAPictureParameterBufferJPEGBaseline`; `decode_scan` submits quant/huffman/slice buffers; `end_picture` submits decode; `output_picture` pushes frame.
  - Negotiation path `gst_va_jpeg_dec_negotiate` reopens decoder when input state changes and handles VA format/caps feature selection.
  - Driver-specific caps adjustments: `_fixup_sink_caps`, `_fixup_src_caps`, `has_internal_nv12_color_convertion`.
- **Dependencies**:
  - `GstJpegDecoder` parsed scan/frame structures.
  - VA JPEG decode parameter structs (`VAPictureParameterBufferJPEGBaseline`, IQ/huffman/slice buffers).
  - VA video format helpers and base decoder utilities.
- **Integration role**:
  - Bridges JPEG parser output to VA decode execution and handles surface/caps negotiation for system-memory and dmabuf paths.
  - Encodes known Intel driver quirks into caps and format behavior.
- **Risks / edge cases**:
  - Limited profile support (baseline SOF0 path).
  - Strong driver-conditional hacks (i965/iHD), including RGB/NV12 special-casing; portability risk across VA stacks.
  - Relies on caps `sampling` value; malformed/incomplete caps can cause `NOT_NEGOTIATED`.
  - Table invalidation strategy assumes parser supplies refreshed quant/huffman data as needed.
- **Study notes**:
  - Debug order: caps/sampling selection -> profile/rt_format choice -> negotiate reopen path -> scan buffer submission.
  - Intel-specific fixups are essential context when behavior differs across machines.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/va/gstvajpegdec.h`

- **Purpose**: Public declaration for JPEG VA decoder registration.
- **Important symbols/configuration**:
  - `gst_va_jpeg_dec_register(...)`.
- **Dependencies**:
  - `gstvadevice.h`.
- **Integration role**:
  - Entry for plugin/device code to register `vajpegdec`.
- **Risks**:
  - Very low; mainly signature/implementation alignment.
- **Study notes**:
  - No additional logic; all behavior is in `gstvajpegdec.c`.

