# Research: sources/multimedia/ffmpeg/libavcodec/dnxuc_parser.c

Source group: `group-023324-818d976b7730`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/libavcodec/diracdec.c`
- **Purpose:** Full Dirac/VC-2 video decoder implementation (bitstream parse, transform decode, motion compensation, frame reordering/output).
- **Important symbols/config:** `DiracContext`, `DiracFrame`, `DiracBlock`, `Plane`, `SubBand`; limits like `MAX_REFERENCE_FRAMES`, `MAX_DELAY`, `MAX_BLOCKSIZE`; parse/unit constants (`DATA_UNIT_HEADER_SIZE`, parse-code flags); `DIRAC_MAX_QUANT_INDEX` checks via `diractab`.
- **Dependencies:** Dirac bit coding (`dirac_arith.h`, `dirac_vlc.h`), DWT (`dirac_dwt.h`), DSP backends (`diracdsp.h`, `videodsp.h`, `mpegvideoencdsp.h`), FFmpeg threading (`execute`, `execute2`, `ff_thread_once`).
- **Integration role:** Registers `ff_dirac_decoder`; consumes sequence/picture units, maintains reference and delayed-frame queues, outputs `AVFrame`.
- **Risks:** High complexity around slice parsing and damaged-bitstream tolerance; many integer/bounds paths (slice sizes, quant deltas, block sizes, reference lookup); motion-comp edge handling and per-thread buffers are bug-prone.
- **Study notes:** Trace flow in order: `dirac_decode_frame` -> `dirac_decode_data_unit` -> `dirac_decode_picture_header` -> (`dirac_unpack_*`) -> `dirac_decode_frame_internal`; then study low-delay/HQ slice paths and MC/OBMC path separately.

### `sources/multimedia/ffmpeg/libavcodec/diracdsp.c`
- **Purpose:** C DSP kernels for Dirac: hpel filtering, subpel interpolation (put/avg), weighted prediction, OBMC accumulation, clamped write/add, dequant.
- **Important symbols/config:** `FILTER` tap macro; `PIXOP_BILINEAR`, `DIRAC_WEIGHT`, `ADD_OBMC`, `DEQUANT_SUBBAND` macro-generated kernels; `ff_diracdsp_init`.
- **Dependencies:** `diracdsp.h` interface; x86 override hook `ff_diracdsp_init_x86`.
- **Integration role:** Backend function table consumed by `diracdec.c` (`DiracDSPContext`).
- **Risks:** Macro-heavy code can hide assumptions (fixed widths 8/16/32, even-step loops, stride semantics); correctness depends on caller-provided alignment/geometry.
- **Study notes:** Map each function family to callsites in `diracdec.c` (`mc_subpel`, `block_mc`, HQ dequant path).

### `sources/multimedia/ffmpeg/libavcodec/diracdsp.h`
- **Purpose:** Public internal interface for Dirac DSP operations.
- **Important symbols/config:** `DiracDSPContext` function-pointer matrix (`put/avg` by width/subpel mode), weighting callbacks, OBMC/dequant functions; `DECL_DIRAC_PIXOP` prototypes.
- **Dependencies:** Consumed by `diracdec.c`, implemented in `diracdsp.c` and arch-specific files.
- **Integration role:** Decouples codec logic from C/SIMD implementations.
- **Risks:** Table index conventions are non-obvious (`width` index 0/1/2 and `subpel` mode 0..3); misuse causes wrong interpolation path.
- **Study notes:** Keep this file as the contract when auditing SIMD replacements.

### `sources/multimedia/ffmpeg/libavcodec/diractab.c`
- **Purpose:** Shared Dirac/VC-2 quantization-related static tables.
- **Important symbols/config:** `ff_dirac_default_qmat`, `ff_dirac_qscale_tab`, `ff_dirac_qoffset_intra_tab`, `ff_dirac_qoffset_inter_tab`.
- **Dependencies:** Referenced by decoder/encoder quant/dequant logic.
- **Integration role:** Central numeric constants for quant index -> scale/offset mapping.
- **Risks:** Any table corruption or size mismatch cascades into severe decode/encode artifacts; boundary reliance via `DIRAC_MAX_QUANT_INDEX`.
- **Study notes:** Verify index bounds where used (`quant > DIRAC_MAX_QUANT_INDEX - 1` checks in decoder).

### `sources/multimedia/ffmpeg/libavcodec/diractab.h`
- **Purpose:** Declaration header for shared Dirac quant tables.
- **Important symbols/config:** extern table declarations; `DIRAC_MAX_QUANT_INDEX` macro based on `ff_dirac_qscale_tab` length.
- **Dependencies:** Included by Dirac codec code.
- **Integration role:** Single source of quant-table ABI between C units.
- **Risks:** Depends on `FF_ARRAY_ELEMS` visibility from included headers in translation units.
- **Study notes:** Good anchor for table-size assumptions during refactors.

### `sources/multimedia/ffmpeg/libavcodec/dnxhd_parser.c`
- **Purpose:** DNxHD/VC-3 parser that finds frame boundaries from header prefix and CID-derived frame size.
- **Important symbols/config:** `DNXHDParserContext` (`cur_byte`, `remaining`, `w`, `h`); `dnxhd_find_frame_end`, `dnxhd_parse`; `PARSER_FLAG_COMPLETE_FRAMES`.
- **Dependencies:** `ff_dnxhd_check_header_prefix`, `ff_dnxhd_get_frame_size`, `ff_dnxhd_get_hr_frame_size`, `ff_combine_frame`.
- **Integration role:** Supplies packetized frame chunks to DNxHD decoder.
- **Risks:** Stateful incremental parsing can desync on malformed input; correctness depends on late header fields (`w/h/cid`) arriving before size determination.
- **Study notes:** Watch `remaining` transitions and EOF behavior for streaming robustness.

### `sources/multimedia/ffmpeg/libavcodec/dnxhddata.c`
- **Purpose:** Canonical DNxHD/DNxHR profile data and VLC/quant/run tables plus CID lookup helpers.
- **Important symbols/config:** Massive static tables (weights, DC/AC VLCs, run tables), `dnxhd_cid_table[]` (`CIDEntry` records), `ff_dnxhd_get_cid_table`, `ff_dnxhd_get_frame_size`, `ff_dnxhd_get_hr_frame_size`, `ff_dnxhd_find_cid`.
- **Dependencies:** `dnxhddata.h`, FFmpeg logging/macros/rationals.
- **Integration role:** Shared truth source for parser/decoder/encoder profile behavior and bitstream syntax tables.
- **Risks:** Table-driven code is brittle to manual edits; wrong CID metadata affects compatibility and packet sizing; experimental/MBAFF gating in `ff_dnxhd_find_cid` is policy-sensitive.
- **Study notes:** Treat `CIDEntry` as schema; audit by CID path (decoder init, encoder selection, parser size detection).

### `sources/multimedia/ffmpeg/libavcodec/dnxhddata.h`
- **Purpose:** DNxHD/DNxHR shared type/constants and helper inlines.
- **Important symbols/config:** `CIDEntry` struct, flags (`DNXHD_INTERLACED`, `DNXHD_MBAFF`, `DNXHD_444`), header-prefix constants/check helpers, function declarations.
- **Dependencies:** Used by parser/decoder/encoder.
- **Integration role:** Shared API boundary for DNx family modules.
- **Risks:** Prefix checks are strict and format-specific; false positives/negatives here affect parser lock-on.
- **Study notes:** `ff_dnxhd_check_header_prefix_hr` logic is key for DNxHR variable header handling.

### `sources/multimedia/ffmpeg/libavcodec/dnxhddec.c`
- **Purpose:** DNxHD/DNxHR decoder (header parse, VLC decode, block inverse transform, macroblock/frame reconstruction).
- **Important symbols/config:** `DNXHDContext`, `RowContext`, per-bitdepth block decode functions, `dnxhd_decode_header`, `dnxhd_decode_row`, `dnxhd_decode_macroblock`; `UNCHECKED_BITSTREAM_READER`.
- **Dependencies:** `dnxhddata` tables/functions, VLC subsystem, IDCT/BlockDSP, FFmpeg threading (`execute2`).
- **Integration role:** Registers `ff_dnxhd_decoder`; works with parser-provided frame units and outputs decoded frames.
- **Risks:** Complex feature matrix (interlaced fields, MBAFF, ACT, 4:2:2/4:4:4, 8/10/12-bit); malformed scan offsets and variable headers can trigger decode failures; ACT variable mode partly unsupported (logged).
- **Study notes:** Best reading path: header validation -> VLC table selection by CID -> row threading -> macroblock mapping for 4:2:2 vs 4:4:4.

### `sources/multimedia/ffmpeg/libavcodec/dnxhdenc.c`
- **Purpose:** DNxHD/DNxHR encoder with profile selection, quantization/VLC coding, rate control (fast and RD), slice/threaded output.
- **Important symbols/config:** `AVOption` profile/nitris/ibias; quantization paths (`dnxhd_10bit_dct_quantize*`), VLC init from tables, RC pipelines (`dnxhd_encode_fast`, `dnxhd_encode_rdo`), per-row threading and slice offsets.
- **Dependencies:** `dnxhddata` CID tables, MPEGvideo encode DSP stack, thread helpers, optional x86 init hook.
- **Integration role:** Registers `ff_dnxhd_encoder`; enforces profile/pix_fmt constraints and writes compliant coding units/headers.
- **Risks:** Tight coupling between CID constraints and RC fit; encode can fail when bits cannot fit (`qmax` guidance); interlaced unsupported for DNxHR profiles; thread-context cloning needs careful state isolation.
- **Study notes:** Separate concerns when studying: init/profile gating, quant+VLC pipeline, then RC search strategy and slice packing.

### `sources/multimedia/ffmpeg/libavcodec/dnxhdenc.h`
- **Purpose:** Internal DNxHD encoder context/structure declarations.
- **Important symbols/config:** `DNXHDEncContext` fields for CID/profile, qmat/VLC/RC buffers, thread copies, block scratch, slice bookkeeping, function pointer `get_pixels_8x4_sym`.
- **Dependencies:** Used mainly by `dnxhdenc.c` and arch-specific init.
- **Integration role:** State container enabling per-thread encode and shared rate-control bookkeeping.
- **Risks:** Large mutable state with mixed per-frame/permanent buffers; ownership/lifetime discipline is essential.
- **Study notes:** Useful map for memory lifecycle (`init` allocations vs `encode_end` frees).

### `sources/multimedia/ffmpeg/libavcodec/dnxuc_parser.c`
- **Purpose:** Parser for DNxUncompressed (SMPTE RDD 50) streams, framing by `'pack'` chunk signature and size.
- **Important symbols/config:** `DNxUcParseContext` with `remaining`; `dnxuc_parse` state machine and `ff_combine_frame` integration.
- **Dependencies:** Parser framework and `av_bswap32`.
- **Integration role:** Provides frame packet boundaries before decode stage for `AV_CODEC_ID_DNXUC`.
- **Risks:** Relies on signature scan and declared size validity; malformed sizes can delay resync.
- **Study notes:** Compare logic to `dnxhd_parser.c`: same incremental framing pattern, different sync marker and size semantics.

