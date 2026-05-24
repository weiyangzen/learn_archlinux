# Research: sources/multimedia/ffmpeg/libavcodec/wavpackdata.c

Source group: `group-023403-8ba41ab9fe41`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/libavcodec/wavpack.c`
- **Purpose**: Main WavPack audio decoder implementation for FFmpeg; handles both PCM and DSD-coded WavPack blocks, mono/stereo, float/int output, hybrid mode, and multiblock channel assembly.
- **Important symbols/config**:
  - `WavpackFrameContext` holds per-block entropy/decorr/hybrid state and DSD decode scratch tables.
  - `WavpackContext` holds stream-level state (`fdec[]`, channel assembly offset, DSD contexts/progress refs).
  - Core decode paths: `wv_unpack_mono()`, `wv_unpack_stereo()`, `wv_unpack_dsd_high()`, `wv_unpack_dsd_fast()`, `wv_unpack_dsd_copy()`.
  - Block metadata parser in `wavpack_decode_block()` consumes `WP_ID_*` sections (`DECTERMS`, `DECWEIGHTS`, `DATA`, `DSD_DATA`, `EXTRABITS`, `CHANINFO`, etc.).
  - Integrity checks: `wv_check_crc()` and optional strict handling via `AV_EF_CRCCHECK` / `AV_EF_EXPLODE`.
- **Dependencies**:
  - FFmpeg bitstream/bytestream (`get_bits`, `bytestream2`), threading (`threadprogress`, `execute2`), refstruct pool, channel layout APIs.
  - Shared WavPack helpers/macros/types from `wavpack.h`.
  - DSD conversion via `dsd.h` (`ff_dsd2pcm_translate`).
- **Integration role**:
  - Registered as `ff_wavpack_decoder` (`AV_CODEC_ID_WAVPACK`) with frame/slice threading capability.
  - Decodes packet blocks, assembles channels across multiblock packets, configures `AVCodecContext` format/layout/rate dynamically, and outputs planar audio frames.
- **Risks / edge cases**:
  - Complex metadata/state machine; malformed block sizes/flags can desync parse.
  - Hybrid/extra-bits and float reconstruction have many bounds/shift checks; correctness relies on strict bit accounting.
  - DSD path uses shared state across frames and thread progress sync; ordering bugs could create race/stale-state issues.
  - CRC failure behavior differs by error-recognition flags (hard fail vs fill with `0x69` pattern).
- **Study notes**:
  - Follow flow: `wavpack_decode_frame()` → per-block `wavpack_decode_block()` → unpacker path.
  - Understand `stereo` vs `stereo_in` (`false stereo` semantics) and `joint` transform timing.
  - DSD has 3 modes (copy/fast/high); high/fast include custom entropy/range decoders.

---

### `sources/multimedia/ffmpeg/libavcodec/wavpack.h`
- **Purpose**: Shared WavPack codec definitions used by both decoder and encoder.
- **Important symbols/config**:
  - Format flags (`WV_MONO`, `WV_JOINT_STEREO`, `WV_FLOAT_DATA`, `WV_DSD_DATA`, hybrid flags, block flags).
  - Metadata IDs (`WP_ID_*`) and ID flag bits (`WP_IDF_*`).
  - Core structs: `Decorr`, `WvChannel`.
  - Median and weight update macros (`GET_MED`, `INC_MED`, `DEC_MED`, `UPDATE_WEIGHT_CLIP`).
  - Utility transforms `wp_exp2()` / `wp_log2()` and sample-rate table `wv_rates`.
- **Dependencies**: `libavutil` attributes/intmath and shared lookup tables from `wavpackdata.c`.
- **Integration role**: Contract layer between encoder/decoder and common data; centralizes constants so bitstream semantics stay aligned.
- **Risks / edge cases**:
  - Macro-heavy logic is terse and easy to misuse.
  - `wp_exp2()` returns `INT_MIN` on large exponent input; callers must tolerate sentinel-like behavior.
- **Study notes**:
  - This file defines the wire-format vocabulary; read before decoder/encoder internals.
  - `MAX_TERM/MAX_TERMS` and flag bit positions drive many array/shift assumptions in both sides.

---

### `sources/multimedia/ffmpeg/libavcodec/wavpackdata.c`
- **Purpose**: Provides static lookup tables for WavPack log/exponent approximations.
- **Important symbols/config**:
  - `ff_wp_exp2_table[256]`
  - `ff_wp_log2_table[256]`
- **Dependencies**: Included by `wavpack.h` users through `extern` declarations.
- **Integration role**: Performance-critical numeric support for entropy and predictor parameter encoding/decoding.
- **Risks / edge cases**:
  - Tables are authoritative constants; accidental modification would silently corrupt coding behavior.
- **Study notes**:
  - No logic here; correctness depends on consistency with original WavPack reference behavior.

---

### `sources/multimedia/ffmpeg/libavcodec/wavpackenc.c`
- **Purpose**: WavPack lossless encoder implementation for PCM/float planar audio.
- **Important symbols/config**:
  - `WavPackEncodeContext` stores per-stream tuning, working buffers, decorrelation state/history, and metadata state.
  - Compression tuning in `wavpack_encode_init()` maps `compression_level` to filter families, passes, branch search flags.
  - Signal pre-scan paths: `scan_int23()`, `scan_int32()`, `scan_float()` decide magnitude/shift and extra-bits metadata.
  - Core decorrelation search/optimization:
    - Mono/stereo first-pass search: `wv_mono()`, `wv_stereo()`.
    - Optional deeper optimization: `analyze_mono()/analyze_stereo()` with recurse/sort/delta adjustments.
  - Bitstream writing: metadata emit + entropy words in `wavpack_encode_block()`, including optional `WP_ID_EXTRABITS`.
- **Dependencies**:
  - FFmpeg encode APIs (`ff_get_encode_buffer`, `PutBitContext`, bytestream writers, AVOptions).
  - Shared constants/types/macros from `wavpack.h` and decorrelation specs from `wavpackenc.h`.
- **Integration role**:
  - Registered as `ff_wavpack_encoder` for `AV_CODEC_ID_WAVPACK`.
  - Converts incoming planar sample formats (`U8P/S16P/S32P/FLTP`) into one or more WavPack blocks per frame with channel-pair packing.
- **Risks / edge cases**:
  - High algorithmic complexity and many mutable buffers; easy place for subtle state bugs and performance regressions.
  - Extensive shift/weight arithmetic and signedness-sensitive macros.
  - Large temporary memory footprint proportional to block size and search depth.
  - Output validity depends on strict metadata/data parity with decoder expectations.
- **Study notes**:
  - Best entrypoint for understanding encode flow: `wavpack_encode_frame()` → per channel pair `wavpack_encode_block()`.
  - Separate “finding good residuals” (decorrelation search) from “serializing residuals” (entropy word coding).

---

### `sources/multimedia/ffmpeg/libavcodec/wavpackenc.h`
- **Purpose**: Encoder-side decorrelation spec database and sizing metadata.
- **Important symbols/config**:
  - `WavPackDecorrSpec` (`joint_stereo`, `delta`, `terms[]`).
  - Spec tables by effort profile: `fast_specs`, `default_specs`, `high_specs`, `very_high_specs`.
  - Index helpers: `decorr_filters[]`, `decorr_filter_sizes[]`, `decorr_filter_nterms[]`.
- **Dependencies**: Depends on `wavpack.h` limits/types.
- **Integration role**: Provides candidate predictor-term sequences used by encoder search loops.
- **Risks / edge cases**:
  - Very large static tables; hard to audit manually and easy to introduce copy/edit mistakes.
  - Any mismatch with search logic assumptions (`nterms`, term ranges, cross-decorrelation handling) can degrade compression or break behavior.
- **Study notes**:
  - This is data-driven strategy, not algorithm code; pairing with `wv_mono()/wv_stereo()` clarifies how specs are selected and refined.

---

### `sources/multimedia/ffmpeg/libavcodec/wbmpdec.c`
- **Purpose**: Decoder for WBMP (1-bit WAP bitmap) images.
- **Important symbols/config**:
  - `getv()` parses WBMP variable-length integers (7-bit continuation format).
  - `wbmp_decode_frame()` parses type/fix header fields, dimensions, and bitplane payload.
  - Output format fixed to `AV_PIX_FMT_MONOBLACK`.
- **Dependencies**: FFmpeg decode/frame buffer helpers and `bytestream2`.
- **Integration role**: Registered as `ff_wbmp_decoder` (`AV_CODEC_ID_WBMP`) for image decoding pipelines.
- **Risks / edge cases**:
  - Minimal header validation (`type` must be zero; one byte skipped for “fix header”); malformed streams can still cause odd dimensions before `ff_set_dimensions` rejects.
  - If line stride differs from packed width, manual row copy path (`readbits`) is used.
- **Study notes**:
  - Simple codec; main correctness points are varint parsing and packed-bit row copying.

---

### `sources/multimedia/ffmpeg/libavcodec/wbmpenc.c`
- **Purpose**: Encoder for WBMP monochrome bitmap images.
- **Important symbols/config**:
  - `putv()` writes WBMP varints.
  - `wbmp_encode_frame()` emits WBMP header (`type=0`, fixed header byte 0), width/height varints, then packed image data.
  - Pixel format constrained to `AV_PIX_FMT_MONOBLACK`.
- **Dependencies**: FFmpeg encode packet allocation and byte writers.
- **Integration role**: Registered as `ff_wbmp_encoder`; produces WBMP bytestream from mono frames.
- **Risks / edge cases**:
  - Size estimate is simple (`image bytes + 32`); relies on `ff_get_encode_buffer` and final shrink.
  - Assumes source frame already correctly packed/monochrome.
- **Study notes**:
  - Encode/decode pair is intentionally minimal and mostly symmetric around varints + packed rows.

---

### `sources/multimedia/ffmpeg/libavcodec/wcmv.c`
- **Purpose**: Decoder for WinCAM Motion Video (`wcmv`) using zlib-compressed block updates over a previous frame.
- **Important symbols/config**:
  - `WCMVContext`: bytes-per-pixel (`bpp`), zlib stream wrapper, persistent `prev_frame`, temporary `block_data`.
  - `decode_init()` maps `bits_per_coded_sample` to output pixel format (`RGB565LE`, `BGR24`, `BGRA`).
  - `decode_frame()`:
    - Reads block count and optional compressed block-table region.
    - Reuses/updates `prev_frame` (`ff_reget_buffer`) and applies each rectangular block via `inflate`.
    - Marks I-frame only when single full-frame block.
- **Dependencies**:
  - FFmpeg buffer/image utilities and zlib wrapper (`ff_inflate_init`, raw `inflate` APIs).
- **Integration role**:
  - Registered as `ff_wcmv_decoder`; outputs progressive frame updates where unchanged regions persist from prior decoded frame.
- **Risks / edge cases**:
  - Trust boundary includes block headers and compressed payload sizes; many bounds checks exist, but malformed zlib streams remain a key risk surface.
  - Decoder state is frame-dependent (`prev_frame`), so lost/corrupt packet affects subsequent P-frames.
  - Uses vertical-flip addressing (`height - y - 1`) when writing blocks; coordinate misunderstandings can cause artifacts.
- **Study notes**:
  - Treat this as “delta rectangles + zlib payload” codec.
  - Good points to audit: block-table parse branches (`blocks > 5` vs small), size-prefix logic, and inflate loop error handling.

