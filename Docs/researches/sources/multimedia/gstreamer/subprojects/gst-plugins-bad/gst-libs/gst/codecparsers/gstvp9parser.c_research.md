# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/codecparsers/gstvp9parser.c

Source group: `group-024378-ea15adcfcf22`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/codecparsers/gstvp9parser.c`

- **Purpose**: Implements VP9 uncompressed-header and superframe-index parsing, plus parser state updates that must persist across frames (references, loop-filter deltas, segmentation-derived quant/filter tables).
- **Important symbols/config**:
  - `GstVp9ParserPrivate`: private state (`ref_deltas`, `mode_deltas`, persisted segmentation data, per-reference stored sizes).
  - Parse helpers: `parse_profile`, `parse_frame_size(_from_refs)`, `parse_loopfilter`, `parse_quantization`, `parse_segmentation`, `parse_tile_info`.
  - State transition helpers: `gst_vp9_parser_reset`, `setup_past_independence`, `loop_filter_update`, `segmentation_update`, `reference_update`.
  - API entry points: `gst_vp9_parser_new/free`, `gst_vp9_parser_parse_frame_header`, `gst_vp9_parser_parse_superframe_info`.
- **Dependencies**:
  - GStreamer bit APIs (`GstBitReader`, unchecked bit-read helpers), GLib utilities/macros (`g_new0`, `g_assert`, `CLAMP`, `memcpy`/`memset`).
  - Local quant math from `vp9utils.h` (`gst_vp9_dc_quant`, `gst_vp9_ac_quant`).
  - Public ABI/types/constants from `gstvp9parser.h`.
- **Integration role**: Core VP9 parser backend for codecparsers library users; outputs `GstVp9FrameHdr` and `GstVp9SuperframeInfo` and keeps cross-frame decode context needed by downstream VP9 decoders/parsers.
- **Risks / edge cases**:
  - Heavy use of unchecked bit reads (`_unchecked`) assumes framing/size validity; malformed/truncated payloads can still be risky if upstream bounds are insufficient.
  - Strict profile/chroma constraints can reject unusual streams; behavior is spec-driven but interoperability-sensitive.
  - `first_partition_size == 0` treated as hard parse error.
  - Subtle statefulness: keyframe/intra-only/error-resilient paths reset/update history differently; bugs here cause long-tail decode drift.
- **Study notes**:
  - Read parsing in spec order, then `gst_vp9_parser_update` to understand temporal state flow.
  - Track segmentation pipeline: header parse -> save/update persisted data -> compute per-segment quant/filter outputs.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/codecparsers/gstvp9parser.h`

- **Purpose**: Public VP9 parser API/types/constants for GStreamer codecparsers.
- **Important symbols/config**:
  - Stream constants: frame marker/sync/superframe marker, limits (`GST_VP9_MAX_*`, reference counts, contexts).
  - Core enums: `GstVp9ParserResult`, `GstVP9Profile`, frame/color/filter/reference enums.
  - Data structs: `GstVp9FrameHdr`, `GstVp9LoopFilter`, `GstVp9QuantIndices`, `GstVp9SegmentationInfo/Data`, `GstVp9Segmentation`, `GstVp9SuperframeInfo`, `GstVp9Parser`.
  - API warning gate: `GST_USE_UNSTABLE_API` warning indicates unstable interface contract.
- **Dependencies**: GLib/GStreamer base headers and `codecparsers-prelude.h` export macros.
- **Integration role**: ABI boundary for users linking `gstcodecparsers`; defines what `gstvp9parser.c` fills and what consumers should read.
- **Risks / edge cases**:
  - API marked unstable; downstream code should expect future field/API changes.
  - Some fields are parser-computed state, not direct bitstream values; misuse can cause confusion.
- **Study notes**:
  - Treat `GstVp9FrameHdr` as parsed-per-frame, `GstVp9Parser` as long-lived context.
  - Distinguish “raw header flags” vs “derived segmentation/filter/quant results”.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/codecparsers/meson.build`

- **Purpose**: Build/install/package definition for `gstcodecparsers` library and introspection artifacts.
- **Important symbols/config**:
  - `codecparser_sources` / `codecparser_headers` include VP8/VP9 parser/util files among many codec parsers.
  - Compile args `cp_args`: enables unstable API and symbol overrides (notably VP8 bool-decoder symbol renaming).
  - Library target: `gstcodecparsers = library('gstcodecparsers-' + api_version, ...)`.
  - Pkg-config: package name `gstreamer-codecparsers-1.0`.
  - Optional GIR generation (`build_gir` gate) with explicit `--c-include` list including VP9 headers.
- **Dependencies**: `gstbase_dep`, `gstvideo_dep`, `gst_dep`, Meson/GNOME GIR tooling.
- **Integration role**: Wires parser sources into shipped shared library + headers + pkg-config + introspection dependency override.
- **Risks / edge cases**:
  - Changes to sources/headers lists must stay synchronized with install/GIR lists to avoid missing symbols/docs.
  - `GST_USE_UNSTABLE_API` compile flag is globally enforced for this library build.
- **Study notes**:
  - For adding parser modules, update both source/header arrays and GIR include/export metadata.
  - Dependency override (`meson.override_dependency`) controls how subprojects consume this target.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/codecparsers/nalutils.c`

- **Purpose**: Shared NAL bitstream reader/writer utilities for H.264/H.265-style byte streams, including EPB handling, Exp-Golomb parsing, start-code scan, and RBSP/NAL writing.
- **Important symbols/config**:
  - Reader lifecycle: `nal_reader_init`, `nal_reader_read/skip/skip_long`, `nal_reader_get_*`, `nal_reader_get_ue/se`, `nal_reader_has_more_data`.
  - Writer lifecycle: `nal_writer_init/reset`, `nal_writer_do_rbsp_trailing_bits`, `nal_writer_reset_and_get_memory/data`, `nal_writer_put_*`.
  - Internal NAL assembly: `nal_writer_create_nal_data` inserts start code/length prefix and emulation-prevention bytes.
- **Dependencies**: `nalutils.h`, GStreamer byte/bit reader-writer APIs, GLib assertions/returns.
- **Integration role**: Foundation utility reused by codec-specific parsers/bitwriters; centralizes tricky RBSP/NAL byte-level correctness.
- **Risks / edge cases**:
  - EPB detection logic is subtle (`epb_cache` rolling window); regressions can silently corrupt parser bit alignment.
  - `nal_reader_skip_long` chunked-skip logic depends on cache-size assumptions.
  - Writer must remain byte-aligned (or append trailing bits) before finalization; otherwise output can be invalid.
- **Study notes**:
  - Validate with crafted test vectors containing EPBs (`00 00 03 xx`) and boundary-alignment cases.
  - Distinguish packetized length-prefix mode vs Annex B start-code mode when inspecting output.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/codecparsers/nalutils.h`

- **Purpose**: Internal interface/macros for NAL reader/writer utilities and parser-side checked-read helpers.
- **Important symbols/config**:
  - Types: `NalReader`, `NalWriter`.
  - Internal APIs marked `G_GNUC_INTERNAL`.
  - Macro families:
    - Validation (`CHECK_ALLOWED_*`, `WARN_ALLOWED_MAX_*`).
    - Read helpers (`READ_UINT*`, `READ_UE`, `READ_SE`) using `goto error`/`goto warning`.
    - Write helpers (`WRITE_UINT*`, `WRITE_UE`, `WRITE_BYTES`) similarly flow-controlled.
  - Utility inline: `div_ceil`.
- **Dependencies**: GStreamer base bit/byte reader-writer headers; optional `config.h`.
- **Integration role**: Shared contract and coding pattern layer used by codec parsers to reduce repetitive bit IO and bounds checks.
- **Risks / edge cases**:
  - Macros require caller labels (`error`, optionally `warning`); misuse causes compile/flow issues.
  - Macro argument naming typo in warning string (`WRITE_BYTES` references `val`) is harmless for logic but diagnostic quality issue.
- **Study notes**:
  - When reusing macros, verify function has expected labels and local variable types.
  - Keep macro side-effect assumptions in mind when passing expressions.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/codecparsers/parserutils.c`

- **Purpose**: Implements generic VLC decode helper over `GstBitReader`.
- **Important symbols/config**:
  - `decode_vlc(br, res, table, length)`: peeks variable `cbits`, compares against table entries, then `SKIP`s matched bit length.
- **Dependencies**: `parserutils.h` macros (`SKIP`), GStreamer bit reader APIs.
- **Integration role**: Lightweight common primitive likely reused by parsers with static VLC tables.
- **Risks / edge cases**:
  - Linear scan by table order; correctness depends on caller-supplied table ordering and `cbits/cword` consistency.
  - Failure path uses generic warning; limited diagnostics about which VLC table entry failed.
- **Study notes**:
  - For performance-sensitive parsers, table structure/order matters.
  - Ensure tables are prefix-safe and `length` exact to avoid false misses.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/codecparsers/parserutils.h`

- **Purpose**: Shared parser utility macros and VLC table definition.
- **Important symbols/config**:
  - Safe read/skip macros with `goto failed`.
  - Unchecked read macros (`U_READ_*`) for performance paths.
  - `VLCTable` struct (`value`, `cword`, `cbits`) and `decode_vlc` declaration.
- **Dependencies**: `gst/gst.h`, `gst/base/gstbitreader.h`.
- **Integration role**: Common style and error-handling contract across parser modules.
- **Risks / edge cases**:
  - Macro flow-control contract (`failed` label mandatory).
  - Unchecked macros bypass bounds safety; caller must ensure enough bits remain.
  - Macro namespace (`CHECK_ALLOWED`) overlaps conceptually with `nalutils.h` versions; include-context clarity is needed.
- **Study notes**:
  - Prefer safe macros unless profiling justifies unchecked access.
  - Keep consistent failure labels in parsing functions using these macros.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/codecparsers/vp8utils.c`

- **Purpose**: Holds VP8 static probability/normalization tables and exposes initializers to load defaults/update-prob tables into runtime parser structs.
- **Important symbols/config**:
  - Large constant tables: `vp8_norm`, `vp8_mv_update_probs`, `vp8_default_mv_probs`, mode probs, token update/default probs.
  - Initializer APIs: `gst_vp8_token_update_probs_init`, `gst_vp8_token_probs_init_defaults`, `gst_vp8_mv_update_probs_init`, `gst_vp8_mv_probs_init_defaults`, `gst_vp8_mode_probs_init_defaults`.
- **Dependencies**: `vp8utils.h`, `string.h` for `memcpy`.
- **Integration role**: Data source for VP8 parser decode probability contexts; centralizes canonical defaults from reference codec materials.
- **Risks / edge cases**:
  - Table integrity is critical; accidental edits break decode behavior in non-obvious ways.
  - Mostly data-heavy, so correctness risk is higher than algorithmic risk.
- **Study notes**:
  - Treat as reference-data module; changes should be verified against VP8 spec/reference implementation vectors.
  - Key-frame vs non-key-frame mode prob initialization is explicitly branched.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/codecparsers/vp8utils.h`

- **Purpose**: Internal declarations for VP8 probability-table initialization helpers.
- **Important symbols/config**:
  - Declares five `G_GNUC_INTERNAL` init functions operating on `GstVp8*Probs` types.
- **Dependencies**: `gst/codecparsers/gstvp8parser.h` for probability struct types.
- **Integration role**: Narrow interface layer used by VP8 parser implementation(s) to bootstrap decoding probabilities.
- **Risks / edge cases**:
  - Internal visibility means API stability is only intra-library; external users should not rely on it.
- **Study notes**:
  - Simple API surface; most complexity sits in `vp8utils.c` static tables.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/codecparsers/vp9utils.c`

- **Purpose**: Provides VP9 quantization lookup tables (8/10/12-bit) and conversion helpers from qindex/delta to quant scale.
- **Important symbols/config**:
  - Static lookup tables: `dc_qlookup*`, `ac_qlookup*` each sized `QINDEX_RANGE`.
  - Helpers: local `clamp`, exported `gst_vp9_dc_quant`, `gst_vp9_ac_quant`.
  - Uses `MAXQ`, `QINDEX_RANGE`, bit-depth switch dispatch.
- **Dependencies**: `vp9utils.h`.
- **Integration role**: Numeric backend consumed by VP9 parser’s segmentation/quant update logic to compute per-segment dequant values.
- **Risks / edge cases**:
  - Unsupported bit depth returns `-1`; upstream callers must ensure valid bit-depth selection.
  - Table corruption or off-by-one index handling would have broad decode-quality impact.
- **Study notes**:
  - Inputs are clamped before lookup; this bounds invalid stream deltas.
  - Useful seam for unit tests: deterministic mapping checks for representative qindex/delta/bit-depth tuples.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/codecparsers/vp9utils.h`

- **Purpose**: Public-internal header for VP9 quant helper APIs/constants.
- **Important symbols/config**:
  - Constants: `MAXQ`, `QINDEX_RANGE`, `QINDEX_BITS`.
  - Declarations: `gst_vp9_dc_quant`, `gst_vp9_ac_quant`.
- **Dependencies**: `<stdint.h>`, `<glib.h>`.
- **Integration role**: Shared contract between VP9 parser logic and quant lookup implementation.
- **Risks / edge cases**:
  - Header guard name (`__VP9_QUANT_H__`) reflects quant-specific scope; keep consistency if extended.
- **Study notes**:
  - Minimal interface; all behavior detail in `vp9utils.c` tables and switches.

