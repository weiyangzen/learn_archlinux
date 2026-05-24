# Research: sources/multimedia/ffmpeg/libavcodec/mpegvideo_unquantize.c

Source group: `group-023362-f841221672c1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/libavcodec/mpegvideo_parser.c`
- **Purpose:** Packet/frame parser for MPEG-1/2 video; finds frame boundaries and extracts lightweight header metadata before full decode.
- **Important symbols/config:** `MpvParseContext`, `mpeg1_find_frame_end()`, `mpegvideo_extract_headers()`, `mpegvideo_parse()`, parser registration `ff_mpegvideo_parser`.
- **Dependencies:** Uses parser core (`ParseContext`, `ff_combine_frame`), start-code scanning (`avpriv_find_start_code`), MPEG-1/2 constants/tables (`mpeg12.h`, `ff_mpeg12_frame_rate_tab`), timestamp fetch (`ff_fetch_timestamp`).
- **Integration role:** Feeds demuxed chunks into full-frame parser output and populates `AVCodecParserContext`/`AVCodecContext` fields (type, size, framerate, format, repeat/field info).
- **Risks/study notes:** Start-code state machine is subtle; partial/corrupt streams can desync `frame_start_found`. Header parsing intentionally stops at slice start for speed, so metadata is best-effort.

### `sources/multimedia/ffmpeg/libavcodec/mpegvideo_unquantize.c`
- **Purpose:** Scalar C implementations of inverse quantization for MPEG-1, MPEG-2, and H.263 style blocks.
- **Important symbols/config:** `ff_init_scantable()`, `dct_unquantize_*` variants, `ff_mpv_unquantize_init()`, `ff_mpeg2_non_linear_qscale`.
- **Dependencies:** `MPVContext` fields (`q_scale_type`, matrices, DC scales, scan tables), architecture-specific init hooks (x86/ARM/NEON/etc.).
- **Integration role:** Provides function pointers in `MPVUnquantDSPContext`; decoder/encoder paths call selected implementation per codec/profile/bitexact mode.
- **Risks/study notes:** Bitexact paths toggle mismatch/parity behavior (`block[63] ^= sum&1`); sign/rounding differences are compatibility-critical.

### `sources/multimedia/ffmpeg/libavcodec/mpegvideo_unquantize.h`
- **Purpose:** API contract for unquantization DSP context and init functions.
- **Important symbols/config:** `MPVUnquantDSPContext` function-pointer table; `ff_mpv_unquantize_init(...)` and per-arch initializers.
- **Dependencies:** `config.h` arch macros; forward decl `MpegEncContext`.
- **Integration role:** Shared header between generic and optimized unquantize backends.
- **Risks/study notes:** MIPS macro special-case (`q_scale_type` arg) is ABI-sensitive; call sites must match macro-expanded signature.

### `sources/multimedia/ffmpeg/libavcodec/mpegvideodata.c`
- **Purpose:** Static MPEG video tables for quantization and scan orders.
- **Important symbols/config:** `ff_default_chroma_qscale_table`, `ff_mpeg2_non_linear_qscale`, `ff_mpeg12_dc_scale_table`, alternate scan arrays.
- **Dependencies:** Consumed by decode/encode headers and unquantize logic.
- **Integration role:** Central constants for qscale mapping and block traversal behavior.
- **Risks/study notes:** Table values are spec-derived; accidental edits cause broad bitstream drift.

### `sources/multimedia/ffmpeg/libavcodec/mpegvideodata.h`
- **Purpose:** Declarations for MPEG data tables with hidden visibility control.
- **Important symbols/config:** externs for scan/DC/qscale tables; `ff_mpeg1_dc_scale_table` alias.
- **Dependencies:** `attributes_internal.h` visibility macros.
- **Integration role:** Include point for MPEG-family modules needing static tables.
- **Risks/study notes:** Visibility push/pop matters for symbol export discipline in shared builds.

### `sources/multimedia/ffmpeg/libavcodec/mpegvideodec.h`
- **Purpose:** Public internal decoder-side API for MPEGvideo core.
- **Important symbols/config:** init/start/end/flush APIs, `mpeg_get_qscale()`, `check_marker()`, qscale type constants.
- **Dependencies:** `GetBitContext`, MPEG picture/context types, `ff_mpeg2_non_linear_qscale`.
- **Integration role:** Used by MPEG-like decoders to share lifecycle and helper primitives.
- **Risks/study notes:** `mpeg_get_qscale()` behavior depends on `q_scale_type`; mismatch gives wrong quantization strength across frame.

### `sources/multimedia/ffmpeg/libavcodec/mpegvideoenc.h`
- **Purpose:** Large shared encoder core definitions for MPEGvideo-based encoders.
- **Important symbols/config:** `MPVEncContext`, `MPVMainEncContext`, MB-type flags, common AVOption macro blocks, utility inlines.
- **Dependencies:** FDCT/ME/ratecontrol DSP contexts, `MpegEncContext`, `PutBitContext`, `RateControlContext`.
- **Integration role:** Backbone state and option plumbing for MPEG-1/2/4, H.263-family encoders.
- **Risks/study notes:** Struct is densely coupled; field changes affect many modules and threading assumptions (`slice_to_mainenc` path).

### `sources/multimedia/ffmpeg/libavcodec/mpegvideoencdsp.c`
- **Purpose:** Generic encoder DSP helpers (denoise, basis try/add, pixel metrics, edge drawing, shrinkers).
- **Important symbols/config:** `denoise_dct_c`, `try_8x8basis_c`, `pix_sum_c`, `pix_norm1_c`, `draw_edges_8_c`, `shrink22/44/88`, `ff_mpegvideoencdsp_init`.
- **Dependencies:** `ff_square_tab`, `av_image_copy_plane`, arch-specific init overrides.
- **Integration role:** Supplies default function pointers; hot loops may be replaced by SIMD backends.
- **Risks/study notes:** Pointer arithmetic and stride math are correctness-critical; edge drawing assumes specific padding semantics.

### `sources/multimedia/ffmpeg/libavcodec/mpegvideoencdsp.h`
- **Purpose:** Interface for encoder DSP function table and constants.
- **Important symbols/config:** `MpegvideoEncDSPContext`, `BASIS_SHIFT`, `RECON_SHIFT`, edge flags.
- **Dependencies:** `AVCodecContext` for init routing.
- **Integration role:** Shared contract between generic C and per-arch optimized implementations.
- **Risks/study notes:** Function signatures include `ptrdiff_t` strides; mismatched types in arch code can break on 64-bit.

### `sources/multimedia/ffmpeg/libavcodec/mpl2dec.c`
- **Purpose:** MPL2 subtitle decoder converting line markup to ASS.
- **Important symbols/config:** `mpl2_event_to_ass()`, style markers (`/`, `\`, `_`), line separator `|`, codec `ff_mpl2_decoder`.
- **Dependencies:** ASS utility layer (`ff_ass_add_rect`, default header/flush), `AVBPrint`.
- **Integration role:** Produces ASS subtitle rectangles for subtitle rendering pipeline.
- **Risks/study notes:** Styling reset behavior is simplistic (per segment); malformed lines are mostly passed through.

### `sources/multimedia/ffmpeg/libavcodec/mqc.c`
- **Purpose:** MQ arithmetic coder shared data and context initialization.
- **Important symbols/config:** state tables `ff_mqc_qe`, `ff_mqc_nlps`, `ff_mqc_nmps`; `ff_mqc_init_contexts()`.
- **Dependencies:** `mqc.h` state layout/constants.
- **Integration role:** Common backbone for MQ encoder/decoder (e.g., JPEG2000-style coding contexts).
- **Risks/study notes:** Table integrity is fundamental; incorrect state transitions corrupt entropy decoding globally.

### `sources/multimedia/ffmpeg/libavcodec/mqc.h`
- **Purpose:** MQ coder API and state struct for both encode/decode.
- **Important symbols/config:** `MqcState`, context IDs (`MQC_CX_UNI`, `MQC_CX_RL`), init/encode/decode/flush declarations.
- **Dependencies:** Used by `mqc.c`, `mqcdec.c`, `mqcenc.c`.
- **Integration role:** Stable interface for modules requiring MQ arithmetic coding.
- **Risks/study notes:** `raw` mode bypass path changes decode semantics; callers must initialize with matching mode/reset.

### `sources/multimedia/ffmpeg/libavcodec/mqcdec.c`
- **Purpose:** MQ decoder implementation.
- **Important symbols/config:** `bytein()`, `exchange()`, `ff_mqc_initdec()`, bypass mode `mqc_decode_bypass()`, `ff_mqc_decode()`.
- **Dependencies:** Shared state tables from `mqc.c`.
- **Integration role:** Decodes arithmetic-coded bits from coded bitplanes/streams.
- **Risks/study notes:** Renormalization and marker-byte handling are fragile and spec-tied; off-by-one in `c/a/ct` logic breaks full stream decode.

### `sources/multimedia/ffmpeg/libavcodec/mqcenc.c`
- **Purpose:** MQ encoder implementation.
- **Important symbols/config:** `byteout()`, `renorme()`, `setbits()`, `ff_mqc_initenc()`, `ff_mqc_encode()`, `ff_mqc_flush_to()`.
- **Dependencies:** Shared MQ tables/state model.
- **Integration role:** Produces compressed MQ bitstream with proper carry/byte-stuffing behavior.
- **Risks/study notes:** Flush/carry propagation is subtle; `ff_mqc_flush_to()` copies state to avoid mutating live coder, which is easy to misuse if misunderstood.

### `sources/multimedia/ffmpeg/libavcodec/mscc.c`
- **Purpose:** Decoder for Mandsoft Screen Capture (`mscc`) and Screen Recorder Gold (`srgc`) codecs.
- **Important symbols/config:** `MSCCContext`, zlib inflate path, custom RLE `rle_uncompress()`, palette handling, two codec registrations.
- **Dependencies:** `zlib_wrapper`, `bytestream2`, side-data palette API, `ff_get_buffer`.
- **Integration role:** Converts compressed screen-capture packets into RGB/PAL frames.
- **Risks/study notes:** Multiple compression layers (zlib + RLE) with cursor moves; malformed streams can trigger bounds failures, so checks in copy/run paths are critical.

### `sources/multimedia/ffmpeg/libavcodec/msgsmdec.c`
- **Purpose:** Microsoft GSM 06.10 block decoder wrapper.
- **Important symbols/config:** `ff_msgsm_decode_block()`, LE bitreader mode (`BITSTREAM_READER_LE`), two-frame decode per MS block.
- **Dependencies:** `gsmdec_template.c`/`gsm_decode_block`, constants like `GSM_MS_BLOCK_SIZE`, `GSM_FRAME_SIZE`.
- **Integration role:** Bridges MS packed layout to generic GSM decoder core.
- **Risks/study notes:** Assumes exact block size and ordering; bitstream endian setting is essential.

### `sources/multimedia/ffmpeg/libavcodec/msgsmdec.h`
- **Purpose:** Header declaration for MS GSM block decode helper.
- **Important symbols/config:** `ff_msgsm_decode_block(...)`.
- **Dependencies:** `AVCodecContext`.
- **Integration role:** Shared API for decoder modules that consume MS-GSM payloads.
- **Risks/study notes:** Minimal wrapper; correctness mostly inherited from template decoder.

### `sources/multimedia/ffmpeg/libavcodec/msmpeg4.c`
- **Purpose:** Shared MSMPEG4/WMV1/WMV2 backend helpers for both encode/decode.
- **Important symbols/config:** static init (`msmpeg4_common_init_static`), `ff_msmpeg4_common_init`, coded block/DC predictors (`ff_msmpeg4_coded_block_pred`, `ff_msmpeg4_pred_dc`), WMV scan/DC-table setup.
- **Dependencies:** MSMPEG4/WMV data tables, RL init, thread-once init, optional WMV2 DSP init.
- **Integration role:** Centralizes version-specific prediction/scantable setup used by both decoder and encoder backends.
- **Risks/study notes:** Predictor behavior varies by version and flags (`inter_intra_pred`, `h263_aic_dir`); tiny condition differences affect bitstream compatibility.

### `sources/multimedia/ffmpeg/libavcodec/msmpeg4.h`
- **Purpose:** Public internal declarations/constants for MSMPEG4 backend helpers.
- **Important symbols/config:** bitrate thresholds `II_BITRATE`, `MBAC_BITRATE`, `DC_MAX`, predictor/init function prototypes.
- **Dependencies:** `mpegvideo.h`.
- **Integration role:** Shared include for MSMPEG4 encoder/decoder modules.
- **Risks/study notes:** Constants gate feature behavior (e.g., per-MB RL, inter-intra prediction); tuning affects compatibility/quality tradeoffs.

### `sources/multimedia/ffmpeg/libavcodec/msmpeg4_vc1_data.c`
- **Purpose:** Large static VLC/scantable data and one-time VLC table initialization shared by MSMPEG4 and VC-1 pieces.
- **Important symbols/config:** `ff_msmp4_mb_i_vlc`, `ff_msmp4_dc_vlc`, `ff_msmp4_vc1_vlcs_init_once()`, huge `ff_msmp4_dc_tables`, `ff_wmv1_scantable`.
- **Dependencies:** VLC builder helpers, thread-once infra.
- **Integration role:** Provides canonical VLC decode tables used by msmpeg4 decode/encode paths.
- **Risks/study notes:** Table-heavy file; corruption or mismatched dimensions in static builders can silently poison decoding.

### `sources/multimedia/ffmpeg/libavcodec/msmpeg4_vc1_data.h`
- **Purpose:** Declarations for MSMPEG4/VC-1 shared VLC and scan tables.
- **Important symbols/config:** `MSMP4_MB_INTRA_VLC_BITS`, `MSMP4_DC_VLC_BITS`, `WMV1_SCANTABLE_COUNT`, exported table externs.
- **Dependencies:** `vlc.h`, visibility macros.
- **Integration role:** Interface layer for modules consuming prebuilt VLC assets.
- **Risks/study notes:** Bit-width macros must stay synchronized with table generation code.

### `sources/multimedia/ffmpeg/libavcodec/msmpeg4data.c`
- **Purpose:** Massive MSMPEG4 data repository: RL tables, MV VLC symbols/lengths, DC scale tables, inter/intra tables.
- **Important symbols/config:** `ff_rl_table`, `ff_v2_dc_*`, `ff_msmp4_mv_table{0,1}` + `_lens`, WMV1/old FF DC scales, `ff_wmv2_inter_table`.
- **Dependencies:** `h263data`, `mpeg4videodata`, RL framework.
- **Integration role:** Data source for both msmpeg4 decoder and encoder table initialization/bit coding.
- **Risks/study notes:** Extremely sensitive static data; values encode format compatibility and compression behavior.

### `sources/multimedia/ffmpeg/libavcodec/msmpeg4data.h`
- **Purpose:** Header for MSMPEG4 table exports and related constants.
- **Important symbols/config:** `NB_RL_TABLES`, `MSMPEG4_MV_TABLES_NB_ELEMS`, `WMV2_INTER_CBP_TABLE_COUNT`, extern declarations.
- **Dependencies:** `rl.h`, visibility macros.
- **Integration role:** Single include point for msmpeg4 data consumers.
- **Risks/study notes:** Comment notes MV packing form; consumers must decode `(mvx,mvy)` encoding consistently.

### `sources/multimedia/ffmpeg/libavcodec/msmpeg4dec.c`
- **Purpose:** Main decoder backend for MSMPEG4v1/v2/v3 and WMV1.
- **Important symbols/config:** MB decoders (`msmpeg4v12_decode_mb`, `msmpeg4v34_decode_mb`), header parser, motion/DC/block decode functions, static VLC init, codec registrations.
- **Dependencies:** H.263 core decode path, msmpeg4 data/VLC tables, thread-once init, `ff_msmpeg4_common_init`.
- **Integration role:** Implements format-specific entropy/header/MB parsing on top of shared MPEG/H.263 reconstruction core.
- **Risks/study notes:** Many version branches and escape modes (`esc1/2/3`) with strict bit-level behavior; error handling paths intentionally tolerate some corruption depending on `err_recognition`.

### `sources/multimedia/ffmpeg/libavcodec/msmpeg4dec.h`
- **Purpose:** Decoder context/type declarations for msmpeg4 decode backend.
- **Important symbols/config:** `MSMP4DecContext` fields (bitrate, table indices, skip flags, esc lengths), VLC bit-size macros, decode API prototypes.
- **Dependencies:** `H263DecContext`, `MpegEncContext` relationships.
- **Integration role:** Shared state contract between msmpeg4 decode units.
- **Risks/study notes:** `mpv_to_msmpeg4()` relies on no slice threading; threading model changes would require context layout redesign.

### `sources/multimedia/ffmpeg/libavcodec/msmpeg4enc.c`
- **Purpose:** Encoder backend for MSMPEG4v2/v3 and WMV1.
- **Important symbols/config:** MV lookup table build (`init_mv_table`), adaptive RL table selection (`find_best_tables`), header/MB/block/motion writers, static init, codec registrations.
- **Dependencies:** `MPVEncContext` core, msmpeg4 data tables, RL utilities, thread-once init.
- **Integration role:** Emits msmpeg4-family compliant bitstreams using shared ratecontrol and macroblock analysis from MPEGvideo core.
- **Risks/study notes:** Bitstream compatibility depends on exact escape coding and table choice logic; `find_best_tables` heuristics trade compression vs compatibility constraints.

### `sources/multimedia/ffmpeg/libavcodec/msmpeg4enc.h`
- **Purpose:** Encoder context declarations and function prototypes for msmpeg4 encoding backend.
- **Important symbols/config:** `MSMPEG4EncContext` with table indices and `ac_stats` histogram; helper prototypes for motion/block/header pieces.
- **Dependencies:** `mpegvideoenc.h`, `rl.h`, `put_bits.h`.
- **Integration role:** Interface between generic encoder core and msmpeg4-specific writers.
- **Risks/study notes:** Context cast helper assumes threading/layout constraints analogous to decoder side.

### `sources/multimedia/ffmpeg/libavcodec/msp2dec.c`
- **Purpose:** Decoder for Microsoft Paint (MSP) v2 images.
- **Important symbols/config:** Per-line packet index table decode, literal/RLE line payload handling, output `AV_PIX_FMT_MONOBLACK`.
- **Dependencies:** `bytestream2`, frame buffer allocation helpers.
- **Integration role:** Converts MSP2 packetized monochrome bitmap data into frame output.
- **Risks/study notes:** Row packet sizes can be inconsistent; code clamps and warns but may still output partially corrupt rows.

### `sources/multimedia/ffmpeg/libavcodec/msrle.c`
- **Purpose:** Microsoft RLE video decoder (1/4/8/24 bpp variants).
- **Important symbols/config:** `MsrleContext`, init chooses pixel format, optional uncompressed fallback path, calls shared `ff_msrle_decode()`, palette/extradata support.
- **Dependencies:** `msrledec.h`, palette helpers, frame buffer APIs.
- **Integration role:** Legacy AVI-style RLE decode path producing PAL8/BGR/monochrome frames.
- **Risks/study notes:** Uncompressed detection is heuristic (`height*stride == packet size`); wrong detection can misinterpret payload format.

