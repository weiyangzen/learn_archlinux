# Research: sources/multimedia/ffmpeg/libavcodec/h2645_parse.c

Source group: `group-023336-4e3960320879`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/ffmpeg/libavcodec/h263dec.c`
- **Purpose:** Main H.263-family decoder implementation, also serving MPEG-4 Part 2 / MSMPEG4 / WMV1/2 / RV10/20 / FLV1 paths via shared `MPVContext`.
- **Key symbols/config:** `h263_get_format()`, `ff_h263_decode_init()`, `decode_slice()`, `ff_h263_decode_frame()`, `h263_hwaccel_pixfmt_list_420`, `ff_h263_decoder` / `ff_h263p_decoder`, `FF_BUG_AUTODETECT` padding heuristics.
- **Dependencies:** Heavy use of `mpegvideo*`, `mpeg4videodec`, `msmpeg4dec`, `wmv2dec`, error resilience (`ff_er_*`), thread progress, hwaccel callbacks (`FF_HW_CALL`).
- **Integration role:** Entry point for packet->frame decode lifecycle (header parse, context init/reinit, MB/slice decode, ER, frame output, hwaccel start/end hooks).
- **Risks:** High branch complexity with many codec-specific workarounds; heuristic padding-bug detection can misclassify bitstreams; dynamic resolution/format paths are fragile; `UNCHECKED_BITSTREAM_READER` increases reliance on manual bounds/error checks.
- **Study notes:** Trace init-time function-pointer selection (`decode_header`, `decode_mb`) first, then follow `decode_slice` MB loop and end-of-slice handling (`SLICE_END/NOEND`) for behavior under corrupt streams.

### FILE: `sources/multimedia/ffmpeg/libavcodec/h263dec.h`
- **Purpose:** Internal decoder contract and state container for H.263-family decode.
- **Key symbols/config:** VLC bit-width macros (`H263_MV_VLC_BITS`, etc.), `H263DecContext`, status codes (`FRAME_SKIPPED`, `SLICE_*`), function pointers `decode_header`/`decode_mb`.
- **Dependencies:** `GetBitContext`, `MPVContext`, VLC tables (`ff_h263_*_vlc` externs), aligned block storage.
- **Integration role:** Shared state passed across header parsing, resync, MB decoding, and reconstruction code in multiple compilation units.
- **Risks:** Mutable cross-codec state in one struct raises regression risk when adding per-codec behavior.
- **Study notes:** Map struct fields by codec family (H.263+, MPEG-4, MSMPEG4, RV) to understand which fields are active in each mode.

### FILE: `sources/multimedia/ffmpeg/libavcodec/h263dsp.c`
- **Purpose:** C reference implementations for H.263 loop filters and DSP init dispatch.
- **Key symbols/config:** `ff_h263_loop_filter_strength[32]`, `h263_h_loop_filter_c`, `h263_v_loop_filter_c`, `ff_h263dsp_init`.
- **Dependencies:** `av_clip`, `FFABS`, arch-specific init hooks (`*_x86`, `*_riscv`, `*_mips`).
- **Integration role:** Supplies deblocking primitives used after MB reconstruction in H.263 decode paths.
- **Risks:** Pixel clamping relies on bit tricks; correctness depends on valid `qscale` indexing (0..31 expected).
- **Study notes:** Compare C path with arch overrides to validate identical edge handling.

### FILE: `sources/multimedia/ffmpeg/libavcodec/h263dsp.h`
- **Purpose:** Interface for H.263 DSP operations and loop-filter strength table.
- **Key symbols/config:** `H263DSPContext` function pointers, `ff_h263dsp_init` and arch init declarations.
- **Dependencies:** Consumed by H.263 decode code and architecture-specific implementations.
- **Integration role:** ABI between codec logic and optimized DSP backends.
- **Risks:** Function pointer contract must remain stable across C and asm backends.
- **Study notes:** Good anchor for locating SIMD replacements.

### FILE: `sources/multimedia/ffmpeg/libavcodec/h263enc.h`
- **Purpose:** H.263 encoder-side declarations plus inline helpers for motion and CBP decisions.
- **Key symbols/config:** `ff_h263_get_mv_penalty`, `ff_h263_encode_*`, `get_p_cbp()` inline RD/non-RD CBP selection, `FF_MPV_FLAG_CBP_RD`.
- **Dependencies:** `h263data.h` tables (`ff_h263_inter_MCBPC_bits`, `ff_h263_cbpy_tab`), encoder contexts (`MPVEncContext`).
- **Integration role:** Shared header for MPEG video encoder modules using H.263 syntax decisions.
- **Risks:** RD branch mutates block state (clears blocks/indexes) and can affect downstream logic if assumptions change.
- **Study notes:** `get_p_cbp()` is a key rate-distortion hotspot and behavior switch.

### FILE: `sources/multimedia/ffmpeg/libavcodec/h264.h`
- **Purpose:** Common H.264 constants/enums for NAL types and normative limits.
- **Key symbols/config:** `H264_NAL_*`, `QP_MAX_NUM`, `H264_MAX_*` bounds (SPS/PPS counts, DPB, refs, dimensions).
- **Dependencies:** Used broadly by parser/decoder/bitstream handling.
- **Integration role:** Centralized spec-derived constraints for validation and buffer sizing.
- **Risks:** Any mismatch with spec limits can cause over-accept/reject behavior.
- **Study notes:** Useful baseline when auditing bounds checks in H.264 parsers/decoders.

### FILE: `sources/multimedia/ffmpeg/libavcodec/h2645_parse.c`
- **Purpose:** Shared NAL/RBSP parsing and packet splitting for H.264/HEVC/VVC/LCEVC.
- **Key symbols/config:** `ff_h2645_extract_rbsp`, `ff_h2645_packet_split`, `get_bit_length`, per-codec NAL header parsers, `ff_h2645_unit_requires_zero_byte`.
- **Dependencies:** `bytestream2`, `GetBitContext`, codec-id dispatch, RBSP buffer allocator, AVBuffer APIs.
- **Integration role:** Front-door bitstream normalization before codec-specific slice/SEI/SPS parsing.
- **Risks:** Complex stateful buffer growth and escaped-byte tracking; malformed NALFF/start-code streams can trigger many error paths; correctness depends on careful `size_bits`/padding handling.
- **Study notes:** Follow two packet modes separately: Annex-B start-code vs NAL length-prefixed (`H2645_FLAG_IS_NALFF`).

### FILE: `sources/multimedia/ffmpeg/libavcodec/h2645_parse.h`
- **Purpose:** Public/internal API and data structures for H.264/5 family packet parsing.
- **Key symbols/config:** `H2645NAL`, `H2645RBSP`, `H2645Packet`, split flags (`H2645_FLAG_*`), `get_nalsize()` inline validator.
- **Dependencies:** `AVBufferRef`, logging/error APIs, bitreader.
- **Integration role:** Contract between demux/parser layers and codec decoders for per-NAL iteration.
- **Risks:** Ownership rules around `rbsp_buffer` vs `rbsp_buffer_ref` are subtle and easy to misuse.
- **Study notes:** Memory-ownership comments are essential for safe caller usage.

### FILE: `sources/multimedia/ffmpeg/libavcodec/h2645_sei.c`
- **Purpose:** Decode common H.264/HEVC/VVC SEI payloads and map them into frame/context side data.
- **Key symbols/config:** `ff_h2645_sei_message_decode`, `ff_h2645_sei_to_frame`, `ff_h2645_sei_to_context`, `ff_h2645_sei_ctx_replace`, `ff_h2645_sei_reset`; codec gates `IS_H264/HEVC/VVC`.
- **Dependencies:** Many `libavutil` metadata types (HDR10+, mastering display, content light, film grain, stereo3d, display matrix, ambient environment), ITU-T T.35 parsers, A53 CC parsing.
- **Integration role:** Bridges bitstream metadata into FFmpeg side-data model consumed by filters/renderers/applications.
- **Risks:** High metadata-format diversity; buffer/refcount lifecycle errors would leak or double-free; per-codec persistence semantics (e.g., film grain/mastering flags) are nuanced.
- **Study notes:** Separate “decode SEI payload” from “attach to frame/context”; the latter has most integration side effects.

### FILE: `sources/multimedia/ffmpeg/libavcodec/h2645_sei.h`
- **Purpose:** Type definitions for parsed SEI state and APIs for decode/reset/attachment.
- **Key symbols/config:** `H2645SEI` aggregate and sub-structs (A53, AFD, HDR, LCEVC, unregistered, frame packing, display orientation, film grain, mastering/content light).
- **Dependencies:** `AVBufferRef`, frame side-data types, VUI linkage (`H2645VUI`), `SEIType`.
- **Integration role:** Shared state object passed between SEI parser and frame output path.
- **Risks:** Large/heterogeneous state; partial reset or copy bugs would produce stale metadata.
- **Study notes:** Track which fields are ownership-bearing pointers vs plain value flags.

### FILE: `sources/multimedia/ffmpeg/libavcodec/h2645_vui.c`
- **Purpose:** Parse common VUI parameters shared by H.264/HEVC style bitstreams.
- **Key symbols/config:** `ff_h2645_decode_common_vui_params`, `EXTENDED_SAR`, mapping through `ff_h2645_pixel_aspect`, validation to “unspecified” for invalid color enums.
- **Dependencies:** Golomb/bit readers, `libavutil` color descriptor name helpers.
- **Integration role:** Produces normalized SAR/color/chroma-location info used by decoders and metadata export.
- **Risks:** Invalid streams can carry unsupported enum values; this code sanitizes but caller must respect defaults.
- **Study notes:** Color field sanitization is a key compatibility behavior.

### FILE: `sources/multimedia/ffmpeg/libavcodec/h2645_vui.h`
- **Purpose:** Struct/API definition for common VUI parameter storage and decode entry.
- **Key symbols/config:** `H2645VUI` fields for SAR, overscan, video signal, colorimetry, chroma location.
- **Dependencies:** `AVRational`, color/chroma enums, bitreader.
- **Integration role:** Shared parsed VUI container across codec-specific SPS parsing.
- **Risks:** Downstream code may incorrectly assume presence flags imply fully valid values.
- **Study notes:** Presence flags are as important as values when consuming this struct.

### FILE: `sources/multimedia/ffmpeg/libavcodec/h2645data.c`
- **Purpose:** Static table for H.264/5 SAR index -> rational mapping.
- **Key symbols/config:** `ff_h2645_pixel_aspect[17]`.
- **Dependencies:** Used by VUI parser.
- **Integration role:** Canonical lookup for non-extended SAR values.
- **Risks:** Low; table errors would globally skew display aspect handling.
- **Study notes:** Small but foundational for VUI correctness.

### FILE: `sources/multimedia/ffmpeg/libavcodec/h2645data.h`
- **Purpose:** Declaration header for common H.264/5 data tables.
- **Key symbols/config:** extern `ff_h2645_pixel_aspect`.
- **Dependencies:** Included by VUI parser and any module needing SAR lookup.
- **Integration role:** Lightweight cross-file linkage.
- **Risks:** Minimal.
- **Study notes:** None beyond symbol location.

### FILE: `sources/multimedia/ffmpeg/libavcodec/h264_cabac.c`
- **Purpose:** Core H.264 CABAC macroblock decoding implementation, including context initialization tables and residual/motion decoding logic.
- **Key symbols/config:** Large `cabac_context_init_I/PB` tables, `ff_h264_init_cabac_states`, `ff_h264_decode_mb_cabac`, many `decode_cabac_*` helpers, `CABAC(h)` and `UNCHECKED_BITSTREAM_READER`.
- **Dependencies:** CABAC primitives (`cabac.h`), H.264 slice/context structures (`h264dec.h`, `h264data.h`, `h264_mvpred.h`), arch-specific optimized includes (`x86/loongarch`).
- **Integration role:** Hot-path entropy decode for CABAC-coded slices; outputs MB type, refs, MVs, CBP, residual coefficients, qscale, and neighbor caches.
- **Risks:** Extremely branch-dense and stateful; subtle cache/ref/list interactions; malformed streams can stress rare error branches; performance-sensitive changes risk regressions.
- **Study notes:** Best read in phases: (1) CABAC state init, (2) MB type/skip parsing, (3) motion/ref decode, (4) residual decode by chroma format, (5) write-back tables/caches.

