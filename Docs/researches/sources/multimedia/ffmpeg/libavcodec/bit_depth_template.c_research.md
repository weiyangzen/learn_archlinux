# Research: sources/multimedia/ffmpeg/libavcodec/bit_depth_template.c

Source group: `group-023311-5fb76dc9b965`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/libavcodec/binkaudio.c`
- **Purpose:** Decodes Bink Audio in two codec IDs (`BINKAUDIO_RDFT`, `BINKAUDIO_DCT`) into float PCM.
- **Important symbols/config:** `BinkAudioContext`, `decode_init`, `decode_block`, `binkaudio_receive_frame`, `quant_table[96]`, `bands[]`, overlap-add via `previous[][]`; compile-time gates `CONFIG_BINKAUDIO_*`.
- **Dependencies:** `get_bits`, `av_tx` transform API (RDFT/DCT), WMA critical freq table (`ff_wma_critical_freqs`), FFmpeg decode buffer/packet APIs.
- **Integration role:** Codec entrypoints `ff_binkaudio_rdft_decoder` and `ff_binkaudio_dct_decoder`; handles packet chunking (`ch_offset`) for multi-channel decode in 2-channel blocks.
- **Risks:** Bitstream truncation/incomplete packets; channel/frame-size math edge cases; transform scaling mismatches can cause amplitude errors.
- **Study notes:** Follow `decode_init` scaling/band derivation first, then `decode_block` coefficient parse paths (`version_b` vs legacy) and final overlap logic.

## `sources/multimedia/ffmpeg/libavcodec/binkdata.h`
- **Purpose:** Static lookup tables for Bink **video** entropy/scan/quantization behavior.
- **Important symbols/config:** `bink_scan`, `bink_tree_bits/lens`, `bink_patterns`, large `bink_intra_quant`/`bink_inter_quant`, `binkb_*` run/seeds/ratio tables.
- **Dependencies:** Header-only constants, consumed by Bink video decoder logic elsewhere.
- **Integration role:** Central data-driven decode behavior; avoids recomputing codec-specific tables at runtime.
- **Risks:** Any table corruption or indexing bug causes severe visual artifacts or OOB reads in callers.
- **Study notes:** Map each table to its caller usage (scan order, VLC trees, quant matrices) when reviewing Bink video pipeline.

## `sources/multimedia/ffmpeg/libavcodec/binkdsp.c`
- **Purpose:** C fallback DSP primitives for Bink video blocks (IDCT, block scaling, pixel add).
- **Important symbols/config:** `IDCT_TRANSFORM` macro, `bink_idct_c`, `bink_idct_add_c`, `bink_idct_put_c`, `scale_block_c`, `add_pixels8_c`, `ff_binkdsp_init`.
- **Dependencies:** `binkdsp.h`; plain integer math and byte operations.
- **Integration role:** Function-pointer backend for Bink decode path; can be replaced by arch-optimized implementations.
- **Risks:** `dest += block` byte adds rely on unsigned wrap behavior; precision/rounding sensitive in IDCT.
- **Study notes:** Verify row/col transform ordering and `MUNGE_ROW` scaling assumptions against bitstream spec.

## `sources/multimedia/ffmpeg/libavcodec/binkdsp.h`
- **Purpose:** Declares `BinkDSPContext` vtable for Bink DSP ops.
- **Important symbols/config:** Function pointers `idct_put`, `idct_add`, `scale_block`, `add_pixels8`; init API `ff_binkdsp_init`.
- **Dependencies:** `<stdint.h>`.
- **Integration role:** Contract between codec logic and C/optimized DSP backends.
- **Risks:** Caller must respect alignment/comments and block dimensions.
- **Study notes:** Cross-check that all function pointers are initialized before first decode call.

## `sources/multimedia/ffmpeg/libavcodec/bintext.c`
- **Purpose:** Decodes BINTEXT/XBIN/IDF text-art streams into `PAL8` frames using VGA/CGA fonts.
- **Important symbols/config:** `XbinContext`, `decode_init`, `draw_char`, `decode_frame`; flags `BINTEXT_PALETTE`, `BINTEXT_FONT`.
- **Dependencies:** font providers (`avpriv_cga_font_get`, `avpriv_vga16_font_get`), palette data (`ff_cga_palette`), `ff_draw_pc_font`.
- **Integration role:** Three decoders (`ff_bintext_decoder`, `ff_xbin_decoder`, `ff_idf_decoder`) share one rendering core.
- **Risks:** Extradata size/flag mismatches, unsupported font heights, stream truncation inside compression modes.
- **Study notes:** Start with extradata parsing and palette/font selection, then per-codec packet loop differences.

## `sources/multimedia/ffmpeg/libavcodec/bintext.h`
- **Purpose:** Shared flag definitions for binary text-family decoders and demuxer-to-decoder signaling.
- **Important symbols/config:** `BINTEXT_PALETTE`, `BINTEXT_FONT`.
- **Dependencies:** None beyond include guards.
- **Integration role:** Keeps flag semantics consistent across BINTEXT/XBIN/IDF.
- **Risks:** ABI/semantic drift if demuxer and decoder disagree on these bits.
- **Study notes:** Treat as protocol constants, not just local implementation details.

## `sources/multimedia/ffmpeg/libavcodec/bit_depth_template.c`
- **Purpose:** Macro template that parameterizes pixel/coefficient types and helpers by `BIT_DEPTH`.
- **Important symbols/config:** `pixel/pixel2/pixel4`, `dctcoef`, `idctin`, `AV_RN*P`/`AV_WN*P`, `CLIP`, `FUNC` naming macros.
- **Dependencies:** `mathops.h`, `rnd_avg.h`, `intreadwrite.h`; compile-time defines (`BIT_DEPTH`, optional `IN_IDCT_DEPTH`).
- **Integration role:** Included by multiple codec/DSP sources to generate 8-bit and >8-bit variants.
- **Risks:** Preprocessor misuse can silently generate wrong types/functions; include-order assumptions are strict.
- **Study notes:** Track where this template is included and with which macro settings.

## `sources/multimedia/ffmpeg/libavcodec/bitpacked_dec.c`
- **Purpose:** Decodes “bitpacked” raw UYVY-tagged frames into FFmpeg pixel formats.
- **Important symbols/config:** `BitpackedContext.decode`, `bitpacked_decode_uyvy422` (zero-copy), `bitpacked_decode_yuv422p10` (unpack 20-bit groups).
- **Dependencies:** `av_image_fill_arrays`, threading buffer API `ff_thread_get_buffer`.
- **Integration role:** Single decoder `ff_bitpacked_decoder`; dispatch based on `codec_tag`, `bits_per_coded_sample`, `pix_fmt`.
- **Risks:** Width must be even for 4:2:2 unpack path; packet-size assumptions must match frame dimensions.
- **Study notes:** Validate unpack bit mapping against encoder for roundtrip correctness.

## `sources/multimedia/ffmpeg/libavcodec/bitpacked_enc.c`
- **Purpose:** Encodes `YUV422P10` frames into packed 20-bits-per-2-pixel UYVY-style bitstream.
- **Important symbols/config:** `encode_yuv422p10`, `encode_init`, `put_bits` packing order (`u,y0,v,y1`).
- **Dependencies:** `put_bits.h`, pixel descriptor API, encode buffer API.
- **Integration role:** `ff_bitpacked_encoder` counterpart to decoder; constrained to `AV_PIX_FMT_YUV422P10`.
- **Risks:** Requires even width; clipped 10-bit output may hide upstream range errors.
- **Study notes:** Compare pack/unpack ordering with `bitpacked_dec.c` to catch endian/bit-position mistakes.

## `sources/multimedia/ffmpeg/libavcodec/bitstream.c`
- **Purpose:** Utility writers for bit-level output (`ff_put_string`, `ff_copy_bits`).
- **Important symbols/config:** `ff_copy_bits` optimized path when byte/word aligned.
- **Dependencies:** `put_bits.h`, `AV_RB16`, `memcpy`.
- **Integration role:** Shared helper for codecs writing headers/payload fragments.
- **Risks:** Caller-provided `length` is bits; wrong unit causes buffer corruption.
- **Study notes:** Observe alignment fast path conditions (`put_bits_count(pb) & 7`, `CONFIG_SMALL`).

## `sources/multimedia/ffmpeg/libavcodec/bitstream.h`
- **Purpose:** Public/internal bitreader API selector and macro front-end for BE/LE implementations.
- **Important symbols/config:** Default-endianness selection macros, `BITS_RL_VLC` macro, aliasing of `bits_*` names.
- **Dependencies:** `bitstream_template.h`, `vlc.h`, config flags.
- **Integration role:** Central include that materializes `bits_*_be/le` APIs and optional default aliases.
- **Risks:** Misdefined `BITSTREAM_*` macros can produce wrong endianness or missing symbols.
- **Study notes:** Understand include-time behavior (header guard intentionally excludes template tail).

## `sources/multimedia/ffmpeg/libavcodec/bitstream_filters.c`
- **Purpose:** Registry/iteration layer for all compiled bitstream filters.
- **Important symbols/config:** extern list of `ff_*_bsf`, `av_bsf_iterate`, `av_bsf_get_by_name`, `ff_bsf_child_class_iterate`.
- **Dependencies:** generated `bsf_list.c`, `bsf_internal.h`.
- **Integration role:** Discovery API used by CLI/lib users to find and enumerate BSFs.
- **Risks:** Registry/list mismatch at build time breaks availability or name lookup.
- **Study notes:** Useful anchor when tracing “filter not found” behavior.

## `sources/multimedia/ffmpeg/libavcodec/bitstream_template.h`
- **Purpose:** Templated implementation of high-performance bitreader core for LE/BE variants.
- **Important symbols/config:** `BitstreamContext{LE,BE}`, refill/read/peek/skip/align functions, VLC readers, `UNCHECKED_BITSTREAM_READER`.
- **Dependencies:** `intreadwrite`, `vlc.h`, `sign_extend`, `AV_INPUT_BUFFER_PADDING_SIZE` contract.
- **Integration role:** Included from `bitstream.h` to emit concrete inline APIs.
- **Risks:** Out-of-bounds reads if caller ignores padding requirement; unchecked mode trades safety for speed.
- **Study notes:** Focus on `bits_valid` lifecycle and refill semantics to reason about corner-case bugs.

## `sources/multimedia/ffmpeg/libavcodec/blockdsp.c`
- **Purpose:** Generic block utility ops (clear DCT blocks, fill 8/16-wide pixel blocks).
- **Important symbols/config:** `clear_block_c`, `clear_blocks_c`, `fill_block16_c`, `fill_block8_c`, `ff_blockdsp_init`.
- **Dependencies:** optional arch init hooks (`arm/ppc/riscv/x86/mips`).
- **Integration role:** Shared low-level service for many video decoders/encoders.
- **Risks:** None complex; mainly performance-sensitive hot paths.
- **Study notes:** Check arch overrides if benchmarking or investigating per-arch behavior differences.

## `sources/multimedia/ffmpeg/libavcodec/blockdsp.h`
- **Purpose:** API contract for block DSP helpers.
- **Important symbols/config:** `op_fill_func`, `BlockDSPContext` with clear/fill vtable, arch init declarations.
- **Dependencies:** stdint/stddef.
- **Integration role:** Header used by codecs to call platform-optimized block ops indirectly.
- **Risks:** Alignment and size assumptions in comments must be respected by callers.
- **Study notes:** Good reference for expected block dimensions (`8x4..16x16` constraints).

## `sources/multimedia/ffmpeg/libavcodec/bmp.c`
- **Purpose:** Full BMP decoder for multiple headers, depths, palettes, bitfields, and RLE4/RLE8.
- **Important symbols/config:** `bmp_decode_frame`, `BiCompression`, dynamic pix_fmt selection, palette parsing, top-down vs bottom-up handling.
- **Dependencies:** `bytestream`, `msrledec`, frame buffer API.
- **Integration role:** Registered as `ff_bmp_decoder`; consumes whole BMP bitstream per packet.
- **Risks:** Complex legacy format branches; malformed headers can trigger many edge paths; careful bounds checks are critical.
- **Study notes:** Trace parse order: file header -> info header -> compression/depth -> pix_fmt -> palette -> pixel/RLE payload.

## `sources/multimedia/ffmpeg/libavcodec/bmp.h`
- **Purpose:** Defines BMP compression enum values used by codec code.
- **Important symbols/config:** `BMP_RGB`, `BMP_RLE8`, `BMP_RLE4`, `BMP_BITFIELDS`.
- **Dependencies:** none.
- **Integration role:** Shared constants between bmp decoder/encoder.
- **Risks:** Minimal; semantic mismatch with container fields would break decode/encode decisions.
- **Study notes:** Keep aligned with BMP spec numeric constants.

## `sources/multimedia/ffmpeg/libavcodec/bmp_parser.c`
- **Purpose:** Stream parser that detects BMP frame boundaries in arbitrary input chunks.
- **Important symbols/config:** `BMPParseContext`, state machine over magic + file size + info header size, `ff_combine_frame`.
- **Dependencies:** parser core (`ParseContext`), endian helpers.
- **Integration role:** Enables framed decoding from non-framed transport.
- **Risks:** Heuristic false positives/negatives on malformed data; `remaining_size` accounting is sensitive.
- **Study notes:** Watch `frame_start_found` progression and restart/flush transitions.

## `sources/multimedia/ffmpeg/libavcodec/bmpenc.c`
- **Purpose:** BMP encoder for several RGB/gray/palette formats, including bitfields variants.
- **Important symbols/config:** `bmp_encode_init`, `bmp_encode_frame`, header writing, bottom-up output, row padding to 4 bytes.
- **Dependencies:** `bytestream` writers, palette helpers, encode buffer API.
- **Integration role:** `ff_bmp_encoder`; outputs BMP file structure in packet.
- **Risks:** Big-endian 16-bit special case; palette/mask correctness affects interoperability.
- **Study notes:** Validate `bits_per_coded_sample` and `compression` combination per input pix_fmt.

## `sources/multimedia/ffmpeg/libavcodec/bmvaudio.c`
- **Purpose:** Decoder for Discworld II BMV audio blocks to stereo S16.
- **Important symbols/config:** `bmv_aud_mults`, 65-byte block format (`1 code + 64 data`), `bmv_aud_decode_frame`.
- **Dependencies:** channel layout API, `ff_get_buffer`.
- **Integration role:** Companion audio decoder for BMV container/video.
- **Risks:** Packet-size trust (`total_blocks*65+1`); simplistic scaling/clipping may distort malformed streams.
- **Study notes:** Understand nibble-rotated `code` and per-channel scale derivation.

## `sources/multimedia/ffmpeg/libavcodec/bmvvideo.c`
- **Purpose:** Decoder for Discworld II BMV paletted video with custom block codec and optional embedded palette/audio metadata.
- **Important symbols/config:** `BMVFlags`, `decode_bmv_frame`, directional copy logic (`forward`), `decode_frame`.
- **Dependencies:** `bytestream`, palette output plane, FFmpeg frame API.
- **Integration role:** `ff_bmv_video_decoder`; keeps persistent frame buffer for delta-style reconstruction.
- **Risks:** Complex variable-length nibble coding and copy offsets; high risk of invalid-data paths/OOB if checks regress.
- **Study notes:** Start from packet preamble flags (`BMV_AUDIO`, `BMV_PALETTE`, `BMV_SCROLL`) before the core block decoder.

## `sources/multimedia/ffmpeg/libavcodec/bonk.c`
- **Purpose:** Decoder for Bonk audio (predictive/lattice-based coding) to planar S16.
- **Important symbols/config:** `BonkContext`, `intlist_read`, predictor (`predictor_calc_error`, `predictor_init_state`), optional mid/side and lossy scaling.
- **Dependencies:** `get_bits`, dynamic allocs, channel layout/sample buffer APIs.
- **Integration role:** Stateful audio decoder with internal bitstream accumulation across packets.
- **Risks:** Large state and custom entropy format make it brittle; arithmetic overflow/invalid bitstream handling is a key safety area.
- **Study notes:** Read `bonk_init` constraints first, then decode flow: bitstream accumulation -> `k` decode -> channel synthesis -> postprocessing.

## `sources/multimedia/ffmpeg/libavcodec/brenderpix.c`
- **Purpose:** Decoder for BRender `.pix` images with chunked headers/palette/data.
- **Important symbols/config:** magic checks, chunk IDs (`HEADER1_CHUNK`, `HEADER2_CHUNK`, `IMAGE_DATA_CHUNK`), `pix_decode_header`, `std_pal_table`.
- **Dependencies:** `bytestream2`, image copy helpers.
- **Integration role:** `ff_brender_pix_decoder`; outputs various RGB/ARGB/PAL8 formats.
- **Risks:** Strict chunk sizing and palette assumptions; malformed chunk lengths can desync parsing.
- **Study notes:** Verify format ID mapping and palette path (embedded vs default) when debugging wrong colors.

## `sources/multimedia/ffmpeg/libavcodec/bsf.c`
- **Purpose:** Core implementation of FFmpeg bitstream filter runtime (`AVBSFContext` lifecycle and packet flow).
- **Important symbols/config:** `av_bsf_alloc/init/free/send_packet/receive_packet/flush`, `FFBSFContext` buffer/eof handling, list-chain support (`AVBSFList`, `list_bsf`).
- **Dependencies:** options/logging/memory APIs, codec parameters, `bsf_internal.h`.
- **Integration role:** Fundamental libavcodec API layer used by CLI tools and external applications.
- **Risks:** Ownership/EOF/EAGAIN contract complexity; misuse can deadlock pipelines or leak packets.
- **Study notes:** Internal buffer packet and chain filter (`bsf_list_filter`) behavior are key for debugging multi-BSF graphs.

## `sources/multimedia/ffmpeg/libavcodec/bsf.h`
- **Purpose:** Public API declarations and behavior contracts for bitstream filters.
- **Important symbols/config:** `AVBitStreamFilter`, `AVBSFContext`, send/receive semantics, list APIs.
- **Dependencies:** codec params, packet, dict/log/rational.
- **Integration role:** External-facing API surface for non-decoding packet transformations.
- **Risks:** API misuse around drain rules (NULL packet + repeated receive) is common.
- **Study notes:** Treat the doc comments as normative behavior, especially EAGAIN/EOF sequencing.

## `sources/multimedia/ffmpeg/libavcodec/bsf_internal.h`
- **Purpose:** Internal FF-style extension of BSF definition and helpers.
- **Important symbols/config:** `FFBitStreamFilter` (init/filter/close/flush callbacks), `ff_bsf_get_packet*`.
- **Dependencies:** `bsf.h`, packet APIs.
- **Integration role:** Bridge between public BSF abstraction and internal implementation details.
- **Risks:** Internal ABI stability matters across libavcodec compilation units.
- **Study notes:** Use when implementing new BSFs; public `AVBitStreamFilter` alone is insufficient internally.

## `sources/multimedia/ffmpeg/libavcodec/bswapdsp.c`
- **Purpose:** Byte-swap DSP helpers for 16/32-bit arrays.
- **Important symbols/config:** `bswap_buf`, `bswap16_buf`, `ff_bswapdsp_init`.
- **Dependencies:** `libavutil/bswap.h`, arch init hooks.
- **Integration role:** Shared utility context for codecs needing endian conversion at scale.
- **Risks:** Low functional risk; primarily performance-sensitive.
- **Study notes:** Confirm arch-specific overrides if throughput is a concern.

## `sources/multimedia/ffmpeg/libavcodec/bswapdsp.h`
- **Purpose:** Declares `BswapDSPContext` and init functions.
- **Important symbols/config:** function pointers `bswap_buf`, `bswap16_buf`.
- **Dependencies:** stdint.
- **Integration role:** API contract for endian-swap backends.
- **Risks:** Caller must pass valid lengths/types to avoid overruns.
- **Study notes:** Small and stable; mainly used as indirection point for SIMD backends.

## `sources/multimedia/ffmpeg/libavcodec/bytestream.h`
- **Purpose:** Inline byte-level read/write API (`bytestream` / `bytestream2`) with bounds-checked and unchecked variants.
- **Important symbols/config:** `GetByteContext`, `PutByteContext`, `DEF` macro-generated getters/setters/peekers, seek/skip/copy helpers.
- **Dependencies:** `intreadwrite`, `common`, asserts.
- **Integration role:** Ubiquitous parsing/writing primitive used across many codecs.
- **Risks:** Confusing checked (`bytestream2_get_*`) vs unchecked (`*_u`) usage can introduce subtle OOB bugs.
- **Study notes:** Audit callers for correct use of `*_u` only when prior bounds checks are guaranteed.

## `sources/multimedia/ffmpeg/libavcodec/c93.c`
- **Purpose:** Decoder for Interplay C93 paletted video using 8x8 block opcodes and optional palette updates.
- **Important symbols/config:** `C93BlockType`, `copy_block`, `draw_n_color`, `decode_frame`, fixed frame size `320x192`.
- **Dependencies:** `bytestream2`, dual-frame buffering via `AVFrame` refs.
- **Integration role:** Maintains previous/current frame state for motion/predictive blocks.
- **Risks:** Block offset validity and overlap checks are critical; malformed streams can hit unsupported overlap case.
- **Study notes:** Track `bt` nibble consumption and per-block opcode semantics.

## `sources/multimedia/ffmpeg/libavcodec/cabac.c`
- **Purpose:** Defines CABAC lookup tables and decoder initialization.
- **Important symbols/config:** `ff_h264_cabac_tables`, offsets (`H264_*_OFFSET`), `ff_init_cabac_decoder`.
- **Dependencies:** `cabac.h`, memory alignment macros.
- **Integration role:** Shared entropy core data for H.264 and related CABAC-using paths.
- **Risks:** Table integrity is fundamental; init math must reject impossible states to avoid later decode corruption.
- **Study notes:** Distinguish table subregions (norm shift/LPS/mlps/last-coeff offsets).

## `sources/multimedia/ffmpeg/libavcodec/cabac.h`
- **Purpose:** CABAC context/type declarations and table offset constants.
- **Important symbols/config:** `CABACContext`, `CABAC_BITS`, `CABAC_MASK`, extern table declaration.
- **Dependencies:** stdint.
- **Integration role:** Header contract for CABAC decoder inline functions and codec callers.
- **Risks:** Changing `CABAC_BITS` ripples through all decode logic; tightly coupled compile-time assumption.
- **Study notes:** Use with `cabac_functions.h` together; this header alone is structural.

## `sources/multimedia/ffmpeg/libavcodec/cabac_functions.h`
- **Purpose:** Inline CABAC decode operations (normal bin, bypass, terminate, VLC helpers) with arch overrides.
- **Important symbols/config:** `get_cabac_inline`, `get_cabac_bypass`, `get_cabac_terminate`, `refill/refill2`, `renorm` paths.
- **Dependencies:** `cabac.h`, arch-specific headers (`x86/arm/aarch64/...`), config safety flags.
- **Integration role:** Hot-path entropy decode API used directly by codec parsers.
- **Risks:** Extremely performance- and correctness-sensitive; unchecked reader mode reduces safety checks.
- **Study notes:** When debugging bitstream errors, inspect `low/range/bytestream` invariants and refill conditions.

## `sources/multimedia/ffmpeg/libavcodec/canopus.c`
- **Purpose:** Parses Canopus INFO tags to extract sample aspect ratio and field order metadata.
- **Important symbols/config:** `ff_canopus_parse_info_tag`, `par_x/par_y`, `field_order` mapping.
- **Dependencies:** `bytestream2`, `av_reduce`.
- **Integration role:** Shared helper for Canopus-family codecs/containers carrying this side metadata.
- **Risks:** Tag size assumptions (short vs long INFO) and opaque skipped fields may break with variant tags.
- **Study notes:** Useful for metadata correctness issues rather than pixel decode failures.

## `sources/multimedia/ffmpeg/libavcodec/canopus.h`
- **Purpose:** Declaration for shared Canopus metadata parser helper.
- **Important symbols/config:** `ff_canopus_parse_info_tag(...)`.
- **Dependencies:** `avcodec.h`.
- **Integration role:** Small interface boundary for callers in Canopus codec modules.
- **Risks:** Minimal; mostly API consistency.
- **Study notes:** Keep signature stable if reused by multiple decoders.

