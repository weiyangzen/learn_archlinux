# Research: sources/multimedia/ffmpeg/libavcodec/tableprint_vlc.h

Source group: `group-023383-27e25d890391`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/libavcodec/svq1dec.c`
- **Purpose:** Full Sorenson Video 1 decoder path (header parse, intra/inter block decode, motion compensation, frame output).
- **Important symbols/config:** `SVQ1Context`, static VLC tables (`svq1_block_type`, `svq1_motion_component`, mean/multistage tables), block decode macros (`SVQ1_PROCESS_VECTOR`, `SVQ1_ADD_CODEBOOK`), `ff_svq1_decoder`.
- **Dependencies:** `get_bits`, VLC init helpers, `hpeldsp` for halfpel MC, SVQ1 tables from `svq1.h`, FFmpeg frame/buffer APIs.
- **Integration role:** Registered decoder with init/flush/close; keeps previous reference frame (`s->prev`) and handles nonref frame behavior.
- **Risks:** Complex macro-heavy arithmetic and clipping paths; unusual header byte-swapping path (`frame_code != 0x20`); legacy “buggy” mean handling; many malformed-bitstream early returns.
- **Study notes:** Trace `svq1_decode_frame` → `svq1_decode_frame_header` → per-plane block loops; compare intra vs non-intra codebook application and motion-vector predictor state resets.

### `sources/multimedia/ffmpeg/libavcodec/svq1enc.c`
- **Purpose:** SVQ1 encoder (I/P decision by GOP, block RD-ish scoring, motion estimation reuse from MPEG/H.263 helpers, bitstream output).
- **Important symbols/config:** `SVQ1EncContext`, `encode_block`, `svq1_encode_plane`, `svq1_write_header`, AVOptions (`motion-est`), `ff_svq1_encoder`.
- **Dependencies:** MPV/MpegEnc motion-estimation internals, `hpeldsp`, H.263 MV coding, SVQ1 codebooks/VLC tables, `svq1encdsp` scoring primitive.
- **Integration role:** Codec entrypoint for AVCodec encode flow; writes SVQ1 extradata ident (`write_ident`), outputs `AV_PIX_FMT_YUV410P`.
- **Risks:** Heavy coupling to legacy motion-estimation structs; many manual buffer/stride manipulations; packet-size heuristic (`put_bytes_left < 3000`) is approximate.
- **Study notes:** Follow per-MB candidate selection (`intra`, `inter`, `skip`) and bitstream reordering (`reorder_pb[6]`) to understand entropy layout.

### `sources/multimedia/ffmpeg/libavcodec/svq1enc_cb.h`
- **Purpose:** Precomputed codebook sum tables used by encoder fast scoring.
- **Important symbols/config:** `svq1_inter_codebook_sum`, `svq1_intra_codebook_sum` (`[4][16*6]`).
- **Dependencies:** Included by encoder only; paired with full codebooks from `svq1.h`.
- **Integration role:** Avoids recomputing vector sums in `encode_block`.
- **Risks:** Static data correctness is critical; mismatch with codebook ordering would silently degrade quality/rate.
- **Study notes:** Map `stage*16+i` addressing in encoder loop to these arrays.

### `sources/multimedia/ffmpeg/libavcodec/svq1encdsp.h`
- **Purpose:** Small DSP abstraction for encoder scoring (`ssd_int8_vs_int16`), with C fallback + arch overrides.
- **Important symbols/config:** `SVQ1EncDSPContext`, `ssd_int8_vs_int16_c`, `ff_svq1enc_init`.
- **Dependencies:** `config.h` arch macros; optional PPC/RISCV/X86 init stubs.
- **Integration role:** Injected into encoder context for hot inner-loop distance calculations.
- **Risks:** Integer accumulation may overflow if assumptions change; perf-sensitive.
- **Study notes:** Verify each arch impl preserves exact score semantics vs C.

### `sources/multimedia/ffmpeg/libavcodec/svq3.c`
- **Purpose:** Large SVQ3 video decoder (QuickTime-oriented), with H.264-like intra/inter tools, custom slice framing, MC, IDCT/dequant.
- **Important symbols/config:** `SVQ3Context`, `SVQ3Frame`, block decode helpers (`svq3_decode_block`, `svq3_decode_mb`), MC paths (`svq3_mc_dir*`), extradata parser (`svq3_decode_extradata`), `ff_svq3_decoder`.
- **Dependencies:** H264 DSP/pred tables, Golomb reader, half/third-pel DSP, optional zlib for watermark handling, FFmpeg draw-horiz-band path.
- **Integration role:** Maintains 3-picture refs (`cur/last/next`) and supports delayed output for non-low-delay streams.
- **Risks:** Very stateful MB/slice decoding; many boundary and prediction-cache cases; optional watermark decrypt path increases complexity; B-frame frame-num math fragile on bad streams.
- **Study notes:** Start with init/extradata assumptions (`SEQH`), then trace slice header parsing and macroblock type transitions.

### `sources/multimedia/ffmpeg/libavcodec/synth_filter.c`
- **Purpose:** Polyphase synthesis filter helpers (float/fixed, 32- and 64-subband variants) used in audio decode pipelines.
- **Important symbols/config:** `synth_filter_float(_64)`, `synth_filter_fixed(_64)`, ring-buffer offsets (`& 511` / `& 1023`), `ff_synth_filter_init`.
- **Dependencies:** `AVTX`/IMDCT callback for float paths; `DCADCTContext` and fixed-point helpers (`clip23`, `norm20/21`) for fixed paths.
- **Integration role:** Function-pointer backend, with optional arch replacement.
- **Risks:** Off-by-one/ring-wrap mistakes would produce audible artifacts; fixed-point scaling constants are precision-critical.
- **Study notes:** Compare float vs fixed loop structure; understand `synth_buf2` carry-over role between calls.

### `sources/multimedia/ffmpeg/libavcodec/synth_filter.h`
- **Purpose:** Public interface for synthesis filter function pointers and init hooks.
- **Important symbols/config:** `SynthFilterContext` with four function pointers; `ff_synth_filter_init*` prototypes.
- **Dependencies:** `libavutil/tx.h`, `dcadct.h`.
- **Integration role:** Shared contract used by decoders that need these synthesis kernels.
- **Risks:** ABI mismatch if signatures diverge across C/asm backends.
- **Study notes:** Pair with `synth_filter.c` to verify pointer initialization and expected buffer sizes.

### `sources/multimedia/ffmpeg/libavcodec/tableprint.h`
- **Purpose:** Utility macros/functions to print C arrays/tables for code generation tools.
- **Important symbols/config:** `WRITE_1D_FUNC*`, `WRITE_2D_FUNC`, `WRITE_ARRAY(_ALIGNED)`, `WRITE_2D_ARRAY`, platform `FMT` for `size_t`.
- **Dependencies:** stdio + `libavutil/common.h` for `FF_ARRAY_ELEMS`.
- **Integration role:** Build-time table emitter, not runtime codec logic.
- **Risks:** Macro-heavy output formatting; type/format mismatch can generate invalid source.
- **Study notes:** Understand generated function naming pattern (`write_<type>_array`) before using in new table generators.

### `sources/multimedia/ffmpeg/libavcodec/tableprint_vlc.h`
- **Purpose:** Specialized helpers to emit hardcoded VLC tables/types.
- **Important symbols/config:** stubbed `av_log`/alloc macros, inclusion of `vlc.c`, `write_vlc_type`, `WRITE_VLC_*` macros.
- **Dependencies:** `tableprint.h`, `vlc.h`, `libavutil/reverse.c`.
- **Integration role:** Generates static VLC initializers offline by reusing VLC construction code.
- **Risks:** Intentionally overrides memory/log symbols; easy to misuse outside generation context.
- **Study notes:** The casted pointer-offset print in `write_vlc_type` is key to reconstructing runtime table pointers.

### `sources/multimedia/ffmpeg/libavcodec/tak.c`
- **Purpose:** Shared TAK parsing/validation code used by parser/decoder.
- **Important symbols/config:** `TAKStreamInfo` parsing (`tak_parse_streaminfo`), `tak_get_nb_samples`, `ff_tak_check_crc`, `ff_tak_decode_frame_header`.
- **Dependencies:** bitreader (`BITSTREAM_READER_LE`), CRC24/CRC tables, channel layout constants.
- **Integration role:** Canonical streaminfo/header interpretation layer.
- **Risks:** Bitfield parsing strictness may reject malformed-but-playable streams; metadata flag currently treated as invalid in header decode.
- **Study notes:** Check how frame size type maps to sample counts and max constraints.

### `sources/multimedia/ffmpeg/libavcodec/tak.h`
- **Purpose:** TAK shared constants, enums, structures, and API declarations.
- **Important symbols/config:** bit-width macros, frame flags, `TAKFrameSizeType`, `TAKStreamInfo`, parser/decoder helper prototypes.
- **Dependencies:** `get_bits.h`.
- **Integration role:** Single source of protocol layout for demux/parser/decoder.
- **Risks:** Any macro drift breaks on-wire parsing everywhere.
- **Study notes:** Use this file as schema reference before reading `tak.c`/`takdec.c`.

### `sources/multimedia/ffmpeg/libavcodec/tak_parser.c`
- **Purpose:** Packet parser that detects TAK frame boundaries and duration/keyframe hints.
- **Important symbols/config:** `TAKParseContext`, `tak_parse`, sync scan (`0xFF 0xA0`), `ff_tak_decode_frame_header` + `ff_tak_check_crc`.
- **Dependencies:** `ParseContext` frame combiner helpers, TAK common parser code.
- **Integration role:** Upstream framing support when demuxer does not deliver exact frames.
- **Risks:** Sync scanning in buffered data can false-trigger on random bytes; logic around `needed`/`index` is subtle.
- **Study notes:** Track transitions of `pc->frame_start_found` and how `next` is computed.

### `sources/multimedia/ffmpeg/libavcodec/takdec.c`
- **Purpose:** Full TAK audio decoder (residual coding, LPC, per-subframe prediction, channel decorrelation, output format conversion).
- **Important symbols/config:** `TAKDecContext`, residue coding tables (`xcodes`), `decode_channel/subframe/residues`, `decorrelate`, `ff_tak_decoder`.
- **Dependencies:** TAK common header parser, `audiodsp` scalarproduct, `takdsp` decorrelation kernels, threaded frame buffers.
- **Integration role:** Produces planar PCM (`U8P/S16P/S32P`) with dynamic channel layout and sample-rate handling.
- **Risks:** High algorithmic complexity and many bounds checks; signed/unsigned arithmetic in predictor math is fragile; multichannel decorrelation mapping is error-prone.
- **Study notes:** Understand control flow for mono/stereo vs multichannel codecs separately; then inspect post-processing (LPC + sample_shift).

### `sources/multimedia/ffmpeg/libavcodec/takdsp.c`
- **Purpose:** Core channel decorrelation primitives for TAK.
- **Important symbols/config:** `decorrelate_ls/sr/sm/sf`, `ff_takdsp_init`.
- **Dependencies:** optional RISCV/X86 asm backends via `config.h`.
- **Integration role:** Called from `takdec.c` for dmode transformations.
- **Risks:** Integer rounding/overflow behavior affects bitexact decode.
- **Study notes:** Compare each mode to corresponding `takdec.c` `dmode` semantics.

### `sources/multimedia/ffmpeg/libavcodec/takdsp.h`
- **Purpose:** TAK DSP function-pointer interface.
- **Important symbols/config:** `TAKDSPContext` with 4 decorrelation callbacks; init prototypes.
- **Dependencies:** none beyond stdint.
- **Integration role:** Decouples decoder algorithm from architecture-specific acceleration.
- **Risks:** Signature mismatch across C/asm would break decoding.
- **Study notes:** Simple API file; main value is mapping to `takdec` decorrelation modes.

### `sources/multimedia/ffmpeg/libavcodec/targa.c`
- **Purpose:** TGA image decoder with palette, raw/RLE paths, orientation/interleave handling, optional horizontal flip.
- **Important symbols/config:** `TargaContext`, `targa_decode_rle`, `advance_line`, `decode_frame`, `ff_targa_decoder`.
- **Dependencies:** `bytestream2`, TGA enums from `targa.h`, FFmpeg image buffer APIs.
- **Integration role:** Decodes AV_CODEC_ID_TARGA into GRAY8/PAL8/RGB555/BGR24/BGRA.
- **Risks:** RLE decode boundary handling is delicate; mixed header/palette inconsistencies tolerated partly; interleave/orientation interactions easy to regress.
- **Study notes:** Follow header parsing constraints first, then raw vs RLE data path.

### `sources/multimedia/ffmpeg/libavcodec/targa.h`
- **Purpose:** Shared TGA constants for compression mode and orientation/interleave flags.
- **Important symbols/config:** `enum TargaCompr`, `enum TargaFlags`.
- **Dependencies:** none.
- **Integration role:** Common semantic constants for encoder/decoder.
- **Risks:** Low; mostly declarative.
- **Study notes:** Keep flag meaning handy when reading `targa.c` and `targaenc.c`.

### `sources/multimedia/ffmpeg/libavcodec/targa_y216dec.c`
- **Purpose:** Decoder for Pinnacle TARGA CineWave YUV16 (`AV_CODEC_ID_TARGA_Y216`).
- **Important symbols/config:** init sets `AV_PIX_FMT_YUV422P16`, 14-bit sample depth; frame loop expands packed words into planar Y/U/V.
- **Dependencies:** basic FFmpeg decode/buffer APIs.
- **Integration role:** Niche codec entry with direct unpacking.
- **Risks:** Assumes aligned-width packing (`FFALIGN(width,4)`); insufficient-data check is strict.
- **Study notes:** Value expansion uses `<<2 | >>14` to scale 14-bit packed words into 16-bit plane values.

### `sources/multimedia/ffmpeg/libavcodec/targaenc.c`
- **Purpose:** TGA encoder for several pixel formats with optional RLE.
- **Important symbols/config:** `TargaContext.rle` option, `targa_encode_rle`, `targa_encode_normal`, `targa_encode_frame`, footer `"TRUEVISION-XFILE."`, `ff_targa_encoder`.
- **Dependencies:** `ff_rle_encode`, image utilities, pixel format descriptors, AVOptions.
- **Integration role:** Encodes BGR24/BGRA/RGB555/GRAY8/PAL8 to TGA.
- **Risks:** RLE fallback logic must keep size bounds; palette handling and pointer arithmetic (`out += 32 * pal_bpp`) is non-obvious and sensitive.
- **Study notes:** Compare header field setup per pixel format, especially palette branch and alpha descriptor bits.

### `sources/multimedia/ffmpeg/libavcodec/tdsc.c`
- **Purpose:** Decoder for TDSC screen codec (zlib-compressed frame records with RAW/JPEG tiles + cursor overlay).
- **Important symbols/config:** `TDSCContext`, `tdsc_decode_tiles`, `tdsc_decode_jpeg_tile` (embedded MJPEG decoder), cursor loaders/painter (`tdsc_load_cursor`, `tdsc_paint_cursor`), `ff_tdsc_decoder`.
- **Dependencies:** zlib, nested MJPEG decode context, bytestream parsing, image copy helpers.
- **Integration role:** Maintains persistent reference frame and composited cursor for incremental desktop updates.
- **Risks:** Many untrusted sizes/coordinates; mixed tag parsing (`TDSF`, `DTSM`, `TDSB`) can desync; cursor format handling includes partially supported variants.
- **Study notes:** Understand two-stage pipeline: inflate packet → parse/update reference frame → copy out and paint cursor.

### `sources/multimedia/ffmpeg/libavcodec/textdec.c`
- **Purpose:** Raw text subtitle decoders (text/vplayer/stl/pjs/subviewer1) into ASS events.
- **Important symbols/config:** `TextContext` (`linebreaks`, `keep_ass_markup`, `readorder`), `text_decode_frame`, `text_flush`, codec registrations guarded by `CONFIG_*`.
- **Dependencies:** ASS helpers (`ff_ass_bprint_text_event`, `ff_ass_add_rect`, header init), `AVBPrint`, AVOptions.
- **Integration role:** Lightweight subtitle normalization layer with optional line-break conversion (`|` for some formats).
- **Risks:** Minimal; chiefly markup escaping behavior differences (`keep_ass_markup`).
- **Study notes:** `readorder` handling on flush is relevant for deterministic subtitle ordering.

### `sources/multimedia/ffmpeg/libavcodec/texturedsp.c`
- **Purpose:** CPU decompression kernels for block-compressed textures (DXT1/3/5, RGTC, YCoCg variants, etc.) to RGBA/gray targets.
- **Important symbols/config:** per-format block funcs (`dxt1_block`, `dxt5_block`, `rgtc1u_gray_block`, etc.), helpers (`extract_color`, `decompress_indices`, `premult2straight`, `ycocg2rgba`), `ff_texturedsp_init`, threaded template include.
- **Dependencies:** low-level endian helpers, math (`sqrtf`), template executor (`texturedsp_template.c`).
- **Integration role:** Shared primitive layer used by texture/video decoders needing GPU-style block formats.
- **Risks:** Bit unpacking/interpolation correctness is format-critical; premultiplied-alpha conversions can introduce rounding artifacts; many similar paths invite copy/paste bugs.
- **Study notes:** Validate each format’s alpha and channel convention (DXT2/4 premultiplied, DXT5Y YCoCg, DXN channel swap).

### `sources/multimedia/ffmpeg/libavcodec/texturedsp.h`
- **Purpose:** Public API/contexts for texture block decompress/compress and threaded execution.
- **Important symbols/config:** `TextureDSPContext`, `TextureDSPEncContext`, `TextureDSPThreadContext`, block size constants, threaded exec prototypes.
- **Dependencies:** none beyond std headers and `AVCodecContext` forward usage.
- **Integration role:** Contract between codec wrappers and format-specific block kernels.
- **Risks:** Function-pointer misuse (wrong `tex_ratio/raw_ratio` or function choice) can corrupt output.
- **Study notes:** Pair `TextureDSPThreadContext` fields with template executor flow to understand per-slice scheduling and data strides.

