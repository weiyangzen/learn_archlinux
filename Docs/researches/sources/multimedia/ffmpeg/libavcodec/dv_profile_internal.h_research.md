# Research: sources/multimedia/ffmpeg/libavcodec/dv_profile_internal.h

Source group: `group-023326-05323861c599`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/libavcodec/dv.c`
- **Purpose:** Builds DV per-profile dynamic mapping tables from DIF slots to macroblock coordinates and byte offsets.
- **Important symbols/config:** `dv_calc_mb_coordinates()` (profile/format-specific coordinate packing), `ff_dv_init_dynamic_tables()` (fills `DVwork_chunk[]`), profile gates `DV_PROFILE_IS_1080i50` / `DV_PROFILE_IS_720p50`.
- **Dependencies:** `dv_internal.h` (`DVwork_chunk`), `dv_profile.h` (`AVDVProfile`), pixel format enums.
- **Integration role:** Shared by DV encoder/decoder startup to precompute work scheduling and macroblock placement.
- **Risks:** Heavy magic constants/table math; easy to break layout for specific modes (720/960/1280/1440) with subtle off-by-one errors.
- **Study notes:** Trace one profile end-to-end (e.g., 1080i50) and verify `buf_offset`/`mb_coordinates` against DIF layout docs.

### `sources/multimedia/ffmpeg/libavcodec/dv.h`
- **Purpose:** Public DV constants/macros for section IDs, pack IDs, profile predicates, and timing/frame limits.
- **Important symbols/config:** `DVSectionType`, `DVPackType`, `DV_PROFILE_IS_*`, `DV_MAX_FRAME_SIZE`, `DV_TIMESCALE_*`, `DV_MAX_BPM`.
- **Dependencies:** Used by DV encode/decode/profile code.
- **Integration role:** Central protocol definitions ensuring pack/section values stay consistent across modules.
- **Risks:** Predicate macros depend on exact `video_stype`/`dsf`; wrong values silently misroute logic.

### `sources/multimedia/ffmpeg/libavcodec/dv_internal.h`
- **Purpose:** Internal DV shared structures/helpers.
- **Important symbols/config:** `DVwork_chunk`, `ff_dv_init_dynamic_tables()`, `dv_work_pool_size()`, `dv_calculate_mb_xy()`.
- **Dependencies:** `dv.h`, `dv_profile.h`.
- **Integration role:** Bridges table generation and threaded slice workers in `dvdec.c`/`dvenc.c`.
- **Risks:** 720p half-frame Y adjustment in `dv_calculate_mb_xy()` is format-specific and fragile.

### `sources/multimedia/ffmpeg/libavcodec/dv_profile.c`
- **Purpose:** Defines DV profile database and profile selection routines.
- **Important symbols/config:** `dv_profiles[]` (all supported variants), audio shuffle tables, `ff_dv_frame_profile()`, `av_dv_codec_profile2()`, bug-compat hacks for malformed legacy files.
- **Dependencies:** `libavutil` logging/pixdesc/rational helpers, `AVCodecContext`.
- **Integration role:** Single source of truth for format parameters consumed by DV encoder/decoder/audio handling.
- **Risks:** Heuristic fallbacks (`QuickTime 3`, PAL/dsf mismatches) can mis-detect edge cases; order of profile matching matters.
- **Study notes:** Map each `video_stype` + `dsf` pair to frame dimensions/pixfmt and confirm downstream assumptions.

### `sources/multimedia/ffmpeg/libavcodec/dv_profile.h`
- **Purpose:** Public API/type definitions for DV profiles.
- **Important symbols/config:** `AVDVProfile` fields (frame, geometry, SAR, audio shuffle/min samples), `DV_PROFILE_BYTES`, API functions `av_dv_frame_profile`, `av_dv_codec_profile(2)`.
- **Dependencies:** pixel format and rational types.
- **Integration role:** Contract between core DV internals and callers selecting/inspecting profiles.
- **Risks:** Struct field semantics are dense; misuse (e.g., `time_base` vs frame rate) causes subtle timing errors.

### `sources/multimedia/ffmpeg/libavcodec/dv_profile_internal.h`
- **Purpose:** Internal DV profile helpers not intended as full public API.
- **Important symbols/config:** `ff_dv_print_profiles()`, `ff_dv_frame_profile()` with optional `AVCodecContext`.
- **Dependencies:** `avcodec.h`, `dv_profile.h`.
- **Integration role:** Internal logging/selection path for codec init/packet parsing.

### `sources/multimedia/ffmpeg/libavcodec/dv_tablegen.c`
- **Purpose:** Offline generator for hardcoded DV VLC lookup table source.
- **Important symbols/config:** calls `dv_vlc_map_tableinit()`, emits `dv_vlc_map` C initializer via `tableprint`.
- **Dependencies:** `dv_tablegen.h`, `tableprint.h`.
- **Integration role:** Build-time utility to freeze runtime-generated tables into static headers.
- **Risks:** Generator/header drift if constants in `dvdata` change but generated table isn’t refreshed.

### `sources/multimedia/ffmpeg/libavcodec/dv_tablegen.h`
- **Purpose:** Defines DV VLC map shape and runtime/static initialization logic.
- **Important symbols/config:** `DV_VLC_MAP_RUN_SIZE`, `DV_VLC_MAP_LEV_SIZE`, `dv_vlc_pair`, `dv_vlc_map_tableinit()`, `CONFIG_SMALL` / `CONFIG_HARDCODED_TABLES` branches.
- **Dependencies:** `dvdata.h` VLC arrays.
- **Integration role:** Encoder fast path (`dvenc.c`) run/level→VLC mapping backend.
- **Risks:** Signed-level indexing trick (`(-j)&0x1ff`) and small/full table variants are easy to regress.

### `sources/multimedia/ffmpeg/libavcodec/dvaudio.h`
- **Purpose:** Tiny helper for DV audio sample count extraction from frame header bytes.
- **Important symbols/config:** `dv_get_audio_sample_count(buffer, dsf)`.
- **Dependencies:** none beyond stdint.
- **Integration role:** Used by parser and decoder to set accurate per-packet duration/nb_samples.
- **Risks:** Relies on fixed byte offsets and coded mode bits; invalid headers can produce wrong durations.

### `sources/multimedia/ffmpeg/libavcodec/dvaudio_parser.c`
- **Purpose:** Lightweight parser for Ulead DV audio packets to compute duration.
- **Important symbols/config:** `dvaudio_parse()` sets `s1->duration` from `buf+244`; parser returns packet unchanged.
- **Dependencies:** `dvaudio.h`, parser framework.
- **Integration role:** Timestamp/duration correction stage before decode.
- **Risks:** No validation beyond size check; assumes specific packet layout.

### `sources/multimedia/ffmpeg/libavcodec/dvaudiodec.c`
- **Purpose:** Decodes Ulead DV audio into interleaved stereo `S16`.
- **Important symbols/config:** `DVAudioContext` (`block_size`, `is_12bit`, `shuffle[]`), `decode_init()`, `dv_audio_12to16()`, `decode_frame()`.
- **Dependencies:** channel layout utils, endian helpers, `dvaudio.h`.
- **Integration role:** Standalone audio decoder with PAL/NTSC and 12/16-bit handling.
- **Risks:** Shuffle math and 12-bit companding are correctness-critical; block size detection via codec tag/block_align can reject unusual containers.

### `sources/multimedia/ffmpeg/libavcodec/dvbsub_parser.c`
- **Purpose:** Packet reassembler/parser for DVB subtitles across transport packet boundaries.
- **Important symbols/config:** `DVBSubParseContext` ring-like buffer, sync checks (`0x20 0x00`), segment scan (`0x0f` ... `0xff` terminator).
- **Dependencies:** parser framework, big-endian reads.
- **Integration role:** Feeds complete DVB subtitle payloads to subtitle decoder.
- **Risks:** Fixed `PARSE_BUF_SIZE`; malformed streams can cause frequent resets/discards.

### `sources/multimedia/ffmpeg/libavcodec/dvbsubdec.c`
- **Purpose:** Full DVB subtitle decoder: parses segments, manages state objects/regions/CLUTs, outputs bitmap subtitle rects.
- **Important symbols/config:** segment parsers (`page/region/clut/object/displaydef/end`), RLE readers (`2/4/8-bit`), `save_subtitle_set()`, options `compute_edt`, `compute_clut`, `dvb_substream`.
- **Dependencies:** bytestream/get_bits, colorspace conversion, threading init, subtitle API.
- **Integration role:** Core DVB subtitle decode pipeline with stateful composition across packets.
- **Risks:** Complex mutable linked structures and many bounds checks; high risk of memory/state bugs on malformed streams.
- **Study notes:** Follow state lifecycle: init → parse page/region/object updates → emit on display end or PTS logic.

### `sources/multimedia/ffmpeg/libavcodec/dvbsubenc.c`
- **Purpose:** DVB subtitle encoder from bitmap subtitle rectangles.
- **Important symbols/config:** RLE encoders `dvb_encode_rle2/4/8`, `dvbsub_encode()`, option `min_bpp`.
- **Dependencies:** bytestream writers, colorspace RGB↔YUV helpers.
- **Integration role:** Builds DVB segment stream (display definition, page, CLUT, region, object, end segment).
- **Risks:** Tight output buffer accounting and segment-size calculations; odd/even field splitting assumptions.

### `sources/multimedia/ffmpeg/libavcodec/dvbtxt.h`
- **Purpose:** Inline helpers for identifying DVB teletext data identifiers/unit IDs.
- **Important symbols/config:** `ff_data_identifier_is_teletext()`, `ff_data_unit_id_is_teletext()`.
- **Dependencies:** none significant.
- **Integration role:** Shared predicate helpers for teletext-related demux/codec logic.
- **Risks:** Small but standards-bound; wrong ranges would misclassify payloads.

### `sources/multimedia/ffmpeg/libavcodec/dvd_nav_parser.c`
- **Purpose:** Reassembles DVD NAV unit from paired PCI + DSI packets and exports combined payload with timing.
- **Important symbols/config:** `DVDNavParseContext` (`lba`, `buffer`, `copied`), fixed sizes `PCI_SIZE`/`DSI_SIZE`.
- **Dependencies:** parser framework, BE reads.
- **Integration role:** Ensures navigation decoder receives coherent NAV block instead of fragmented pieces.
- **Risks:** Strict size/type checks may drop nonconforming streams; resets on mismatch.

### `sources/multimedia/ffmpeg/libavcodec/dvdata.c`
- **Purpose:** Static DV codec tables: zigzag, quant shifts/offset, VLC run/level/length.
- **Important symbols/config:** `ff_dv_zigzag248_direct`, `ff_dv_quant_shifts`, `ff_dv_vlc_len/run/level`.
- **Dependencies:** exported via `dvdata.h`.
- **Integration role:** Fundamental constants consumed by DV encoder/decoder/tablegen.
- **Risks:** Large manual tables; accidental edits are catastrophic and hard to review.

### `sources/multimedia/ffmpeg/libavcodec/dvdata.h`
- **Purpose:** Declarations/macros for DV static tables.
- **Important symbols/config:** `NB_DV_VLC`, `NB_DV_ZERO_LEVEL_ENTRIES`, extern table declarations.
- **Integration role:** Header contract for DV table consumers.

### `sources/multimedia/ffmpeg/libavcodec/dvdec.c`
- **Purpose:** Main DV video decoder (DCT coeff parsing, dequant/IDCT, macroblock placement, threading).
- **Important symbols/config:** `DVDecContext`, static VLC table `dv_rl_vlc`, `dv_init_static()`, `dv_init_weight_tables()`, `dv_decode_video_segment()`, `dvvideo_decode_frame()`.
- **Dependencies:** DV profile/data/internal headers, IDCT/VLC/get_bits/thread APIs.
- **Integration role:** Core decode path for `AV_CODEC_ID_DVVIDEO`.
- **Risks:** Multi-pass AC bitstream reconstruction/concealment is intricate; profile-specific edge handling (720/1080, chroma modes) is bug-prone.
- **Study notes:** Read in three layers: frame/profile setup, per-segment bit parsing, pixel reconstruction/writeback.

### `sources/multimedia/ffmpeg/libavcodec/dvdsub.c`
- **Purpose:** Utility parser for textual DVD palette specification.
- **Important symbols/config:** `ff_dvdsub_parse_palette()`.
- **Dependencies:** `avstring`, `strtoul`.
- **Integration role:** Shared by DVD subtitle encoder/decoder option parsing.
- **Risks:** Assumes valid comma/space-separated hex list; minimal validation.

### `sources/multimedia/ffmpeg/libavcodec/dvdsub.h`
- **Purpose:** Public declaration for DVD subtitle palette parser helper.
- **Integration role:** Lightweight cross-file API.

### `sources/multimedia/ffmpeg/libavcodec/dvdsub_parser.c`
- **Purpose:** Reassembles full DVD subtitle packets (including HD-DVD variant length signaling).
- **Important symbols/config:** `DVDSubParseContext` (`packet`, `packet_len`, `packet_index`), handles 16-bit or 32-bit packet lengths.
- **Dependencies:** parser framework, memory helpers.
- **Integration role:** Supplies complete subtitle packets to decoder.
- **Risks:** Allocates based on declared packet length; malformed lengths can trigger resets or large alloc attempts (guarded by INT_MAX check).

### `sources/multimedia/ffmpeg/libavcodec/dvdsubdec.c`
- **Purpose:** DVD subtitle decoder for classic and HD subpicture command streams.
- **Important symbols/config:** `DVDSubContext`, command parser `decode_dvd_subtitles()`, RLE decoders (`decode_run_2bit/8bit`, `decode_rle`), palette handling (`guess_palette`, IFO parsing), cached packet reconstruction.
- **Dependencies:** subtitle API, get_bits, colorspace, file IO (`ifo_palette`), AVOptions.
- **Integration role:** Decodes subtitle commands into bitmap rect + palette, supports forced-sub filtering and extradata palette/size.
- **Risks:** Command stream parsing is stateful and offset-sensitive; malformed offsets or mixed command sets can cause drops/failures.
- **Study notes:** Track command opcodes (`0x01..0x06`, HD variants `0x83..0x86`) and how they influence decode paths.

### `sources/multimedia/ffmpeg/libavcodec/dvdsubenc.c`
- **Purpose:** DVD subtitle encoder converting bitmap rects to SPU command stream + RLE payload.
- **Important symbols/config:** `dvd_encode_rle()`, palette selection pipeline (`count_colors` → `select_palette` → `build_color_map`), virtual rectangle merging, option `even_rows_fix`.
- **Dependencies:** bytestream, palette helper `dvdsub.h`, image size checks, bprint for extradata.
- **Integration role:** Generates compliant DVD subpicture packets and matching extradata (`size:`/`palette:`).
- **Risks:** Single-rectangle output constraint leads to merge complexity; strict output buffer math and coordinate bounds are critical.

### `sources/multimedia/ffmpeg/libavcodec/dvenc.c`
- **Purpose:** Main DV video encoder (DCT, quantization/classing, VLC packing into DIF structure).
- **Important symbols/config:** `DVEncContext`, init (`dvvideo_encode_init`), quant/VLC helpers (`dv_rl2vlc*`), block analysis (`dv_init_enc_block`), SD/HD quant logic (`dv_guess_qnos`, `dv_guess_qnos_hd`), DIF/pack writers (`dv_write_pack`, `dv_write_dif_id`, `dv_format_frame`), frame encode entrypoint.
- **Dependencies:** DV profile/table/data/internal, FDCT/pixblock/ME compare, put_bits/threading.
- **Integration role:** Produces `AV_CODEC_ID_DVVIDEO` bitstream compliant DIF layout for multiple DV flavors.
- **Risks:** Very dense rate-control-by-bit-budget heuristics; SD vs DV100 branches have different assumptions and many constants.
- **Study notes:** Separate understanding into (1) block transform/classing, (2) qlevel fitting, (3) muxing into DIF packs.

### `sources/multimedia/ffmpeg/libavcodec/dxa.c`
- **Purpose:** Decoder for DXA (ScummVM/Feeble Files) paletted video with multiple compression modes.
- **Important symbols/config:** `DxaDecContext` (prev frame, decompression buffer, palette), `decode_13()` block opcode interpreter, `decode_frame()` with zlib decompress and mode dispatch (`NULL`, raw, XOR, method 12/13).
- **Dependencies:** zlib, bytestream helpers, frame buffer APIs.
- **Integration role:** Legacy game video decoder producing `AV_PIX_FMT_PAL8` frames.
- **Risks:** Complex block opcode/motion-vector bounds logic; malformed streams can trigger out-of-bounds without careful checks (many are present).

