# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/libs/h265bitwriter.c

Source group: `group-024640-fd93b987d456`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/libs/h264parser.c`
- **Purpose**: Regression/unit coverage for H.264 parser + SEI creation paths in `gsth264parser`, including Annex-B and AVC-length-prefixed identification, SPS/PPS decode config parsing, SEI parse/serialize roundtrips, split logic, and framerate overflow handling.
- **Important symbols/config**: `test_h264_parse_*`, `test_h264_create_sei`, `test_h264_decoder_config_record`, `test_h264_split_avc`, `test_h264_parse_overflow_framerate`; large static NAL fixtures (`slice_dpa`, SEI payload samples, codec-data arrays); helper comparators like `check_sei_pic_timing`, `check_sei_mdcv`, etc.
- **Dependencies**: `gst/check/gstcheck.h`, `gst/codecparsers/gsth264parser.h`, GLib `GArray`/memory APIs, endian macros (`GST_WRITE_UINT*`, `GST_READ_UINT*`), parser object lifecycle (`gst_h264_nal_parser_new/free`).
- **Integration role**: Validates codecparser behavior expected by higher-level elements/muxers/demuxers that rely on robust NAL boundary detection, SEI handling, and decoder config parsing.
- **Risks/edge coverage**: Explicit overflow/near-`G_MAXUINT32` AVC length tests, partial NAL header behavior, missing SPS causing `BROKEN_LINK` in pic-timing SEI, chained SEI handling, and bitstream-vs-packetized output consistency.
- **Study notes**: Good reference for expected parser return codes (`OK`, `NO_NAL_END`, `BROKEN_DATA`, `NO_NAL`), and for memory ownership patterns when copying SEI payload internals before freeing arrays.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/libs/h265bitwriter.c`
- **Purpose**: Roundtrip validation of H.265 bitwriter APIs by writing VPS/SPS/PPS/slice/filler headers, converting to NAL, parsing back, and checking field-level equality.
- **Important symbols/config**: Huge static canonical structs (`vps`, `sps`, `pps`, `slice_hdr`) with dense profile/HRD/scaling-list/range-extension setup; tests `test_h265_bitwriter_vps_sps_pps_slice_hdr`, `test_h265_bitwriter_filler`.
- **Dependencies**: `gst/check/gstcheck.h`, `gst/codecparsers/gsth265bitwriter.h`, parser side APIs from H.265 codecparser, repeated `CHECK_FIELD` macro comparisons, conversion via `gst_h265_bit_writer_convert_to_nal`.
- **Integration role**: Guards conformance of writer output consumed later by parser and downstream packetizers/encapsulation code.
- **Risks/edge coverage**: Massive field matrix reduces silent regressions in optional syntax branches (HRD, VUI, scaling lists, PPS/SPS extensions), but maintenance cost is high due to brittle exhaustive checks.
- **Study notes**: Useful as a template for creating deterministic header fixtures and for validating “writer emits parseable bitstream with semantic parity.”

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/libs/h265parser.c`
- **Purpose**: Broad H.265 parser testbed: NAL identification, HEVC length-prefixed mode, SEI parse/create/copy/free, profile derivation logic, VPS/SPS/PPS/SCC parsing, decoder config record parsing, NAL split behavior, and classification macros.
- **Important symbols/config**: `test_h265_format_range_profiles_exact_match/partial_match` (Table A.2 profile mapping), `test_h265_parse_scc`, `test_h265_create_sei`, `test_h265_split_hevc`, plus helper setters `set_format_range_fields`, `set_chroma_idc_and_depth`.
- **Dependencies**: `gst/codecparsers/gsth265parser.h`, `gstcheck`, GLib arrays, parser state access (`parser->sps[...]` priming in one test), SEI helpers (`gst_h265_sei_copy/free`).
- **Integration role**: Locks down decoder-facing metadata interpretation (profiles, SCC extension, SEI HDR/timecode payloads) used by negotiation/caps/stream analysis.
- **Risks/edge coverage**: Handles non-standard but compatible profile signaling, near-overflow NAL lengths, partial NAL behavior differences vs H.264, and extension parsing correctness.
- **Study notes**: Strong reference for expected profile fallback/priority behavior when constraint flags are imperfect; also shows explicit lifecycle discipline for copied SEI payloads.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/libs/h266parser.c`
- **Purpose**: H.266/VVC parser coverage including VPS/SPS/PPS/slice-header parsing, vvcC decoder config record parsing (including GCI-heavy case), and advanced SEI support (registered/unregistered user data + digitally signed content init/selection/verification).
- **Important symbols/config**: `test_h266_parse_*`, `test_h266_parse_decoder_config_record*`, `test_h266_create_sei` / `test_h266_create_sei_suffix`; H.274 payload comparator helpers for DSC messages.
- **Dependencies**: `gst/codecparsers/gsth266parser.h`, gst-check, GLib arrays/memory; NAL fixtures with both prefix and suffix SEI usage; explicit SEI clear/copy functions (`gst_h266_sei_clear/copy`).
- **Integration role**: Early conformance net for newer VVC parser APIs and SEI serialization paths likely consumed by muxers, analysis components, and security/metadata-aware flows.
- **Risks/edge coverage**: Complex dynamic SEI payload ownership/cleanup is error-prone; tests explicitly clear each message before array unref, indicating non-trivial memory semantics.
- **Study notes**: Good canonical examples for DSC SEI fields and suffix-SEI generation, and for validating `GST_H266_SEI_NAL_UNIT_TYPE_AUTO` behavior in create helpers.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/libs/h26xgopmapper.c`
- **Purpose**: Behavioral tests for GOP pattern generation in `GstH26XGOPMapper` (intra-only, B-frame patterns, pyramid mode, big GOP sizes, parameter validation, index/reset iteration).
- **Important symbols/config**: Fixture `setup/teardown`; tests `test_parameter_validation`, `test_intra_only_gop_32_frames`, `test_gop_with_b_frames`, `test_gop_with_b_pyramid`, `test_big_gop`; helper `count_gop_types`.
- **Dependencies**: `gstcheck`, mapper API from `../../ext/vulkan/base/gsth26xgopmapper.h`.
- **Integration role**: Verifies deterministic GOP planning likely used by encoder/control logic in Vulkan-related H26x paths.
- **Risks/edge coverage**: Validates bounds (`idr_period`, `num_bframes`) and iteration wrap semantics; comments include minor wording inconsistencies, so assertions are the source of truth.
- **Study notes**: Shows expected cycle behavior (`get_next` wraps to new IDR pattern) and practical count expectations for large GOP configurations.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/libs/insertbin.c`
- **Purpose**: Concurrency/state tests for `GstInsertBin` dynamic insert/remove operations during active streaming and idle states, with callback success/failure verification and ordering checks.
- **Important symbols/config**: Callback counters (`cb_count`), thread synchronization globals (`GMutex`, `GCond`, `push_thread`, `block_probe_id`), macros `push_buffer`, `block_thread`, `unblock_thread`; single comprehensive `test_insertbin_simple`.
- **Dependencies**: `gst/gst.h`, `gst/check/gstcheck.h`, `gst/insertbin/gstinsertbin.h`, gst-check pad harness utilities.
- **Integration role**: Protects runtime graph mutation semantics for live pipelines where elements are inserted/removed on streaming threads.
- **Risks/edge coverage**: Thread-affinity assertions are strict; race-sensitive behavior is guarded by pad blocking probes. Also checks invalid ops (duplicate insert, parented/no-pad elements, remove of non-member).
- **Study notes**: Useful pattern for testing asynchronous pipeline edits with deterministic synchronization and callback accounting.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/libs/isoff.c`
- **Purpose**: ISO BMFF (`isoff`) parser tests for box header parsing and fragmented MP4 structures (`moof`, `traf`, `trun`, `tfdt`, PIFF `tfxd/tfrf`) plus `moov` track metadata parsing.
- **Important symbols/config**: Header tests (`isoff_box_header_*`) cover minimal/long-size/uuid variants; structure tests (`isoff_moof_parse*`, `isoff_moov_parse`) validate field values against canned binary fixtures from `isoff.h`.
- **Dependencies**: `gst/check/gstcheck.h`, `gst/base/base.h`, `gst/isoff/gstisoff.h`, fixture arrays/constants in local `isoff.h`.
- **Integration role**: Ensures low-level MP4 fragment parsing correctness used by DASH/ISOBMFF demuxing and segment timeline/sample interpretation.
- **Risks/edge coverage**: Verifies data-offset math (`trun->data_offset == moof size + header`), sample-flag semantics for sync/non-sync samples, and optional timing boxes; sensitive to fixture drift but high regression value.
- **Study notes**: Practical map of how parsed box structs are expected to be populated and traversed (`GArray` ownership + free functions).

