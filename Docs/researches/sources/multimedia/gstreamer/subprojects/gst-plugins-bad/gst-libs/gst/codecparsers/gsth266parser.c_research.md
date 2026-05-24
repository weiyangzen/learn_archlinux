# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/codecparsers/gsth266parser.c

Source group: `group-024375-acf911f084fe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/codecparsers/gsth266parser.c`

### Purpose
Core H.266/VVC bitstream parser library for GStreamer codecparsers.  
It identifies NAL units (Annex-B and length-prefixed), parses major syntax structures (VPS/SPS/PPS/APS/picture header/slice/SEI/AUD/OPI/DCI), updates parser state, and exposes helpers for profile mapping, decoder config records (`vvcC`), and SEI creation/insertion.

### Important symbols and configuration
- Parser lifecycle/state:
  - `gst_h266_parser_new/free`
  - parser caches arrays of `vps/sps/pps/aps`, active pointers, last parsed pointers, CTU/slice maps, last buffering-period SEI, current picture header.
- NAL identification:
  - `gst_h266_parser_identify_nalu[_unchecked]` (Annex-B)
  - `gst_h266_parser_identify_nalu_vvc`, `...identify_and_split_nalu_vvc` (length-prefixed, malformed split recovery)
  - header parse: `gst_h266_parse_nalu_header`
- Parameter-set parsing and activation:
  - `gst_h266_parse_vps/sps/pps/aps` and parser wrappers `gst_h266_parser_parse_*`
  - VPS derivation/check logic: `gst_h266_parser_derive_output_layer_sets`, `gst_h266_parser_check_vps`
  - active set + CTB mapping: `gst_h266_parser_set_active_sps_pps`, `gst_h266_parser_generate_ctb_map`
- Slice/picture/SEI:
  - `gst_h266_parse_picture_hdr_structure`, `gst_h266_parser_parse_slice_hdr`
  - `gst_h266_parser_parse_sei`, `gst_h266_parser_parse_sei_message`
  - SEI utilities: `gst_h266_sei_clear/copy/split_messages`, `gst_h266_create_sei_memory[_vvc]`, `gst_h266_parser_insert_sei[_vvc]`
- Static tables/constants:
  - SEI placement map `gst_h266_sei_payload_placement` (prefix/suffix/both policy)
  - scan-order and scaling defaults (`square_DiagScanOrder_*`, `scaling_pred_all_*`)
  - H.273 SAR table `aspect_ratios`
  - profile string table `h266_profiles`

### Dependencies
- Internal:
  - `gsth266parser.h` for types/API
  - `nalutils.h` for bitstream `NalReader/NalWriter`, `READ_*`/`WRITE_*` macros, start-code scanning
  - `gsth274parser.h` for SEI payload families (registered/unregistered user data, digitally signed content)
- GStreamer/GLib:
  - `GstBitReader`, `GstByteReader`, `GstBuffer`, `GstMemory`, `GArray`, logging/assert/macros

### Integration role
- Acts as the canonical syntax parser used by higher-level demuxers/parsers/decoders in the GStreamer pipeline.
- Maintains cross-NAL context (parameter sets, picture header inheritance, HRD/SEI state), enabling correct slice interpretation and metadata extraction.
- Bridges both transport styles:
  - Annex-B elementary streams
  - `vvc1/vvi1` style length-prefixed streams and decoder configuration record parsing

### Risks / weak spots
- Very large, stateful parser with many spec-dependent conditionals; high regression risk when extending syntax support.
- Error-path inconsistency risk: `gst_h266_parse_picture_hdr_structure()` has `GstH266ParserResult` return type but `error_with_ret` returns `FALSE` literal, which depends on enum numeric layout.
- SEI write path supports only selected payload types; unsupported types are skipped (`GST_FIXME`), which can silently drop metadata if caller expects full round-trip.
- Multiple complex index/bounds paths (tiles/slices/CTU maps, scaling/chroma QP tables) rely on many invariant checks; malformed streams stress these paths heavily.

### Study notes
- Best reading order:
  1. NAL identification (`identify_*`, header parsing)
  2. VPS/SPS/PPS parsing and activation logic
  3. Picture header + slice parsing (inheritance between PH/SH)
  4. SEI parse/write/insert utilities
  5. `vvcC` decoder config record parsing
- Key conceptual anchors:
  - Parser correctness depends on persistent state updates across NALs.
  - Many fields are inferred/defaulted when flags are absent; those defaults are as important as explicit reads.
  - HRD/SEI timing parsing is tightly coupled to previously parsed buffering-period data.

