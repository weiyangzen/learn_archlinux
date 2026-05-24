# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/msdk/gstmsdkdecproputil.c

Source group: `group-024577-16af29ec5bd1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/msdk/gstmsdkdec.c`
- **Purpose:** Base Intel MSDK/oneVPL video decoder implementation (`GstMsdkDec`) for GStreamer, handling lifecycle, caps negotiation, memory/pool strategy, async decode tasking, and frame output.
- **Important symbols/config:** `G_DEFINE_TYPE(GstMsdkDec, ...)`, `MsdkDecTask`, `gst_msdkdec_handle_frame()`, `gst_msdkdec_negotiate()`, `gst_msdkdec_init_decoder()`, `gst_msdkdec_decide_allocation()`, `gst_msdkdec_drain()`, properties `hardware` and `async-depth`.
- **Dependencies:** GStreamer video decoder APIs, MFX decode APIs (`MFXVideoDECODE_*`), `gstmsdkcontext*`, `gstmsdkallocator*`, `gstmsdkcaps*`, plus VA/DMABuf on Linux or D3D11 on Windows.
- **Integration role:** Acts as common engine used by codec-specific decoders (H.264/H.265/etc.) via class hooks (`configure`, `post_configure`, `preinit_decoder`, `postinit_decoder`), while subclasses set codec IDs/plugins and optional ext buffers.
- **Risks:** Complex renegotiation/reset paths (dynamic resolution, `MFX_ERR_INCOMPATIBLE_VIDEO_PARAM`), surface lifetime bookkeeping (`locked_msdk_surfaces`), mixed downstream allocator behavior (`do_copy` fallback), and timing/frame matching logic (PTS vs MFX timestamps) are error-prone.
- **Study notes:** Focus on control flow in `handle_frame()` (header decode → negotiate → async decode loop), surface acquisition/recycling, and allocation decision branches (own pool vs downstream pool vs copy-to-system-memory).

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/msdk/gstmsdkdec.h`
- **Purpose:** Public/private base decoder type definitions and shared state layout for MSDK decoder subclasses.
- **Important symbols/config:** `GstMsdkDec` struct fields for context, `mfxVideoParam`, pool state, surface tracking, renegotiation flags, extra ext-buffers arrays (`MAX_BS_EXTRA_PARAMS`, `MAX_VIDEO_EXTRA_PARAMS`), `error_report` (MFX >= 1025).
- **Dependencies:** `msdk.h`, `gstmsdkcontext.h`, `gstmsdkcaps.h`, decoder property/util headers.
- **Integration role:** Contract between base decoder implementation and codec-specific subclasses; subclasses inherit and override function pointers in `GstMsdkDecClass`.
- **Risks:** Large mutable shared struct increases coupling; many flags (`do_renego`, `do_realloc`, `force_reset_on_res_change`, `sfc`, `do_copy`) can interact in subtle ways.
- **Study notes:** Track which fields are base-owned vs subclass-owned and when fields are valid (pre/post init, pre/post negotiation).

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/msdk/gstmsdkdecproputil.c`
- **Purpose:** Small helper module to install decoder subclass properties and check mutability state.
- **Important symbols/config:** `gst_msdkdec_prop_install_output_oder_property()` (note spelling), `gst_msdkdec_prop_install_error_report_property()`, `gst_msdkdec_prop_check_state()`.
- **Dependencies:** GObject property system, enum types from `msdk-enums.h`.
- **Integration role:** Reused by H.264/H.265 decoders for consistent property installation and state checks.
- **Risks:** Minimal logic; main risk is property naming/ID mismatch across subclass code.
- **Study notes:** Confirms output-order/error-report are optional subclass-installed properties, not base-installed in `gstmsdkdec.c`.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/msdk/gstmsdkdecproputil.h`
- **Purpose:** Declarations/constants for decoder property helper utilities.
- **Important symbols/config:** property defaults (`PROP_OUTPUT_ORDER_DEFAULT`, `PROP_ERROR_REPORT_DEFAULT`), shared property ID enum (`GST_MSDKDEC_PROP_*`).
- **Dependencies:** `msdk-enums.h`, GStreamer/GObject types.
- **Integration role:** Centralizes property IDs used by base + subclasses to avoid divergence.
- **Risks:** Enum ordering must stay compatible with all users.
- **Study notes:** The helper function name includes `output_oder` typo and is used consistently.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/msdk/gstmsdkenc.c`
- **Purpose:** Base Intel MSDK/oneVPL video encoder implementation (`GstMsdkEnc`) handling encoder init/reinit, task-based async encode, memory import/copy paths, allocation proposals, common property plumbing, and extended coding options.
- **Important symbols/config:** `gst_msdkenc_init_encoder()`, `ensure_bitrate_control()`, `gst_msdkenc_encode_frame()`, `gst_msdkenc_finish_frame()`, `gst_msdkenc_flush_frames()`, `gst_msdkenc_set_common_property()`, `gst_msdkenc_install_common_properties()`, ext options (`option2`, `option3`, `ext-coding-props`).
- **Dependencies:** GStreamer `GstVideoEncoder`, MFX encode APIs (`MFXVideoENCODE_*`), msdk context/allocator/caps helpers, VA or D3D11 backends.
- **Integration role:** Shared engine for codec-specific encoders (e.g., H.264) via class hooks (`set_format`, `configure`, `set_src_caps`, `need_reconfig`, `set_extra_params`, `is_format_supported`).
- **Risks:** Reconfig while streaming (`reconfig` flag), ROI/stateful per-frame controls, frame-task matching by timestamps, and upload/copy fallback paths can cause latency, ordering, or memory bugs if mismatched.
- **Study notes:** Read path in order: `set_format()` → `init_encoder()` → `handle_frame()` → `encode_frame()` → `finish_frame()`, then inspect dynamic property update helpers that trigger reconfiguration.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/msdk/gstmsdkenc.h`
- **Purpose:** Base encoder type/class declarations, shared property enum, and helper APIs for common property handling and ROI/ext options.
- **Important symbols/config:** `GstMsdkEnc` state (context, tasks, pools, rate-control props, ext options, `reconfig`), `GstMsdkEncClass` hooks, `MsdkEncTask`, `GST_MSDKENC_PROP_*` enum, `check_update_property_*` macros.
- **Dependencies:** MFX headers, GStreamer video encoder API, msdk context/caps helpers.
- **Integration role:** Defines ABI/contracts used by codec-specific encoders and base implementation.
- **Risks:** Very broad shared state increases subclass coupling; property enum changes are high-impact.
- **Study notes:** Map each property to where it is consumed in `gstmsdkenc.c` and subclass configure code.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/msdk/gstmsdkh264dec.c`
- **Purpose:** H.264 decoder subclass registration and codec-specific configuration on top of `GstMsdkDec`.
- **Important symbols/config:** `gst_msdkh264dec_configure()` sets `CodecId=MFX_CODEC_AVC`, applies deprecated `DecodedOrder` property, optionally attaches `MFX_EXTBUFF_DECODE_ERROR_REPORT`; class installs `output-order` and optional `report-error`.
- **Dependencies:** Base decoder + property util + caps template helper.
- **Integration role:** Thin specialization layer providing H.264 codec setup, pad templates/caps, and plugin feature registration as `msdkh264dec`.
- **Risks:** Reliance on deprecated `DecodedOrder`; property behavior gated by MFX version for error-report support.
- **Study notes:** Most heavy logic is inherited from base decoder; this file is mainly configure/registration glue.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/msdk/gstmsdkh264dec.h`
- **Purpose:** H.264 decoder subclass type declaration.
- **Important symbols/config:** `GstMsdkH264Dec` extends base with `output_order`; register function prototype.
- **Dependencies:** `gstmsdkdec.h`.
- **Integration role:** Minimal subclass surface to expose codec-specific property/state.
- **Risks:** Low; mostly structural.
- **Study notes:** Confirms only extra instance field is output ordering mode.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/msdk/gstmsdkh264enc.c`
- **Purpose:** H.264 encoder subclass specialization over `GstMsdkEnc`, including profile/level negotiation, H.264-specific coding options, SEI insertion (frame packing + closed captions), and ROI-driven reconfig hooks.
- **Important symbols/config:** `gst_msdkh264enc_configure()`, `gst_msdkh264enc_set_format()`, `gst_msdkh264enc_set_src_caps()`, `gst_msdkh264enc_pre_push()`, ROI hooks (`need_reconfig`, `set_extra_params`), large property set (CABAC, pyramids, tune, QP bounds, intra-refresh, deblock, pic-timing-sei).
- **Dependencies:** Base encoder, `gst/codecparsers/gsth264parser.h`, pbutils (`gst_codec_utils_h264_get_level_idc`), H.264 SEI helpers.
- **Integration role:** Supplies codec-specific MFX ext buffers and output bitstream metadata while reusing base async encode/memory flow.
- **Risks:** SEI insertion mutates output AUs post-encode; ROI-triggered reinit frequency can impact performance; inter-property interactions (`low-power` deprecated vs `tune`, B/P pyramid vs GOP/reference constraints) can produce unexpected configs.
- **Study notes:** Validate property-to-MFX mapping carefully; follow `set_property` updates that set `reconfig`, then see how `handle_frame` in base responds.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/msdk/gstmsdkh264enc.h`
- **Purpose:** H.264 encoder subclass type/state declaration.
- **Important symbols/config:** `GstMsdkH264Enc` adds `mfxExtCodingOption option`, double-buffered ROI state, H.264 controls/properties, parser + SEI caches.
- **Dependencies:** `gstmsdkenc.h`, H.264 parser API.
- **Integration role:** Holds per-codec state consumed by H.264 subclass config and pre-push logic.
- **Risks:** State-heavy struct; stale SEI/parser/ROI state across reconfig must be managed correctly.
- **Study notes:** Useful map of all H.264-only knobs and runtime caches.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/msdk/gstmsdkh265dec.c`
- **Purpose:** H.265 decoder subclass over `GstMsdkDec`, adding HEVC plugin loading and codec-specific registration/caps.
- **Important symbols/config:** `gst_msdkh265dec_configure()` loads HW/SW HEVC plugin UID (`MFX_PLUGINID_HEVCD_*`), sets `CodecId=MFX_CODEC_HEVC`, `DecodedOrder`, optional decode error-report ext buffer.
- **Dependencies:** Base decoder, msdk plugin-loading utility, property util, caps template helper.
- **Integration role:** Registers `msdkh265dec` and prepares HEVC decode session prerequisites before base decode flow runs.
- **Risks:** Plugin load failure blocks decode; same deprecated `DecodedOrder` dependence as H.264; MFX-version-gated error reporting.
- **Study notes:** Compare with H.264 decoder file: key extra is explicit plugin loading and broader advertised output formats.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/msdk/gstmsdkh265dec.h`
- **Purpose:** H.265 decoder subclass type declaration.
- **Important symbols/config:** `GstMsdkH265Dec` with `output_order`; register prototype.
- **Dependencies:** `gstmsdkdec.h`.
- **Integration role:** Thin type wrapper for codec-specific decoder.
- **Risks:** Low; mainly declaration glue.
- **Study notes:** Mirrors H.264 decoder header structure almost exactly.

