# Research: sources/multimedia/ffmpeg/libavcodec/cbs_lcevc_syntax_template.c

Source group: `group-023315-102943a45d35`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/libavcodec/cbs_h266_syntax_template.c`
- **Purpose:** VVC/H.266 syntax template implementing parse/serialize routines for many NAL payloads (OPI/DCI/VPS/SPS/PPS/APS/AUD/PH/slice/SEI, plus shared helpers like alignment, PTL, DPB, VUI, HRD, ref pic lists).
- **Important symbols/config:**
  - Template-style `FUNC(...)` functions consumed by codec wrapper macros (read/write builds).
  - Heavy use of CBS syntax macros (`u/ue/se/flag/fixed/infer/CHECK`) for range-checked bit IO and inferred fields.
  - Relies on `CodedBitstreamH266Context` state (`vps[]`, `sps[]`, `pps[]`, `ph`) for cross-NAL validation.
  - Includes complex derived-state logic (OLS/DPB/HRD computation, subpicture/tile/slice derivation).
- **Dependencies:** CBS core helpers, h2645 RBSP utilities for payload extension checks, FFmpeg logging/error codes, VVC constants/types (`H266Raw*`, `VVC_*`).
- **Integration role:** Core H.266 bitstream decomposition/recomposition engine used by CBS to normalize syntax trees and regenerate compliant RBSP.
- **Risks/edge cases:**
  - Very high branch complexity and spec-coupled inference rules; easy regression surface.
  - Multiple explicit `AVERROR_PATCHWELCOME`/TODO-style paths indicate unsupported corner cases.
  - Potential correctness hotspots in derived loops (tiles/slices/subpics/OLS maps, bounds and inferred defaults).
  - One suspicious duplication: `ols_timing_hrd_parameters()` calls `sublayer_hrd_parameters()` with `nal_sub_layer_hrd_parameters` for both NAL and VCL branches.
- **Study notes:** Start with helper primitives (`nal_unit_header`, `rbsp_trailing_bits`, `extension_data`), then trace dependency chain `vps/sps/pps -> picture_header -> slice_header`; compare every inferred branch with VVC spec clauses annotated in comments.

## `sources/multimedia/ffmpeg/libavcodec/cbs_internal.h`
- **Purpose:** Internal CBS framework contract shared by all codec backends.
- **Important symbols/config:**
  - `CodedBitstreamType` vtable (`split_fragment/read_unit/write_unit/assemble_fragment/flush/close`).
  - `CodedBitstreamUnitTypeDescriptor` for content layout (`INTERNAL_REFS` vs `COMPLEX`) and ownership semantics.
  - Compile-time feature toggles (`CBS_H264`, `CBS_H266`, `CBS_JPEG`, etc.) and tracing toggles.
  - Trace macros for read/write element callbacks with bit-span capture.
- **Dependencies:** `cbs.h`, bit IO (`get_bits.h`/`put_bits.h`), `AVClass`, `AVBufferRef`/`refstruct`.
- **Integration role:** Glue layer that lets each codec register typed unit decomposition while CBS manages lifecycle, tracing, and generic operations.
- **Risks:** Macro-heavy API; incorrect offset descriptors can cause ownership bugs/UAF. Bit-range macros (`MAX_UINT_BITS`) must not be used with unsafe shift widths.
- **Study notes:** Understand descriptor macros (`CBS_UNIT_*`) first; then map how codec files instantiate `unit_types[]` and `ff_cbs_type_*`.

## `sources/multimedia/ffmpeg/libavcodec/cbs_jpeg.c`
- **Purpose:** CBS backend for JPEG marker-segment splitting, per-segment parsing/writing, and whole-image reassembly.
- **Important symbols/config:**
  - Dual inclusion of `cbs_jpeg_syntax_template.c` for read/write via macro remapping.
  - `cbs_jpeg_split_fragment()` scans markers, validates SOI/SOS/EOI flow, handles byte-stuffed scan entropy payload.
  - `cbs_jpeg_read_unit()` dispatches by marker type; SOS stores remaining scan bytes by reference.
  - `cbs_jpeg_assemble_fragment()` rebuilds JPEG stream and re-applies `0xff 00` stuffing in scan data.
  - `cbs_jpeg_unit_types[]` maps marker ranges to raw structs with internal-ref fields.
- **Dependencies:** `cbs_internal.h`, marker/types from `cbs_jpeg.h`, AVBuffer and memory APIs.
- **Integration role:** Enables structured editing/inspection of JPEG segments via generic CBS APIs.
- **Risks:** Marker scanning and stuffing/unstuffing must stay symmetric; malformed length fields can desync parsing.
- **Study notes:** Verify round-trip invariants around SOS payload handling first (header length vs entropy payload boundaries).

## `sources/multimedia/ffmpeg/libavcodec/cbs_jpeg.h`
- **Purpose:** Raw JPEG CBS data model and marker constants.
- **Important symbols/config:**
  - Marker enums (`SOF*`, `DHT`, `DQT`, `SOS`, `APPn`, `COM`, etc.).
  - Structs for frame header, scan header/data, DQT/DHT specs, APP payload, comment payload.
  - Internal-ref pattern fields (`Ap`/`Ap_ref`, `Cm`/`Cm_ref`, scan `data`/`data_ref`).
- **Dependencies:** `libavutil/buffer.h`.
- **Integration role:** Type contract used by JPEG syntax template and descriptor table in `cbs_jpeg.c`.
- **Risks:** Large fixed arrays (`JPEG_MAX_COMPONENTS=255`) require strict length validation in parser.
- **Study notes:** Map each struct to its corresponding marker parser in the syntax template.

## `sources/multimedia/ffmpeg/libavcodec/cbs_jpeg_syntax_template.c`
- **Purpose:** Shared JPEG segment syntax logic compiled twice (read/write).
- **Important symbols/config:**
  - Parsers/serializers for frame header, quant tables, Huffman tables, scan header, APP data, comment.
  - Length-driven loops (`Lq`, `Lh`, `Ls`, `Lp`, `Lc`) with explicit bounds/range checks.
- **Dependencies:** Wrapper-provided macros (`u/us/CHECK/FUNC`) and JPEG raw structs.
- **Integration role:** Canonical bitfield-level definition for JPEG segments used by `cbs_jpeg.c`.
- **Risks:** Any mismatch between declared lengths and consumed bytes breaks segment alignment; DHT value accumulation is a critical validator.
- **Study notes:** Track how each `L*` field constrains loop counts; this is central to safety and round-trip correctness.

## `sources/multimedia/ffmpeg/libavcodec/cbs_lcevc.c`
- **Purpose:** CBS backend for LCEVC NAL parsing/writing with process-block payload architecture.
- **Important symbols/config:**
  - Read/write macro template inclusion of `cbs_lcevc_syntax_template.c`.
  - LVCC/Annex-B split handling in `cbs_lcevc_split_fragment()` using H2645 packet splitter.
  - Process-block list management APIs: allocate/find/add/delete/free blocks.
  - Complex payload ownership via refstruct custom destructors (`free_picture_config`, `free_encoded_data`, `free_additional_info`).
  - Descriptor table `cbs_lcevc_process_block_types[]` binds payload types to RW handlers.
- **Dependencies:** CBS core, H2645 splitter/assembler helpers, SEI support, refstruct and AVBuffer.
- **Integration role:** Bridges raw LCEVC transport units to typed process-block payload objects; maintains parameter-set-like state in context.
- **Risks:** Ownership is intricate (mix of refstruct + AVBuffer refs); list mutation/order and payload size derivation can corrupt output if mishandled.
- **Study notes:** Read lifecycle functions (`alloc_process_block_payload`, list add/delete/free, flush/close) before syntax logic.

## `sources/multimedia/ffmpeg/libavcodec/cbs_lcevc.h`
- **Purpose:** LCEVC CBS type system, context state, and process-block API declarations.
- **Important symbols/config:**
  - Raw structs for sequence/global/picture config, encoded data, additional info (SEI/VUI), filler, process block, NAL.
  - `LCEVCProcessBlockState` and per-type read/write function pointer signatures.
  - `CodedBitstreamLCEVCContext` caches active `sc/gc/pc` refs and H2645 common parser state.
  - Public helpers for block type lookup and list operations.
- **Dependencies:** `cbs_h2645.h`, `cbs_sei.h`, `lcevc.h`.
- **Integration role:** Shared ABI between syntax template and higher-level CBS users manipulating LCEVC blocks.
- **Risks:** Field naming/semantics are spec-dense; incorrect assumptions about optional fields or ref ownership propagate into parser/writer failures.
- **Study notes:** Track which structs are refcount-backed (`*_ref`/refstruct pointers) versus plain POD payload.

## `sources/multimedia/ffmpeg/libavcodec/cbs_lcevc_syntax_template.c`
- **Purpose:** LCEVC bit-level syntax for NALs and process blocks, built for both reader and writer.
- **Important symbols/config:**
  - Core helpers: `nal_unit_header`, `byte_alignment`, `rbsp_trailing_bits`.
  - Block parsers: sequence/global/picture config, encoded data, additional info (SEI/VUI/custom), filler.
  - `process_block()` handles known/unknown payload types and payload extension bits.
  - `process_block_list()` reads variable-size block headers (`payload_size_type` + optional multi-byte size).
- **Dependencies:** Wrapper macros (`xu/xue/xse/infer/allocate`) and external SEI/H2645 helpers.
- **Integration role:** Implements actual payload grammar behind descriptor dispatch in `cbs_lcevc.c`.
- **Risks:** Two-pass writer size computation and extension-bit handling are delicate; unknown payload fallback must preserve bytes exactly.
- **Study notes:** Validate size accounting path (`payload_size`, header bits, extension bits, RBSP end bits) for round-trip fidelity.

## `sources/multimedia/ffmpeg/libavcodec/cbs_mpeg2.c`
- **Purpose:** CBS backend for MPEG-2 start-code-based unitization, parse/write dispatch, and stream reassembly.
- **Important symbols/config:**
  - Read/write inclusion of `cbs_mpeg2_syntax_template.c`.
  - `cbs_mpeg2_split_fragment()` uses start-code scanning (`avpriv_find_start_code`) and appends unit payloads.
  - Slice handling stores bit-offset (`data_bit_start`) for residual slice data.
  - `cbs_mpeg2_write_slice()` handles unaligned bit-copy path vs fast aligned memcpy path.
  - `cbs_mpeg2_unit_types[]` includes range descriptor for slice start codes and internal ref offsets.
- **Dependencies:** CBS core, MPEG-2 raw types/template, startcode utility.
- **Integration role:** Provides structured MPEG-2 access-unit manipulation under generic CBS interface.
- **Risks:** Start-code boundary detection and non-byte-aligned slice payload copying are common corruption points.
- **Study notes:** Focus on split/assemble symmetry and slice header+payload boundary behavior, especially when `data_bit_start % 8 != 0`.

