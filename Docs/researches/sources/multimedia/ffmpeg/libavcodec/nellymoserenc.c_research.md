# Research: sources/multimedia/ffmpeg/libavcodec/nellymoserenc.c

Source group: `group-023363-60c76e3a1ba5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/libavcodec/msrledec.c`
- **Purpose:** Decodes Microsoft RLE video payloads into `AVFrame` pixels for depths 4/8/16/24/32.
- **Key symbols/config:** `msrle_decode_pal4()`, `msrle_decode_8_16_24_32()`, public entry `ff_msrle_decode()`. Handles RLE escapes (`00 00` EOL, `00 01` EOP, `00 02` delta, `00 nn` absolute).
- **Dependencies:** `bytestream2_*` readers, `AVCodecContext` geometry/stride, `AVFrame` writable plane.
- **Integration role:** Shared decode helper used by codec wrappers handling container-specific setup/palette.
- **Risks:** Many bounds checks, but behavior differs by depth path; some overrun branches skip data and continue rather than hard-fail (possible concealment vs strictness tradeoff). 16/32-bit writes use direct casts (`*(uint16_t*)output`), sensitive to alignment assumptions.
- **Study notes:** Bottom-up line traversal is central; delta and padded absolute-copy behavior are format-specific and easy to regress.

## `sources/multimedia/ffmpeg/libavcodec/msrledec.h`
- **Purpose:** Declares `ff_msrle_decode()` shared decoder API.
- **Key symbols/config:** `int ff_msrle_decode(AVCodecContext*, AVFrame*, int depth, GetByteContext*)`.
- **Dependencies:** `avcodec.h`, `bytestream.h`.
- **Integration role:** Interface layer between container/codec frontends and core RLE decode implementation.
- **Risks:** No extra guardrails in header; caller must ensure frame allocation/depth correctness.
- **Study notes:** Good anchor to locate all MSRLE decoder call sites.

## `sources/multimedia/ffmpeg/libavcodec/msrleenc.c`
- **Purpose:** Encodes `AV_PIX_FMT_PAL8` frames to Microsoft RLE.
- **Key symbols/config:** `MSRLEContext` (`curframe`, `last_frame`), helpers `write_run/absolute/delta/yskip`, `encode_line()`, `encode()`, `ff_msrle_encoder`.
- **Dependencies:** FFmpeg packet/frame APIs (`ff_alloc_packet`, `av_frame_replace`, side-data palette), bytestream writer helpers.
- **Integration role:** Standalone encoder for `AV_CODEC_ID_MSRLE`; manages GOP/keyframe decision and delta coding against previous frame.
- **Risks:** Packet worst-case sizing heuristic must remain consistent with emitted syntax; stateful delta logic is complex (yskip rewrites already written EOL bytes).
- **Study notes:** Encoder intentionally allows “wasteful” forms for simplicity/correctness; good candidate for future compression-ratio optimization.

## `sources/multimedia/ffmpeg/libavcodec/mss1.c`
- **Purpose:** Decoder for Microsoft Screen 1 (paletted screen codec).
- **Key symbols/config:** `MSS1Context` (`MSS12Context`, `SliceContext`), arithmetic coder (`arith_*`), `decode_pal()`, `mss1_decode_frame()`, `ff_mss1_decoder`.
- **Dependencies:** Common MSS1/2 layer in `mss12.*`; bitstream via `GetBitContext`.
- **Integration role:** MSS1-specific front-end that initializes arithmetic coding and delegates region decode to shared recursive machinery.
- **Risks:** Inter frames hard-fail if previous state marked corrupted; overread tolerance handled via `MAX_OVERREAD`.
- **Study notes:** Palette updates are keyframe-time; output is `AV_PIX_FMT_PAL8` with copied palette plane each frame.

## `sources/multimedia/ffmpeg/libavcodec/mss12.c`
- **Purpose:** Shared core for MSS1/MSS2: adaptive models, pixel-context decoding, recursive region splitting, inter/intra handling.
- **Key symbols/config:** `Model` adaptation (`model_reset/update/rescale`), `PixContext`, `decode_region*`, `ff_mss12_decode_rect()`, init/end (`ff_mss12_decode_init/end`).
- **Dependencies:** `mss12.h` data structures, `avctx->extradata` parsing, memory alloc (`av_malloc_array`), palette ops.
- **Integration role:** Central decode engine reused by MSS1 and MSS2 (different arithmetic coders/front-end framing).
- **Risks:** High complexity and deep recursion in rectangle splits; strict extradata assumptions; subtle version check expression `if (version != AV_RB32(...) > 1)` is precedence-sensitive and worth extra scrutiny.
- **Study notes:** Inter decode supports copy-from-last and motion compensation via mask symbols (`0x02/0x04/...`), making state continuity essential.

## `sources/multimedia/ffmpeg/libavcodec/mss12.h`
- **Purpose:** Shared declarations/macros for MSS1/MSS2 decoding framework.
- **Key symbols/config:** `Model`, `ArithCoder`, `PixContext`, `SliceContext`, `MSS12Context`; macro-generated arithmetic helpers `ARITH_GET_BIT` / `ARITH_GET_MODEL_SYM`.
- **Dependencies:** `get_bits.h`, `bytestream.h`, `avcodec.h`.
- **Integration role:** Contract between common core (`mss12.c`) and codec-specific frontends (`mss1.c`, `mss2.c`).
- **Risks:** Macro-based arithmetic API can obscure control flow; misuse of function pointers in `ArithCoder` would break decode.
- **Study notes:** `MAX_OVERREAD` and model thresholds define robustness/behavior envelope.

## `sources/multimedia/ffmpeg/libavcodec/mss2.c`
- **Purpose:** Decoder for Microsoft Screen 2 / WMV9 Screen hybrid content.
- **Key symbols/config:** `MSS2Context` (includes VC1 context), second arithmetic coder (`arith2_*`), `decode_rle`, `decode_555`, `decode_wmv9`, `mss2_decode_frame()`.
- **Dependencies:** VC1/MPEG decode stack, MSS12 common layer, MSS2 DSP helpers (`mss2dsp`).
- **Integration role:** Orchestrates mixed coding modes (RLE/arithmetic/WMV9 rectangles), palette/motion metadata, and final RGB output assembly.
- **Risks:** Very branchy bitstream state machine with many mode combinations; frame-state correctness (`last_pic`, `pal_pic`, motion vectors) is critical; malformed rectangle metadata can trigger decode rejection.
- **Study notes:** Supports slice split and optional WMV9 sub-rectangles; behavior changes significantly between keyframe/non-keyframe and RGB555/RGB24 modes.

## `sources/multimedia/ffmpeg/libavcodec/mss2dsp.c`
- **Purpose:** C DSP routines for MSS2 pixel operations.
- **Key symbols/config:** `mss2_blit_wmv9_template()`, masked/unmasked YUV420->RGB blits, masked gray fill, `upsample_plane_c()`.
- **Dependencies:** `av_clip_uint8`, `FF_PTR_ADD`, function table in `mss2dsp.h`.
- **Integration role:** Performance-sensitive pixel conversion/upsampling backend used by `mss2.c`.
- **Risks:** Assumes specific chroma subsampling stepping; arithmetic constants and rounding directly affect color fidelity.
- **Study notes:** `upsample_plane_c()` does vertical then horizontal interpolation in-place; useful to inspect for edge behavior on odd sizes.

## `sources/multimedia/ffmpeg/libavcodec/mss2dsp.h`
- **Purpose:** Declares MSS2 DSP function-pointer interface.
- **Key symbols/config:** `MSS2DSPContext` members for blit/mask/fill/upsample, `ff_mss2dsp_init()`.
- **Dependencies:** standard integer types.
- **Integration role:** Allows architecture-specific DSP replacement behind stable API.
- **Risks:** Incorrect function table init would break decode paths at runtime.
- **Study notes:** Good entrypoint for SIMD optimization work.

## `sources/multimedia/ffmpeg/libavcodec/mss3.c`
- **Purpose:** Decoder for Microsoft Screen 3 / ATC Screen.
- **Key symbols/config:** Custom `RangeCoder`, model families (`Model`, `Model2`, `Model256`), block coders (fill/image/DCT/Haar), `reset_coders()`, `mss3_decode_frame()`.
- **Dependencies:** `mss34dsp` for quant matrix and DCT output, frame buffer APIs.
- **Integration role:** Block-based YUV420 intra/inter decode with adaptive entropy models and multiple block transform modes.
- **Risks:** Model/rangecoder state corruption can cascade; many hand-rolled probabilistic updates make integer overflow/underflow edges sensitive.
- **Study notes:** `quality` drives quant matrix and Haar scaling; decode region can be partial (`dec_x/dec_y/dec_width/dec_height`) and must stay 16-aligned.

## `sources/multimedia/ffmpeg/libavcodec/mss34dsp.c`
- **Purpose:** Shared DSP for MSS3/MSS4 (quant matrix generation + integer IDCT put).
- **Key symbols/config:** `ff_mss34_gen_quant_mat()`, macro-based `DCT_TEMPLATE`, `ff_mss34_dct_put()`.
- **Dependencies:** JPEG quant tables (`jpegquanttables.h`), clipping helpers.
- **Integration role:** Reusable transform backend for screen-codec family.
- **Risks:** Integer-math IDCT macro is dense; accidental edits can silently damage reconstruction quality.
- **Study notes:** Quant scaling mirrors MJPEG-style quality mapping; IDCT writes 8x8 with +128 level shift.

## `sources/multimedia/ffmpeg/libavcodec/mss34dsp.h`
- **Purpose:** Public declarations for MSS3/4 DSP helpers.
- **Key symbols/config:** `ff_mss34_gen_quant_mat`, `ff_mss34_dct_put`.
- **Dependencies:** stdint/stddef.
- **Integration role:** Shared header consumed by both MSS3 and MSS4 decoders.
- **Risks:** API is small but low-level; wrong stride/block assumptions cause memory errors.
- **Study notes:** Handy abstraction boundary for adding SIMD variants.

## `sources/multimedia/ffmpeg/libavcodec/mss4.c`
- **Purpose:** Decoder for Microsoft Screen 4 / MTS2 (Expression Encoder Screen).
- **Key symbols/config:** Static VLC tables (`dc_vlc`, `ac_vlc`, `vec_entry_vlc`), block modes (`DCT`, `IMAGE`, `SKIP`), `mss4_decode_dct_block()`, `mss4_decode_image_block()`.
- **Dependencies:** `mss34dsp`, unary coding helper, MJPEG AC tables for VLC setup.
- **Integration role:** YUV444 frame decode using per-macroblock mode signaling and either DCT-coded or vector/image-coded content.
- **Risks:** Complex image-block path with multiple cached selectors; malformed bitstreams can desync quickly. Requires robust bounds via `get_bits` availability checks.
- **Study notes:** Initializes VLCs once via `ff_thread_once`; quality changes regenerate quant matrices.

## `sources/multimedia/ffmpeg/libavcodec/msvideo1.c`
- **Purpose:** Decoder for Microsoft Video-1 in 8-bit paletted or 16-bit RGB555 mode.
- **Key symbols/config:** `Msvideo1Context`, block decoders `msvideo1_decode_8bit/16bit`, macro `CHECK_STREAM_PTR`.
- **Dependencies:** frame allocation/copy palette helpers, LE/BE read macros.
- **Integration role:** Legacy block codec decoder for AVI-era content.
- **Risks:** Decoder mostly logs/returns on stream pointer overruns; skip-code handling and bottom-up block traversal are easy bug hotspots.
- **Study notes:** 4x4 block coding with 1/2/8-color modes and run-style skip blocks; palette may come from extradata or packet side data.

## `sources/multimedia/ffmpeg/libavcodec/msvideo1enc.c`
- **Purpose:** Encoder for Microsoft Video-1 (`AV_PIX_FMT_RGB555`).
- **Key symbols/config:** `Msvideo1EncContext`, mode decision (`MODE_SKIP/FILL/2COL/8COL`), ELBG clustering calls, skip-run emission.
- **Dependencies:** ELBG quantizer (`avpriv_elbg_do`), bytestream writing, packet allocator.
- **Integration role:** Produces block-coded MS Video-1 with basic inter-frame skip strategy and periodic keyframes.
- **Risks:** Heuristic scoring/penalties control quality-size tradeoff; previous-frame buffer and skip bookkeeping must stay consistent.
- **Study notes:** Encoder optimizes per 4x4 block and writes EOF marker `00 00`; keyframe flag inferred from skip usage and key interval.

## `sources/multimedia/ffmpeg/libavcodec/mv30.c`
- **Purpose:** Decoder for MidiVid 3.0 (`mv30`) to YUV420P.
- **Key symbols/config:** Custom IDCT paths (`idct_put/add`, reduced `idct2_*`), quant-table generation, coefficient VLC decode, intra/inter macroblock pipelines.
- **Dependencies:** `BlockDSP`, `copy_block8`, static VLC init (`cbp_tab`), frame history (`prev_frame`).
- **Integration role:** Stateful predictive block decoder with optional motion vectors and per-block mode coding.
- **Risks:** Multiple packed bitstreams in one packet (`mask`, modes, coeffs, mvectors) make bit accounting fragile; MV bounds checks are essential.
- **Study notes:** Intra/inter quant tables derive from JPEG-like luma/chroma tables with AA&N scaling factors.

## `sources/multimedia/ffmpeg/libavcodec/mvcdec.c`
- **Purpose:** Decoder for SGI Motion Video Compressor 1/2 (`mvc1`/`mvc2`).
- **Key symbols/config:** `decode_mvc1()` 16-bit block patterns; `decode_mvc2()` palette/indexed 4x4 block grammar; `vflip` from extradata `"BottomUp"`.
- **Dependencies:** bytestream readers, codec-id split, pixel writers.
- **Integration role:** Handles two related but distinct legacy SGI screen/video formats.
- **Risks:** MVC2 has several short-packet early-fail paths; unsupported bitmap feature currently `AVERROR_PATCHWELCOME`.
- **Study notes:** MVC1 adjusts coded dimensions to multiples of 4 (+3 before align).

## `sources/multimedia/ffmpeg/libavcodec/mvha.c`
- **Purpose:** Decoder for MidiVid Archive codec (`mvha`) with two entropy containers (`LZYV` zlib or `HUFY` Huffman).
- **Key symbols/config:** Huffman tree builder `build_vlc()`, `Node` graph, post-decode prediction restore (`add_left_pred`, `add_median_pred`).
- **Dependencies:** zlib wrapper, VLC builder, lossless video DSP.
- **Integration role:** Decodes compressed residual planes then reconstructs full YUV422P image via predictors.
- **Risks:** Tree-building has overflow-sensitive count accumulation; malformed symbol/probability metadata can invalidate VLC.
- **Study notes:** Frame storage is bottom-up and predictor pass is applied after decompression/huffman decode.

## `sources/multimedia/ffmpeg/libavcodec/mwsc.c`
- **Purpose:** Decoder for MatchWare Screen Capture codec (`mwsc`): zlib + custom RLE/copy-from-previous.
- **Key symbols/config:** `rle_uncompress()` supports literal run, long run (`run==0`), and copy-from-prev (`run==255`).
- **Dependencies:** zlib inflate wrapper, previous-frame state (`prev_frame`), bytestream reader/writer contexts.
- **Integration role:** Stateful screen codec decode to `AV_PIX_FMT_BGR24`; marks keyframe when no back-reference used.
- **Risks:** Decompressed-size buffer is coarse upper bound (`32 * w * h`); uncompress loop has several position arithmetic checks that are critical for safety.
- **Study notes:** Writes bottom-up (starts at last line), mirroring source codec ordering.

## `sources/multimedia/ffmpeg/libavcodec/mxpegdec.c`
- **Purpose:** Decoder for Mobotix MxPEG (JPEG-derived with macroblock update bitmask).
- **Key symbols/config:** `MXpegDecodeContext` with double-buffered pictures, MXM COM parser (`mxpeg_decode_mxm`), dimension validator, JPEG marker loop.
- **Dependencies:** MJPEG decoder internals (`ff_mjpeg_decode_*`), HpelDSP copy helper, AVFrame reference management.
- **Integration role:** Extends MJPEG decode to partial MB updates against reference frame using MXM bitmask metadata.
- **Risks:** Requires synchronization of SOF, MXM, and SOS markers; incomplete-frame handling (`has_complete_frame`) can suppress output until full coverage seen.
- **Study notes:** Non-key frames without MXM are skipped; strict checks ensure SOF/MXM macroblock grid consistency.

## `sources/multimedia/ffmpeg/libavcodec/nellymoser.c`
- **Purpose:** Shared tables and helper logic for Nellymoser encoder/decoder.
- **Key symbols/config:** Dequantization and band tables; `ff_nelly_get_sample_bits()` bit-allocation routine over 124 spectral bins.
- **Dependencies:** math helpers (`av_log2`, clipping), constants in `nellymoser.h`.
- **Integration role:** Central psychoacoustic-ish bit-distribution logic reused on both encode and decode sides.
- **Risks:** Fixed-point-like shifts/headroom logic is delicate; off-by-one in bit budgeting would corrupt stream compatibility.
- **Study notes:** `ff_nelly_get_sample_bits` iteratively solves target bit count (`NELLY_DETAIL_BITS`) via offset search.

## `sources/multimedia/ffmpeg/libavcodec/nellymoser.h`
- **Purpose:** Common constants, extern tables, and API for Nellymoser.
- **Key symbols/config:** core sizes (`NELLY_BLOCK_LEN`, `NELLY_BUF_LEN`, `NELLY_SAMPLES`, etc.), table externs, `ff_nelly_get_sample_bits`.
- **Dependencies:** stdint.
- **Integration role:** Shared contract for `nellymoser.c`, decoder, encoder.
- **Risks:** Constants encode bitstream layout; accidental changes break interoperability.
- **Study notes:** Useful reference for frame/block dimensions when tracing bitstream parse.

## `sources/multimedia/ffmpeg/libavcodec/nellymoserdec.c`
- **Purpose:** Decoder for Nellymoser Asao audio to float mono PCM.
- **Key symbols/config:** `NellyMoserDecodeContext`, `nelly_decode_block()`, IMDCT via `av_tx`, overlap-add windowing via `ff_sine_128`.
- **Dependencies:** float DSP, tx/MDCT framework, shared tables from `nellymoser.*`.
- **Integration role:** Parses 64-byte Nelly blocks, reconstructs two 128-sample segments each, outputs `AV_SAMPLE_FMT_FLT`.
- **Risks:** Bit parsing depends on exact header/detail partition; insufficient packet size handled but leftover bytes only warned.
- **Study notes:** Noise fill for zero-bit bins uses LFG randomness; decoder enforces mono layout.

## `sources/multimedia/ffmpeg/libavcodec/nellymoserenc.c`
- **Purpose:** Encoder for Nellymoser Asao from float mono PCM.
- **Key symbols/config:** `NellyMoserEncodeContext`, MDCT pipeline, exponent search (`get_exponent_greedy`/`dynamic` trellis), quant LUTs, `encode_block()`.
- **Dependencies:** float DSP + MDCT (`av_tx`), audio frame queue, shared Nelly tables/helpers.
- **Integration role:** Produces 64-byte fixed-size Nelly blocks with optional trellis exponent optimization.
- **Risks:** Trellis memory (`opt/path`) is large; quant/index LUT logic is brittle and tightly coupled to decoder table semantics.
- **Study notes:** Supports several sample rates (8k/11.025k/16k/22.05k/44.1k) but always mono; frame size fixed at `NELLY_SAMPLES`.

