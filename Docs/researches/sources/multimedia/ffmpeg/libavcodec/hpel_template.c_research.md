# Research: sources/multimedia/ffmpeg/libavcodec/hpel_template.c

Source group: `group-023340-b21a1a1368b3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/ffmpeg/libavcodec/h274.c`
- **Purpose:** Implements H.274 film grain synthesis and SEI picture-hash verification helpers (MD5/CRC/checksum) for decoded frames.
- **Key symbols/config:** `H274FilmGrainDatabase`, `film_grain_db` lazy cache, `init_slice*`, `generate`, `ff_h274_apply_film_grain`, `H274HashContext`, `ff_h274_hash_*`.
- **Dependencies:** `AVFilmGrainParams`/`AVFilmGrainH274Params`, `AVFrame`, `av_md5`, `av_crc`, `bswapdsp`, atomics + mutex (`stdatomic`, `libavutil/thread.h`).
- **Integration role:** Called by codecs/bitstream paths that expose H.274 grain metadata; also reused for SEI hash validation logic.
- **Risks:** Explicitly limited support (`model_id==0`, `AV_PIX_FMT_YUV420P`); overlapping intensity intervals are known unsupported (`FIXME`); large static LUT/tables; correctness depends on endian-handling in hash paths.
- **Study notes:** Grain pipeline is: per-16x16 PRNG seed -> per-8x8 synthesis/deblock -> blend pass. Database residency bitset + mutex avoids recomputing transform slices.

## FILE: `sources/multimedia/ffmpeg/libavcodec/h274.h`
- **Purpose:** Public interface for H.274 grain application and hash verification utilities.
- **Key symbols/config:** `ff_h274_film_grain_params_supported()`, `ff_h274_apply_film_grain()`, `H274SEIPictureHash`, `H274HashContext`, `H274SEIFrameFieldInfo`.
- **Dependencies:** `libavutil/film_grain_params.h`, `AVFrame`, pixel format enums.
- **Integration role:** Contract layer used by decoders/SEI parsing code.
- **Risks:** API only guarantees support for model 0 + YUV420P; callers must gate parameters via helper or handle `PATCHWELCOME` errors.
- **Study notes:** `H274SEIPictureHash` union layout is hash-type dependent; caller must set `hash_type` correctly before verify.

## FILE: `sources/multimedia/ffmpeg/libavcodec/half2float.c`
- **Purpose:** Thin wrapper to reuse `libavutil` half-float conversion implementation in `libavcodec`.
- **Key symbols/config:** Single include of `libavutil/half2float.c`.
- **Dependencies:** `libavutil` conversion code.
- **Integration role:** Build-time source sharing.
- **Risks:** None local; behavior fully delegated.
- **Study notes:** Any functional change happens upstream in `libavutil/half2float.c`, not here.

## FILE: `sources/multimedia/ffmpeg/libavcodec/hap.c`
- **Purpose:** Shared Hap utility routines used by both encoder and decoder.
- **Key symbols/config:** `ff_hap_set_chunk_count`, `ff_hap_free_context`, `ff_hap_parse_section_header`.
- **Dependencies:** `HapContext`/`HapChunk` from `hap.h`, `bytestream2`, `av_reallocp_array`.
- **Integration role:** Enforces chunk-table consistency and parses section framing across Hap paths.
- **Risks:** Incorrect section sizing immediately yields `AVERROR_INVALIDDATA`; chunk count changes mid-frame are treated as corruption.
- **Study notes:** `ff_hap_set_chunk_count` is central defensive logic against malformed decode-instruction containers.

## FILE: `sources/multimedia/ffmpeg/libavcodec/hap.h`
- **Purpose:** Hap shared types, enums, and utility prototypes.
- **Key symbols/config:** `HapTextureFormat`, `HapCompressor`, `HapSectionType`, `HapChunk`, `HapContext`.
- **Dependencies:** `bytestream.h`, `texturedsp.h`, AVOption-compatible integer fields for encoder options.
- **Integration role:** Common ABI between `hapdec.c`, `hapenc.c`, and utility code.
- **Risks:** `HapContext` carries both encode and decode state; misuse across lifecycle paths can leak stale state if not reset/freed correctly.
- **Study notes:** `texture_count`/`texture_section_size` distinguish single-texture Hap from dual-texture HapM/HapQA flows.

## FILE: `sources/multimedia/ffmpeg/libavcodec/hapdec.c`
- **Purpose:** Vidvox Hap decoder (`Hap1/Hap5/HapY/HapA/HapM`) with optional second-stage Snappy decompression.
- **Key symbols/config:** `hap_parse_decode_instructions`, `hap_parse_frame_header`, `hap_can_use_tex_in_place`, `decompress_chunks_thread`, `hap_decode`, `ff_hap_decoder`.
- **Dependencies:** `hap.h`, `snappy.h`, `texturedsp`, frame/thread helpers (`execute2`, `ff_thread_get_buffer`).
- **Integration role:** Parses Hap container sections, resolves chunk maps, decompresses texture payloads, then dispatches GPU-texture block decode via `texturedsp`.
- **Risks:** Many malformed-stream checks but high reliance on header consistency; chunk offsets/sizes can invalidate frame quickly; dual-texture mode handling is strict.
- **Study notes:** Fast path avoids temp buffer when chunks are contiguous and uncompressed (`HAP_COMP_NONE`), otherwise threaded per-chunk decompression is used.

## FILE: `sources/multimedia/ffmpeg/libavcodec/hapenc.c`
- **Purpose:** Vidvox Hap encoder for Hap/Hap Alpha/Hap Q with optional Snappy second-stage compression and chunking.
- **Key symbols/config:** `hap_compress_frame`, `hap_write_section_header`, `hap_write_frame_header`, `hap_encode`, AVOptions (`format`, `chunks`, `compressor`), `ff_hap_encoder`.
- **Dependencies:** `snappy-c`, `texturedsp` encoder path, `hap.h`, `bytestream`.
- **Integration role:** Produces DXT-compressed texture stream, optionally chunked+Snappy-compressed, emits Hap section headers/tables.
- **Risks:** Chunk count is adjusted down to DXT-block-divisible value; packet is allocated pessimistically then shrunk; Snappy failures are fatal.
- **Study notes:** Encoder may fallback chunk-by-chunk to raw if Snappy output is larger, mixing compressor types per chunk in one frame.

## FILE: `sources/multimedia/ffmpeg/libavcodec/hashtable.c`
- **Purpose:** Generic fixed-size Robin Hood open-addressing hash table for bytewise keys/values.
- **Key symbols/config:** `FFHashtableContext`, `ff_hashtable_alloc/get/set/delete/clear/freep`, PSL-based entry layout macros.
- **Dependencies:** `av_crc` (CRC32 hash), `av_mallocz/av_calloc`, FFmpeg error/macros.
- **Integration role:** Reusable internal container for codec-side maps without external dependencies.
- **Risks:** `ff_hashtable_clear()` zeroes table storage but does not reset `nb_entries`, which can break capacity logic/perf expectations after clear.
- **Study notes:** Entry format is `[psl][key][value]` with aligned stride; insertion uses Robin Hood swapping and a local swap buffer in context.

## FILE: `sources/multimedia/ffmpeg/libavcodec/hashtable.h`
- **Purpose:** Public API for internal Robin Hood hashtable.
- **Key symbols/config:** Opaque `FFHashtableContext`, alloc/get/set/delete/clear/free prototypes and usage semantics.
- **Dependencies:** `<stddef.h>`.
- **Integration role:** Interface contract for modules that need fixed-capacity hash maps.
- **Risks:** API is intentionally fixed-size; callers must handle insertion failure (`0`) when full.
- **Study notes:** Equality is bytewise identity; callers should use canonicalized key representations.

## FILE: `sources/multimedia/ffmpeg/libavcodec/hca_data.h`
- **Purpose:** Static tables/constants for CRI HCA decoding (quantization, windows, ATH curve, scaling).
- **Key symbols/config:** `max_bits_table`, `quant_spectrum_*`, `window[128]`, `scale_conversion_table`, `ath_base_curve`, etc.
- **Dependencies:** `<stdint.h>`.
- **Integration role:** Data backbone for `hcadec.c` unpack/dequant/IMDCT/HFR logic.
- **Risks:** Table-driven codec logic is sensitive to corruption; indices must be range-safe.
- **Study notes:** Includes psychoacoustic and reconstruction constants (ATH, dequantizer scaling, HFR conversion bias).

## FILE: `sources/multimedia/ffmpeg/libavcodec/hcadec.c`
- **Purpose:** CRI HCA audio decoder with optional cipher handling, ATH processing, band unpack/dequant, HFR reconstruction, and IMDCT synthesis.
- **Key symbols/config:** `HCAContext`, `ChannelContext`, `init_hca`, `cipher_init*`, `ath_init*`, `unpack`, `dequantize_coefficients`, `reconstruct_hfr`, `apply_intensity_stereo`, `decode_frame`.
- **Dependencies:** `hca_data.h`, bitreader/bytestream, `av_tx` MDCT API, `AVFloatDSPContext`, CRC.
- **Integration role:** Full decode path from HCA packet/extradata parsing to planar float PCM output.
- **Risks:** Complex header variants (`comp`/`dec` chunks), encryption/cipher pathways, and channel-config assumptions; many validation checks return hard failures on malformed streams.
- **Study notes:** `init_hca` can be triggered from packet payload if stream carries HCA header in-band; `decode_flush` only resets overlap buffer, not full codec state.

## FILE: `sources/multimedia/ffmpeg/libavcodec/hcom.c`
- **Purpose:** HCOM mono audio decoder using bitstream-guided dictionary traversal.
- **Key symbols/config:** `HCOMContext`, `HEntry`, `hcom_init`, `hcom_decode`, `delta_compression`, dictionary in extradata.
- **Dependencies:** bitreader, codec buffer API, big-endian reads.
- **Integration role:** Legacy/format-specific decoder producing `AV_SAMPLE_FMT_U8`.
- **Risks:** Highly dependent on valid extradata dictionary; malformed trees can cause invalid references (partially checked at init).
- **Study notes:** Decoding walks a binary tree per bit until a leaf emits delta/sample and resets to root.

## FILE: `sources/multimedia/ffmpeg/libavcodec/hdr_parser.c`
- **Purpose:** Parser for Radiance HDR frame boundaries in raw/bytestream mode.
- **Key symbols/config:** `HDRParseContext`, `hdr_parse`, `pc.state64`, sentinel detection (`"ADIANCE\n"` sliding window).
- **Dependencies:** parser framework (`ParseContext`, `ff_combine_frame`), intreadwrite helpers.
- **Integration role:** Splits concatenated HDR images into packetized frames for decoder.
- **Risks:** Signature scan is heuristic over byte stream; malformed/embedded text patterns could affect boundary detection.
- **Study notes:** Supports complete-frame mode shortcut; marks every parsed image as keyframe I-picture.

## FILE: `sources/multimedia/ffmpeg/libavcodec/hdrdec.c`
- **Purpose:** Radiance RGBE image decoder to `AV_PIX_FMT_GBRPF32`.
- **Key symbols/config:** `hdr_get_line`, `decompress` (old/new RLE handling), `convert`, `hdr_decode_frame`.
- **Dependencies:** bytestream parsing, frame/thread buffer helpers, dimension checks.
- **Integration role:** Converts textual HDR header + RGBE scanlines into float planar output.
- **Risks:** Header parsing is permissive across orientation strings; malformed scanline RLE may trigger partial/error paths; uses per-line temporary reuse of frame memory.
- **Study notes:** Supports both old-style and modern scanline RLE; sets sample aspect ratio from optional `PIXASPECT`.

## FILE: `sources/multimedia/ffmpeg/libavcodec/hdrenc.c`
- **Purpose:** Radiance RGBE encoder from float planar GBR (`AV_PIX_FMT_GBRPF32`).
- **Key symbols/config:** `float2rgbe`, `rle`, `hdr_encode_frame`, fixed header lines (`#?RADIANCE`, `FORMAT=32-bit_rle_rgbe`).
- **Dependencies:** bytestream writers, encode buffer helpers.
- **Integration role:** Produces `.hdr`-compatible scanline-encoded RGBE output.
- **Risks:** Packet size is estimated up front; relies on shrink after write; RLE path disabled for unsupported widths (<8 or >0x7fff).
- **Study notes:** Encodes `PIXASPECT` from frame SAR and writes orientation as `-Y ... +X ...`.

## FILE: `sources/multimedia/ffmpeg/libavcodec/hnm4video.c`
- **Purpose:** Decoder for Cryo HNM4 paletted video (intra/inter chunks + palette chunks).
- **Key symbols/config:** chunk IDs (`PL/IZ/IU`), `unpack_intraframe`, `decode_interframe_v4`, `decode_interframe_v4a`, `hnm_update_palette`.
- **Dependencies:** bytestream, PAL8 frame handling, internal buffers (`current/previous/processed`).
- **Integration role:** Consumes chunked HNM4 packets and outputs paletted frames with updated palette side data in `data[1]`.
- **Risks:** Heavy pointer arithmetic and custom copy modes; many bounds checks exist but malformed streams can still stress edge cases.
- **Study notes:** Behavior differs by `version` from extradata (`0x4a` path vs older), including post-processing and interframe coding scheme.

## FILE: `sources/multimedia/ffmpeg/libavcodec/hpel_template.c`
- **Purpose:** Template-generated half-pel pixel blend/copy primitives over small block widths.
- **Key symbols/config:** `DEF_HPEL` macro emits `put/avg` functions for 2/4/8/16 widths with two-source averaging.
- **Dependencies:** `pixels.h`, `bit_depth_template.c`, `AV_RN*` read macros.
- **Integration role:** Inlined building block included by `hpeldsp.c`.
- **Risks:** Macro-heavy code is hard to audit; correctness tied to template type definitions (`pixel`, `pixel4`, etc.).
- **Study notes:** Uses packed loads/stores and rounded average helpers for speed.

## FILE: `sources/multimedia/ffmpeg/libavcodec/hpeldsp.c`
- **Purpose:** C reference half-pel DSP implementation and runtime dispatch initialization.
- **Key symbols/config:** `PIXOP2` macro-generated `put/avg` variants, no-rounding variants, `ff_hpeldsp_init`.
- **Dependencies:** `hpel_template.c`, `pel_template.c`, architecture-specific init hooks (`x86/arm/...`).
- **Integration role:** Populates `HpelDSPContext` function tables used by motion compensation code.
- **Risks:** Bit-depth-specific bit tricks (`0xFCFC...`) and macro expansion can hide subtle bugs; high-bit-depth marked `FIXME`.
- **Study notes:** Initializes portable C defaults first, then overrides with SIMD backends by architecture.

## FILE: `sources/multimedia/ffmpeg/libavcodec/hpeldsp.h`
- **Purpose:** API for half-pel motion-compensation function tables.
- **Key symbols/config:** `op_pixels_func`, `HpelDSPContext` table layout (`put/avg`, rounded and non-rounded), init prototypes.
- **Dependencies:** standard integer/ptrdiff headers.
- **Integration role:** Shared contract between codec motion-estimation/compensation code and DSP implementations.
- **Risks:** Callers must honor width/height constraints documented in comments.
- **Study notes:** Table indexing convention is `[blocksize][xhalfpel + 2*yhalfpel]`.

## FILE: `sources/multimedia/ffmpeg/libavcodec/hq_common.c`
- **Purpose:** Defines static CBP VLC lookup table used by multiple Canopus HQ-family decoders.
- **Key symbols/config:** `ff_hq_cbp_vlc`, macro-generated compact initializer.
- **Dependencies:** `hq_common.h` (`VLCElem`, `HQ_CBP_VLC_BITS`).
- **Integration role:** Shared entropy decode primitive in HQA/HQX alpha-capable macroblock paths.
- **Risks:** Table correctness is critical; compile-time generation macros reduce readability.
- **Study notes:** Symbols/lengths are pre-expanded for fast `get_vlc2` lookup.

## FILE: `sources/multimedia/ffmpeg/libavcodec/hq_common.h`
- **Purpose:** Shared declarations for HQ-family VLC common data.
- **Key symbols/config:** `HQ_CBP_VLC_BITS`, external `ff_hq_cbp_vlc`.
- **Dependencies:** `vlc.h`, attributes internals.
- **Integration role:** Small common header included by HQ/HQA/HQX decoders.
- **Risks:** None beyond table ABI consistency.
- **Study notes:** Keeps CBP VLC definition centralized across related codecs.

## FILE: `sources/multimedia/ffmpeg/libavcodec/hq_hqa.c`
- **Purpose:** Canopus HQ/HQA decoder implementation (8-bit YUV422 and YUVA422 variants with slice-based macroblock layouts).
- **Key symbols/config:** `HQContext`, `hq_decode_block`, `hq_decode_mb`, `hqa_decode_mb`, `hq_decode_frame`, `hqa_decode_frame`, static init (`hq_init_static`), `ff_hq_hqa_decoder`.
- **Dependencies:** `hq_hqadsp`, `hq_common`, VLC/RL tables from `hq_hqadata.h`, thread-once init.
- **Integration role:** Full bitstream-to-frame pipeline for AV_CODEC_ID_HQ_HQA.
- **Risks:** Profile/slice offset validation is strict; malformed slice maps or entropy symbols return hard decode errors.
- **Study notes:** HQ and HQA use different frame organization (profile-driven pseudo-random macroblock traversal vs fixed 8-slice scheme).

## FILE: `sources/multimedia/ffmpeg/libavcodec/hq_hqadsp.c`
- **Purpose:** HQ/HQA-specific integer IDCT implementation and pixel writeback.
- **Key symbols/config:** `idct_row`, `idct_col`, `hq_idct_put`, fixed-point constants (`FIX_*`), `ff_hqdsp_init`.
- **Dependencies:** clipping/common helpers, `hq_hqadsp.h`.
- **Integration role:** DSP backend used by `hq_hqa.c` macroblock reconstruction.
- **Risks:** Fixed-point arithmetic precision/saturation assumptions are codec-specific; changes can cause visible mismatch.
- **Study notes:** Comment states this is a variant of AAN IDCT with distinct precision/second-stage behavior.

## FILE: `sources/multimedia/ffmpeg/libavcodec/hq_hqadsp.h`
- **Purpose:** Interface for HQ/HQA DSP context.
- **Key symbols/config:** `HQDSPContext` with `idct_put` callback, `ff_hqdsp_init`.
- **Dependencies:** `<stdint.h>`.
- **Integration role:** Decouples decoder logic from DSP implementation.
- **Risks:** None local.
- **Study notes:** Minimal single-function interface keeps swap-in of optimized backends straightforward.

## FILE: `sources/multimedia/ffmpeg/libavcodec/hqx.c`
- **Purpose:** Canopus HQX decoder (12-bit 4:2:2/4:4:4 with optional alpha), slice-threaded.
- **Key symbols/config:** `HQXContext`, per-slice `GetBitContext`, format enum (`HQX_422/444/422A/444A`), `decode_block`, format-specific MB decoders, `decode_slice_thread`, `ff_hqx_decoder`.
- **Dependencies:** `hqxdsp`, `hqxvlc`, `hq_common`, threading, VLC tables.
- **Integration role:** Handles HQX frame headers/slices, entropy decode, dequant+IDCT, and writes 16-bit planar outputs.
- **Risks:** Complex slice address permutation logic; many header validations but malformed offsets/data can still provoke decode failure paths.
- **Study notes:** Quant tables pack AC table selector in high bits; decoder uses 16 parallel slice threads via `execute2`.

## FILE: `sources/multimedia/ffmpeg/libavcodec/hqxdsp.c`
- **Purpose:** HQX-specific IDCT + dequant scaling and 12-bit-to-16-bit sample packing.
- **Key symbols/config:** `idct_col` (includes quant multiply), `idct_row`, `hqx_idct_put`, `ff_hqxdsp_init`.
- **Dependencies:** `hqxdsp.h`, clipping helpers.
- **Integration role:** Core reconstruction backend for `hqx.c`.
- **Risks:** Fixed-point transform constants and rounding are fidelity-critical; off-by-one changes can alter decoded output.
- **Study notes:** Output stores 12-bit samples expanded to 16-bit via `(v << 4) | (v >> 8)` pattern.

## FILE: `sources/multimedia/ffmpeg/libavcodec/hqxdsp.h`
- **Purpose:** HQX DSP interface definition.
- **Key symbols/config:** `HQXDSPContext::idct_put`, `ff_hqxdsp_init`.
- **Dependencies:** std integer/ptrdiff types.
- **Integration role:** Contract between HQX decoder and DSP implementation.
- **Risks:** None local.
- **Study notes:** Quant table is passed per block, so DSP routine performs integrated dequant+IDCT.

