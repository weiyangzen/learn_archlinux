# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/codecs/gstmpeg2decoder.h

Source group: `group-024380-eb9fcb5f29b6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/codecs/gsth265decoder.c`
- **Purpose:** Abstract `GstVideoDecoder` base for stateless H.265 decode orchestration: parse NALs, track SPS/PPS/VPS, manage DPB/RPS/POC, and delegate actual decode/output to subclass callbacks.
- **Important symbols/config:** `GstH265DecoderPrivate` (core state), dual parsers (`parser` + `preproc_parser`), `level_limits[]` (A.8-derived DPB limits), `preferred_output_delay`, `output_queue`, `process_ref_pic_lists`.
- **Dependencies:** GStreamer video base, `gsth265parser`, `gsth265picture`/`GstH265Dpb`, `GArray`, `GstVecDeque`.
- **Integration role:** Central control-plane between bytestream/packetized input and hardware/software backend subclasses (`new_sequence`, `new_picture`, `start_picture`, `decode_slice`, `end_picture`, `output_picture`).
- **Risks:** Several spec gaps are explicit (`TwoVersionsOfCurrDecPicFlag` TODO, multiple interlace `FIXME`s), SEI parse errors are intentionally ignored, malformed streams can still trigger unusual reference/output order paths.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/codecs/gsth265decoder.h`
- **Purpose:** Public/derivable API for H.265 decoder subclasses.
- **Important symbols/config:** `GstH265Decoder` exposes protected ref-pic-set arrays and counts (`RefPicSet*`, `NumPoc*`) for subclass consumption; class vfunc contract defines full decode lifecycle.
- **Dependencies:** `gsth265parser.h`, `gsth265picture.h`, `GstVideoDecoder`.
- **Integration role:** ABI boundary for stateless implementations (e.g., VAAPI/V4L2/D3D backends) to plug into common stream/DPB logic.
- **Risks:** Protected mutable arrays require subclass discipline; incorrect assumptions about ownership/transfer annotations can leak or double-unref.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/codecs/gsth265picture.c`
- **Purpose:** Implements `GstH265Picture` miniobject and H.265 DPB container/algorithms.
- **Important symbols/config:** `GstH265Dpb` fields (`pic_list`, `max_num_pics`, `num_output_needed`), bump policy (`gst_h265_dpb_needs_bump`, `gst_h265_dpb_bump`), lookup helpers by POC/POC-LSB.
- **Dependencies:** GLib `GArray`, codec-picture private free helper.
- **Integration role:** Storage and bumping backend used by `gsth265decoder.c`.
- **Risks:** DPB correctness depends on caller-maintained `ref/needed_for_output` flags; misuse can stall output or leak stale refs.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/codecs/gsth265picture.h`
- **Purpose:** H.265 picture/slice/DPB data model and helper API.
- **Important symbols/config:** `GstH265Slice` flags (`rap_pic_flag`, `clear_dpb`, etc.), `GstH265Picture` fields for POC/output/ref/interlace metadata, `GST_H265_DPB_MAX_SIZE=16`.
- **Dependencies:** `gstcodecpicture`, H.265 parser types.
- **Integration role:** Shared contract between base decoder and subclasses for per-picture state and references.
- **Risks:** Marked unstable API; direct field access means ABI/API changes can be disruptive across plugins.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/codecs/gsth266decoder.c`
- **Purpose:** Abstract base for stateless H.266/VVC decode flow with SPS-driven reconfiguration, RPL/APS handling, DPB management, and subclass delegation.
- **Important symbols/config:** `GstH266DecoderPrivate`, `level_limits[]` (A.2), `aps_list[]` + `aps_added[][]`, `new_bitstream_or_got_eos`, recovery flags (`no_output_before_recovery_flag`, `gdr_recovery_point_poc`), `preferred_output_delay`.
- **Dependencies:** `gsth266parser`, `gsth266picture`/DPB, `GstQueueArray`.
- **Integration role:** VVC control pipeline: parse NALUs, collect APS dependencies per slice, build ref lists, call subclass decode hooks.
- **Risks:** Explicit TODOs (`parse_sei`, EOS drain comment), inter-layer references currently unsupported (`GST_FLOW_NOT_SUPPORTED`), stream anomalies (multi-slice PH inconsistencies) only warned.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/codecs/gsth266decoder.h`
- **Purpose:** H.266 decoder class/interface declaration.
- **Important symbols/config:** Protected `aps_list`, `RefPicList`/POC tables, per-list activity counts (`NumRefIdxActive`), scaling/RPR-related arrays.
- **Dependencies:** `gsth266parser.h`, `gsth266picture.h`, `GstVideoDecoder`.
- **Integration role:** Defines subclass callback contract parallel to H.265 but aligned to VVC structures.
- **Risks:** Ref-list arrays are non-owning pointers; subclasses must treat lifetime carefully.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/codecs/gsth266picture.c`
- **Purpose:** Implements `GstH266Picture` miniobject and H.266 DPB mechanics.
- **Important symbols/config:** DPB bump criteria mirrors spec C.5.2.x (`num_output_needed`, latency counters, max buffering), helpers for marking non-ref/non-output and POC lookups.
- **Dependencies:** GLib `GArray`, codec-picture core.
- **Integration role:** Core buffer/reference store used by H.266 base decoder.
- **Risks:** Reference/output flags are externally driven; wrong ordering of mark/add/bump can corrupt decode order behavior.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/codecs/gsth266picture.h`
- **Purpose:** Public structs and DPB API for H.266 picture decode state.
- **Important symbols/config:** `GstH266Slice` per-picture flags (`first_slice`, recovery/clear flags), `GstH266Picture` includes PPS crop/size overrides plus `ff_info`.
- **Dependencies:** VVC parser types, `gstcodecpicture`.
- **Integration role:** Shared typed state consumed by decoder base and backend subclass.
- **Risks:** Unstable API warning; direct struct coupling to parser layout increases churn risk.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/codecs/gstmpeg2decoder.c`
- **Purpose:** Stateless MPEG-2 decode base class handling packet parsing, sequence/picture state machine, field pairing, DPB output ordering, and PTS synthesis.
- **Important symbols/config:** `PTSGenerator` (`_pts_sync/_pts_eval`), `GstMpeg2DecoderState` bitmask, per-sequence caches (`seq_hdr/ext/display/scalable`, quant matrix), `need_to_drain/seq_changed`, `preferred_output_delay`.
- **Dependencies:** `gstmpegvideoparser`, `gstmpeg2picture` DPB, `GstVecDeque`.
- **Integration role:** Converts MPEG packet stream into coherent picture lifecycle callbacks (`new_sequence`, `start_picture`, `decode_slice`, `end_picture`, `output_picture`).
- **Risks:** Complex state transitions; malformed ordering of headers/extensions/slices causes hard errors; interlaced first/second-field handling has warning-based recovery paths that can drop/reshape frames.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/codecs/gstmpeg2decoder.h`
- **Purpose:** MPEG-2 decoder subclass API.
- **Important symbols/config:** Adds `new_field_picture` and `start_picture(prev,next)` hooks beyond common lifecycle; `new_sequence` includes multiple extension structs.
- **Dependencies:** MPEG video parser + MPEG-2 picture API + video decoder base.
- **Integration role:** Contract for backends that need explicit field-picture and neighbor-reference context.
- **Risks:** More callback surface increases subclass correctness burden, especially field/interlace paths.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/codecs/gstmpeg2picture.c`
- **Purpose:** Implements `GstMpeg2Picture` and a small MPEG-2 DPB model.
- **Important symbols/config:** DPB is minimal (`ref_pic_list[2]`, `new_pic`), bump chooses lowest-POC output candidate, reference retention based on I/P (`GST_MPEG2_PICTURE_IS_REF`).
- **Dependencies:** codec-picture private free path, MPEG-2 picture header types.
- **Integration role:** Supports MPEG-2 decoder’s output ordering and neighbor selection.
- **Risks:** DPB is intentionally compact; edge cases in reordering/field streams rely heavily on upstream state correctness.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/codecs/gstmpeg2picture.h`
- **Purpose:** MPEG-2 slice/picture/DPB types and inline helpers.
- **Important symbols/config:** `GstMpeg2Slice` bundles parsed headers + packet span (`sc_offset`, `size`); `GstMpeg2Picture` tracks output need, field pairing, POC/TSN/type/structure.
- **Dependencies:** MPEG parser + codec picture + video flags.
- **Integration role:** Common data contract across MPEG-2 base decoder/subclasses.
- **Risks:** Pointer members in `GstMpeg2Slice` are non-owning and only valid for decode-time scope.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/codecs/gstvp8decoder.c`
- **Purpose:** Stateless VP8 decode base class: parse frame header, enforce keyframe bootstrap, manage 3 reference pictures (last/golden/alt), delegate decode, and queue outputs.
- **Important symbols/config:** `wait_keyframe`, `had_sequence`, `gst_vp8_decoder_check_codec_change`, `gst_vp8_decoder_update_reference`, `preferred_output_delay`, delayed `output_queue`.
- **Dependencies:** `gstvp8parser`, `gstvp8picture`, `GstVecDeque`, video decoder base.
- **Integration role:** Lightweight orchestration layer for subclass implementations that actually decode picture payload.
- **Risks:** Non-key frames are dropped until first keyframe; parser/header failure is fatal per-frame; reference update logic assumes compliant refresh/copy flags.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/codecs/gstvp8decoder.h`
- **Purpose:** VP8 decoder class API and protected reference-picture state.
- **Important symbols/config:** Exposes `last_picture`, `golden_ref_picture`, `alt_ref_picture`; lifecycle callbacks (`new_sequence/new_picture/start/decode/end/output`) plus optional output-delay query.
- **Dependencies:** VP8 parser/picture types and `GstVideoDecoder`.
- **Integration role:** Backend-facing ABI for stateless VP8 decode implementations.
- **Risks:** Callback docs mention subclass must consume frames properly; ownership mistakes are easy failure points.

