# Research: sources/multimedia/ffmpeg/libavcodec/flacdsp_lpc_template.c

Source group: `group-023332-5e11c2db60ea`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/libavcodec/fitsdec.c`
- **Purpose:** FITS image decoder; parses FITS headers and decodes grayscale or RGB(A) image data into FFmpeg pixel formats.
- **Important symbols/config:** `FITSContext.blank_val` (`blank_value` AVOption), `fits_read_header()`, `fill_data_min_max()`, `fits_decode_frame()`, `map[] = {2,0,1,3}` for FITS RGBA-plane order to FFmpeg GBR(A) planes.
- **Dependencies/integration:** Uses FITS helpers from `fits.h` (`avpriv_fits_header_*`), FFmpeg frame allocation (`ff_get_buffer`), dimension setup (`ff_set_dimensions`), codec registration `ff_fits_decoder`.
- **Risks:** Grayscale normalization uses min-max scaling and cast to 8/16-bit without explicit clamp path beyond formula; unusual or extreme `BSCALE/BZERO` can produce surprising values. `BLANK` ignored for float FITS (warned). RGB path supports only `BITPIX` 8/16.
- **Study notes:** Good reference for FITS header/data interpretation, row inversion (bottom-first storage), and metadata extraction into `AVFrame->metadata`.

### `sources/multimedia/ffmpeg/libavcodec/fitsenc.c`
- **Purpose:** FITS image encoder payload writer for gray and GBR(A) inputs.
- **Important symbols/config:** `fits_encode_frame()`, `map[]` plane remap, `bitpix`/`naxis3` derivation from pixel format; 16-bit path applies sign-flip (`^ (1<<15)`) to match FITS integer convention (`BZERO` effect).
- **Dependencies/integration:** Uses `ff_get_encode_buffer`, `bytestream_put_be16`, registered as `ff_fits_encoder` with limited pixel formats (`GRAY8/16BE`, `GBRP/GBRAP`, `GBRP16BE/GBRAP16BE`).
- **Risks:** No explicit overflow guard around `data_size` composition besides 64-bit accumulator; assumes valid dimensions from codec context. Writes image data padded to 2880-byte FITS block boundary.
- **Study notes:** This file handles pixel payload layout; FITS header generation is elsewhere in stack (not in this file).

### `sources/multimedia/ffmpeg/libavcodec/flac.c`
- **Purpose:** Shared FLAC utility code for header decoding, STREAMINFO parsing, extradata validation, and channel layout setup.
- **Important symbols/config:** `ff_flac_decode_frame_header()`, `ff_flac_is_extradata_valid()`, `ff_flac_parse_streaminfo()`, `ff_flac_set_channel_layout()`, `sample_size_table`, `flac_channel_layouts`.
- **Dependencies/integration:** Consumed by FLAC decoder/parser; depends on `flacdata` tables, `GetBitContext`, CRC-8 (`AV_CRC_8_ATM`), channel-layout APIs.
- **Risks:** Invalid frame headers are aggressively rejected (sync, reserved codes, CRC mismatch). STREAMINFO parse enforces minimum bps and blocksize sanity.
- **Study notes:** Central for spec conformance checks; parser/decoder reliability starts here.

### `sources/multimedia/ffmpeg/libavcodec/flac.h`
- **Purpose:** Core FLAC constants/enums and inline metadata-block header parser.
- **Important symbols/config:** Limits (`FLAC_STREAMINFO_SIZE`, `FLAC_MAX_CHANNELS`, block/frame bounds), channel decorrelation enums, metadata type enums, `flac_parse_block_header()`.
- **Dependencies/integration:** Included across FLAC decoder/encoder/parser code.
- **Risks:** Mostly declarative; misuse of constants in callers is where behavior issues appear.
- **Study notes:** Useful quick map of FLAC-coded enums and metadata IDs.

### `sources/multimedia/ffmpeg/libavcodec/flac_parse.h`
- **Purpose:** Public shared structs/prototypes for FLAC parser/decoder common paths.
- **Important symbols/config:** `FLACStreaminfo`, `FLACFrameInfo`, APIs for streaminfo parse, frame header decode, extradata validate, channel layout set.
- **Dependencies/integration:** Bridge header between `flac.c`, parser, and decoder.
- **Risks:** ABI-style contract header; mismatches between struct assumptions and parsing code would be high impact.
- **Study notes:** Start here to understand what parser exposes to decoder.

### `sources/multimedia/ffmpeg/libavcodec/flac_parser.c`
- **Purpose:** Robust FLAC bitstream parser that buffers data, finds candidate frame headers, scores header sequences, and outputs best frame boundaries.
- **Important symbols/config:** `FLACParseContext`, ring `FifoBuffer`, header graph nodes `FLACHeaderMarker`, thresholds (`FLAC_MIN_HEADERS`, penalties/scores), `find_new_headers()`, `score_sequences()`, `get_best_header()`.
- **Dependencies/integration:** Uses `ff_flac_decode_frame_header()` for candidate validation, CRC-16 chain checks, parser interface `FFCodecParser`.
- **Risks:** Complexity-heavy heuristic logic; potential corner cases in wraparound buffering, scoring penalties, and junk-frame output decisions. CRC checks are expensive but cached/partially reused.
- **Study notes:** Key file for sync recovery and damaged-stream tolerance; review with tests around noisy input and EOF flush behavior.

### `sources/multimedia/ffmpeg/libavcodec/flacdata.c`
- **Purpose:** Static lookup tables for FLAC sample-rate and blocksize codes.
- **Important symbols/config:** `ff_flac_sample_rate_table[16]`, `ff_flac_blocksize_table[16]`.
- **Dependencies/integration:** Read by parser/encoder/decoder for code-to-value mapping.
- **Risks:** Table correctness is critical; reserved entries are zero and must be handled by callers.
- **Study notes:** Small but foundational for header coding/decoding.

### `sources/multimedia/ffmpeg/libavcodec/flacdata.h`
- **Purpose:** Declarations for FLAC lookup tables.
- **Important symbols/config:** `extern` declarations for sample-rate and blocksize tables.
- **Dependencies/integration:** Included where table access is needed.
- **Risks:** None beyond declaration/definition consistency.
- **Study notes:** Pure linkage header.

### `sources/multimedia/ffmpeg/libavcodec/flacdec.c`
- **Purpose:** Full FLAC audio decoder: metadata handling, frame/subframe decode, residual/LPC reconstruction, decorrelation, CRC policy.
- **Important symbols/config:** `FLACContext`, `decode_frame()`, `decode_subframe*()`, `decode_residuals()`, 33-bps special path (`decoded_33bps`), option `use_buggy_lpc`.
- **Dependencies/integration:** Uses shared parsing (`flac.c`), DSP layer (`flacdsp`), FFmpeg threading/buffer APIs; registered as `ff_flac_decoder`.
- **Risks:** Many numeric edge cases (33-bit, overflow-aware branches, wasted bits validation, mid-stream parameter changes). Strict error policy may reject borderline streams; relaxed policy may continue with CRC errors depending `err_recognition`.
- **Study notes:** Most important FLAC decode implementation file; trace from `flac_decode_frame()` into subframe paths for bug analysis.

### `sources/multimedia/ffmpeg/libavcodec/flacdsp.c`
- **Purpose:** C reference DSP implementations + runtime function-pointer init for FLAC decorrelation/LPC/wasted-bit helpers.
- **Important symbols/config:** `ff_flacdsp_init()`, `flac_lpc_16_c`, `flac_lpc_32_c`, `flac_lpc_33_c`, template inclusions for 16/32 and planar/interleaved decorrelation.
- **Dependencies/integration:** Initializes `FLACDSPContext` used by decoder; can be overridden by arch-specific init (`arm/riscv/x86`).
- **Risks:** Signed/unsigned arithmetic choices are deliberate and subtle; changing types can alter bit-exact behavior.
- **Study notes:** Baseline behavior for SIMD implementations to match.

### `sources/multimedia/ffmpeg/libavcodec/flacdsp.h`
- **Purpose:** FLAC DSP function table definition and init declarations.
- **Important symbols/config:** `FLACDSPContext` callbacks: `decorrelate[]`, `lpc16/lpc32/lpc33`, `wasted32/wasted33`.
- **Dependencies/integration:** Used by decoder and arch-specific DSP backends.
- **Risks:** Function signature mismatches would be catastrophic but compile-time visible.
- **Study notes:** Interface contract for optimization layers.

### `sources/multimedia/ffmpeg/libavcodec/flacdsp_lpc_template.c`
- **Purpose:** Template code for encoder-side LPC residual generation (16/32 variants), with unrolled fast paths.
- **Important symbols/config:** `flac_lpc_encode_c_*`, `lpc_encode_unrolled`, macro-controlled types (`SAMPLE_SIZE`, `CLIP`, `MUL`), `CONFIG_SMALL` alternative path.
- **Dependencies/integration:** Included by `flacencdsp.c`; used by FLAC encoder residual pipeline.
- **Risks:** Macro-heavy control flow is easy to break during refactors; relies on careful arithmetic clipping for 32-bit path.
- **Study notes:** Good target when analyzing encoder speed/bitexact tradeoffs.

### `sources/multimedia/ffmpeg/libavcodec/flacdsp_template.c`
- **Purpose:** Template for FLAC channel decorrelation output routines across sample sizes and planar/interleaved layouts.
- **Important symbols/config:** `flac_decorrelate_indep/ls/rs/ms` generated variants; macros `SAMPLE_SIZE`, `PLANAR`.
- **Dependencies/integration:** Included multiple times by `flacdsp.c` to instantiate four families (16/32 × packed/planar).
- **Risks:** Macro indirection obscures data layout assumptions; subtle if adding formats.
- **Study notes:** Compact expression of FLAC stereo decorrelation math in output stage.

### `sources/multimedia/ffmpeg/libavcodec/flacenc.c`
- **Purpose:** Full FLAC audio encoder: streaminfo/extradata generation, prediction mode selection (fixed/LPC), Rice parameter optimization, stereo decorrelation, frame bitstream writing, MD5 tracking.
- **Important symbols/config:** `FlacEncodeContext`, large AVOptions set (`compression_level`, LPC mode/order, partition orders, `ch_mode`, `exact_rice_parameters`, `multi_dim_quant`), `encode_residual_ch()`, `channel_decorrelation()`, `write_frame_*()`.
- **Dependencies/integration:** Uses LPC module (`lpc.h`), encoder DSP (`flacencdsp`), tables from `flacdata`, CRC/MD5 helpers; outputs codec extradata and flush-side updated STREAMINFO.
- **Risks:** High algorithmic complexity with many heuristics/paths; 32/33-bps and residual-limit fallbacks are delicate. Some choices are performance-sensitive and can affect compression ratio materially.
- **Study notes:** Primary file for tuning quality/speed; follow option defaults by compression level first, then residual/order search logic.

### `sources/multimedia/ffmpeg/libavcodec/flacencdsp.c`
- **Purpose:** Initializes FLAC encoder DSP functions for LPC residual encode kernels.
- **Important symbols/config:** `ff_flacencdsp_init()`, template instantiations from `flacdsp_lpc_template.c`, optional x86 override.
- **Dependencies/integration:** Used by `flacenc.c` via `FLACEncDSPContext`.
- **Risks:** Minimal C-side risk; arch override must preserve exactness.
- **Study notes:** Thin glue layer between generic templates and encoder core.

### `sources/multimedia/ffmpeg/libavcodec/flacencdsp.h`
- **Purpose:** Encoder DSP interface for LPC residual encode callbacks.
- **Important symbols/config:** `FLACEncDSPContext` with `lpc16_encode` and `lpc32_encode`; init declarations.
- **Dependencies/integration:** Shared between encoder core and backend implementations.
- **Risks:** Header guard/end comment mismatch is cosmetic only; API itself is straightforward.
- **Study notes:** Small contract header for encoder-side SIMD/C dispatch.

### `sources/multimedia/ffmpeg/libavcodec/flashsv.c`
- **Purpose:** Decoder for Flash Screen Video v1 and v2 (block-based zlib-compressed screen content, with v2 diff/priming features).
- **Important symbols/config:** `FlashSVContext`, `flashsv_decode_frame()`, `flashsv_decode_block()`, `decode_hybrid()` for v2 15-bit/palette mode, keyframe block cache (`blocks`, `keyframe`, `keyframedata`).
- **Dependencies/integration:** Uses `zlib_wrapper`/zlib inflate, FFmpeg frame APIs, dual codec registrations (`ff_flashsv_decoder`, `ff_flashsv2_decoder`).
- **Risks:** Some v2 features are explicitly unsupported (`iframe`, custom palette, `zlibprime_curr` -> `AVERROR_PATCHWELCOME`), so decode coverage is partial. Error path in per-block inflate can log and continue.
- **Study notes:** Good example of legacy screen-codec block pipelines and incremental keyframe-reference decoding.

### `sources/multimedia/ffmpeg/libavcodec/flashsv2enc.c`
- **Purpose:** Encoder for Flash Screen Video v2 with block diffs, optional 15/7 hybrid colorspace, and zlib priming against keyframe blocks.
- **Important symbols/config:** `FlashSV2Context`, `Block`, `Palette`, `write_bitstream()`, `encode_block()`, keyframe heuristics/reconfiguration (`reconfigure_at_keyframe`), compression options (`compression_level`, `global_quality` influence).
- **Dependencies/integration:** zlib deflate via wrapper, FFmpeg packet APIs, outputs `AV_CODEC_ID_FLASHSV2`.
- **Risks:** Several TODO/placeholder paths remain (custom palette writing, optimum palette generation, zlibPrimeCompressCurrent details), so implementation is intentionally incomplete in spec terms.
- **Study notes:** Practical but heuristic-heavy implementation; quality/rate behavior depends on “dumb” compile-time mode and keyframe heuristics.

### `sources/multimedia/ffmpeg/libavcodec/flashsvenc.c`
- **Purpose:** Simpler Flash Screen Video (v1) encoder: fixed block grid, block-wise change detection vs previous frame, zlib-compressed changed blocks.
- **Important symbols/config:** `FlashSVContext`, fixed `BLOCK_WIDTH/HEIGHT` (64x64), `copy_region_enc()` diff check, `encode_bitstream()`, GOP-based keyframe forcing.
- **Dependencies/integration:** Uses `compress2` from zlib, FFmpeg buffer/packet APIs; registers `ff_flashsv_encoder`.
- **Risks:** Fixed block strategy and simple diffing can be suboptimal; packet size estimate is coarse upper bound. No advanced v2 diff-range or palette features.
- **Study notes:** Baseline/reference implementation for FlashSV encoding path and simplest inter-frame block skip logic.

