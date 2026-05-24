# Research: sources/multimedia/ffmpeg/libavcodec/zlib_wrapper.h

Source group: `group-023407-ac911d46214c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/libavcodec/xan.c`
- **Purpose:** Decoder for Wing Commander III Xan video (`xan_wc3`), outputting `AV_PIX_FMT_PAL8`.
- **Important symbols/config:** `XanContext`; chunk tags `PALT`, `SHOT`, `VGA `; `xan_huffman_decode`, `xan_unpack`, run-copy/output helpers; gamma correction via `gamma_lookup` (`RUNTIME_GAMMA` disabled).
- **Dependencies:** FFmpeg bit/byte stream helpers, frame APIs, palette handling.
- **Integration role:** Parses in-band palette/control chunks, decodes frame opcodes + motion runs, updates `last_frame` for inter-frame copy.
- **Risks:** Many early `break/return` paths can yield partial decode; strict segment bounds can reject malformed-but-playable files; overlap copy path is unsupported (`avpriv_request_sample`).
- **Study notes:** Decode flow is “parse tags/palette -> split 4 data segments -> Huffman opcode stream + optional unpacked image data -> run interpreter”.

### `sources/multimedia/ffmpeg/libavcodec/xbm_parser.c`
- **Purpose:** Packet parser for XBM text images.
- **Important symbols/config:** `XBMParseContext`; `KEY` (`"\n#define"` signature), `END` (`";\n"`); `ff_combine_frame`.
- **Dependencies:** Parser core (`ParseContext`), `parser_internal.h`.
- **Integration role:** Finds frame boundaries in streaming text and emits complete XBM frame buffers.
- **Risks:** Boundary heuristics are signature-based and may be fragile with unusual formatting.
- **Study notes:** Parser sets every output as I-frame with duration 1; no codec-level validation here.

### `sources/multimedia/ffmpeg/libavcodec/xbmdec.c`
- **Purpose:** XBM decoder to `AV_PIX_FMT_MONOWHITE`.
- **Important symbols/config:** `parse_str_int` for `_width/_height`; `get_nibble` LUT for hex parsing; `ff_reverse` bit reversal.
- **Dependencies:** FFmpeg decode buffer APIs + reverse table.
- **Integration role:** Converts XBM C-text bitmap payload (`{...}` or `(...)`) into planar mono frame bytes.
- **Risks:** Text parsing is permissive and format-dependent; malformed nibble sequences hard-fail.
- **Study notes:** It scans for `'x'`/`'$'` prefixes and decodes per-byte hex, including compact forms.

### `sources/multimedia/ffmpeg/libavcodec/xbmenc.c`
- **Purpose:** XBM encoder from `AV_PIX_FMT_MONOWHITE`.
- **Important symbols/config:** `ANSI_MIN_READLINE` controls wrapping; per-nibble bit-reversal LUT for output hex.
- **Dependencies:** Packet allocation + codec encode callback API.
- **Integration role:** Emits compilable C-style XBM text (`#define ...`, `image_bits[]`).
- **Risks:** Size estimation is manual; format fixed to one symbol naming scheme (`image_*`).
- **Study notes:** Width is byte-packed and line wrapping is tuned for old ANSI readline limits.

### `sources/multimedia/ffmpeg/libavcodec/xface.c`
- **Purpose:** Shared X-Face math/tables utilities.
- **Important symbols/config:** Big integer ops (`ff_big_add/div/mul`); probability tables; large guess tables `g_*`; `ff_xface_generate_face`.
- **Dependencies:** `xface.h`, assertions.
- **Integration role:** Core primitive used by both X-Face decoder and encoder.
- **Risks:** Table-driven generation is opaque; off-by-one behavior around border logic is subtle.
- **Study notes:** `ff_xface_generate_face` applies a predictive/XOR-like reconstruction based on neighbor bit history.

### `sources/multimedia/ffmpeg/libavcodec/xface.h`
- **Purpose:** Common X-Face constants/types/API.
- **Important symbols/config:** Fixed size `48x48`; printable alphabet range (`'!'..'~'`); `XFACE_MAX_DIGITS`, `XFACE_MAX_WORDS`; `BigInt`, `ProbRange`.
- **Dependencies:** Shared by `xface*.c`.
- **Integration role:** Contract between X-Face encoder/decoder and shared utility code.
- **Risks:** Constants are tightly coupled to legacy format assumptions.
- **Study notes:** Comments explain why word counts/digit limits are dimensioned conservatively.

### `sources/multimedia/ffmpeg/libavcodec/xfacedec.c`
- **Purpose:** X-Face text decoder to mono bitmap.
- **Important symbols/config:** `pop_integer`, `pop_greys`, `decode_block` recursive octree-like decode.
- **Dependencies:** `xface.h` shared math/probability functions.
- **Integration role:** Parses printable-stream BigInt, decodes 9 sub-block trees, generates final face bitmap.
- **Risks:** Ignores invalid non-print chars (tolerant), truncates long streams, fixed-size only.
- **Study notes:** Output conversion packs 1=black/0=white into `AV_PIX_FMT_MONOWHITE`.

### `sources/multimedia/ffmpeg/libavcodec/xfaceenc.c`
- **Purpose:** X-Face encoder from mono bitmap.
- **Important symbols/config:** `all_white/all_black`, `encode_block`, `push_integer`, `ProbRangesQueue`.
- **Dependencies:** `xface.h`, BigInt helpers.
- **Integration role:** Inverse of `xfacedec`: image -> predictive transform -> probability queue -> BigInt printable string.
- **Risks:** Queue capacity is fixed (`XFACE_PIXELS*2`); strict 48x48 requirement.
- **Study notes:** Encoded payload ends with newline + NUL.

### `sources/multimedia/ffmpeg/libavcodec/xiph.c`
- **Purpose:** Utility to split packed Xiph extradata into three headers.
- **Important symbols/config:** `avpriv_split_xiph_headers`; supports Matroska-style and lavc-style packing.
- **Dependencies:** intreadwrite helpers, error codes.
- **Integration role:** Shared helper for Vorbis/Theora-like codec init paths.
- **Risks:** Returns `-1` for unknown packing (not `AVERROR_*`), so callers must handle both styles.
- **Study notes:** Includes overflow/size guards around laced lengths.

### `sources/multimedia/ffmpeg/libavcodec/xiph.h`
- **Purpose:** Public declaration for Xiph header splitting helper.
- **Important symbols/config:** API docs define semantics and parameters.
- **Dependencies:** Included where extradata demux/init parsing is needed.
- **Integration role:** Lightweight interface layer for `xiph.c`.
- **Risks:** None in header itself.
- **Study notes:** Explicitly documents “three headers” model.

### `sources/multimedia/ffmpeg/libavcodec/xl.c`
- **Purpose:** Decoder for Miro VideoXL (`AV_CODEC_ID_VIXL`) to `YUV411P`.
- **Important symbols/config:** `xl_table` differential expansion; reversed line storage; endian-swapped dword unpack.
- **Dependencies:** basic decode/frame APIs.
- **Integration role:** Legacy codec support path.
- **Risks:** Requires width multiple of 4 and sufficient packet size; limited validation beyond that.
- **Study notes:** Reconstructs Y and chroma through cumulative deltas.

### `sources/multimedia/ffmpeg/libavcodec/xma_parser.c`
- **Purpose:** XMA2 parser that computes frame duration metadata.
- **Important symbols/config:** `skip_packets`; 2048-byte packet cadence; duration from first byte * 128.
- **Dependencies:** parser framework.
- **Integration role:** Metadata parser only (no splitting/combining).
- **Risks:** Duration only updated for packet-size-aligned buffers; assumes XMA packet structure.
- **Study notes:** Always returns full input buffer unchanged.

### `sources/multimedia/ffmpeg/libavcodec/xpmdec.c`
- **Purpose:** XPM text image decoder to `AV_PIX_FMT_BGRA`.
- **Important symbols/config:** massive named-color table; `mod_strcspn` comment-aware scanning; `ascii2index`; `color_string_to_rgba`.
- **Dependencies:** string/memory utils + frame APIs.
- **Integration role:** Parses C-style XPM arrays into indexed palette mapping then raster output.
- **Risks:** Parsing logic is format-fragile (`"c "` token search); large palette table maintenance burden.
- **Study notes:** Supports hex forms `#RGB/#RGBA/#RRGGBB/#RRGGBBAA` and named colors (case-insensitive lookup).

### `sources/multimedia/ffmpeg/libavcodec/xsubdec.c`
- **Purpose:** DivX XSUB subtitle bitmap decoder.
- **Important symbols/config:** timecode parser (`[hh:mm:ss.mmm-...]`), optional alpha variant (`DXSA`), 4-color palette, custom RLE/interlaced decode.
- **Dependencies:** subtitle structs, bitstream readers.
- **Integration role:** Converts encoded subtitle packets to `AVSubtitleRect` bitmap+palette.
- **Risks:** Strict header/timecode expectations; malformed RLE/field layout errors out.
- **Study notes:** Ignores unreliable “second field offset” value by design.

### `sources/multimedia/ffmpeg/libavcodec/xsubenc.c`
- **Purpose:** XSUB subtitle encoder.
- **Important symbols/config:** `put_xsub_rle`, `xsub_encode_rle`, timestamp formatter `make_tc`, fixed 4-color assumptions.
- **Dependencies:** bytestream + put_bits utilities.
- **Integration role:** Encodes one bitmap subtitle rect into DivX XSUB packet format.
- **Risks:** Single-rect only; no palette reduction/text rendering; timestamp path uses `pts/1000` heuristic.
- **Study notes:** Writes two interlaced fields and stores first-field length in header.

### `sources/multimedia/ffmpeg/libavcodec/xvididct.c`
- **Purpose:** Xvid-compatible “Walken” IDCT implementation.
- **Important symbols/config:** row/column transforms (`idct_row`, `idct_col_*`), rounding constants, sparse-path optimization by row activity mask.
- **Dependencies:** `idctdsp`, arch-specific init hooks.
- **Integration role:** Alternative MPEG-4 IDCT profile for compatibility with Xvid outputs.
- **Risks:** Precision/rounding intentionally non-generic; behavior tied to legacy MMX/SSE error profile.
- **Study notes:** `ff_xvid_idct_init` installs C functions, then optional x86/MIPS overrides.

### `sources/multimedia/ffmpeg/libavcodec/xvididct.h`
- **Purpose:** Interface for Xvid IDCT module.
- **Important symbols/config:** function declarations for core/init + arch init.
- **Dependencies:** `idctdsp.h`.
- **Integration role:** Header boundary between codec users and IDCT implementation.
- **Risks:** None directly.
- **Study notes:** `perm_type` expectation is `FF_IDCT_PERM_NONE` in implementation.

### `sources/multimedia/ffmpeg/libavcodec/xwd.h`
- **Purpose:** Shared XWD constants.
- **Important symbols/config:** version/header/cmap sizes; pixmap format enums; visual class enums.
- **Dependencies:** used by parser/encoder/decoder.
- **Integration role:** Prevents duplicated magic numbers.
- **Risks:** None directly.
- **Study notes:** Central reference for XWD spec-ish constants.

### `sources/multimedia/ffmpeg/libavcodec/xwd_parser.c`
- **Purpose:** Stream parser for XWD frame boundaries.
- **Important symbols/config:** sliding 100-byte header buffer; `left` byte countdown after header detection.
- **Dependencies:** parser core + `xwd.h`.
- **Integration role:** Detects complete XWD image payload using header-derived `size`.
- **Risks:** Trusts parsed `header_size/ncolors/height/lsize` for total size; malformed headers can desync parsing.
- **Study notes:** Supports `PARSER_FLAG_COMPLETE_FRAMES` fast path.

### `sources/multimedia/ffmpeg/libavcodec/xwddec.c`
- **Purpose:** XWD decoder with many visual/pixel-format mappings.
- **Important symbols/config:** validates header fields; maps `(vclass,bpp,pixdepth,masks,byte-order)` to FFmpeg pixel formats.
- **Dependencies:** bytestream helpers, image size checks, `xwd.h`.
- **Integration role:** Core XWD ingest path from serialized dump to frame buffers (+palette for PAL8).
- **Risks:** Unsupported feature exits (`xoffset`, non-Z pixmap, unknown mask combos); strict checks may reject edge files.
- **Study notes:** Separates logical row size (`rsize`) from file row stride (`lsize`) and skips padding.

### `sources/multimedia/ffmpeg/libavcodec/xwdenc.c`
- **Purpose:** XWD encoder for multiple pixel formats.
- **Important symbols/config:** builds XWD header fields, mask selections, endian flags, optional colormap emission.
- **Dependencies:** pixdesc utilities, palette helpers, `xwd.h`.
- **Integration role:** Inverse of decoder; serializes raw frame + colormap into XWD dump format.
- **Risks:** Unsupported pixel formats hard-fail; writes fixed window name `lavcxwdenc`.
- **Study notes:** Uses systematic palette generation when source is not PAL8.

### `sources/multimedia/ffmpeg/libavcodec/xxan.c`
- **Purpose:** Wing Commander IV Xan (`xan_wc4`) decoder to `YUV420P`.
- **Important symbols/config:** `xan_unpack_luma`, `xan_unpack` LZ-like block unpack, `xan_decode_chroma`, frame types 0/1.
- **Dependencies:** bytestream + frame APIs.
- **Integration role:** Handles WC4-specific luma/chroma coding and differential reconstruction.
- **Risks:** Complex offset/table logic; malformed chroma/correction offsets frequently invalidate packet.
- **Study notes:** Maintains internal luma state buffer and persistent picture for frame reuse.

### `sources/multimedia/ffmpeg/libavcodec/y41pdec.c`
- **Purpose:** Decoder for raw packed `y41p` to planar `YUV411P`.
- **Important symbols/config:** bottom-up scanline traversal; 12-byte groups for 8 luma samples + 2 U + 2 V.
- **Dependencies:** basic decode/frame APIs.
- **Integration role:** Raw format unpacker.
- **Risks:** Warns (not errors) when width not divisible by 8; strict minimum input-size check.
- **Study notes:** Decodes from last row to first.

### `sources/multimedia/ffmpeg/libavcodec/y41penc.c`
- **Purpose:** Encoder for planar `YUV411P` to packed `y41p`.
- **Important symbols/config:** hard requirement width % 8 == 0; bitrate guessed from raw geometry.
- **Dependencies:** encode buffer APIs.
- **Integration role:** Raw format packer, inverse of decoder ordering.
- **Risks:** Fails init on invalid width; assumes valid planar layout.
- **Study notes:** Also writes rows bottom-up to match format convention.

### `sources/multimedia/ffmpeg/libavcodec/ylc.c`
- **Purpose:** Decoder for YUY2 Lossless Codec (`ylc`).
- **Important symbols/config:** builds 4 VLC tables from unary-coded histograms; symbolic tables (`table_y1/u/y2/v`); predictive reconstruction pass.
- **Dependencies:** VLC infrastructure, bswap DSP, thread-capable buffer API.
- **Integration role:** Two-stage decode: entropy decode residual-like symbols, then spatial predictor reconstruction into `YUYV422`.
- **Risks:** Bitstream complexity + dynamic VLC build increases corruption sensitivity; many invalid-data exits.
- **Study notes:** Uses frame threads capability and endian-swaps packed bitstream chunks before bit reading.

### `sources/multimedia/ffmpeg/libavcodec/yop.c`
- **Purpose:** Decoder for Psygnosis YOP (PAL8 video).
- **Important symbols/config:** `paint_lut` for 2x2 paint patterns; `motion_vector` for block copy; nibble-stream control.
- **Dependencies:** palette/frame APIs.
- **Integration role:** Updates per-frame palette subset, then decodes 2x2 macroblocks by paint-or-copy semantics.
- **Risks:** Motion copy can reference before frame start (guarded); strict packet-size/nibble consumption checks.
- **Study notes:** Uses extradata (`num_pal_colors`, `first_color[]`) to place palette updates differently on odd/even frames.

### `sources/multimedia/ffmpeg/libavcodec/yuv4dec.c`
- **Purpose:** Decoder for libquicktime `yuv4` packed 4:2:0 into `YUV420P`.
- **Important symbols/config:** per-2x2 macro read order: U, V, then 4 Y; U/V xor with `0x80`.
- **Dependencies:** decode/frame APIs.
- **Integration role:** Simple raw unpacker.
- **Risks:** Size check is coarse but required; assumes data layout exactly matches expected packing.
- **Study notes:** Handles odd dimensions via `(w+1)/2`, `(h+1)/2` loops.

### `sources/multimedia/ffmpeg/libavcodec/yuv4enc.c`
- **Purpose:** Encoder for `yuv4` packed 4:2:0 from `YUV420P`.
- **Important symbols/config:** writes U/V xor `0x80`; last odd row duplicates luma row pairing.
- **Dependencies:** encode buffer APIs.
- **Integration role:** Inverse packer for decoder counterpart.
- **Risks:** Assumes source planes valid for odd sizes; no advanced validation.
- **Study notes:** Packet size formula mirrors decoder expectation.

### `sources/multimedia/ffmpeg/libavcodec/zerocodec.c`
- **Purpose:** Decoder for ZeroCodec lossless video (zlib + simple interframe zero-delta).
- **Important symbols/config:** `previous_frame`; `FFZStream`; keyframe vs P-frame handling with conditional delta restore.
- **Dependencies:** `zlib_wrapper`, frame APIs.
- **Integration role:** Decompress each row then for P-frames replace zero bytes with previous-frame bytes.
- **Risks:** Requires reference frame for non-key packets; inflate failures are fatal.
- **Study notes:** Pixel format fixed to `UYVY422`; has flush hook to clear reference state.

### `sources/multimedia/ffmpeg/libavcodec/zlib_wrapper.c`
- **Purpose:** Safe FFmpeg wrappers for zlib init/end.
- **Important symbols/config:** custom alloc/free hooks (`av_malloc_array`, `av_free`); `ff_inflate_init/end`, `ff_deflate_init/end`.
- **Dependencies:** zlib + FFmpeg logging/error utils.
- **Integration role:** Centralizes zlib lifecycle and consistent error logging.
- **Risks:** Conditional compilation (`CONFIG_*_WRAPPER`) can omit functions depending on build.
- **Study notes:** Maintains `inited` flag to make end-calls idempotent/safe.

### `sources/multimedia/ffmpeg/libavcodec/zlib_wrapper.h`
- **Purpose:** Declares zlib wrapper API and `FFZStream`.
- **Important symbols/config:** `FFZStream { z_stream, inited }`; documented init/end semantics.
- **Dependencies:** zlib headers.
- **Integration role:** Used by codecs like `zerocodec`, `zmbv`, `zmbvenc`.
- **Risks:** Caller must zero/init struct correctly if bypassing wrappers.
- **Study notes:** API intentionally mirrors zlib lifecycle with FFmpeg error codes.

### `sources/multimedia/ffmpeg/libavcodec/zmbv.c`
- **Purpose:** Decoder for Zip Motion Blocks Video.
- **Important symbols/config:** keyframe/delta flags, format enum (8/15/16/32bpp etc), per-format `decode_xor_*`, zlib/uncompressed paths.
- **Dependencies:** `zlib_wrapper`, image/frame APIs.
- **Integration role:** Decodes keyframes as raw images; P-frames via motion vectors + XOR residuals + optional palette deltas.
- **Risks:** Format/version restrictions; strict decompressed-size checks; many unsupported-mode exits (`PATCHWELCOME`).
- **Study notes:** Maintains `cur/prev` raw frame buffers and swaps each frame.

### `sources/multimedia/ffmpeg/libavcodec/zmbvenc.c`
- **Purpose:** Encoder for ZMBV.
- **Important symbols/config:** fixed block size `16`; motion search range; entropy-like block score table; keyframe interval; zlib deflate.
- **Dependencies:** `zlib_wrapper`, packet APIs.
- **Integration role:** Produces key/delta frames with block motion vectors and XOR payload, then zlib-compresses.
- **Risks:** ME is simple heuristic; compression-size assumptions depend on conservative zlib bounds.
- **Study notes:** Supports PAL8/RGB555/RGB565/(optional BGR24)/BGR0 and emits matching format code in keyframe header.

