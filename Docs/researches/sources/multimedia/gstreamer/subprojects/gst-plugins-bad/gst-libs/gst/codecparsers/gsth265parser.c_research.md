# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/codecparsers/gsth265parser.c

Source group: `group-024373-15433809d2cf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/codecparsers/gsth265parser.c`

### Purpose
Core HEVC/H.265 bitstream parser implementation for GStreamer codecparsers.  
It handles:
- NAL identification (Annex-B and length-prefixed HEVC)
- Parsing VPS/SPS/PPS/slice headers/SEI
- Parser state tracking (latest and indexed parameter sets)
- Profile derivation/mapping
- SEI creation/insertion utilities
- Decoder configuration record (`hvcC`) parsing

### Important symbols and configuration
- Constants:
  - `MAX_DPB_SIZE = 16`
  - `GST_H265_MAX_SLICE_SEGMENTS_PER_PICTURE = 1800` (updated per H.265 V10 07/2024 Table A.8)
  - `EXTENDED_SAR = 255`
- Default tables:
  - `default_scaling_list0/1/2`
  - Scan maps: `zigzag_*`, `uprightdiagonal_*`
  - SAR mapping table `aspect_ratios[]`
- Key parser state helpers:
  - `gst_h265_parser_get_vps/sps/pps()` return only `valid` entries
  - `gst_h265_parse_nalu_header()` extracts type/layer/temporal id
- High-value APIs:
  - Identify NALs: `gst_h265_parser_identify_nalu[_unchecked|_hevc|_and_split_nalu_hevc]`
  - Parse units: `gst_h265_parser_parse_vps/sps[_ext]/pps/slice_hdr[_ext]/sei`
  - Update state: `gst_h265_parser_update_vps/sps/pps`
  - Profile helpers: `gst_h265_profile_tier_level_get_profile`, `gst_h265_get_profile_from_sps`, string converters
  - SEI write/insert: `gst_h265_create_sei_memory[_hevc]`, `gst_h265_parser_insert_sei[_hevc]`
  - `hvcC` parse: `gst_h265_parser_parse_decoder_config_record`

### Dependencies
- Internal:
  - `nalutils.h` (`NalReader`, `NalWriter`, start-code scan, read/write macros)
  - `gsth265parser.h` (public structs/enums/results)
- GStreamer/GLib:
  - `gstbitreader`, `gstbytereader`, `GArray`, `GList`, `GstBuffer`, `GstMemory`
  - Logging categories/macros and `g_return_*` validation patterns

### Integration role
This file is the parser backbone for HEVC handling in GStreamer:
- Maintains consistent parser context across NALs (critical for linked parsing of slices/SEI timing)
- Bridges container formats (Annex-B vs hvc1/hev1 length-prefixed)
- Exposes utilities used by demuxers/parsers/muxers to read, link, synthesize, and inject HEVC metadata
- Supports downstream capability/profile decisions via PTL/profile inference

### Risks and edge cases
- Link dependencies: slice/PPS/SPS/VPS parsing can return `GST_H265_PARSER_BROKEN_LINK` when references are missing.
- Partial support:
  - Multilayer/3D extensions are explicitly skipped with warnings.
  - VPS multiple HRD sets noted as workaround (`FIXME`) rather than full modeled storage.
- Robustness constraints:
  - Many bounds checks prevent overread; malformed streams still may yield partial parse behavior.
  - SEI parsing/writing supports selected payload types; unknown types are skipped.
- Memory lifecycle:
  - Dynamic allocations in slice/SEI structures require paired free helpers (`gst_h265_slice_hdr_free`, `gst_h265_sei_free`).
- Compatibility nuance:
  - `hvcC` `configuration_version` accepts `0` for backward compatibility though spec expects `1`.

### Study notes
- Read flow in this order for comprehension:
  1. NAL identify functions
  2. VPS/SPS/PPS parsing + `fill_sps/fill_pps`
  3. Slice header parsing (largest dependency fan-in)
  4. SEI parse/copy/free and SEI generation/insertion
  5. Profile mapping logic (`profiles_map`, extension profile matcher)
  6. `hvcC` parser for container-level metadata
- The parser heavily relies on macro-based bit reads (`READ_*`, `CHECK_ALLOWED*`); behavior is mostly “read + range-check + fail-fast”.
- Default-value initialization before conditional syntax parsing is a recurring correctness pattern; preserve it when modifying fields.

