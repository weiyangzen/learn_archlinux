# Research: sources/multimedia/ffmpeg/libavcodec/aliaspixdec.c

Source group: `group-023303-99b4e1bc1995`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/libavcodec/agm.c`
- **Purpose:** Decoder for Amuse Graphics Movie video (`ff_agm_decoder`), supporting multiple AGM codec tags with DCT-based intra/inter paths plus raw/run-length paths for YUV420 and BGR24 variants.
- **Important symbols/configuration:** `AGMContext`; `read_code()` variable-length token parser; `decode_intra_*`/`decode_inter_*`; motion vectors via `decode_motion_vectors()`; custom Huffman unpacking (`decode_huffman2()`, `build_huff()`); quant setup in `compute_quant_matrix()`; tag-based mode switches in `decode_init()` (`rgb`, `dct`, `plus`).
- **Dependencies:** FFmpeg bitstream helpers (`GetBitContext`, `GetByteContext`, VLC API), IDCT DSP (`idctdsp`), JPEG quant tables, block copy helpers, frame/buffer APIs.
- **Integration role:** Full frame decode callback (`decode_frame`) with reference-frame management (`prev_frame`), cropping export, and codec registration through `FFCodec`.
- **Risks:** Complex branching by `flags` and codec tag increases bug surface; many bounds-sensitive operations (MV range checks, block sizes, bytestream skips); custom Huffman tree construction is fragile for malformed streams; underread/overread warnings indicate tolerant parsing that may hide malformed inputs.
- **Study notes:** Track control flow from `decode_frame()` first (header parse -> decode path), then inspect `flags` semantics (`1`/`2`/`3`) across intra/inter decode functions; pay attention to bottom-up raster writes (`blocks_h - 1 - y`).

## `sources/multimedia/ffmpeg/libavcodec/ahx_parser.c`
- **Purpose:** Packet parser that splits AHX audio stream into block-aligned frames by recurring sync/header pattern.
- **Important symbols/configuration:** `AHXParseContext` (`ParseContext`, `header`, `size`); `ahx_parse()` detects first 4-byte header then searches for repeat to mark next frame boundary.
- **Dependencies:** `parser.h`/`parser_internal.h`, `ff_combine_frame()` for handling partial input.
- **Integration role:** Registered as `ff_ahx_parser` for `AV_CODEC_ID_AHX`; sets parser metadata (`duration=1152`, `key_frame=1`).
- **Risks:** Heuristic boundary detection assumes stable repeating header; false positives possible if payload matches header pattern.
- **Study notes:** Understand interaction with `ff_combine_frame()` and `pc->state` rolling window to reason about streaming/fragmented inputs.

## `sources/multimedia/ffmpeg/libavcodec/aic.c`
- **Purpose:** Apple Intermediate Codec video decoder (`ff_aic_decoder`) for YUV420 frames using slice-based entropy decoding and IDCT reconstruction.
- **Important symbols/configuration:** `AICContext`; band/scanning tables (`aic_*_scan`, `aic_num_band_coeffs`); coefficient decode (`aic_decode_coeffs` with unary/Golomb); block recombination (`recombine_block*`); dequant/IDCT path in `aic_decode_slice()`.
- **Dependencies:** bitreader/bytestream, unary/golomb helpers, `IDCTDSPContext`, frame threading (`ff_thread_get_buffer`).
- **Integration role:** Parses frame header + per-slice size table, decodes slices into destination frame, supports frame-thread capability.
- **Risks:** Slice-size table trust must be validated tightly (done, but malformed data can still stress paths); interlaced vs progressive recombination logic is easy to break; many index/scan assumptions.
- **Study notes:** Map coefficient bands to destination blocks first; then follow one macroblock through `aic_decode_coeffs -> recombine -> unquant -> idct -> put`.

## `sources/multimedia/ffmpeg/libavcodec/alac.c`
- **Purpose:** ALAC decoder (`ff_alac_decoder`) handling compressed and verbatim elements, mono/stereo channel elements, LPC prediction, Rice entropy decoding, and optional extra-bit behavior.
- **Important symbols/configuration:** `ALACContext`; `alac_set_info()` parses 36-byte atom-like extradata; `decode_element()` core per-element decode; `rice_decompress()`, `lpc_prediction()`, stereo decorrelation and extra-bit append via `ALACDSPContext`; option `extra_bits_bug`.
- **Dependencies:** bit/bytestream APIs, channel-layout utilities, thread buffer API, `alac_data.*` lookup tables, `alacdsp`.
- **Integration role:** Main ALAC audio decode path that fills planar S16/S32 output and configures channel layout from ALAC metadata.
- **Risks:** Bit-depth/channel consistency checks are critical; malformed packets can trigger element/channel mismatch; extra-bit ordering compatibility toggle suggests nonstandard stream variants.
- **Study notes:** Start with extradata parsing and `sample_fmt` selection, then trace `alac_decode_frame()` element loop (`TYPE_*`) and channel offset mapping.

## `sources/multimedia/ffmpeg/libavcodec/alac_data.c`
- **Purpose:** Shared ALAC static tables for encoder/decoder channel mapping and expected element sequence.
- **Important symbols/configuration:** `ff_alac_channel_layout_offsets`, `ff_alac_ch_layouts`, `ff_alac_channel_elements`.
- **Dependencies:** `AVChannelLayout` macros/types.
- **Integration role:** Central compatibility layer used by both `alac.c` and `alacenc.c` to map logical element order to FFmpeg channel order/layout.
- **Risks:** Any table mismatch causes channel swaps or invalid element packing/unpacking.
- **Study notes:** Verify table semantics alongside decoder `ch_index` handling and encoder `write_frame()` element iteration.

## `sources/multimedia/ffmpeg/libavcodec/alac_data.h`
- **Purpose:** Public internal header declaring ALAC shared enums/constants/tables.
- **Important symbols/configuration:** `enum AlacRawDataBlockType`, `ALAC_MAX_CHANNELS`, extern table declarations.
- **Dependencies:** `<stdint.h>`, `libavutil/channel_layout.h`.
- **Integration role:** Contract between ALAC encoder/decoder and shared data module.
- **Risks:** Enum/order changes are ABI-sensitive inside libavcodec internals; table dimension constants must stay synchronized with `.c`.
- **Study notes:** Use this as the authoritative type/schema reference when reading `alac.c`/`alacenc.c`.

## `sources/multimedia/ffmpeg/libavcodec/alacdsp.c`
- **Purpose:** ALAC DSP helper implementations with optional arch-specific overrides.
- **Important symbols/configuration:** `decorrelate_stereo()`, `append_extra_bits()`, `ff_alacdsp_init()` dispatch (`riscv`, `x86` if enabled).
- **Dependencies:** `config.h` feature macros, architecture-specific init hooks.
- **Integration role:** Performance/portability layer called by decoder for hot sample post-processing.
- **Risks:** SIMD overrides must preserve bit-exact behavior; shift/overflow semantics are format-sensitive.
- **Study notes:** Compare generic functions against arch-optimized versions when investigating decode discrepancies.

## `sources/multimedia/ffmpeg/libavcodec/alacdsp.h`
- **Purpose:** Interface for ALAC DSP operations.
- **Important symbols/configuration:** `ALACDSPContext` function pointers and init declarations.
- **Dependencies:** Standard integer types.
- **Integration role:** Decouples decoder core from architecture-specific implementations.
- **Risks:** Function signature mismatch would break runtime dispatch silently.
- **Study notes:** Keep this header aligned with any new optimized backend additions.

## `sources/multimedia/ffmpeg/libavcodec/alacenc.c`
- **Purpose:** ALAC encoder (`ff_alac_encoder`) for S16P/S32P input, including predictor estimation, stereo mode selection, Rice entropy coding, and QuickTime-style extradata emission.
- **Important symbols/configuration:** `AlacEncodeContext`; `write_element_header()`/`write_element()`; LPC setup (`calc_predictor_params`, `ff_lpc_calc_coefs`); stereo decorrelation (`estimate_stereo_mode`, `alac_stereo_decorrelation`); entropy coder (`alac_entropy_coder`); options `min_prediction_order`, `max_prediction_order`.
- **Dependencies:** put_bits, LPC module, math helpers, shared ALAC tables.
- **Integration role:** Produces ALAC bitstream and extradata compatible with decoder/containers.
- **Risks:** Bitstream size fallback logic (compressed -> verbatim) can affect determinism; predictor/order settings impact compression and potential edge correctness; assumes max two-channel internal buffers per element operation.
- **Study notes:** Validate symmetry with decoder: element headers, extra bits handling, decorrelation parameters, and channel element ordering.

## `sources/multimedia/ffmpeg/libavcodec/aliaspixdec.c`
- **Purpose:** Decoder for Alias/Wavefront PIX RLE image format.
- **Important symbols/configuration:** `decode_frame()` parses 10-byte header, selects `AV_PIX_FMT_BGR24` or `AV_PIX_FMT_GRAY8`, performs run-length expansion.
- **Dependencies:** bytestream helpers, frame allocation/dimension checks.
- **Integration role:** Simple intra image decoder registered as `ff_alias_pix_decoder`.
- **Risks:** RLE run validation is line-width dependent; malformed streams can cause premature line/frame termination.
- **Study notes:** Note coordinate progression (`x`, `y`) and per-line reset behavior to debug off-by-one issues.

## `sources/multimedia/ffmpeg/libavcodec/aliaspixenc.c`
- **Purpose:** Encoder for Alias/Wavefront PIX, emitting header + per-line RLE runs for gray or BGR24.
- **Important symbols/configuration:** `encode_frame()`, max packet sizing (`ALIAS_HEADER_SIZE + 4*W*H`), run chunking capped at 255.
- **Dependencies:** bytestream put helpers, packet allocation APIs.
- **Integration role:** Complements decoder for still-image encode path in ffmpeg.
- **Risks:** Worst-case packet preallocation may be large; strict pixel format support only (`GRAY8`, `BGR24`).
- **Study notes:** Verify roundtrip with decoder on boundary cases (single-pixel runs, 255+ run splits).

## `sources/multimedia/ffmpeg/libavcodec/allcodecs.c`
- **Purpose:** Central codec registry/lookup implementation for libavcodec.
- **Important symbols/configuration:** huge `extern` list of `FFCodec` symbols; `codec_list` include; `av_codec_iterate()`, `avcodec_find_encoder/decoder()`, `find_codec_by_name()`, static init `av_codec_init_static()`.
- **Dependencies:** compile-time config, thread-once init, codec descriptors, generated `codec_list.c`.
- **Integration role:** Entry point for codec discovery and compatibility population of deprecated public fields.
- **Risks:** Registry ordering and compile-time feature toggles affect selection behavior; experimental codec fallback logic can change chosen implementation subtly.
- **Study notes:** For availability issues, inspect generated `codec_list.c` + config flags first, then this file’s filtering logic.

## `sources/multimedia/ffmpeg/libavcodec/alsdec.c`
- **Purpose:** MPEG-4 ALS decoder with support for Rice/BGMC entropy coding, block switching, joint stereo/multi-channel correlation, optional floating-point residual reconstruction, and CRC checks.
- **Important symbols/configuration:** `ALSSpecificConfig`, `ALSDecContext`, `ALSBlockData`, `ALSChannelData`; config parse (`read_specific_config()`); block parsing/decoding (`read_var_block_data`, `decode_var_block_data`, `decode_blocks*`); multi-channel revert (`revert_channel_correlation()`); float path (`read_diff_float_data()`); decoder entry (`decode_frame`).
- **Dependencies:** MPEG4 audio config parser, BGMC, MLZ, CRC, bswap DSP, unary/Rice bit readers, softfloat helpers.
- **Integration role:** Complex lossless audio decode backend (`ff_als_decoder`) with channel config handling and error-recognition-aware CRC behavior.
- **Risks:** Very high complexity and many conditional tools/features; numerous dynamic allocations and pointer arithmetic paths; malformed streams can trigger deep corner cases (block partitions, channel dependency graphs, float side data, lag indexing).
- **Study notes:** Read in layers:  
  1. `read_specific_config()` + `decode_init()` resource setup  
  2. `read_frame_data()` high-level mode selection  
  3. block decode pipeline (const/var, LTP, LPC reconstruction)  
  4. multi-channel correlation and floating-point extensions.

