# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/closedcaption/gstcodecseiinserter.h

Source group: `group-024441-427b3a7fca7e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/closedcaption/gstcea608mux.c`
- **Purpose:** `GstAggregator` element (`cea608mux`) that merges two raw CEA-608 fields (`cc1` field 0 + `cc3` field 1) into `s334-1a` output at negotiated framerate.
- **Important symbols/config:**
  - Pad templates: request sinks `cc1`/`cc3`, always src with `closedcaption/x-cea-608,format=s334-1a`.
  - Property `force-live` (construct-only) forwards to `GstAggregator` live timeout behavior.
  - Core flow: `find_best_pad()`, `gst_cea608_mux_aggregate()`, `finish_s334_both_fields()`, `take_s334_both_fields()`.
  - Uses `CCBuffer` padding strategy (`VALID | INPUT_REMOVE`) and output padding enabled.
- **Dependencies:** GStreamer base/video/aggregator APIs + local `ccutils` (`cc_buffer_*`, `cdp_fps_entry_from_fps`, `drop_ccp_from_cc_data`).
- **Integration role:** Caption mux stage for pipelines producing split field raw-608 streams and needing packed S334-1A output.
- **Risks/edge cases:**
  - Timestamp scheduling depends on sink segment running-time conversion; mis-segmented input can stall/flush oddly.
  - `take_s334_both_fields()` assumes line offset 0 when rewriting first byte.
  - EOS handling emits buffered residual captions, but timing continuity relies on `n_output_buffers`.
- **Study notes:** Compare behavior with `GstAggregator` timeout semantics and `min-upstream-latency` in live pipelines.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/closedcaption/gstcea608mux.h`
- **Purpose:** Type and instance definition for `GstCea608Mux`.
- **Important symbols/config:** `GstCea608Mux` state fields: `CCBuffer *cc_buffer`, `earliest_input_running_time`, `start_time`, `n_output_buffers`, `cdp_fps_entry`.
- **Dependencies:** `GstAggregator` base class + `ccutils.h`.
- **Integration role:** Shared ABI for element registration and state layout used by `gstcea608mux.c`.
- **Risks:** Struct state is timing-sensitive; external edits must preserve reset/flush invariants.
- **Study notes:** Follow how each state member is reset in `stop/flush` and consumed in `aggregate`.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/closedcaption/gstclosedcaption.c`
- **Purpose:** Plugin entrypoint registering closed-caption elements in one module.
- **Important symbols/config:** `closedcaption_init()` initializes `ccutils` debug category and registers `cccombiner`, `cea608mux`, converter/extractor/line21/h26x inserter/extractor elements.
- **Dependencies:** All element headers plus `GST_PLUGIN_DEFINE`.
- **Integration role:** Central glue making these element factories available at runtime.
- **Risks:** Uses `ret |= GST_ELEMENT_REGISTER(...)`; registration failure behavior depends on macro return conventions.
- **Study notes:** Good map of module surface area and element names exposed to pipeline users.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/closedcaption/gstcodecseiinserter.c`
- **Purpose:** Abstract base element for codec SEI insertion workflow (H.264/H.265 subclasses).
- **Important symbols/config:**
  - Enums/types: `GstCodecSEIInsertMetaOrder` (`decode`/`display`), `GstCodecSEIInsertType` flags (`CC`, `UNREGISTERED`).
  - Properties: `caption-meta-order`, `remove-caption-meta`, `sei-types`, `remove-sei-unregistered-meta`.
  - Virtuals used: `start/stop/set_caps/get_num_buffered/push/pop/drain/insert_sei`.
  - Event serialization strategy via `current_frame_events`.
- **Dependencies:** GStreamer core/video (`GstVideoCodecFrame`, caption meta, unregistered SEI meta), subclass callbacks.
- **Integration role:** Handles generic chain/event/query/latency/meta-copy-remove logic; codec-specific bitstream operations delegated to subclasses.
- **Risks/edge cases:**
  - Mutex protects property/state reads, but long operations inside lock include meta extraction + `insert_sei`.
  - `push` failure currently returns `GST_FLOW_OK` with logged error (possible silent degradation).
  - Reordering path can remove/re-add metas; correctness depends on subclass frame mapping.
- **Study notes:** Understand this first; H264/H265 inserters mostly adapt reorder+SEI encoding details.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/closedcaption/gstcodecseiinserter.h`
- **Purpose:** Public/semipublic API for abstract codec SEI inserter and subclass contract.
- **Important symbols/config:**
  - `GstCodecSEIInserterClass` virtual function table.
  - `GstCodecSEIInsertType` flags and `GST_CODEC_SEI_INSERT_ALL`.
  - Shared property ID enum for subclasses.
  - Helper setters/getters for sei-types and removing unregistered meta.
- **Dependencies:** `gst/video/video.h` for frame/meta types.
- **Integration role:** Common interface used by h264/h265 inserter subclasses.
- **Risks:** ABI-sensitive virtual signatures and property IDs must remain consistent.
- **Study notes:** Subclass implementation checklist is directly encoded by class virtuals.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/closedcaption/gsth264ccextractor.c`
- **Purpose:** `h264ccextractor` decoder-like filter that emits caption buffers in display order from H.264 stream.
- **Important symbols/config:**
  - Inherits `GstH264Decoder`; src caps are closedcaption formats (608 raw/s334-1a, 708 cc_data/cdp).
  - Uses `cur_data` (per-input captions) and `out_data` (display-order output queue) via `GstVecDeque`.
  - Negotiation updates on caption type/fps changes.
  - GAP event emitted when a decoded picture has no caption payload.
- **Dependencies:** `gst/codecs` H.264 decoder base classes + `GstVideoCaptionMeta`.
- **Integration role:** Pulls caption metas attached to encoded video frames and outputs standalone caption stream aligned to display order.
- **Risks:** Assumes upstream provides metas; no direct SEI parse here. Field-pair logic can be tricky for interlaced split-frame cases.
- **Study notes:** Compare with H265 counterpart; architecture is nearly identical.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/closedcaption/gsth264ccextractor.h`
- **Purpose:** Final type declaration for `GstH264CCExtractor`.
- **Important symbols/config:** `G_DECLARE_FINAL_TYPE(..., GstH264Decoder)` and element register declaration.
- **Dependencies:** `gsth264decoder.h`.
- **Integration role:** Minimal type exposure for plugin registration and compilation linkage.
- **Risks:** None beyond standard macro ABI consistency.
- **Study notes:** Behavior is all in `.c`.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/closedcaption/gsth264reorder.c`
- **Purpose:** H.264 reorder/DPB utility for SEI inserter path; maps display/decode order and strips existing caption SEI before reinsertion.
- **Important symbols/config:**
  - Core object `GstH264Reorder` with parser, DPB, frame/output queues, current picture/slice state, latency.
  - Spec-heavy logic: SPS/PPS parsing, POC calculation (types 0/1/2), frame-num gap handling, MMCO, sliding window marking, bumping.
  - `gst_h264_reorder_remove_caption_sei()` removes CEA-708 registered-user-data SEI from AU.
  - `gst_h264_reorder_insert_sei()` injects newly constructed SEI NAL.
- **Dependencies:** `gst/codecparsers` + `gst/codecs` H.264 parser/picture/DPB internals.
- **Integration role:** Backend engine for `h264ccinserter` when `caption-meta-order=display` (or pass-through when reorder disabled).
- **Risks/edge cases:**
  - Complex spec-state transitions; malformed streams can trigger warnings and fallback behaviors.
  - Buffer reconstruction duplicates memory per NAL; potential overhead on high bitrate streams.
  - Error path removes frame from queue and decrements counters; must stay consistent with caller expectations.
- **Study notes:** Focus on three paths: `set_caps`, `push`, and caption SEI strip/reinsert.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/closedcaption/gsth264reorder.h`
- **Purpose:** Public API for H.264 reorder helper object.
- **Important symbols/config:** lifecycle/dataflow calls: `new`, `set_caps`, `push`, `pop`, `drain`, `get_num_buffered`, `insert_sei`, plus `gst_h264_reorder_is_cea708_sei`.
- **Dependencies:** GStreamer core/video.
- **Integration role:** Consumed by H.264 inserter element implementation.
- **Risks:** API assumes caller-managed frame ownership discipline.
- **Study notes:** `push`+`pop` contract mirrors queue-style decoder pipelines.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/closedcaption/gsth264seiinserter.c`
- **Purpose:** Implements `h264ccinserter` and `h264seiinserter` elements on top of `GstCodecSEIInserter`.
- **Important symbols/config:**
  - `GstH264CCInserter` wires virtuals to `GstH264Reorder`.
  - `insert_sei` builds H.264 SEI messages from metas:
    - `GstVideoCaptionMeta` (`CEA708_RAW`) -> registered user data (`GA94`, type code 3).
    - `GstVideoSEIUserDataUnregisteredMeta` -> unregistered SEI payload.
  - `h264seiinserter` subclass adds exposed `sei-types` and `remove-sei-unregistered-meta`, defaulting to ALL.
- **Dependencies:** `gstcodecseiinserter`, `gsth264reorder`, H264 parser structures, video SEI meta APIs.
- **Integration role:** Production element users place in encoded H.264 pipeline to write SEI from buffer metas.
- **Risks:** Caption insertion assumes payload length multiple of 3 for cc_count derivation; malformed meta sizes may encode inconsistent cc_count.
- **Study notes:** Distinction: `h264ccinserter` (CC-focused default) vs `h264seiinserter` (generic SEI types).

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/closedcaption/gsth264seiinserter.h`
- **Purpose:** Type declarations for H.264 CC inserter and H.264 generic SEI inserter.
- **Important symbols/config:** Struct members `reorder`, `sei_array` in `GstH264CCInserter`; subtype `GstH264SEIInserter`.
- **Dependencies:** base inserter + reorder headers.
- **Integration role:** ABI declarations used by plugin and subclass code.
- **Risks:** Uses older `G_TYPE_INSTANCE_GET_CLASS` macros (legacy style); consistency required.
- **Study notes:** Shows inheritance layering clearly.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/closedcaption/gsth265ccextractor.c`
- **Purpose:** H.265 equivalent of `h264ccextractor`; outputs caption stream in display order.
- **Important symbols/config:** Inherits `GstH265Decoder`; same `cur_data`/`out_data` queueing, dynamic caps renegotiation, GAP generation when no captions.
- **Dependencies:** H.265 decoder base classes + video caption metadata APIs.
- **Integration role:** Extractor for encoded H.265 workflows carrying caption meta.
- **Risks:** Same as H264 extractor: metadata availability and reorder correctness depend on decoder picture callbacks.
- **Study notes:** Nearly one-to-one pattern with H264 version; useful for cross-checking behavior regressions.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/closedcaption/gsth265ccextractor.h`
- **Purpose:** Final type declaration for H.265 CC extractor.
- **Important symbols/config:** `G_DECLARE_FINAL_TYPE(..., GstH265Decoder)`.
- **Dependencies:** `gsth265decoder.h`.
- **Integration role:** Compile-time type exposure + element registration.
- **Risks:** Minimal.
- **Study notes:** Functional logic resides in `.c`.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/closedcaption/gsth265reorder.c`
- **Purpose:** H.265 reorder/DPB helper for SEI insertion with optional decode/display order correction and caption-SEI stripping.
- **Important symbols/config:**
  - Large state machine around parser + `GstH265Dpb`, RPS derivation (`PocSt*`, `PocLt*`, `RefPicSet*`), POC tracking, IRAP/EOS rules.
  - Two-parser design (`parser` + `preproc_parser`) for staged parse/link/update.
  - `gst_h265_reorder_remove_caption_sei()` strips CEA708 registered SEI from prefix/suffix SEI NALUs.
  - Latency derived from SPS max reorder pics and fps.
- **Dependencies:** H.265 parser/DPB APIs and utility from H.264 reorder (`gst_h264_reorder_is_cea708_sei`).
- **Integration role:** Backend for `h265ccinserter`/`h265seiinserter`.
- **Risks/edge cases:**
  - Very stateful; slice parsing and RPS derivation are fragile under malformed bitstreams.
  - Frame-state reset timing is critical (`gst_h265_reorder_reset_frame_state`).
  - Memory/copy overhead from AU reconstruction similar to H264 path.
- **Study notes:** Key checkpoints: `parse_nalu` -> buffered `nalu[]` decode pass -> `start_current_picture` -> `finish_picture`.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/closedcaption/gsth265reorder.h`
- **Purpose:** Public API for H.265 reorder helper.
- **Important symbols/config:** same queue-style contract as H.264 reorder (`new/set_caps/push/pop/drain/get_num_buffered/insert_sei`).
- **Dependencies:** GStreamer core/video.
- **Integration role:** Adapter boundary between generic inserter base and H.265 bitstream logic.
- **Risks:** Caller misuse of frame ownership/order can desync queues.
- **Study notes:** Symmetry with H264 API simplifies shared inserter architecture.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/closedcaption/gsth265seiinserter.c`
- **Purpose:** Implements `h265ccinserter` and `h265seiinserter` atop abstract codec SEI inserter.
- **Important symbols/config:**
  - `GstH265CCInserter` delegates to `GstH265Reorder`.
  - Builds H.265 SEI messages from caption metas and unregistered SEI metas.
  - Subclass `h265seiinserter` exposes `sei-types` and `remove-sei-unregistered-meta`, default ALL.
- **Dependencies:** `gstcodecseiinserter`, `gsth265reorder`, H.265 parser SEI types, video SEI meta APIs.
- **Integration role:** Encoded H.265 stream mutator writing SEI from per-buffer metadata.
- **Risks:** Same payload-shape assumptions as H264 (`cc_count` from size/3); malformed metadata can yield nonconformant SEI payloads.
- **Study notes:** Closely parallels H264 inserter; differences mostly in H.265 SEI constructors and reorder backend.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/closedcaption/gsth265seiinserter.h`
- **Purpose:** Type declarations for H.265 CC inserter and generic H.265 SEI inserter.
- **Important symbols/config:** `GstH265CCInserter` fields `reorder`, `sei_array`; subtype `GstH265SEIInserter`.
- **Dependencies:** codec SEI inserter + H.265 reorder headers.
- **Integration role:** ABI for registration, subclassing, and cross-file linkage.
- **Risks:** Same legacy macro style caveat as H264 header.
- **Study notes:** Mirrors H264 header; useful for side-by-side maintenance.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/closedcaption/gstline21dec.c`
- **Purpose:** `line21decoder` video filter that scans interlaced SD frames for line-21 CC and attaches `GstVideoCaptionMeta` (CEA608 S334-1A).
- **Important symbols/config:**
  - Properties: `ntsc-only` and `mode` (`add/drop/replace` caption meta behavior).
  - Format handling includes native YUV + `v210` luma conversion helper.
  - `gst_line_21_decoder_scan()` probes up to `max_line_probes` lines and caches discovered line offset.
  - Uses zvbi raw decoder configuration tuned for BT.601/525-line assumptions.
- **Dependencies:** `GstVideoFilter` + zvbi APIs via local `decoder.h` utilities.
- **Integration role:** Bridge from analog/VBI-style embedded captions in raw SD video into metadata-driven caption pipeline.
- **Risks/edge cases:**
  - Strict assumptions: interlaced, width 720, and often NTSC-like dimensions.
  - Bottom-field-first unsupported by zvbi path (commented limitation).
  - Line probing heuristics may miss CC on noisy/nonstandard sources.
- **Study notes:** Most critical path is set_info compatibility gating + scan loop + mode-driven meta insertion/removal.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/closedcaption/gstline21dec.h`
- **Purpose:** Type/enum/state declaration for `GstLine21Decoder`.
- **Important symbols/config:** `GstLine21DecoderMode` enum, decoder state fields (`line21_offset`, `max_line_probes`, `convert_v210`, `zvbi_decoder`, `ntsc_only`, `mode`).
- **Dependencies:** GStreamer video + `decoder.h` (zvbi integration).
- **Integration role:** Shared state contract between object lifecycle, format setup, and scan logic.
- **Risks:** Struct couples runtime buffers and decoder object; stop/finalize/reset ordering must remain correct.
- **Study notes:** Header comments explain operational assumptions (offset probing, conversion path).

