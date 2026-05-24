# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/closedcaption/gstccextractor.h

Source group: `group-024440-43b4bb9e2ced`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/closedcaption/bcd.h`
- **Purpose:** Inline BCD helpers for Teletext/CC page/subpage numbering (legacy libzvbi utility layer).
- **Important symbols/config:**
  - Types: `vbi_pgno`, `vbi_subno`.
  - Sentinels: `VBI_ANY_SUBNO`, `VBI_NO_SUBNO` (`0x3F7F`).
  - Conversion/API: `vbi_dec2bcd`/`vbi_bin2bcd`, `vbi_bcd2dec`/`vbi_bcd2bin`, `vbi_add_bcd`, `vbi_is_bcd`, `vbi_bcd_digits_greater`.
- **Dependencies:** `misc.h` (`_vbi_inline`, `vbi_bool`, utility macros/types).
- **Integration role:** Shared low-level numeric layer for Teletext/CC identifiers in decode/control paths.
- **Risks:** Several operations are explicitly undefined for non-BCD nibbles (`0xA..0xF`); `vbi_pgno`/`vbi_subno` are signed `int` despite “numeric ID” semantics.
- **Study notes:** `vbi_add_bcd` and validity checks use nibble-carry bit tricks (`0x06666666`, `0x11111110`) for branchless speed.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/closedcaption/bit_slicer.c`
- **Purpose:** Decode one raw VBI scanline into bits/bytes by detecting CRI/FRC and sampling payload at configured phase/rate.
- **Important symbols/config:**
  - Macro-generated slicers: `BIT_SLICER(...)` emits per-pixfmt functions (`bit_slicer_Y8`, `bit_slicer_YUYV`, RGB variants, etc.).
  - Core macros: `GREEN`, `SAMPLE`, `CRI`, `PAYLOAD`, `CORE`.
  - Low-pass path: `low_pass_bit_slicer_Y8` chosen for high samples/bit (`LP_AVG`).
  - Public entry points: `vbi3_bit_slicer_slice`, `..._slice_with_points`, `..._set_params`, ctor/dtor and log hook.
- **Dependencies:** `misc.h`, `bit_slicer.h`, pixfmt constants/macros, logging/memory helpers.
- **Integration role:** Core demodulation engine used by higher raw decoder APIs; selects specialized decode function in `set_params`.
- **Risks:**
  - Heavy macro/template style is hard to audit and easy to break.
  - `slice_with_points` debug support is effectively limited (non-Y8 warns/falls back).
  - Threshold adaptation is stateful; reusing one slicer across different capture characteristics can degrade decode.
- **Study notes:** `set_params` is the key control surface (format mapping, rate math, payload endian/mode, phase for NRZ vs biphase, bounds checks).

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/closedcaption/bit_slicer.h`
- **Purpose:** Public API + private struct layout for `vbi3_bit_slicer`.
- **Important symbols/config:**
  - `vbi3_modulation` enum (`NRZ/BIPHASE`, `LSB/MSB`).
  - Sampling point debug model: `vbi3_bit_slicer_bit`, `vbi3_bit_slicer_point`.
  - API: `set_params`, `slice`, `slice_with_points`, logging, lifecycle.
  - Private state fields include rates, threshold, phase/step, payload mode, pixfmt interpretation data.
- **Dependencies:** `sampling_par.h` (pixfmt/types/log hooks).
- **Integration role:** Contract between callers/raw-decoder and implementation in `bit_slicer.c`.
- **Risks:** Public header exposes “private” struct internals; callers could misuse fields if not disciplined.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/closedcaption/ccutils.c`
- **Purpose:** Shared closed-caption utilities for CDP/cc_data conversion plus `CCBuffer` queueing/scheduling/padding logic.
- **Important symbols/config:**
  - Framerate table (`cdp_fps_table`) maps CDP fps ID ↔ rational fps and per-frame limits.
  - Converters: `convert_cea708_cc_data_to_cdp`, `convert_cea708_cdp_to_cc_data`.
  - Extraction/cleanup: `cc_data_extract_cea608`, `drop_ccp_from_cc_data`, `compact_cc_data`.
  - `CCBuffer` object stores separated CEA-608 field1/field2 + CEA-708 data; supports push/take APIs and padding policies.
- **Dependencies:** GStreamer base/video helpers (`GstByteReader/Writer`, timecode, `GArray`, debug macros).
- **Integration role:** Central utility layer used by `cccombiner` and `ccconverter` for framing, buffering, pacing, and padding semantics.
- **Risks:**
  - Many fixed-size stack buffers in callers depend on table limits/correct truncation.
  - Padding/valid-timeout policy is subtle; wrong flags can change stream semantics (valid vs invalid padding).
  - Some assumptions on ordering (CEA-608 triplets before CEA-708 payload) are enforced by truncation/breaks.
- **Study notes:** Understand `cc_buffer_get_out_sizes()` first; it drives alternation between fields, padding insertion, and backlog behavior.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/closedcaption/ccutils.h`
- **Purpose:** Public/internal declarations for caption conversion and `CCBuffer`.
- **Important symbols/config:**
  - `struct cdp_fps_entry` + lookup functions.
  - CDP mode flags (`GstCCCDPMode`).
  - Buffer limits (`MAX_CDP_PACKET_LEN=256`, `MAX_CEA608_LEN=32`).
  - CEA-608 padding strategy flags and exported `GType`.
  - `CCBuffer` API for push/take/discard/policy configuration.
- **Dependencies:** `gst/gst.h`, `gst/video/video.h`.
- **Integration role:** Shared interface consumed by combiner/converter.
- **Risks:** Semantics comment for `INPUT_REMOVE` appears inconsistent with implementation behavior; worth cross-checking during maintenance.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/closedcaption/decoder.c`
- **Purpose:** Legacy compatibility wrapper (`vbi_raw_decoder`) around newer `vbi3_raw_decoder`.
- **Important symbols/config:**
  - Active code delegates decode/service mgmt/parameter ops to `vbi3_raw_decoder_*` with mutex locking.
  - Disabled `#if 0` block contains old inline bit slicer implementation for reference only.
  - `vbi_initialize_gst_debug()` initializes debug category.
- **Dependencies:** `glib.h` (mutex), `misc.h`, `decoder.h`, `raw_decoder.h`.
- **Integration role:** Keeps old API surface operational while internals use newer raw decoder.
- **Risks:** Dual legacy/new concepts in one file can mislead maintainers; `pattern` pointer cast to concrete decoder type is fragile ABI-wise.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/closedcaption/decoder.h`
- **Purpose:** Legacy raw-decoder API/types, including pixfmt and sampling parameter model.
- **Important symbols/config:**
  - `vbi_pixfmt` enum + `VBI_PIXFMT_BPP` and pixfmt-set macros.
  - `vbi_modulation` enum.
  - `vbi_raw_decoder` struct: public sampling geometry plus private mutex/state.
  - Raw decoder API (`init/reset/destroy/add/remove/check/decode/parameters/resize`).
- **Dependencies:** `bcd.h`, `sliced.h`, `glib.h`.
- **Integration role:** External-facing compatibility header for older callers; bridges to new internals via `decoder.c`.
- **Risks:** Large public struct with mixed public/private fields invites misuse; keeping enum/macros synced with newer code is maintenance-sensitive.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/closedcaption/gstcccombiner.c`
- **Purpose:** `GstAggregator` element combining video with caption input into per-frame `GstVideoCaptionMeta`.
- **Important symbols/config:**
  - Pads: always `sink`/`src`, request `caption`.
  - Core flow: collect caption buffers by running-time window per video frame; optional scheduling via `CCBuffer`.
  - Format handling paths for `CEA708_CDP`, `CEA708_RAW`, `CEA608_S334_1A`, `CEA608_RAW`.
  - Properties: `schedule`, `max-scheduled`, `output-padding`, `cea608-padding-strategy`, `cea608-padding-valid-timeout`, `schedule-timeout`, `input-meta-processing`.
- **Dependencies:** GStreamer aggregator/video/base APIs; `ccutils`.
- **Integration role:** Mux-like metadata combiner in pipelines where captions arrive on separate pad.
- **Risks:**
  - Timing logic depends on valid PTS/duration and segment conversion; malformed timestamps can drop/misalign captions.
  - Interlaced field handling and scheduling/padding policies are complex and easy to regress.
  - Caption type change mid-stream is treated as error.
- **Study notes:** Read `gst_cc_combiner_collect_captions()` and `dequeue_caption()` together; they define synchronization behavior.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/closedcaption/gstcccombiner.h`
- **Purpose:** Type/state definition for `GstCCCombiner`.
- **Important symbols/config:**
  - Input-meta processing enum (`APPEND/DROP/FAVOR/FORCE`).
  - Runtime state: pad refs, fps/interlace flags, current/previous running-time window, pending caps.
  - Scheduling state: `CCBuffer`, sequence counter, fps entry, timeout controls.
- **Dependencies:** GStreamer base/video, `ccutils.h`.
- **Integration role:** Shared internal layout used by class/instance code in `.c`.
- **Risks:** Many mutable timing fields; correctness relies on strict state transitions in aggregator callbacks.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/closedcaption/gstccconverter.c`
- **Purpose:** `GstBaseTransform` converting among CC formats: CEA-608 raw/S334-1A, CEA-708 cc_data/CDP.
- **Important symbols/config:**
  - Caps negotiation logic (`transform_caps`, `fixate_caps`, `set_caps`) with CDP framerate constraints.
  - Conversion matrix implemented via dedicated per-pair functions.
  - Uses `CCBuffer` to merge/split across framerate differences and packet limits.
  - Timecode handling: interpolation/scaling across frame-rate changes; optional CDP section filtering via `cdp-mode`.
- **Dependencies:** GStreamer base/video, `ccutils`.
- **Integration role:** Canonical format bridge between caption producers/consumers with different representations.
- **Risks:**
  - Framerate scaling and buffering state (`input_frames`/`output_frames`) is subtle; discontinuities require careful reset/drain.
  - Many truncation rules (max triplets/pairs) can silently discard data under overload.
  - Drop-frame timecode assumptions for 30000/1001 and 60000/1001 are heuristic.
- **Study notes:** Start from `gst_cc_converter_transform()` dispatch, then trace `can_take_buffer()` and `drain_input()` for pacing behavior.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/closedcaption/gstccconverter.h`
- **Purpose:** Type/state definition for `GstCCConverter`.
- **Important symbols/config:**
  - `GstCCConverterCDPMode` flags (`TIME_CODE`, `CC_DATA`, `CC_SVC_INFO`).
  - Runtime fields: in/out field IDs, in/out caption types, CDP sequence counter, in/out fps, `CCBuffer`.
  - Pacing metadata: frame counters, current output timecode, previous buffer for meta copying.
- **Dependencies:** GStreamer base/video, `ccutils.h`.
- **Integration role:** Internal state contract backing converter runtime logic.
- **Risks:** Stateful converter; misuse across caps changes/discont without reset would desync output pacing.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/closedcaption/gstccextractor.c`
- **Purpose:** Element that extracts `GstVideoCaptionMeta` from video buffers and outputs caption stream on a dynamic `caption` src pad.
- **Important symbols/config:**
  - Pads: always `sink`/`src`, sometimes `caption`.
  - Creates/removes caption pad dynamically based on detected metadata.
  - Forwards sticky events to caption pad, rewriting stream-start/caps appropriately.
  - Optional property `remove-caption-meta` strips caption meta from outgoing video.
- **Dependencies:** GStreamer core/video, `GstFlowCombiner`.
- **Integration role:** Demux-style helper after decoder to split embedded caption meta into a separate stream.
- **Risks:**
  - Requires valid video caps; otherwise negotiation fails.
  - Dynamic caption-type changes trigger caps updates mid-stream; downstream must handle.
  - Gaps are synthesized when no caption meta is present, which affects downstream timing semantics.
- **Study notes:** `gst_cc_extractor_handle_meta()` is the key function for pad creation, caps selection, and metadata-to-buffer conversion.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/closedcaption/gstccextractor.h`
- **Purpose:** Type/state definition for `GstCCExtractor`.
- **Important symbols/config:**
  - Holds sink/src/caption pads, active `caption_type`, cached `GstVideoInfo`, `GstFlowCombiner`, and `remove_caption_meta` flag.
- **Dependencies:** GStreamer core/base/video.
- **Integration role:** Minimal state container for extractor lifecycle and chain/event handling.
- **Risks:** Dynamic caption pad lifecycle must stay consistent with reset/state transitions to avoid stale flow-combiner entries.

