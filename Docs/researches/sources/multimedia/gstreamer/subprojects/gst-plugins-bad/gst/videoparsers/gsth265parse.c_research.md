# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/videoparsers/gsth265parse.c

Source group: `group-024508-b3255bead5eb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/videoparsers/gsth265parse.c`

- **Purpose:** Implements `h265parse` (`GstBaseParse` subclass) to parse HEVC NAL units, assemble access units, convert stream format (`byte-stream`/`hvc1`/`hev1`) and alignment (`nal`/`au`), and keep caps/metadata synchronized with in-band headers and SEI.
- **Important symbols/config:**
  - Property: `config-interval` (`-1`, `0`, `>0`) controls VPS/SPS/PPS reinsertion cadence.
  - State enums: parse state bits (`GOT_SPS/PPS/SLICE`), format/alignment enums, SEI lifecycle (`EXPIRED/ACTIVE/PARSED`).
  - Core pipeline methods: `gst_h265_parse_handle_frame*`, `gst_h265_parse_process_nal`, `gst_h265_parse_update_src_caps`, `gst_h265_parse_pre_push_frame`.
  - Codec-data builder: `gst_h265_parse_make_codec_data` (hvcC generation from stored VPS/SPS/PPS).
- **Dependencies:**
  - GStreamer base/video stack: `GstBaseParse`, pads/caps/events, tags (`pbutils`).
  - Codec parser library: `gst/codecparsers/gsth265parser`.
  - Video parse utilities: user-data extraction, HDR/static metadata propagation.
- **Integration role:**
  - Normalizes upstream HEVC bitstreams for downstream decoders/payloader/muxers.
  - Negotiates and updates src caps (`profile`, `tier`, `level`, dimensions, FPS, PAR, colorimetry, HDR fields, `codec_data`).
  - Handles force-key-unit flow and optional AUD insertion for byte-stream AU output.
  - Can inject VPS/SPS/PPS in-band at IDR boundaries when needed.
- **Risks / edge cases:**
  - `gst_h265_parse_push_codec_buffer()` maps original `nal` then reassigns `nal` before `gst_buffer_unmap()`; this looks like a map/unmap object mismatch.
  - `gst_h265_parse_reset_stream_info()` assigns `parsed_par_n` twice; `parsed_par_d` reset appears missing (likely typo).
  - Heuristic profile fallback may diverge from strict bitstream signaling for broken streams.
  - Byte-stream wrapping path has an explicit hack assuming 4-byte start code behavior.
  - SEI/HDR state expiration is tied to IRAP cadence; unusual streams may cause frequent caps churn.
- **Study notes:**
  - Focus review on caps-update gating (`update_caps`, `codec_data_modified`, `push_codec`) because that drives renegotiation stability.
  - Validate timestamp/marker behavior across AU/NAL alignment transitions and split-packetized mode.
  - Add targeted tests for corrupted NAL handling, AUD insertion, and mid-stream codec-data changes.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/videoparsers/gsth265parse.h`

- **Purpose:** Declares `GstH265Parse`/`GstH265ParseClass` and full parser instance state layout.
- **Important symbols/config:**
  - Type macros (`GST_TYPE_H265_PARSE`, casts/checks).
  - Persistent stream fields: geometry/FPS/PAR/colorimetry, codec-data, format/alignment flags.
  - Parsing/control fields: parser handle, NAL caches (VPS/SPS/PPS arrays), frame-level flags, insertion/event state, HDR/user-data state.
  - Runtime control fields: `interval`, `force_key_unit_event`, trickmode discard flag.
- **Dependencies:** `gstbaseparse`, HEVC codecparser, `gst/video`, and local `gstvideoparseutils`.
- **Integration role:** Serves as shared contract between lifecycle/caps/frame/event logic in `.c`; centralizes parser state needed across callbacks.
- **Risks / notes:**
  - Large mutable state machine; correctness depends on precise reset sequencing (`reset`, `reset_stream_info`, `reset_frame`).
  - Header itself reveals tight coupling between parsing, negotiation, metadata, and event handling.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/videoparsers/gsth266parse.c`

- **Purpose:** Implements `h266parse` (VVC parser, since 1.26) with HEVC-like architecture: NAL parsing, AU boundary detection, stream-format/alignment conversion, caps generation, and codec-parameter reinsertion.
- **Important symbols/config:**
  - Property: `config-interval` semantics mirror `h265parse`.
  - Format/alignment enums: `byte-stream`, `vvc1`, `vvi1`; `au`/`nal`.
  - Private cache struct (`GstH266ParsePrivate`) stores parsed VPS/SPS/PPS/APS/PH objects to avoid oversized instance struct.
  - Core routines: `gst_h266_parse_process_nal`, `gst_h266_parse_collect_nal`, `gst_h266_parse_update_src_caps`, `gst_h266_parse_make_codec_data`, `gst_h266_parse_pre_push_frame`.
  - Added VVC-specific metadata flow: DSC SEI parsing and attachment via `gstvideodscmeta`.
- **Dependencies:**
  - `gst/codecparsers/gsth266parser`, GStreamer base/video, `pbutils`.
  - `gst/video/gstvideodscmeta.h` and H.274 DSC-related parser payload types.
- **Integration role:**
  - Bridges raw/packetized VVC into downstream-preferred caps and framing.
  - Produces vvcc-like `codec_data` for AU-aligned packetized outputs.
  - Propagates user-data SEI, HDR fields, and DSC verification/selection/initialization metadata.
  - Supports in-band VPS/SPS/PPS insertion near IRAP/GDR positions (`idr_pos`) when codec refresh needed.
- **Risks / edge cases:**
  - Same map/unmap pattern concern as H265 in `gst_h266_parse_push_codec_buffer()` (unmap after pointer reassignment).
  - `parsed_par_n` reset duplicated; `parsed_par_d` reset appears missing here too.
  - Multiple SEI payloads still marked `FIXME`/`TODO`; timing/DU/scalable nesting handling is incomplete.
  - Interlaced handling in mixed-mode (`FFI`) relies on latest observed frame-field SEI; per-picture variability can be imperfect.
  - `last_nuh_layer_id` is used in AU boundary logic; its update path is not visible in this provided chunk and should be verified in full source.
- **Study notes:**
  - Compare with `h265parse` for deliberate behavioral differences (APS treatment, codec-data order, interlace model).
  - Validate vvcc generation against ISO/IEC 14496-15 expectations, especially PTL/general constraints serialization.
  - Prioritize tests for packetized split mode, EOS/EOB AU completion, and DSC meta lifetimes across frame resets.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/videoparsers/gsth266parse.h`

- **Purpose:** Declares `GstH266Parse` public instance/class layout and private pointer.
- **Important symbols/config:**
  - Type macros and `gst_h266_parse_get_type`.
  - State mirrors H265 parser but adapted for VVC: VPS/SPS/PPS storage, `sei_frame_field`, interlace mode, `idr_pos`, `last_nuh_layer_id`.
  - DSC-related state fields (`dsc_initialization/selection/verification` + lifecycle states).
  - ABI padding (`GST_PADDING_LARGE`) and explicit private data pointer.
- **Dependencies:** `gstbaseparse`, VVC codecparser headers, video core, parse utils.
- **Integration role:** Defines all per-instance state consumed by parse/caps/pre-push paths; includes extensibility hooks (private struct + padding) for plugin evolution.
- **Risks / notes:**
  - High state density makes reset discipline critical.
  - Header comments/documentation indicate intended APS awareness, while storage arrays currently track VPS/SPS/PPS only (APS handled in-band in `.c` by design).

