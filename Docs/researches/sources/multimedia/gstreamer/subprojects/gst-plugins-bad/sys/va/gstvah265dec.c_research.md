# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/va/gstvah265dec.c

Source group: `group-024608-2e8038fca244`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [gstvah264enc.c](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/va/gstvah264enc.c)

- **Purpose:** Implements VA-API H.264 encoder elements (`vah264enc`, `vah264lpenc`) on top of `GstVaBaseEnc`, including capability negotiation, profile/level choice, GOP/reorder logic, rate control, VA parameter packing, and bitstream header generation.
- **Important symbols/configuration:** `GstVaH264Enc` state (properties, `gop`, `rc`, `sequence_hdr`), `GstVaH264EncFrame` per-frame metadata, property table (`key-int-max`, `b-frames`, `ref-frames`, `qpi/qpp/qpb`, `rate-control`, `bitrate`, `target-usage`, `cpb-size`, `aud`, `cc-insert`, etc.), constants like `MAX_GOP_SIZE`, header size bounds, HRD scaling (`SX_BITRATE`, `SX_CPB_SIZE`).
- **Key processing flow:** reconfig path (`_decide_profile` -> `_validate_parameters` -> `_ensure_rate_control` -> `_generate_gop_structure` -> `_calculate_level` -> `_calculate_coded_size` -> `_init_packed_headers` -> open VA encoder), frame reorder (`_push_one_frame`/`_pop_one_frame`), encode (`_encode_one_frame`) with SPS/PPS/slice/AUD/SEI assembly and VA param submission.
- **Dependencies:** GStreamer core/video codec APIs, H.264 bitwriter (`gsth264bitwriter.h`), VA helpers (`gstvaencoder`, `gstvabaseenc`, `gstvadisplay_*`, `gstvaprofile`), libva H.264 encode structs and packed-header capabilities.
- **Integration role:** Core H.264 VA encoder backend for this plugin family; dynamically registers hardware-specific element names and rate-control enum type per device/entrypoint.
- **Risks/constraints:** only progressive encoding and 4:2:0 input are supported; many capability fallbacks silently mutate requested settings (profile, CABAC/DCT8x8, refs/B-frames, trellis, rate control); complex GOP/pyramid + reference replacement logic is correctness-sensitive; TODOs remain for lookahead, field/stereo, weighted B prediction, latency modeling.
- **Study notes:** Focus on reconfig and property normalization first, then GOP map generation, then how reference lists are built and reordered into VA slice params; compare `PROP_*` values vs runtime-mutated `self->gop`/`self->rc` to understand user-visible behavior.

## [gstvah264enc.h](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/va/gstvah264enc.h)

- **Purpose:** Public-local declaration for H.264 VA encoder registration entry point.
- **Important symbols/configuration:** `gst_va_h264_enc_register(plugin, device, sink_caps, src_caps, rank, entrypoint)`.
- **Dependencies:** `gstvadevice.h` types (`GstVaDevice`, VA entrypoint).
- **Integration role:** Called by plugin initialization to register per-device/per-entrypoint H.264 encoder elements.
- **Risks:** Minimal; API surface is narrow, but correctness depends on caller-provided caps/device/entrypoint.
- **Study notes:** Treat as module boundary; real behavior is in `gstvah264enc.c`.

## [gstvah265dec.c](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/va/gstvah265dec.c)

- **Purpose:** Implements VA-API H.265 decoder element (`vah265dec`) by bridging `GstH265Decoder` parsed state into VA picture/slice/IQ buffers and output surfaces.
- **Important symbols/configuration:** `GstVaH265Dec` (`dpb_size`, cached `pic_param`, `WpOffsetHalfRangeC`, `prev_slice`), profile helpers (`_is_range_extension_profile`, `_is_screen_content_ext_profile`), profile map table (`GstH265Profile` -> `VAProfileHEVC*`), caps completion for `alignment=au` and stream-format list.
- **Key processing flow:** sequence handling (`gst_va_h265_dec_new_sequence`) chooses VA profile/rt-format and renegotiation; picture start fills `VAPictureParameterBufferHEVCExtension` (+rext/scc + scaling lists); slice decode caches one slice and submits previous slice on next call/end-picture; end-picture marks last-slice and submits decode; output path wraps VA surface buffer to downstream frame.
- **Dependencies:** `GstH265Decoder` parser/DPB/reference sets, VA decoder API wrappers (`gst_va_decoder_*`, `gst_va_base_dec_*`), HEVC VA structs including extension structs.
- **Integration role:** Hardware decode endpoint for H.265 in VA plugin stack, with support for NV12 and P010 output paths and optional HEVC range/screen-content extension fields.
- **Risks/constraints:** relies on precise slice submission ordering via `prev_slice`; ref-list/index resolution depends on matching POC in populated VA reference frame table; parser/API gaps noted in comments (e.g., assumptions for offset precision); TODO list indicates gaps (interlaced/multiview/SCC buffer specifics, comment says 10-bit TODO although code already maps 10/12-bit formats).
- **Study notes:** Understand the “submit previous slice” pattern first, then inspect `start_picture` VA param fill and reference-frame population; verify how negotiation triggers when SPS/crop/profile/rt-format changes.

## [gstvah265dec.h](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/va/gstvah265dec.h)

- **Purpose:** Public-local declaration for H.265 VA decoder registration entry point.
- **Important symbols/configuration:** `gst_va_h265_dec_register(plugin, device, sink_caps, src_caps, rank)`.
- **Dependencies:** `gstvadevice.h` and plugin registration types.
- **Integration role:** Entry used during plugin/device discovery to expose `vah265dec`.
- **Risks:** Minimal; mostly a linkage/API contract header.
- **Study notes:** Use as the top-level hook when tracing plugin registration flow into `gstvah265dec.c`.

