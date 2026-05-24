# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/codecparsers/gsth265parser.h

Source group: `group-024374-e8818962f474`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/codecparsers/gsth265parser.h`

### Purpose
Public C API and data model for GStreamer’s H.265/HEVC bitstream parser (`gstcodecparsers`).  
It defines HEVC syntax structures, parser state, result codes, and utility APIs for parsing, linking, and emitting NAL/SEI/config-record data.

### Important symbols and configuration
- Build/API guard:
  - `#ifndef GST_USE_UNSTABLE_API` emits warnings: this header is explicitly unstable.
- Size/limit macros:
  - `GST_H265_MAX_SUB_LAYERS`, `GST_H265_MAX_VPS_COUNT`, `GST_H265_MAX_SPS_COUNT`, `GST_H265_MAX_PPS_COUNT`.
  - Multilayer additions: `GST_H265_MAX_LAYERS`, `GST_H265_MAX_VPS_DIMENSIONS` (since 1.30).
- Classification macros:
  - Slice checks: `GST_H265_IS_B_SLICE`, `...P...`, `...I...`.
  - NAL class checks: `GST_H265_IS_NAL_TYPE_IDR/IRAP/BLA/CRA/RADL/RASL`.
- Core enums:
  - `GstH265Profile`, `GstH265ProfileIDC`, `GstH265NalUnitType`, `GstH265ParserResult`, `GstH265SEIPayloadType`, `GstH265SliceType`, `GstH265Level`, `GstH265ScalabilityId`.
- Core structs:
  - Bitstream units/metadata: `GstH265NalUnit`, `GstH265SEIMessage`, `GstH265DecoderConfigRecord`.
  - Parameter sets and timing: `GstH265VPS`, `GstH265SPS`, `GstH265PPS`, `GstH265VUIParams`, `GstH265HRDParams`, extensions (`SPS/PPS/VPS` ext variants).
  - Decode-facing syntax: `GstH265SliceHdr`, RPS structs, scaling lists, prediction weight tables.
  - Parser context: `GstH265Parser` (arrays of VPS/SPS/PPS + last seen pointers).
- Public API families:
  - Lifecycle: `gst_h265_parser_new/free`.
  - NAL discovery: Annex-B and length-prefixed (`...identify_nalu...`, `...identify_and_split_nalu_hevc`).
  - Parse: NAL, VPS/SPS/SPS-ext/PPS/slice/sei/decoder-config-record.
  - State management: `update_vps/sps/pps`, `link_slice_hdr`.
  - Utility: copy/free for slice and SEI, quant-matrix reorder helpers, profile/string conversion, SEI creation and insertion into `GstBuffer`.

### Dependencies
- Includes:
  - `<gst/gst.h>`
  - `<gst/codecparsers/codecparsers-prelude.h>`
- Relies on GLib/GStreamer types and containers:
  - `guint*`, `gboolean`, `gsize`, `GArray`, `GstMemory`, `GstBuffer`, `GST_PADDING`.

### Integration role
- Acts as the canonical HEVC parser contract for GStreamer components that need:
  - Raw NAL parsing from byte-stream or HVCC style packets.
  - SPS/PPS/VPS tracking and slice-header linkage.
  - SEI extraction/injection for AU processing.
  - HEVCDecoderConfigurationRecord parsing for ISO BMFF/MP4 pipelines.
- Parser state (`GstH265Parser`) is intended to persist across NALs so later slices can resolve earlier parameter sets.

### Risks and edge cases
- Unstable API warning indicates potential ABI/API churn across releases.
- Many fixed-size arrays mirror spec maxima; callers must trust parser bounds and always check `GstH265ParserResult`.
- Linking dependency risk:
  - Slice/SPS/PPS/VPS may arrive out of order; `BROKEN_LINK` is possible until update/link steps are done.
- Format ambiguity risk:
  - Must choose correct path for Annex-B start-code streams vs length-prefixed HEVC (`nal_length_size`).
- Ownership/lifetime risk:
  - Several structs contain pointers/heap-backed fields (`entry_point_offset_minus1`, SEI arrays, decoder config arrays); use provided `*_free`/`*_copy` helpers correctly.

### Study notes
- Read implementation (`.c`) next to confirm:
  - Exact ownership rules for `GArray **messages` and decoder config record.
  - Behavior differences between `identify_nalu` and `identify_nalu_unchecked`.
  - How `parse_vui_params` toggles parsing cost/coverage.
- Useful mental model:
  - `identify -> parse parameter sets -> update parser -> parse/link slices -> optional SEI/config utilities`.


