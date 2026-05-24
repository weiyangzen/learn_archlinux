# Research: sources/multimedia/ffmpeg/libavcodec/sbrdsp_template.c

Source group: `group-023378-27ce1492ec3f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/libavcodec/sanm.c`
- **Purpose:** Full decoder for LucasArts Smush/SANM video, handling two families: palette-based ANIM/SAN (`version==0`, `AV_PIX_FMT_PAL8`) and BL16 (`version==1`, `AV_PIX_FMT_RGB565`).
- **Important symbols/config:** `SANMVideoContext` owns parsing state, frame buffers (`fbuf/frm0/frm1/frm2`), palette delta machinery (`pal`, `delta_pal`, `shift_pal`), glyph/tile/motion tables (`p4x4glyphs`, `p8x8glyphs`, `c47_mv`, `c37_mv`, `c4tbl`), and STOR/FTCH state (`stored_frame`, `stor_size`).
- **Core flow:** `decode_frame()` routes to `decode_anim()` or `decode_bl16()`. ANIM path iterates chunk tags (`NPAL/XPAL/FOBJ/STOR/FTCH`) and dispatches subcodecs (`old_codec1/2/4/20/21/23/31/37/45/47/48`) via `process_frame_obj()`. BL16 path decodes per-frame headers/codebooks then subcodecs (`bl16_decode_0..8`).
- **Dependencies:** FFmpeg bitstream helpers (`bytestream2_*`), buffer allocators (`av_fast_padded_mallocz`, `av_fast_malloc`), frame APIs (`ff_get_buffer`, `ff_set_dimensions`), copy kernels (`copy_block4/8/16`), logging/reporting APIs.
- **Integration role:** Registers `ff_sanm_decoder`; outputs indexed or RGB565 frame planes and updates palette side data for PAL8.
- **Risks/edge behavior:** Many legacy subcodecs with format-specific quirks; heavy bounds checks exist but logic is complex (MV validation, recursive block decode in codec47/BL16 `0xFF`, dynamic dimension changes, STOR replay semantics). Silent/lenient handling for some invalid or missing data is intentional for game assets.

## `sources/multimedia/ffmpeg/libavcodec/sbc.c`
- **Purpose:** Shared SBC utility logic used by both encoder and decoder.
- **Important symbols/config:** `sbc_offset4/sbc_offset8` loudness offset tables from A2DP spec; `ff_sbc_crc8()` and `ff_sbc_calculate_bits()`.
- **Core algorithms:**  
  1. CRC-8 over header bits (byte-aligned + tail bit handling).  
  2. Bit allocation (“bitneed/bitslice/bitpool”) with separate paths for mono/dual vs stereo/joint-stereo.
- **Dependencies:** `sbc.h` for `sbc_frame`; `AVCRC`/`av_crc`.
- **Integration role:** Central normative bit allocation and CRC behavior; encode/decode correctness depends on exact equivalence.
- **Risks:** Spec-faithful but branch-heavy; subtle off-by-one in bitpool loops would break interoperability, so this file is high regression sensitivity.

## `sources/multimedia/ffmpeg/libavcodec/sbc.h`
- **Purpose:** Common SBC constants, enums, frame struct, and shared function declarations.
- **Important symbols/config:** Syncwords (`SBC_SYNCWORD`, `MSBC_SYNCWORD`), mode/allocation/frequency/subband macros, `MSBC_BLOCKS`, alignment (`SBC_ALIGN`), `SBCDEC_FIXED_EXTRA_BITS`.
- **Data model:** `struct sbc_frame` stores parsed header fields, joint flags, scale factors, and subband samples (`sb_sample_f` encoder view, `sb_sample` decoder view via union).
- **Dependencies:** `libavutil/crc.h`, `mem_internal.h`.
- **Integration role:** Contract between parser/encoder/decoder/DSP; field meanings drive frame sizing, packing, and synthesis.

## `sources/multimedia/ffmpeg/libavcodec/sbc_parser.c`
- **Purpose:** Frame parser for SBC/mSBC streams.
- **Important symbols/config:** `SBCParseContext` with small header buffer to handle partial input; `sbc_parse_header()` computes frame length and stream params.
- **Core behavior:** Detects mSBC special header (`0xAD 00 00` -> fixed 57-byte frame), validates SBC syncword, extracts mode/blocks/subbands/bitpool, computes frame length formula, updates `AVCodecContext` (`sample_rate`, channel count, `frame_size`) and parser `duration`.
- **Dependencies:** parser framework (`ParseContext`, `ff_combine_frame`), `sbc.h` constants.
- **Integration role:** Packet boundary recovery and metadata propagation before decode.
- **Risks:** Header buffering logic must handle arbitrary packet splits; malformed headers return sentinel negatives and rely on parser combine machinery.

## `sources/multimedia/ffmpeg/libavcodec/sbcdec.c`
- **Purpose:** SBC decoder implementation: bitstream unpack + synthesis to PCM.
- **Important symbols/config:** `SBCDecContext` (`sbc_frame` + synthesis state `V`/`offset`), `sbc_unpack_frame()`, `sbc_synthesize_four/eight()`.
- **Core flow:** Parse sync/header/CRC/bitpool; reconstruct quantized subband samples; optional joint-stereo undo; allocate planar S16 output; run synthesis filterbank per block/subband.
- **Dependencies:** shared SBC helpers (`ff_sbc_crc8`, `ff_sbc_calculate_bits`), synthesis tables from `sbcdec_data.h`, FFmpeg frame API.
- **Integration role:** Registered as `ff_sbc_decoder` with dynamic channel config capability.
- **Risks:** Fixed-point-style arithmetic and bit extraction are sensitive to overflow/shift correctness; malformed input returns negative parse errors (-1..-4 semantics).

## `sources/multimedia/ffmpeg/libavcodec/sbcdec_data.h`
- **Purpose:** Static decoder synthesis/prototype tables for SBC.
- **Important symbols/config:** Macros `SS4/SS8/SN4/SN8` scale constants into fixed-point integer tables; arrays `sbc_proto_*` and `synmatrix*`.
- **Dependencies:** `sbc.h` (`SBCDEC_FIXED_EXTRA_BITS`).
- **Integration role:** Read-only coefficients used by `sbcdec.c` synthesis loops.
- **Risks:** Any table or scaling macro drift changes decoded audio; correctness depends on exact constants.

## `sources/multimedia/ffmpeg/libavcodec/sbcdsp.c`
- **Purpose:** SBC encoder DSP “building blocks” in C plus arch-dispatch hooks.
- **Important symbols/config:** Analysis kernels (`sbc_analyze_*`), input reorder/deinterleave (`sbc_enc_process_input_4s/8s`), scale factor calculators (`sbc_calc_scalefactors`, `_j`), init `ff_sbcdsp_init()`.
- **Core behavior:** Performs SIMD-friendly polyphase analysis preparation and transform, manages circular X buffers, computes per-subband scalefactors and joint-stereo decision.
- **Dependencies:** `sbcdsp_data.h` constant tables; `sbc.h`; optional arch init (`arm/x86`).
- **Integration role:** Encoder-side performance/quality-critical primitives used by `sbcenc.c`.
- **Risks:** Reordering code is intricate (special 8-subbands edge paths, wraparound copies); small mistakes cause spectral corruption without immediate crashes.

## `sources/multimedia/ffmpeg/libavcodec/sbcdsp.h`
- **Purpose:** Interface for SBC DSP context and function pointers.
- **Important symbols/config:** `SBCDSPContext` includes X history buffer, `position`, `increment`, analysis/input/scalefactor callbacks; constants `SCALE_OUT_BITS`, `SBC_X_BUFFER_SIZE`.
- **Dependencies:** `sbc.h`, aligned memory macros.
- **Integration role:** ABI-like contract between encoder and C/arch-specific DSP implementations.
- **Risks:** Function pointer contracts assume strict data layout/alignment; mismatch can break optimized backends.

## `sources/multimedia/ffmpeg/libavcodec/sbcdsp_data.h`
- **Purpose:** Large constant tables for SBC analysis filter in SIMD-friendly reordered form.
- **Important symbols/config:** `SBC_PROTO_FIXED_SCALE`, `SBC_COS_TABLE_FIXED_SCALE`, `F_PROTO/F_COS`; four major aligned tables for 4/8 subbands, even/odd phases.
- **Dependencies:** `sbc.h`, alignment macros.
- **Integration role:** Used by analysis kernels in `sbcdsp.c` and arch variants.
- **Risks:** Table ordering is phase-dependent; accidental edits can silently degrade coding efficiency/quality.

## `sources/multimedia/ffmpeg/libavcodec/sbcenc.c`
- **Purpose:** SBC/mSBC encoder implementation.
- **Important symbols/config:** `SBCEncContext` (`max_delay`, `msbc`, `sbc_frame`, `SBCDSPContext`), option table (`sbc_delay`, `msbc`, profile hook), `sbc_pack_frame()`.
- **Core flow:** Init chooses mode/subbands/blocks/bitpool from bitrate/channels/delay/profile; per frame: process PCM into analysis buffer, run analysis/scalefactors, optionally joint stereo, pack bits + CRC into SBC frame.
- **Dependencies:** shared SBC helpers, `sbcdsp` primitives, FFmpeg putbits and encoder APIs.
- **Integration role:** Registered as `ff_sbc_encoder`; outputs compliant SBC or mSBC frames.
- **Risks:** Parameter-derivation heuristics have many constraints; invalid combos return errors. Frame-size and bitpool math must match spec and parser/decoder expectations exactly.

## `sources/multimedia/ffmpeg/libavcodec/sbr.h`
- **Purpose:** Core SBR (AAC Spectral Band Replication) structures and function-pointer context definitions.
- **Important symbols/config:** `SpectrumParameters`, `SBRData`, `AACSBRContext`, and top-level `SpectralBandReplication` with extensive band tables, patching data, envelope/noise state, QMF buffers, MDCT contexts, DSP context.
- **Dependencies:** `aacps.h`, `sbrdsp.h`, `libavutil/tx.h`, fixed/float abstraction types (`AAC_FLOAT`, `INTFLOAT`, `AAC_SIGNE`).
- **Integration role:** Shared state contract for AAC+SBR decoder pipeline across parsing, HF generation, and QMF synthesis.
- **Risks:** Large mutable state with tight invariants (`kx/m`, band tables, reset logic); integration bugs usually surface as artifacts rather than hard failures.

## `sources/multimedia/ffmpeg/libavcodec/sbrdsp.c`
- **Purpose:** Floating-point SBR DSP primitive implementations.
- **Important symbols/config:** `USE_FIXED 0`; implements core kernels: energy (`sbr_sum_square_c`), QMF shuffles/deinterleave, autocorrelation, HF generation/filtering/noise application.
- **Dependencies:** `sbrdsp.h`, `aac.h`, `libavutil/intfloat.h`, shared template include `sbrdsp_template.c`.
- **Integration role:** Supplies default float backend methods for `ff_sbrdsp_init` (via template), with optional arch overrides.
- **Risks:** Numeric stability/perf tradeoffs in autocorrelation/HF code paths; bit-level sign-flip tricks via union punning are fast but delicate.

## `sources/multimedia/ffmpeg/libavcodec/sbrdsp.h`
- **Purpose:** Public DSP vtable for SBR operations and init declarations.
- **Important symbols/config:** `SBRDSPContext` function pointers for QMF pre/post, autocorrelation, HF gen/filter/noise variants; `ff_sbr_noise_table` extern; arch init prototypes.
- **Dependencies:** `aac_defines.h` type abstraction.
- **Integration role:** Decouples AAC/SBR logic from implementation backend (C, x86, ARM, AArch64, RISC-V).
- **Risks:** Backend implementations must match pointer signatures and expected scaling semantics exactly.

## `sources/multimedia/ffmpeg/libavcodec/sbrdsp_fixed.c`
- **Purpose:** Fixed-point SBR DSP implementation (`USE_FIXED 1`) for integer pipeline builds.
- **Important symbols/config:** SoftFloat-centric energy/autocorrelation/HF routines; explicit rounding/shift guards; fixed noise application returning error on shift overflow.
- **Dependencies:** same SBR DSP contract as float path; includes `sbrdsp_template.c` to wire init/table exports.
- **Integration role:** Drop-in fixed backend with deterministic integer arithmetic.
- **Risks:** High complexity in overflow management and exponent handling; subtle shift/rounding mistakes can produce hard-to-debug distortion or range errors.

## `sources/multimedia/ffmpeg/libavcodec/sbrdsp_template.c`
- **Purpose:** Shared template that defines common SBR DSP wrappers, init wiring, and noise table data for both float/fixed builds.
- **Important symbols/config:** `sbr_sum64x5_c`, `sbr_qmf_deint_bfly_c`, four `hf_apply_noise_*` phase variants, `AAC_RENAME(ff_sbrdsp_init)`, and huge `ff_sbr_noise_table` (with duplicated prefix for SIMD-friendly access).
- **Dependencies:** compile-time `USE_FIXED` branches, arch feature macros, `AAC_RENAME` symbol plumbing.
- **Integration role:** Centralizes common setup logic and shared constants; included by both `sbrdsp.c` and `sbrdsp_fixed.c`.
- **Risks:** Include-template pattern is powerful but easy to break with macro/config mismatches; noise table integrity is critical for decoder output character.



