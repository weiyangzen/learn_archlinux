# Research: sources/multimedia/ffmpeg/libavcodec/lossless_videoencdsp.c

Source group: `group-023352-bb3770e62994`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/libavcodec/libxevd.c`
- **Purpose:** FFmpeg video decoder wrapper for external XEVD (MPEG-5 EVC) library, exposing codec name `evc`.
- **Important symbols/config:** `XevdContext` (decoder handle/state), `get_conf()` thread setup via `av_cpu_count()`, `libxevd_receive_frame()` decoupled packet→frame flow, `export_stream_params()` updates width/height/pixfmt, draining via `draining_mode`.
- **Dependencies:** XEVD API (`xevd_create/decode/pull/config/info/delete`), FFmpeg decode helpers (`ff_decode_get_packet`, `ff_get_buffer`, `ff_decode_frame_props_from_pkt`, `ff_set_dimensions`).
- **Integration role:** Bridges FFmpeg AU-based packet input to XEVD NAL decoding and returns `AVFrame` with timestamps/props; registered as `ff_libxevd_decoder`.
- **Risks:** `libxevd_image_copy()` only accepts `XEVD_CS_YCBCR420_10LE` despite broader `export_stream_params()` mapping; potential unsupported format/runtime mismatch. Several error paths return early during AU loop; correctness depends on packet ownership (`pdata[0]`) and release discipline.
- **Study notes:** Trace lifetime of `pkt_au`, `imgb->pdata[0]`, and release paths in `libxevd_return_frame()` to verify no leaks/double-frees in all error branches.

## `sources/multimedia/ffmpeg/libavcodec/libxeve.c`
- **Purpose:** FFmpeg video encoder wrapper for XEVE (MPEG-5 EVC), exposed as `libxeve`.
- **Important symbols/config:** `XeveContext`, `State` (`STATE_ENCODING`/`STATE_BUMPING`), `get_conf()` maps AVCodecContext + AVOptions into `XEVE_CDSC`, RC modes (`CQP/ABR/CRF`), presets/tune/profile, options table `libxeve_options`.
- **Dependencies:** XEVE API (`xeve_param_default/check/parse/ppt`, `xeve_create/push/encode/config/delete`), FFmpeg encode APIs (`ff_get_encode_buffer`, `ff_encode_add_stats_side_data`).
- **Integration role:** Converts FFmpeg raw frames to XEVE input image buffers, handles delayed output/bumping, emits EVC bitstream packets with timestamps and picture type metadata.
- **Risks:** Early returns in init after `bs_buf` allocation can leak before `close`; `libxeve_color_fmt()` return not checked before using `color_format`; some error logs mention “encodec” typo only cosmetic.
- **Study notes:** Validate option precedence (`AVCodecContext` first, then `xeve-params`) and confirm expected behavior when users set overlapping knobs.

## `sources/multimedia/ffmpeg/libavcodec/libxvid.c`
- **Purpose:** MPEG-4 Part 2 encoder wrapper around `xvidcore` (`libxvid` encoder).
- **Important symbols/config:** `xvid_context` state, plugin pipeline (single pass, custom pass1 logger, pass2 plugin, AQ, SSIM), `xvid_correct_framerate()`, `xvid_strip_vol_header()` for global-header mode.
- **Dependencies:** Xvid API (`xvid_global`, `xvid_encore`, plugins), FFmpeg codec options/matrix validation (`ff_check_codec_matrices`), temp file I/O for pass2.
- **Integration role:** Maps FFmpeg generic options (motion flags, qpel, gop, qmin/qmax, two-pass stats) into xvid structures and emits encoded packets.
- **Risks:** Complex mode matrix (pass1/pass2/single/qscale/plugins) increases regression surface; extradata bootstrap encodes a dummy frame in QuickTime path; multiple allocations and temp-file handling need strict cleanup on failures.
- **Study notes:** Pay attention to codec-tag/global-header behavior (`xvid` tag vs MPEG-4 global VOL), and two-pass buffer swap logic feeding `avctx->stats_out`.

## `sources/multimedia/ffmpeg/libavcodec/libzvbi-teletextdec.c`
- **Purpose:** DVB teletext subtitle decoder using libzvbi; outputs bitmap/text/ASS subtitles.
- **Important symbols/config:** `TeletextContext` options (`txt_page`, `txt_format`, `txt_chop_top`, `txt_transparent`, `txt_opacity`), page queue (`MAX_BUFFERED_PAGES`), event callback `handler()`, parsing via `slice_to_vbi_lines()`.
- **Dependencies:** libzvbi decode/event APIs, FFmpeg subtitle APIs (`AVSubtitleRect`, ASS helpers), DVB teletext utility helpers.
- **Integration role:** Converts PES teletext data units to vbi lines, feeds libzvbi, buffers generated pages, emits one subtitle rect per decode call.
- **Risks:** Buffering capped at 25 pages (drops with error); behavior depends on libzvbi quirks/workarounds (`subtitle_map`, ERASE_PAGE propagation); packet size validity checks are strict and may reject malformed-but-playable streams.
- **Study notes:** Useful hotspot is ASS generation/alignment heuristics in `gen_sub_ass()`; also inspect ownership of `sub_rect` during queue shift and free paths.

## `sources/multimedia/ffmpeg/libavcodec/ljpegenc.c`
- **Purpose:** Lossless JPEG encoder (`ljpeg`) for BGR/BGRA/BGR0 and YUV family formats.
- **Important symbols/config:** `LJpegEncContext`, predictor option `pred` (`left/plane/median`), custom BGR transform path `ljpeg_encode_bgr()`, YUV macroblock path `ljpeg_encode_yuv_mb()`, MJPEG header/trailer helpers.
- **Dependencies:** FFmpeg MJPEG utilities (`ff_mjpeg_encode_picture_header`, Huffman builders, FF escaping), packet allocation utilities.
- **Integration role:** Produces lossless JPEG bitstream with configurable predictor and ICC profile handling.
- **Risks:** Conservative packet size estimation avoids overflow but can over-allocate; many “FIXME” comments around pointer arithmetic/ugly Huff usage indicate legacy/maintenance debt.
- **Study notes:** Compare predictor behavior between BGR and YUV paths; `scratch` buffer sizing (`width + 1`) is central to BGR predictor state.

## `sources/multimedia/ffmpeg/libavcodec/loco.c`
- **Purpose:** Decoder for LOCO codec using adaptive Rice/Golomb residual coding and JPEG-LS-like prediction.
- **Important symbols/config:** `LOCOContext` (`lossy`, `mode`), `RICEContext`, `loco_get_rice()` adaptive state, `loco_predict()`, per-plane reconstruction in `decode_frame()`.
- **Dependencies:** FFmpeg bitreader (`GetBitContext`), Golomb helpers (`get_ur_golomb_jpegls`), pixel buffers via `ff_get_buffer`.
- **Integration role:** Parses extradata for mode/version, selects pixfmt, decodes plane sequence (including special channel ordering/rotation fixes).
- **Risks:** Multiple return styles (`-1`, `AVERROR_*`) mixed; malformed bitstreams can trigger early decode abort; mode-specific plane order/negative strides are easy bug points.
- **Study notes:** Extradata fields (`version`, `mode`, optional `lossy`) are mandatory to understand output format decisions.

## `sources/multimedia/ffmpeg/libavcodec/log2_tab.c`
- **Purpose:** Thin forwarding unit including shared `libavutil/log2_tab.c`.
- **Important symbols/config:** No local symbols; compile-time inclusion only.
- **Dependencies:** `libavutil` log2 table implementation.
- **Integration role:** Makes log2 lookup table available in `libavcodec` build context.
- **Risks:** Minimal; mostly build/link organization.
- **Study notes:** If changing tables, canonical source is in `libavutil`, not here.

## `sources/multimedia/ffmpeg/libavcodec/lossless_audiodsp.c`
- **Purpose:** Core DSP primitives for lossless audio decoders (notably Monkey’s Audio).
- **Important symbols/config:** `scalarproduct_and_madd_int16_c`, `scalarproduct_and_madd_int32_c`, init dispatcher `ff_llauddsp_init()`.
- **Dependencies:** Architecture-specific overrides (`_arm`, `_riscv`, `_x86`) selected via config macros.
- **Integration role:** Function-pointer backend for hot loops in lossless audio prediction/filter steps.
- **Risks:** Assumes even `order` in C loops (`order -= 2` pattern); callers must satisfy contract.
- **Study notes:** Performance-critical; verify parity/length assumptions when reused.

## `sources/multimedia/ffmpeg/libavcodec/lossless_audiodsp.h`
- **Purpose:** Interface for lossless audio DSP context and init hooks.
- **Important symbols/config:** `LLAudDSPContext` function pointers for int16/int32 scalarproduct+madd.
- **Dependencies:** Architecture init function declarations.
- **Integration role:** ABI surface consumed by decoders for portable/optimized DSP dispatch.
- **Risks:** Header comment says len multiple-of-16 recommendation; misuse can hurt SIMD assumptions in arch backends.
- **Study notes:** Treat as contract doc for alignment/length behavior.

## `sources/multimedia/ffmpeg/libavcodec/lossless_videodsp.c`
- **Purpose:** Shared lossless video decode-side DSP ops (byte add, predictors).
- **Important symbols/config:** `add_bytes_c`, `add_median_pred_c`, `add_left_pred_c`, `add_left_pred_int16_c`, `add_gradient_pred_c`, init `ff_llviddsp_init()`.
- **Dependencies:** `mathops.h` (`mid_pred`), arch-specific init (`ppc/riscv/x86`).
- **Integration role:** Used by codecs like MagicYUV decode for fast inverse prediction/reconstruction.
- **Risks:** Uses word-sized unaligned casts in C path; portability depends on platform tolerance and build flags.
- **Study notes:** `pb_7f/pb_80` trick implements byte-wise saturated math with native word ops.

## `sources/multimedia/ffmpeg/libavcodec/lossless_videodsp.h`
- **Purpose:** Decode-side lossless video DSP API.
- **Important symbols/config:** `LLVidDSPContext` function pointers (`add_bytes`, `add_median_pred`, `add_left_pred`, int16/gradient variants).
- **Dependencies:** arch init declarations.
- **Integration role:** Abstracts optimized predictor-add kernels from codec logic.
- **Risks:** Alignment comments are advisory; mismatches may drop SIMD path efficiency.
- **Study notes:** Useful to map which codecs call which predictor primitive.

## `sources/multimedia/ffmpeg/libavcodec/lossless_videoencdsp.c`
- **Purpose:** Encode-side counterpart DSP: forward differencing/prediction residual generation.
- **Important symbols/config:** `diff_bytes_c`, `sub_median_pred_c`, `sub_left_predict_c`, init `ff_llvidencdsp_init()`.
- **Dependencies:** `intreadwrite` helpers, `mathops.h`, arch-specific backends (`riscv/x86`).
- **Integration role:** Used by encoders (e.g., MagicYUV) to generate entropy-friendly residuals.
- **Risks:** Branches for unaligned access rely on `HAVE_FAST_UNALIGNED`; correctness tied to byte-level wraparound arithmetic.
- **Study notes:** Symmetric relationship with decode DSP helps reason about predictor invertibility.

## `sources/multimedia/ffmpeg/libavcodec/lossless_videoencdsp.h`
- **Purpose:** Public interface for encode-side lossless video DSP routines.
- **Important symbols/config:** `LLVidEncDSPContext` function pointers (`diff_bytes`, `sub_median_pred`, `sub_left_predict`).
- **Dependencies:** arch init declarations.
- **Integration role:** Pluggable backend for encoder inner loops.
- **Risks:** Minimal API; correctness mostly in implementations.
- **Study notes:** Keep decode/encode DSP header semantics aligned when extending predictors.

## `sources/multimedia/ffmpeg/libavcodec/lpc.c`
- **Purpose:** Core LPC analysis/quantization utilities for audio codecs.
- **Important symbols/config:** Schur recursion (`compute_ref_coefs`), Welch window/autocorrelation, `quantize_lpc_coefs`, multi-method `ff_lpc_calc_coefs` (Levinson/Cholesky), context lifecycle `ff_lpc_init/end`.
- **Dependencies:** `libavutil/lls` for Cholesky/LLS solving, `lpc_functions.h` for Levinson recursion, optional arch overrides.
- **Integration role:** Shared predictor coefficient generation across codecs needing LPC.
- **Risks:** Numeric stability and parameter bounds are critical; multiple paths (`omethod`, `lpc_passes`, shift constraints) can diverge in quality/bitexactness.
- **Study notes:** Understand order-selection flow (`ORDER_METHOD_EST` vs full quantization) and how `min_shift/max_shift/zero_shift` influence codec bitstream compatibility.

## `sources/multimedia/ffmpeg/libavcodec/lpc.h`
- **Purpose:** LPC API/types/constants contract.
- **Important symbols/config:** `FFLPCType`, order bounds (`MIN/MAX_LPC_ORDER`), order methods, `LPCContext` with function pointers + embedded `LLSModel`.
- **Dependencies:** `libavutil/lls.h`.
- **Integration role:** Shared header used by encoders/decoders invoking LPC analysis.
- **Risks:** `LPCContext` embeds fixed-size model array; ABI-sensitive changes must be careful.
- **Study notes:** Comments document buffer/alignment preconditions for autocorrelation callback.

## `sources/multimedia/ffmpeg/libavcodec/lpc_functions.h`
- **Purpose:** Generic Levinson-Durbin routine/template for fixed/float/double LPC builds.
- **Important symbols/config:** Type macro layer (`LPC_TYPE`, `LPC_USE_FIXED`, `LPC_USE_DOUBLE`), `compute_lpc_coefs()` recursion with optional normalization/failure checks.
- **Dependencies:** `avassert`.
- **Integration role:** Included by `lpc.c` with selected precision mode.
- **Risks:** Macro-driven numeric semantics can be subtle; callers must pass consistent `normalize/fail/err_ptr` usage.
- **Study notes:** Good file to inspect when debugging coefficient instability across precision modes.

## `sources/multimedia/ffmpeg/libavcodec/lscrdec.c`
- **Purpose:** Decoder for LEAD Screen Capture (`lscr`) codec (PNG-filtered, zlib-compressed block updates).
- **Important symbols/config:** `LSCRContext`, persistent `last_picture` (P-frame style updates), block parser in `decode_frame_lscr()`, zlib IDAT decoding in `decode_idat()`.
- **Dependencies:** zlib (`inflate`), FFmpeg PNG DSP (`ff_png_filter_row`), bytestream utilities, `ff_inflate_*` wrappers.
- **Integration role:** Applies region updates into retained frame buffer; emits keyframe only for full-frame block.
- **Risks:** Complex block offset/size parsing; malformed block metadata can break decode. Stateful frame reuse means flush/reset correctness is important.
- **Study notes:** `frame->flags` toggling key/P behavior and bottom-up BGR row addressing are key for integration correctness.

## `sources/multimedia/ffmpeg/libavcodec/lsp.c`
- **Purpose:** LSP/LSF conversion and LPC reconstruction helpers for ACELP-family speech codecs.
- **Important symbols/config:** LSF reorder/min-distance (`ff_acelp_reorder_lsf`, `ff_set_min_dist_lsf`), cosine table interpolation (`ff_cos`), LSP↔LPC conversions (`ff_acelp_lsf2lsp`, `ff_acelp_lspd2lpc`, `ff_amrwb_lsp2lpc`), interpolation decode `ff_acelp_lp_decode`.
- **Dependencies:** math operations/macros (`mid_pred`, `MULL`), optional MIPS specialized include.
- **Integration role:** Shared math kernel for G.729/AMR-WB/QCELP-like decoders/encoders.
- **Risks:** Fixed-point scaling constants and bounds are easy to break; ordering/min-spacing steps are perceptually important.
- **Study notes:** The dual fixed-point and floating-point paths are intentional for bitexact vs analytic workflows.

## `sources/multimedia/ffmpeg/libavcodec/lsp.h`
- **Purpose:** Public API for LSP/LSF and LPC conversion routines.
- **Important symbols/config:** Function declarations, `MAX_LP_HALF_ORDER`, `MAX_LP_ORDER`, behavior notes (e.g., nearly sorted O(n) expectation).
- **Dependencies:** stdint only.
- **Integration role:** Contract consumed by ACELP-based codec implementations.
- **Risks:** Minimal; misuse mainly via invalid order/spacing params.
- **Study notes:** Header comments capture spec references and practical decoder caveats.

## `sources/multimedia/ffmpeg/libavcodec/lzf.c`
- **Purpose:** LZF decompression utility used by codecs/containers needing LZF blocks.
- **Important symbols/config:** `ff_lzf_uncompress()`, dynamic output growth via `lzf_realloc()`, literal/backref decode (`LZF_LITERAL_MAX`, `LZF_LONG_BACKREF`).
- **Dependencies:** bytestream reader, `av_memcpy_backptr`, `av_fast_realloc`.
- **Integration role:** Stateless helper expanding compressed byte streams to caller-managed buffer.
- **Risks:** Output can grow significantly; caller must treat resulting size as untrusted. Validates backref offset (`off > len`) to avoid underflow.
- **Study notes:** Loop condition stops when <=2 input bytes remain; callers should know framing semantics outside this function.

## `sources/multimedia/ffmpeg/libavcodec/lzf.h`
- **Purpose:** Header exposing LZF uncompress API.
- **Important symbols/config:** `ff_lzf_uncompress(GetByteContext*, uint8_t**, size_t*, unsigned*)`.
- **Dependencies:** `bytestream.h`.
- **Integration role:** Reusable decompression API endpoint inside libavcodec.
- **Risks:** Ownership/reallocation semantics are on caller.
- **Study notes:** Track `allocated_size` lifecycle carefully across repeated calls.

## `sources/multimedia/ffmpeg/libavcodec/lzw.c`
- **Purpose:** LZW decoder core supporting GIF and TIFF bitstream modes.
- **Important symbols/config:** `LZWState`, code fetcher `lzw_get_code()`, lifecycle (`ff_lzw_decode_open/init/decode/tail/close`), dictionary arrays (`prefix/suffix/stack`), dynamic code-size growth up to 12 bits.
- **Dependencies:** bytestream utilities, `av_mallocz`.
- **Integration role:** Shared LZW backend used by image codecs/decoders.
- **Risks:** Corrupt streams can cause invalid code paths; decoder signals end by setting `end_code=-1`, so caller sequencing matters.
- **Study notes:** GIF sub-block handling (`bs`) is mode-specific and easy to mishandle in callers if tail not consumed properly.

## `sources/multimedia/ffmpeg/libavcodec/lzw.h`
- **Purpose:** Public interface for LZW decoder and encoder state APIs.
- **Important symbols/config:** `FF_LZW_MODES` (`GIF`, `TIFF`), opaque `LZWState`, encode API declarations and `ff_lzw_encode_state_size`.
- **Dependencies:** stdint.
- **Integration role:** Shared contract for both `lzw.c` and `lzwenc.c` users.
- **Risks:** Mode/little-endian combinations must match container expectations.
- **Study notes:** Opaque decoder state intentionally hides implementation details for ABI flexibility.

## `sources/multimedia/ffmpeg/libavcodec/lzwenc.c`
- **Purpose:** LZW encoder implementation (GIF/TIFF-compatible modes).
- **Important symbols/config:** `LZWEncodeState`, hash-table dictionary (`Code tab`), `clearTable()`, streaming API (`ff_lzw_encode_init/encode/flush`), bit output endianness switch.
- **Dependencies:** put_bits API, assertions/macros.
- **Integration role:** Provides reusable LZW compression backend for encoders/muxers.
- **Risks:** Fixed hash table sizing and clear-table thresholds affect compression ratio/perf; output buffer sizing check is heuristic (`insize*3 > ...`) and returns `-1` on likely overflow.
- **Study notes:** GIF mode has slight code-width behavior differences (`+ (mode==GIF)`) and final padding bit handling.

## `sources/multimedia/ffmpeg/libavcodec/m101.c`
- **Purpose:** Decoder for Matrox Uncompressed SD (`m101`).
- **Important symbols/config:** `m101_decode_init()` reads extradata to pick 8-bit (`YUYV422`) vs 10-bit (`YUV422P10`), `m101_decode_frame()` unpacks line/block layout and optional interlaced field order.
- **Dependencies:** extradata parsing via `AV_RL32`, FFmpeg frame alloc/get buffer.
- **Integration role:** Converts proprietary uncompressed payload into standard FFmpeg pixel formats.
- **Risks:** Hard dependency on correctly-sized extradata; strict stride/packet-size checks reject invalid packets; interlace mapping logic depends on extradata flags.
- **Study notes:** 10-bit unpack path uses 40-byte blocks per 16 pixels and bit extraction from side bytes.

## `sources/multimedia/ffmpeg/libavcodec/mace.c`
- **Purpose:** Decoders for Apple MACE 3:1 and 6:1 audio.
- **Important symbols/config:** Lookup tables (`MACEtab*`), per-channel adaptive state (`ChannelData`), synthesis functions `chomp3`/`chomp6`, custom clip behavior `mace_broken_clip_int16`.
- **Dependencies:** FFmpeg audio decode APIs and planar S16 output.
- **Integration role:** Expands compressed nibble/bitfield-coded MACE packets into PCM samples.
- **Risks:** Output bitexactness relies on historically “broken” clipping and table behavior; malformed odd-sized buffers are truncated/rejected.
- **Study notes:** `is_mace3` controls decode path and sample expansion factor; stereo handled as separate channel states.

## `sources/multimedia/ffmpeg/libavcodec/magicyuv.c`
- **Purpose:** MagicYUV video decoder with slice threading and Huffman residual decoding.
- **Important symbols/config:** `MagicYUVContext`, per-plane slices and VLC tables, prediction modes (`LEFT/GRADIENT/MEDIAN`), `build_huffman()`, 8/10+ bit slice decoders, RGB decorrelation reversal.
- **Dependencies:** bitstream/VLC infra (`get_bits`, `ff_vlc_init_multi_from_lengths`), `lossless_videodsp`, frame threading APIs.
- **Integration role:** Parses MAGY headers, reconstructs planes per slice in parallel, restores color space/range metadata.
- **Risks:** Many bounds/offset validations; malformed headers/slice tables can fail hard. Format support is version/format-byte gated (only version 7).
- **Study notes:** Decode path differs significantly for `bps==8` vs high bit depth; interlaced handling constraints on slice height are strict.

## `sources/multimedia/ffmpeg/libavcodec/magicyuvenc.c`
- **Purpose:** MagicYUV encoder (8-bit subset) with selectable predictor and per-plane Huffman coding.
- **Important symbols/config:** `MagicYUVContext`, predictor option `pred`, slice partitioning (`slice_height`, `nb_slices`), optional RGB correlation transform, Huffman code generation (`magy_huffman_compute_bits`, `generate_codes`), parallel `predict_slice`/`encode_slice`.
- **Dependencies:** `lossless_videoencdsp`, `put_bits/bytestream`, AVOptions, thread execute API.
- **Integration role:** Generates MAGY packet structure (header + slice offsets + code tables + encoded slices) compatible with MagicYUV bitstream layout.
- **Risks:** Encoder currently advertises only 8-bit formats (unlike decoder’s wider coverage); packet size accumulation and slice raw/fallback decisions are critical for correctness.
- **Study notes:** `encode_raw` fallback when Huffman payload would exceed raw slice is key design choice; decorrelation buffer alignment uses `av_cpu_max_align()` for DSP efficiency.

