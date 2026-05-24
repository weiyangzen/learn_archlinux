# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/codecs/gstcodecpicture-private.h

Source group: `group-024379-ff44ae292d02`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/codecs/codecs-prelude.h`
- **Purpose:** Common export/import and API-stability prelude for `gst-codecs` library headers.
- **Important symbols/config:** `GST_USE_UNSTABLE_API` (warning gate), `GST_CODECS_API` (resolves to `GST_API_EXPORT` when `BUILDING_GST_CODECS`, else `GST_API_IMPORT`).
- **Dependencies:** `<gst/gst.h>` and build-time `config.h`-defined export macros.
- **Integration role:** Included by public codec headers to enforce consistent symbol visibility and explicit unstable-API acknowledgement.
- **Risks:** Consumers may ignore warnings and bind against unstable ABI; mis-set `BUILDING_GST_CODECS` can break symbol visibility.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/codecs/gstav1decoder.c`
- **Purpose:** Abstract `GstVideoDecoder` base implementing AV1 stateless decode flow, parser/DPB state handling, and output scheduling.
- **Important symbols/config:** `GstAV1DecoderPrivate`, `_floor_log2`, `gst_av1_decoder_process_sequence`, `gst_av1_decoder_handle_frame`, virtuals (`new_sequence`, `decode_tile`, `output_picture`, etc.), `preferred_output_delay`, `highest_spatial_layer`.
- **Dependencies:** GStreamer video base classes, `gstav1parser`, `gstav1picture`/`GstAV1Dpb`, `GstVecDeque`.
- **Integration role:** Normalizes OBU parsing and reference management; subclasses supply hardware/software backend actions per-picture/tile and final frame output.
- **Risks:** Strong reliance on subclass contract (`g_assert` on mandatory callbacks); malformed OBU ordering fails hard; spatial-layer filtering depends on `operating_point_idc` interpretation; output queue delay errors propagate as flow failures.
- **Study notes:** Core control points are sequence change handling, frame-header creation path (`show_existing_frame` vs new), and delayed output queue draining behavior.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/codecs/gstav1decoder.h`
- **Purpose:** Public API for AV1 decoder base class and subclass virtual interface.
- **Important symbols/config:** `GstAV1Decoder`, `GstAV1DecoderClass`, virtuals (`new_sequence`, `new_picture`, `duplicate_picture`, `start_picture`, `decode_tile`, `end_picture`, `output_picture`, `get_preferred_output_delay`).
- **Dependencies:** `codecs-prelude.h`, `gstav1parser.h`, `gstav1picture.h`, `gst/video/video.h`.
- **Integration role:** Defines subclass extension contract used by concrete decoders (VAAPI/V4L2/etc.).
- **Risks:** `duplicate_picture` is effectively required for `show_existing_frame`; ownership annotations must be followed to avoid frame/picture leaks.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/codecs/gstav1picture.c`
- **Purpose:** AV1 picture miniobject creation and simple AV1 DPB slot management.
- **Important symbols/config:** `gst_av1_picture_new`, `gst_av1_dpb_new/free/clear/add`.
- **Dependencies:** `gstav1picture.h`, private `gst_codec_picture_free`.
- **Integration role:** Provides picture lifecycle + `refresh_frame_flags`-driven reference slot replacement for AV1 decoder base.
- **Risks:** DPB model is fixed-slot replacement only; correctness depends on parser-updated frame header flags.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/codecs/gstav1picture.h`
- **Purpose:** AV1 picture/DPB public data model and inline ref helpers.
- **Important symbols/config:** `GstAV1Picture`, `GstAV1Tile`, `GstAV1Dpb`, inline `ref/unref/replace/clear`, user-data and discontinuity-state helpers.
- **Dependencies:** `gstcodecpicture.h`, AV1 parser types, video types.
- **Integration role:** Shared carrier object between AV1 base decoder and subclasses for per-picture metadata + backend attachments.
- **Risks:** Struct fields are mostly direct/public; misuse of mutable fields can desync parser/DPB assumptions.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/codecs/gstcodecpicture-private.h`
- **Purpose:** Private declaration for common picture free routine.
- **Important symbols/config:** `gst_codec_picture_free`.
- **Dependencies:** `gstcodecpicture.h`, core GStreamer headers.
- **Integration role:** Lets codec-specific picture types share one destructor implementation.
- **Risks:** Private header boundary; external use would couple to non-public ABI.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/codecs/gstcodecpicture.c`
- **Purpose:** Base coded-picture utilities shared across codec picture types.
- **Important symbols/config:** `gst_codec_picture_free`, `gst_codec_picture_set/get_user_data`, `gst_codec_picture_set_discont_state`.
- **Dependencies:** `gstcodecpicture.h`, private header.
- **Integration role:** Centralizes cleanup and metadata hooks used by AV1/H264 picture objects.
- **Risks:** `notify` callbacks run during replacement/free; misuse can cause re-entrancy issues in client-managed payloads.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/codecs/gstcodecpicture.h`
- **Purpose:** Public base struct/API for codec picture miniobjects.
- **Important symbols/config:** `GstCodecPicture` fields (`system_frame_number`, `discont_state`, `user_data`), macros `GST_CODEC_PICTURE_FRAME_NUMBER`, `GST_CODEC_PICTURE_COPY_FRAME_NUMBER`.
- **Dependencies:** GStreamer core/video + `codecs-prelude.h`.
- **Integration role:** Common contract enabling codec-specific picture wrappers to carry frame identity, discont state, and backend-private data.
- **Risks:** ABI-sensitive base struct; direct macro field access means callers can bypass invariants if careless.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/codecs/gsth264decoder.c`
- **Purpose:** Full H.264 stateless decoder base: NAL parsing, SPS/PPS handling, picture lifecycle, DPB/reorder, MMCO, reference-list construction, latency policy.
- **Important symbols/config:** `GstH264DecoderPrivate`, compliance enum/property handling, `gst_h264_decoder_process_sps`, `gst_h264_decoder_parse_slice`, `gst_h264_decoder_finish_picture`, ref-list constructors/modifiers, `get_bump_level`, latency/report state.
- **Dependencies:** `gsth264parser`, `gsth264picture`(+private), `GstVideoDecoder`, `GArray`, `GstVecDeque`.
- **Integration role:** Canonical middle layer between parsed H.264 bitstream semantics and backend-specific decode hooks (`new_sequence/start_picture/decode_slice/end_picture/output_picture`).
- **Risks:** Very stateful with many spec edge paths (interlaced fields, frame-num gaps, MMCO, low-latency bump heuristics); compliance modes intentionally trade strictness for latency; malformed streams can trigger warnings/fallbacks that change output ordering.
- **Study notes:** Trace end-to-end through `handle_frame -> decode_nal -> parse_slice -> start_current_picture -> decode_slice -> finish_picture`; separately study DPB bump criteria and ref list modification logic for B/P slices.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/codecs/gsth264decoder.h`
- **Purpose:** Public API and subclass contract for H.264 decoder base.
- **Important symbols/config:** `GstH264DecoderCompliance`, `GstH264DecoderClass` virtuals, `gst_h264_decoder_set_process_ref_pic_lists`, `gst_h264_decoder_get_picture`.
- **Dependencies:** `codecs-prelude.h`, `gsth264parser.h`, `gsth264picture.h`, video types.
- **Integration role:** Defines behavior knobs (compliance, optional ref-list processing) and required backend callbacks.
- **Risks:** Compliance mode selection materially affects output ordering/latency; subclasses must correctly consume transferred `frame/picture` in `output_picture`.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/codecs/gsth264picture-private.h`
- **Purpose:** Private H.264 picture/DPB extension APIs not exposed in public header.
- **Important symbols/config:** `gst_h264_dpb_get_last_output_poc`, `gst_h264_picture_set_reference`.
- **Dependencies:** `gsth264picture.h`.
- **Integration role:** Used by decoder internals for debug/order tracking and synchronized reference-flag updates across field pairs.
- **Risks:** Private ABI surface; misuse of `other_field` propagation can corrupt reference state.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/codecs/gsth264picture.c`
- **Purpose:** H.264 picture object implementation plus full DPB container/algorithms.
- **Important symbols/config:** `GstH264Dpb` internals (`pic_list`, `max_num_frames`, `max_num_reorder_frames`, `last_output_poc`), DPB APIs (`add/delete_unused/needs_bump/bump/MMCO`), `gst_h264_picture_set_reference`.
- **Dependencies:** `gsth264picture-private.h`, shared `gst_codec_picture_free`, GLib `GArray`.
- **Integration role:** Operational core for reference storage, output order decisions, and memory management control mandated by decoder logic.
- **Risks:** Complex interlaced + MMCO interactions; low-latency bump policy is heuristic and can risk reordering on unusual streams; correctness relies on consistent `needed_for_output/ref` transitions.
- **Study notes:** Focus on `gst_h264_dpb_needs_bump`, `gst_h264_dpb_bump`, and `gst_h264_dpb_perform_memory_management_control_operation` as highest-impact correctness points.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/codecs/gsth264picture.h`
- **Purpose:** Public H.264 picture + DPB model and API.
- **Important symbols/config:** `GstH264Picture` fields (POC, frame_num, reference flags, field pairing), DPB constants/types (`GST_H264_DPB_MAX_SIZE`, `GstH264DpbBumpMode`), full DPB function declarations, ref-check macros.
- **Dependencies:** `gstcodecpicture.h`, `gsth264parser.h`, video types, `codecs-prelude.h`.
- **Integration role:** Shared schema/API underpinning H.264 decoder internals and downstream subclass implementations.
- **Risks:** Large mutable struct is powerful but easy to misuse; external callers must respect ownership rules on DPB query APIs and returned picture refs.

