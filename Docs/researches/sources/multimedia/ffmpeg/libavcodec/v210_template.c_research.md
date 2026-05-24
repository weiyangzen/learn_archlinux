# Research: sources/multimedia/ffmpeg/libavcodec/v210_template.c

Source group: `group-023386-8ab319f8ce49`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/libavcodec/ulti_cb.h`
- **Purpose:** Static 16 KB IBM Ultimotion decoder codebook table.
- **Key symbols/config:** `static const unsigned char ulti_codebook[16384]`.
- **Dependencies:** Header-only data blob; no function/API dependencies.
- **Integration role:** Included by Ultimotion decode logic to map compact codes to sample/quanta tuples.
- **Risks:** Correctness depends on exact table bytes and index math in caller; any mismatch corrupts decode output.
- **Study notes:** Data appears structured in 4-byte groups with patterned progression; likely precomputed vector/quant entries.

### `sources/multimedia/ffmpeg/libavcodec/unary.h`
- **Purpose:** Small helpers for bounded unary-code parsing from bitstreams.
- **Key symbols/config:** `get_unary()`, `get_unary_0_33()`, `get_unary_0_9()`.
- **Dependencies:** `get_bits.h` / `GetBitContext` / `get_bits1`.
- **Integration role:** Reused entropy primitive across codecs needing unary runs with hard max lengths.
- **Risks:** If caller has insufficient bits or wrong `stop/len`, output may silently clamp at `len`.
- **Study notes:** Return value is unary index/length excluding stop bit; wrappers encode common limits.

### `sources/multimedia/ffmpeg/libavcodec/utils.c`
- **Purpose:** Central libavcodec utility implementations (allocation padding, geometry alignment, audio duration math, codec metadata helpers, thread-frame refs, start-code scan, timecode SEI, bitrate guessing).
- **Key symbols/config:** `av_fast_padded_malloc*`, `ff_set_dimensions`, `ff_set_sar`, `avcodec_align_dimensions*`, `avcodec_fill_audio_frame`, `av_get_*bits_per_sample`, `av_get_audio_frame_duration*`, `avpriv_find_start_code`, `ff_thread_ref/replace_frame`, `ff_alloc_timecode_sei`, `ff_guess_coded_bitrate`.
- **Dependencies:** Heavy on `libavutil` helpers plus codec internals (`thread`, `refstruct`, `put_bits`, descriptor APIs).
- **Integration role:** Shared substrate used by many encoders/decoders and public API entry points.
- **Risks:** Large switch-heavy duration/format logic is maintenance-sensitive; subtle overflow/edge-case regressions possible despite many guards.
- **Study notes:** Distinguish public API (`av_*`) vs internal (`ff_*`/`avpriv_*`); alignment and duration paths are especially important for container/codec interoperability.

### `sources/multimedia/ffmpeg/libavcodec/utvideo.h`
- **Purpose:** Common Ut Video constants.
- **Key symbols/config:** Prediction enums (`PRED_*`), compression enums (`COMP_*`), original-format markers (`UTVIDEO_RGB/RGBA/420/422/444`).
- **Dependencies:** `libavutil/macros.h` for `MKTAG`.
- **Integration role:** Shared by Ut Video encoder/decoder for mode tagging and interpretation.
- **Risks:** Mismatched tag constants break compatibility with reference encoder metadata semantics.
- **Study notes:** “Original format” tags are informational (not primary decode control).

### `sources/multimedia/ffmpeg/libavcodec/utvideodec.c`
- **Purpose:** Full Ut Video decoder, including entropy decode, per-slice parsing, predictor restoration, and colorspace-plane reconstruction.
- **Key symbols/config:** `UtvideoContext`; `build_huff`; `decode_plane` / `decode_plane10`; `restore_*` predictor functions (median/gradient, interlaced variants); codec registration `ff_utvideo_decoder`.
- **Dependencies:** `get_bits`, VLC multi tables, `BswapDSP`, `LLVidDSP`, `UTVideoDSP`, threading buffer helpers.
- **Integration role:** Decodes multiple FOURCC families (`UL*`, `UQ*`, `UM*`) into planar FFmpeg pixel formats.
- **Risks:** Complex bitstream/slice offset parsing paths (`pack`/`pro`/legacy) are easy to break; macro-heavy decode loops reduce readability and auditing clarity.
- **Study notes:** Huffman ordering is format-specific (reverse tree ordering); `frame_info` drives predictor mode; interlaced mode changes slice mask behavior.

### `sources/multimedia/ffmpeg/libavcodec/utvideodsp.c`
- **Purpose:** C fallback + arch dispatch for Ut Video plane postprocessing.
- **Key symbols/config:** `restore_rgb_planes_c`, `restore_rgb_planes10_c`, `ff_utvideodsp_init`.
- **Dependencies:** `utvideodsp.h`, arch init hooks (`riscv`, `x86`).
- **Integration role:** Converts delta-like RGB planes back to final component values after entropy/predictor stage.
- **Risks:** Bit-depth wrap/mask behavior must match bitstream spec exactly.
- **Study notes:** 8-bit uses `-0x80` centering; 10-bit uses `-0x200` and `&0x3FF`.

### `sources/multimedia/ffmpeg/libavcodec/utvideodsp.h`
- **Purpose:** DSP context API for Ut Video restoration primitives.
- **Key symbols/config:** `UTVideoDSPContext` function pointers + init prototypes.
- **Dependencies:** `config.h`, pixel format/types.
- **Integration role:** Interface boundary between codec logic and optimized implementations.
- **Risks:** Function pointer contract must stay stable across C/ASM backends.
- **Study notes:** Minimal, clean abstraction; good entry point for SIMD extension work.

### `sources/multimedia/ffmpeg/libavcodec/utvideoenc.c`
- **Purpose:** Ut Video encoder (8-bit family) with Huffman slice coding and selectable predictors.
- **Key symbols/config:** `UtvideoContext`; options `pred=none|left|median`; `encode_plane`; `mangle_rgb_planes`; codec registration `ff_utvideo_encoder`.
- **Dependencies:** `huffman.h`, `lossless_videoencdsp`, `bswapdsp`, bytestream/putbits, codec threading-cap flags.
- **Integration role:** Produces UL* Ut Video packets + 16-byte extradata metadata.
- **Risks:** Prediction/compression feature asymmetry (e.g., gradient unsupported) and many format-specific constraints (subsampling parity, slice limits).
- **Study notes:** Encoder writes code lengths + per-slice offsets + bitstream payload; special single-symbol fast path is implemented.

### `sources/multimedia/ffmpeg/libavcodec/v210_template.c`
- **Purpose:** Shared templated core for v210 packing (8-bit source and 10-bit source variants).
- **Key symbols/config:** `RENAME(v210_enc)`, `WRITE_PIXELS`, `CLIP`, tail handling and line padding.
- **Dependencies:** Included by `v210enc.c` with macro specializations.
- **Integration role:** Avoids duplicate encoder logic across pixel-depth variants.
- **Risks:** Macro/template style can hide subtle tail-condition bugs for non-multiple-of-6 widths.
- **Study notes:** Key calculations: aligned width (48-pixel granularity), stride `aligned_width * 8 / 3`, and per-line zero padding.

### `sources/multimedia/ffmpeg/libavcodec/v210dec.c`
- **Purpose:** Main v210 decoder with stride heuristics, SIMD/C unpack dispatch, and slice threading.
- **Key symbols/config:** `V210DecContext`, `decode_row`, `v210_decode_slice`, `custom_stride` option, `ff_v210_decoder`.
- **Dependencies:** `v210dec_init.h` unpack init, `thread` execution, image/buffer helpers.
- **Integration role:** Converts packed v210 to `AV_PIX_FMT_YUV422P10`.
- **Risks:** Input stride detection (including broken-padding cases and special `bxy2`) is complex and failure-prone with malformed files.
- **Study notes:** Re-inits unpack function when alignment state changes; supports optional leading `INFO` chunk skip for certain tags.

### `sources/multimedia/ffmpeg/libavcodec/v210dec.h`
- **Purpose:** Decoder context definition and x86 init declaration.
- **Key symbols/config:** `V210DecContext` fields (`custom_stride`, `aligned_input`, `thread_count`, `unpack_frame`).
- **Dependencies:** `libavutil` option/log headers.
- **Integration role:** Shared state contract for decode core + init backends.
- **Risks:** Context field coupling with init logic must remain synchronized.
- **Study notes:** `custom_stride` behavior is user-facing via AVOptions.

### `sources/multimedia/ffmpeg/libavcodec/v210dec_init.h`
- **Purpose:** Default C unpack routine and init-time function pointer wiring for v210 decode.
- **Key symbols/config:** `READ_PIXELS`, `v210_planar_unpack_c`, `ff_v210dec_init`.
- **Dependencies:** endian helpers, `config.h`, optional x86 init.
- **Integration role:** Decouples hot unpack primitive from top-level parsing code.
- **Risks:** Macro unpack semantics must match packer bit layout exactly.
- **Study notes:** C path unpacks in 6-pixel groups; SIMD can override via init.

### `sources/multimedia/ffmpeg/libavcodec/v210enc.c`
- **Purpose:** v210 encoder front-end; selects 8-bit/10-bit template path and propagates side data.
- **Key symbols/config:** dual template includes, `encode_init`, `encode_frame`, codec `ff_v210_encoder`.
- **Dependencies:** `v210enc_init.h`, `internal.h` bitrate guess, packet side-data APIs.
- **Integration role:** Produces uncompressed v210 packets from planar YUV422 input.
- **Risks:** Width must be even; line packing assumptions tightly tied to template math.
- **Study notes:** Copies A53 CC and AFD frame side data into packet side data when present.

### `sources/multimedia/ffmpeg/libavcodec/v210enc.h`
- **Purpose:** Encoder DSP context declaration for v210 packing functions.
- **Key symbols/config:** `V210EncContext` function pointers and sample factors.
- **Dependencies:** basic `libavutil` types.
- **Integration role:** ABI between encoder core and C/ASM packing routines.
- **Risks:** Incorrect `sample_factor_*` can mis-size SIMD block handling.
- **Study notes:** Separate pointers for 8-bit and 10-bit source formats.

### `sources/multimedia/ffmpeg/libavcodec/v210enc_init.h`
- **Purpose:** C fallback packers and init dispatch for v210 encoding.
- **Key symbols/config:** `CLIP`, `WRITE_PIXELS`, `v210_planar_pack_8_c`, `v210_planar_pack_10_c`, `ff_v210enc_init`.
- **Dependencies:** `intreadwrite`, `common`, optional x86 init.
- **Integration role:** Defines baseline bit packing used unless optimized backend overrides.
- **Risks:** Clip bounds determine legal code range; wrong bounds create non-compliant output.
- **Study notes:** 8-bit path is unrolled to match assembly pattern.

### `sources/multimedia/ffmpeg/libavcodec/v210x.c`
- **Purpose:** Decoder for `v210x` (big-endian packed variant) to `YUV422P16`.
- **Key symbols/config:** `decode_init`, `decode_frame`, codec `ff_v210x_decoder`.
- **Dependencies:** endian conversion helpers and generic decode buffer allocation.
- **Integration role:** Specialized alternative to v210 for different byte order/packing expectations.
- **Risks:** Strict size assumptions; padded inputs only partially handled (request-sample warning).
- **Study notes:** Output stores 10-bit data left-shifted into 16-bit lanes (`& 0xFFC0`).

### `sources/multimedia/ffmpeg/libavcodec/v308dec.c`
- **Purpose:** Decoder for packed v308 (4:4:4, 8-bit) into planar `YUV444P`.
- **Key symbols/config:** `v308_decode_init`, `v308_decode_frame`, `ff_v308_decoder`.
- **Dependencies:** generic decode helpers only.
- **Integration role:** Straight byte deinterleave path.
- **Risks:** Deprecated codec path; warns on init; width-even warning but decode still proceeds.
- **Study notes:** Input triplet order is `V, Y, U`.

### `sources/multimedia/ffmpeg/libavcodec/v308enc.c`
- **Purpose:** Encoder for planar `YUV444P` to packed v308.
- **Key symbols/config:** `v308_encode_init`, `v308_encode_frame`, `ff_v308_encoder`.
- **Dependencies:** encode buffer helpers and bitrate guess.
- **Integration role:** Simple planar-to-packed mux for legacy format.
- **Risks:** Deprecated path; strict even-width requirement enforced.
- **Study notes:** Writes bytes in `V, Y, U` order, mirroring decoder.

### `sources/multimedia/ffmpeg/libavcodec/v408dec.c`
- **Purpose:** Decoder for packed v408 (4:4:4:4) into planar `YUVA444P`.
- **Key symbols/config:** `v408_decode_init`, `v408_decode_frame`, `ff_v408_decoder`.
- **Dependencies:** basic decode helpers.
- **Integration role:** Legacy QuickTime-style packed alpha format support.
- **Risks:** Deprecated and slated for removal; minimal validation beyond packet size.
- **Study notes:** Input byte order per pixel: `U, Y, V, A`.

### `sources/multimedia/ffmpeg/libavcodec/v408enc.c`
- **Purpose:** Encoder for planar `YUVA444P` to packed v408.
- **Key symbols/config:** `v408_encode_init`, `v408_encode_frame`, `ff_v408_encoder`.
- **Dependencies:** encode buffer helpers.
- **Integration role:** Produces packed QT 4:4:4:4 stream.
- **Risks:** Deprecated path; no advanced compression or metadata handling.
- **Study notes:** Output order is `U, Y, V, A`; uses explicit `CODEC_PIXFMTS_ARRAY`.

### `sources/multimedia/ffmpeg/libavcodec/v410dec.c`
- **Purpose:** Decoder for packed v410 (10-bit 4:4:4) with slice-threaded unpack.
- **Key symbols/config:** `v410_decode_slice`, `v410_decode_frame`, codec `ff_v410_decoder`.
- **Dependencies:** thread execution via `execute2`, endian read helpers.
- **Integration role:** Converts packed 32-bit words into `YUV444P10`.
- **Risks:** Deprecated path; odd-width handling depends on `err_recognition` policy (warn vs fail).
- **Study notes:** Bit extraction: U bits `[11:2]`, Y `[21:12]`, V `[31:22]`.

### `sources/multimedia/ffmpeg/libavcodec/v410enc.c`
- **Purpose:** Encoder for planar `YUV444P10` to packed v410 words.
- **Key symbols/config:** `v410_encode_init`, `v410_encode_frame`, `ff_v410_encoder`.
- **Dependencies:** encode buffer helpers and bitrate guess.
- **Integration role:** Legacy uncompressed 10-bit 4:4:4 output path.
- **Risks:** Deprecated; strict even-width requirement.
- **Study notes:** Packing mirrors decoder extraction (`u<<2 | y<<12 | v<<22`).

