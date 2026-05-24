# Research: sources/multimedia/ffmpeg/libavcodec/truemotion1data.h

Source group: `group-023385-71d0a7b683cc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/libavcodec/truemotion1.c`
- **Purpose**: Decoder for Duck TrueMotion 1 video, mainly 16-bit paths (RGB555/565-like) with partial 24-bit handling (`AV_PIX_FMT_0RGB32` path).
- **Key symbols/config**: `TrueMotion1Context`, `truemotion1_decode_header()`, `truemotion1_decode_16bit()`, `truemotion1_decode_24bit()`, predictor macros (`APPLY_*`, `GET_NEXT_INDEX`), `compression_types[]`.
- **Dependencies**: FFmpeg core decode API (`AVCodecContext`, `ff_reget_buffer`, `ff_set_dimensions`), table data from `truemotion1data.h`.
- **Integration role**: Packet header parse -> table selection/generation -> block/predictor reconstruction -> frame output via `ff_truemotion1_decoder`.
- **Risks**: Heavy macro logic obscures control flow; many early-return unsupported cases (`SPRITE`, odd width, non-multiple-of-4 height, interpolated/special frames); potential fragile stream-boundary behavior handled by in-loop checks.
- **Study notes**: Understand header unscrambling/XOR first, then predictor table generation, then scanline/block decode state (`vert_pred`, `horiz_pred`, change bits).

### `sources/multimedia/ffmpeg/libavcodec/truemotion1data.h`
- **Purpose**: Static decode tables for TrueMotion1 delta sets and vector tables.
- **Key symbols/config**: `ydt*`, `cdt*`, `fat_*`, `pc_tbl2/3/4`, `tables[]`.
- **Dependencies**: Consumed by `truemotion1.c` table-selection and predictor-generation code.
- **Integration role**: Supplies codec-specific entropy/predictor mapping constants.
- **Risks**: Table correctness is critical; comments already flag suspicious entries (e.g., `fat_ydt4` pattern break, `fat_cdts` using `fat_ydt4` in last slot).
- **Study notes**: Treat as reference data; verify semantics against historical TM1 specs if behavior mismatches appear.

### `sources/multimedia/ffmpeg/libavcodec/truemotion2.c`
- **Purpose**: Decoder for TrueMotion 2 using per-stream Huffman-coded token streams and block synthesis.
- **Key symbols/config**: `TM2Context`, stream enums (`TM2_*`), `tm2_build_huff_table()`, `tm2_read_stream()`, block decoders (`tm2_*_block`), `tm2_decode_blocks()`.
- **Dependencies**: `get_bits`, `bytestream`, VLC builder (`ff_vlc_init_from_lengths`), byte-swap DSP.
- **Integration role**: Parses TM2 chunked streams -> reconstructs Y/U/V predictor-domain buffers -> converts to output BGR24 -> registers `ff_truemotion2_decoder`.
- **Risks**: Complex token bookkeeping (`tok_ptrs/tok_lens`), many per-block state transitions; malformed bitstreams can trigger edge paths (mostly guarded); custom YUV->BGR transform is codec-specific and nonstandard.
- **Study notes**: Follow pipeline in order: header -> streams -> tokens/deltas -> block type dispatch -> final pixel conversion/edge extension.

### `sources/multimedia/ffmpeg/libavcodec/truemotion2rt.c`
- **Purpose**: Decoder for TrueMotion2 Real Time variant (`YUV410P`) using simple delta coding.
- **Key symbols/config**: `TrueMotion2RTContext`, `delta_tabs[]`, `truemotion2rt_decode_header()`, `hscale`, `delta_size`.
- **Dependencies**: `get_bits`, FFmpeg buffer/dimension APIs.
- **Integration role**: Header decode -> bitstream delta reconstruction for Y/U/V planes -> mild contrast/chroma adjustments -> `ff_truemotion2rt_decoder`.
- **Risks**: Minimal validation relative to complexity of legacy formats; format assumptions (`delta_size` 2..4, horizontal replication) are strict.
- **Study notes**: Easier than TM2: focus on per-plane delta accumulation and post-adjustment formulas.

### `sources/multimedia/ffmpeg/libavcodec/truespeech.c`
- **Purpose**: TrueSpeech audio decoder (mono), reconstructing 240 samples per 32-byte frame via codebooks, pulse placement, and synthesis filters.
- **Key symbols/config**: `TSContext`, `truespeech_read_frame()`, `truespeech_correlate_filter()`, `truespeech_synth()`.
- **Dependencies**: `truespeech_data.h` tables, bitreader, bswap DSP.
- **Integration role**: Parse compressed params -> generate excitation/filter states over 4 subframes -> output `AV_SAMPLE_FMT_S16` mono.
- **Risks**: Stateful DSP chain is sensitive to arithmetic/sign behavior; no stereo support (`PATCHWELCOME` for other channel counts).
- **Study notes**: Track one frame through functions in call order; many arrays are fixed-size working state reused every subframe.

### `sources/multimedia/ffmpeg/libavcodec/truespeech_data.h`
- **Purpose**: Constant tables for TrueSpeech decoding (codebooks, pulse combinatorics, filter coefficients, decays).
- **Key symbols/config**: `ts_codebook[]`, `ts_pulse_values`, `ts_order2_coeffs`, `ts_pulse_scales`, decay tables.
- **Dependencies**: Used exclusively by `truespeech.c`.
- **Integration role**: Encodes codec model parameters; decoder logic indexes these directly.
- **Risks**: Pure-data correctness risk; hard to audit manually due to volume.
- **Study notes**: Mapping between table purpose and function usage is clear from symbol naming; keep together with `truespeech.c` when refactoring.

### `sources/multimedia/ffmpeg/libavcodec/tscc.c`
- **Purpose**: Decoder for TSCC (Camtasia) combining zlib inflate + MSRLE-style payload decode.
- **Key symbols/config**: `CamtasiaContext`, `decode_frame()`, `decomp_size` calculation, palette handling.
- **Dependencies**: zlib wrapper, `ff_msrle_decode`, palette helper.
- **Integration role**: Inflate compressed frame diff -> decode RLE by pixel depth -> output PAL8/RGB555/BGR24/0RGB32.
- **Risks**: Large `decomp_size` formula tied to worst case; depends on external RLE decoder correctness; empty-picture behavior relies on zlib `Z_DATA_ERROR`.
- **Study notes**: Format is straightforward wrapper architecture; most complexity delegated to zlib + msrle module.

### `sources/multimedia/ffmpeg/libavcodec/tscc2.c`
- **Purpose**: Decoder for TSCC2 (Dora), macroblock-based YUV444 with custom VLC-coded coefficients and slice metadata.
- **Key symbols/config**: `TSCC2Context`, global VLCs (`dc_vlc`, `nc_vlc[]`, `ac_vlc[]`), `tscc2_decode_mb()`, `tscc2_decode_slice()`.
- **Dependencies**: `tscc2data.h` codebooks/lens/symbols, VLC infrastructure, bitreader/bytestream.
- **Integration role**: Parse frame/slice quant metadata -> decode per-macroblock residuals or raw fills -> IDCT4 -> planar output.
- **Risks**: Static global VLC tables initialized once; bitstream errors in AC run/position can corrupt block decode (guarded with bounds checks).
- **Study notes**: Decode order is metadata-heavy; understanding slice quant run-length coding is key before MB path.

### `sources/multimedia/ffmpeg/libavcodec/tscc2data.h`
- **Purpose**: Quantization tables and VLC symbol/length tables for TSCC2 decoder.
- **Key symbols/config**: `tscc2_quants`, `tscc2_dc_vlc_*`, `tscc2_nc_vlc_*`, `tscc2_ac_vlc_*`, `tscc2_ac_vlc_sizes`.
- **Dependencies**: Loaded by `tscc2.c` during one-time VLC construction.
- **Integration role**: Defines codec entropy model and quant curves.
- **Risks**: Dense table payload; any accidental edits are high impact and hard to detect without conformance vectors.
- **Study notes**: Treat as immutable reference data paired with decoder logic assumptions (code counts must match).

### `sources/multimedia/ffmpeg/libavcodec/tta.c`
- **Purpose**: TTA lossless audio decoder, including optional encrypted-format password path.
- **Key symbols/config**: `TTAContext`, `tta_decode_init()`, `tta_decode_frame()`, Rice + hybrid filter + predictor loop, CRC checks.
- **Dependencies**: `ttadata.h`, `ttadsp.h`, unary reader, thread buffer API, AVOption (`password`).
- **Integration role**: Parse extradata header -> setup per-channel filter/rice state -> decode frame residuals -> decorrelate channels -> output PCM.
- **Risks**: Bit-depth-dependent paths (`bps` 1/2/3), special 24-bit direct decode buffer aliasing, encrypted-mode key derivation assumptions.
- **Study notes**: Core decode loop mirrors encoder inverse; follow unary/Rice depth logic carefully to reason about error handling.

### `sources/multimedia/ffmpeg/libavcodec/ttadata.c`
- **Purpose**: Shared TTA constants and lightweight init helpers.
- **Key symbols/config**: `ff_tta_shift_1`, `ff_tta_shift_16`, `ff_tta_filter_configs`, `ff_tta_rice_init()`, `ff_tta_filter_init()`.
- **Dependencies**: Used by both decoder (`tta.c`) and encoder (`ttaenc.c`).
- **Integration role**: Centralizes numeric constants and common state initialization.
- **Risks**: Shared constant changes would break decoder/encoder symmetry.
- **Study notes**: Good anchor file for understanding TTA adaptive parameter initialization.

### `sources/multimedia/ffmpeg/libavcodec/ttadata.h`
- **Purpose**: Shared TTA type definitions and API declarations.
- **Key symbols/config**: `TTAFilter`, `TTARice`, `TTAChannel`, extern constants, init function prototypes.
- **Dependencies**: Included across TTA decoder/encoder/DSP units.
- **Integration role**: Defines ABI-level shared structures for TTA implementation.
- **Risks**: Struct layout changes ripple broadly.
- **Study notes**: Keep synchronized with DSP code assumptions (`MAX_ORDER` 16, but active filter taps are 8 in current C DSP).

### `sources/multimedia/ffmpeg/libavcodec/ttadsp.c`
- **Purpose**: Decoder-side TTA adaptive hybrid filter DSP implementation and init.
- **Key symbols/config**: `tta_filter_process_c()`, `ff_ttadsp_init()`.
- **Dependencies**: `ttadsp.h`, optional x86 asm hook.
- **Integration role**: Called sample-by-sample from `tta.c` decode loop.
- **Risks**: Signed/unsigned arithmetic subtleties are intentional; altering may break bit-exactness.
- **Study notes**: Compare with encoder DSP (`ttaencdsp.c`) to see algebraic inverse relationship.

### `sources/multimedia/ffmpeg/libavcodec/ttadsp.h`
- **Purpose**: Decoder DSP interface for TTA.
- **Key symbols/config**: `TTADSPContext` function pointer, init declarations.
- **Dependencies**: Used by `tta.c` and architecture-specific DSP files.
- **Integration role**: Abstraction layer for C/optimized filter backends.
- **Risks**: Function signature must remain consistent across implementations.
- **Study notes**: Minimal but central to performance portability.

### `sources/multimedia/ffmpeg/libavcodec/ttaenc.c`
- **Purpose**: TTA encoder mirroring decoder model (prediction + adaptive filter + Rice coding + CRC).
- **Key symbols/config**: `TTAEncContext`, `tta_encode_frame()`, dynamic packet growth loop, `get_sample()`.
- **Dependencies**: `ttadata.h`, `ttaencdsp.h`, bit writer, CRC, packet alloc helpers.
- **Integration role**: Produces per-frame TTA bitstream packets from PCM input formats U8/S16/S32(24-bit effective).
- **Risks**: Packet size growth retry loop complexity; channel decorrelation ordering must match decoder inverse exactly.
- **Study notes**: Decoder/encoder are best studied together for transform symmetry and Rice adaptation behavior.

### `sources/multimedia/ffmpeg/libavcodec/ttaencdsp.c`
- **Purpose**: Encoder-side TTA filter DSP (inverse direction of decoder filter process).
- **Key symbols/config**: `ttaenc_filter_process_c()`, `ff_ttaencdsp_init()`.
- **Dependencies**: `ttaencdsp.h`, optional x86 asm.
- **Integration role**: Provides per-sample residual shaping before Rice coding in `ttaenc.c`.
- **Risks**: Any arithmetic mismatch vs decoder-side inverse breaks lossless roundtrip.
- **Study notes**: Compare variable update order with `ttadsp.c`; difference is intentional.

### `sources/multimedia/ffmpeg/libavcodec/ttaencdsp.h`
- **Purpose**: Encoder DSP interface for TTA.
- **Key symbols/config**: `TTAEncDSPContext` function pointer and init declarations.
- **Dependencies**: Encoder core + arch-specific optimizations.
- **Integration role**: Backend abstraction identical in shape to decoder DSP header.
- **Risks**: ABI/signature drift risk.
- **Study notes**: Thin interface; primarily for runtime dispatch.

### `sources/multimedia/ffmpeg/libavcodec/ttmlenc.c`
- **Purpose**: TTML subtitle encoder converting ASS subtitle events/styles to TTML payload + extradata metadata.
- **Key symbols/config**: `TTMLContext`, ASS callbacks (`ttml_text_cb`, `ttml_new_line_cb`), `ttml_write_header_content()`, region/style mapping helpers.
- **Dependencies**: ASS split/parser (`ass_split.h`), `AVBPrint`, XML escaping helpers, `ttmlenc.h`.
- **Integration role**: Builds TTML codec extradata with namespacing/layout and encodes each subtitle rect to TTML text spans.
- **Risks**: Strict validation on style margins/font/alignment; unsupported subtitle rect types fail hard.
- **Study notes**: Two-part extradata format (signature + NUL-separated strings) is important for muxer interoperability.

### `sources/multimedia/ffmpeg/libavcodec/ttmlenc.h`
- **Purpose**: Shared constants for TTML encoder extradata/signature and default XML namespace block.
- **Key symbols/config**: `TTMLENC_EXTRADATA_SIGNATURE`, `TTML_DEFAULT_NAMESPACING`.
- **Dependencies**: Included by `ttmlenc.c`.
- **Integration role**: Keeps wire-format markers centralized.
- **Risks**: Signature/namespace edits can break decoder-side expectations in downstream pipelines.
- **Study notes**: Small but protocol-defining header.

### `sources/multimedia/ffmpeg/libavcodec/twinvq.c`
- **Purpose**: Core TwinVQ decode engine (spectrum decode, LSP envelope, gain/dequant, IMDCT/window, packet/frame management).
- **Key symbols/config**: `ff_twinvq_decode_frame()`, `dequant()`, `decode_lsp()`, `dec_lpc_spectrum_inv()`, `imdct_output()`, `init_mdct_win()`, `init_bitstream_params()`.
- **Dependencies**: `twinvq.h`, AVTX MDCT, float DSP, codec-specific data in mode tables provided by frontend decoders.
- **Integration role**: Shared backend used by VQF/MetaSound TwinVQ frontends.
- **Risks**: Numerically sensitive psychoacoustic reconstruction; complex permutation/bit allocation logic; heavy reliance on mode-table correctness.
- **Study notes**: Start from `ff_twinvq_decode_frame()` and drill into staged transforms; many helper paths are codec-model specific, not generic MDCT patterns.

### `sources/multimedia/ffmpeg/libavcodec/twinvq.h`
- **Purpose**: TwinVQ shared types/constants/context definitions and public internal APIs.
- **Key symbols/config**: `TwinVQContext`, `TwinVQModeTab`, frame enums, codec enums, function pointer hooks (`read_bitstream`, `dec_bark_env`, `decode_ppc`).
- **Dependencies**: Used by `twinvq.c` and specific decoders (`twinvqdec.c`, metasound variant elsewhere).
- **Integration role**: Contract layer for shared TwinVQ backend with frontend-specific parsing/tables.
- **Risks**: Large context with many fixed-size arrays; mismatch between mode-table parameters and context limits can be dangerous.
- **Study notes**: Essential map for navigating TwinVQ codebase.

### `sources/multimedia/ffmpeg/libavcodec/twinvqdec.c`
- **Purpose**: VQF TwinVQ frontend decoder: mode selection, bitstream parsing, bark/LSP/PPC setup, then delegation to shared core.
- **Key symbols/config**: mode table instances (`mode_08_08` ... `mode_44_48`), `twinvq_read_bitstream()`, `dec_bark_env()`, `decode_ppc()`, `twinvq_decode_init()`.
- **Dependencies**: `twinvq.h`, `twinvq_data.h`.
- **Integration role**: Provides VQF-specific tables and parser callbacks plugged into `ff_twinvq_decode_init()`/`ff_twinvq_decode_frame()`.
- **Risks**: Bitrate/sample-rate matrix is hardcoded; unsupported combinations fail; parser must stay aligned with frame-size math.
- **Study notes**: Good entry point for format-level behavior before diving into shared reconstruction in `twinvq.c`.

### `sources/multimedia/ffmpeg/libavcodec/txd.c`
- **Purpose**: Decoder for Renderware TXD texture images (paletted, raw RGBA, DXT1/DXT3-compressed variants).
- **Key symbols/config**: `txd_decode_frame()`, `TXD_DXT1/TXD_DXT3`, depth/version checks.
- **Dependencies**: bytestream API, `texturedsp` DXT block decoders.
- **Integration role**: Parses TXD header fields -> selects pixel format/path -> decodes texture data to frame.
- **Risks**: Limited version/format support; returns `PATCHWELCOME` for unsupported D3D/depth combos.
- **Study notes**: Header parsing offsets are fixed and format fragile; validate size checks when extending.

### `sources/multimedia/ffmpeg/libavcodec/ulti.c`
- **Purpose**: Decoder for IBM Ultimotion video using control-byte commands, codebook/gradient/pattern block synthesis.
- **Key symbols/config**: `UltimotionDecodeContext`, `ulti_decode_frame()`, `ulti_grad()`, `ulti_pattern()`, `ulti_convert_yuv()`.
- **Dependencies**: `ulti_cb.h` codebook, bytestream API, YUV410 output.
- **Integration role**: Stream command interpreter drives per-8x8 block decoding into YUV410 planes.
- **Risks**: Stateful command parsing (`modifier`, `mode`, `uniq`) is brittle; malformed streams can desync quickly (some bounds checks exist).
- **Study notes**: Understand escape opcodes (`0x70`..`0x74`) first; block submodes (codes 1/2/3) then become tractable.

