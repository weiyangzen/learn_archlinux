# Research: sources/multimedia/ffmpeg/libavcodec/avcodec_internal.h

Source group: `group-023310-84882bad81b1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/libavcodec/avcodec.h`
- **Purpose:** Primary public `libavcodec` API surface: context/types (`AVCodecContext`, `AVHWAccel`, subtitle/parser structs), capability/flag macros, and encode/decode function declarations.
- **Important symbols/config:** Send/receive API contract (`avcodec_send_packet/frame`, `avcodec_receive_frame/packet`) with strict `EAGAIN` state-machine rules; large flag sets (`AV_CODEC_FLAG*`, `AV_CODEC_FLAG2*`, `AV_CODEC_EXPORT_DATA_*`); threading callbacks (`execute/execute2`); hwaccel fields (`hw_frames_ctx`, `hw_device_ctx`); parser API (`AVCodecParserContext`, `av_parser_parse2`).
- **Dependencies:** Pulls in many `libavutil` headers (`frame`, `pixfmt`, `samplefmt`, `rational`, `buffer`, etc.) plus codec-local headers (`codec.h`, `packet.h`, `defs.h`, `codec_id.h`).
- **Integration role:** Contract layer between callers (ffmpeg CLI/libavformat/apps) and codec implementations; internal codecs populate behavior via this ABI.
- **Risks:** Extremely stateful API; misuse of flush/drain or buffer ownership causes deadlocks/data loss; many legacy/deprecated fields; threading/custom buffer callbacks are easy to get wrong.
- **Study notes:** Trace lifecycle: alloc context -> set params/options -> open -> send/receive loop -> drain -> flush/free; separately map which fields are user-set vs codec-set.

## `sources/multimedia/ffmpeg/libavcodec/avcodec_internal.h`
- **Purpose:** Internal (non-public) glue API for generic codec layer, explicitly not for individual codec modules.
- **Important symbols/config:** `ff_decode_receive_frame`, `ff_encode_receive_frame`, preinit helpers, flush helpers, thread helpers (`ff_thread_init/flush/receive_frame/get_packet`), `ff_sd_global_map` side-data mapping.
- **Dependencies:** Uses `AVFrame`, `AVPacket`, forward-declared `AVCodecContext`/`AVCodecInternal`.
- **Integration role:** Bridges public `avcodec_*` entry points to shared internal decode/encode/thread orchestration code.
- **Risks:** Internal API stability is not guaranteed; misuse could desync internal state/threads.
- **Study notes:** Pair this header with implementations in generic decode/encode/thread files to understand actual call graph from `avcodec_receive_frame()`.

## `sources/multimedia/ffmpeg/libavcodec/avcodecres.rc`
- **Purpose:** Windows resource script embedding DLL version/product metadata for `libavcodec`.
- **Important symbols/config:** `VERSIONINFO`, `FILEVERSION/PRODUCTVERSION` from `LIBAVCODEC_VERSION_*`; string fields like `OriginalFilename` built from `BUILDSUF/SLIBSUF`; copyright year uses `CONFIG_THIS_YEAR`.
- **Dependencies:** `windows.h`, `libavcodec/version.h`, `libavutil/ffversion.h`, generated `config.h`.
- **Integration role:** Build-time metadata for Windows binaries; no runtime codec behavior.
- **Risks:** Incorrect macros or config generation causes bad version branding/distribution confusion.
- **Study notes:** Verify this when investigating Windows packaging/version mismatch issues.

## `sources/multimedia/ffmpeg/libavcodec/avdct.c`
- **Purpose:** Creates/initializes legacy `AVDCT` helper object exposing DCT/IDCT/pixel-block function pointers via AVOptions.
- **Important symbols/config:** `avdct_options` (`dct`, `idct`, `bits_per_sample`), `avcodec_dct_alloc`, `avcodec_dct_init`; conditional init via `CONFIG_IDCTDSP/FDCTDSP/PIXBLOCKDSP`.
- **Dependencies:** `avcodec.h` (algorithm enums), DSP init modules (`idctdsp`, `fdctdsp`, `pixblockdsp`), `libavutil/opt`.
- **Integration role:** Compatibility/utility layer for selecting DSP transforms outside full codec open path.
- **Risks:** Options marked experimental/debug; function pointers may be `NULL` if corresponding DSP disabled.
- **Study notes:** Track how `AVDCT` copies function tables from temporary `AVCodecContext`-driven DSP init.

## `sources/multimedia/ffmpeg/libavcodec/avdct.h`
- **Purpose:** Public definition for `AVDCT` struct and allocation/init APIs.
- **Important symbols/config:** Function pointers `idct/fdct/get_pixels/get_pixels_unaligned`, `idct_permutation`, algorithm selectors `dct_algo/idct_algo`, `bits_per_sample`.
- **Dependencies:** `libavutil/opt.h` (`AVClass`/AVOptions model).
- **Integration role:** Interface consumed by callers wanting direct DCT/IDCT primitives.
- **Risks:** Caller must initialize with `avcodec_dct_init`; unset pointers possible depending on build config.
- **Study notes:** Use with AVOptions, not raw field mutation, for algorithm selection consistency.

## `sources/multimedia/ffmpeg/libavcodec/avrndec.c`
- **Purpose:** Decoder for Avid AVI codec (`AV_CODEC_ID_AVRN`), outputting `UYVY422`.
- **Important symbols/config:** `AVRnContext` (`interlace`, `tff`), `init()` parses extradata pattern `"1:1("`, `decode_frame()` copies/interleaves fields.
- **Dependencies:** `ff_get_buffer`, `av_image_check_size`, `codec_internal.h` registration macros.
- **Integration role:** Niche intra-frame decoder plugged into standard FFmpeg decode callback model.
- **Risks:** Heavy reliance on packet size/layout and fragile extradata offsets; malformed data can miscompute field mapping.
- **Study notes:** Understand `true_height` computation and interlaced branch copy math; validate assumptions against sample bitstreams.

## `sources/multimedia/ffmpeg/libavcodec/avs.c`
- **Purpose:** Decoder for legacy AVS video format (`AV_CODEC_ID_AVS`, PAL8 318x198 content).
- **Important symbols/config:** Block/subtype enums; optional palette block parsing; vector-table based I/P frame reconstruction with change-map bitstream.
- **Dependencies:** `get_bits`, `ff_reget_buffer`, `ff_set_dimensions`, palette frame plane usage.
- **Integration role:** Game/legacy format support codec using persistent previous frame.
- **Risks:** Fixed dimensions and tight bounds checks; malformed tables/change maps can lead to invalid reads if checks regress.
- **Study notes:** Decode flow is palette update -> subtype/type parse -> block vector application; key for debugging partial frame corruption.

## `sources/multimedia/ffmpeg/libavcodec/avs2.c`
- **Purpose:** Defines shared AVS2 frame-rate lookup table.
- **Important symbols/config:** `ff_avs2_frame_rate_tab[16]` mapping code to `AVRational`.
- **Dependencies:** `avs2.h` declaration.
- **Integration role:** Utility data consumed by AVS2 parser/decoder components.
- **Risks:** Wrong table values would propagate timing/framerate errors.
- **Study notes:** Cross-check indices with AVS2 spec and parser’s `frame_rate_code` usage.

## `sources/multimedia/ffmpeg/libavcodec/avs2.h`
- **Purpose:** AVS2 constants/macros/profiles shared across parser/decoder code.
- **Important symbols/config:** Start-code constants (`SEQ`, `INTRA_PIC`, `INTER_PIC`), helpers `AVS2_ISPIC/ISUNIT`, profiles (`MAIN`, `MAIN10`), frame-rate table extern.
- **Dependencies:** `libavutil/rational.h`.
- **Integration role:** Centralized protocol definitions to keep parser logic consistent.
- **Risks:** Macro misuse or mismatched constants breaks frame boundary detection.
- **Study notes:** Pair with `avs2_parser.c` where these macros drive split logic.

## `sources/multimedia/ffmpeg/libavcodec/avs2_parser.c`
- **Purpose:** Bitstream parser for AVS2-P2; splits frames and extracts basic stream/picture metadata.
- **Important symbols/config:** `avs2_find_frame_end`, `parse_avs2_seq_header`, `parse_avs2_units`, parser registration `ff_avs2_parser`.
- **Dependencies:** `parser.h/parser_internal.h`, `get_bits`, `ff_combine_frame`, AVS2 constants/table.
- **Integration role:** Pre-decode framing + metadata feeding `AVCodecParserContext` and `AVCodecContext` hints (`framerate`, `has_b_frames`, dimensions, pict type).
- **Risks:** Parser assumes minimum header bytes and specific offsets; incomplete packets rely on robust `ParseContext` state.
- **Study notes:** Focus on start-code scanning and how parser updates `s->key_frame/pict_type` before decoder runs.

## `sources/multimedia/ffmpeg/libavcodec/avs3.h`
- **Purpose:** AVS3 constants plus static lookup tables for frame-rate/color metadata mapping.
- **Important symbols/config:** Start codes/macros (`AVS3_ISPIC/ISUNIT`), profile IDs, static tables for framerate, color primaries/transfer/matrix, image type mapping.
- **Dependencies:** `libavutil` enums (`pixfmt`, `rational`, color constants).
- **Integration role:** Shared header for AVS3 parser/decoder logic.
- **Risks:** Static definitions in header can duplicate in each translation unit (intended here due to `static const`); incorrect mapping impacts metadata correctness.
- **Study notes:** Good reference for how AVS3 coded values map to FFmpeg color enums.

## `sources/multimedia/ffmpeg/libavcodec/avs3_parser.c`
- **Purpose:** AVS3 parser for frame boundary detection and lightweight header-derived metadata.
- **Important symbols/config:** `avs3_find_frame_end`, `parse_avs3_nal_units`, `ff_avs3_parser`; handles profile-dependent pixel format hint and ratecode-to-framerate mapping.
- **Dependencies:** `avs3.h`, parser infra (`ff_combine_frame`, `ParseContext`), `get_bits`.
- **Integration role:** Supplies frame packets + parser-side keyframe/pict_type/framerate hints to decode pipeline.
- **Risks:** Start-code scanning is looser in first phase (checks byte type early); malformed data can confuse picture-type inference.
- **Study notes:** Compare behavior with AVS2 parser; note AVS3 parser currently sets width/height from `avctx` rather than parsing them here.

## `sources/multimedia/ffmpeg/libavcodec/avuidec.c`
- **Purpose:** Decoder for Avid Meridien uncompressed (`AVUI`) into `YUVA422P`.
- **Important symbols/config:** Extradata atom scan for `"APRGAPRG0001"` to detect interlace; packet layout split into opaque/alpha planes; `bits_per_coded_sample==32` gates transparency.
- **Dependencies:** `ff_get_buffer`, big-endian read helpers, codec registration.
- **Integration role:** Handles legacy production format ingest with field-aware unpacking.
- **Risks:** Strict assumptions on packet/extradata layout and skip lines (486 vs others); easy to break with variant files.
- **Study notes:** Key math: `opaque_length`, interlaced field addressing, per-pixel alpha inversion (`0xFF - alpha`).

## `sources/multimedia/ffmpeg/libavcodec/avuienc.c`
- **Purpose:** Encoder for Avid Meridien uncompressed (`AVUI`) from `UYVY422`.
- **Important symbols/config:** Init enforces only `720x486` or `720x576`; builds fixed 144-byte extradata atoms; frame writer handles progressive/interlaced packing and line skips.
- **Dependencies:** `ff_get_encode_buffer`, `av_mallocz`, endian writers, codec caps (`EXPERIMENTAL`, `ENCODER_REORDERED_OPAQUE`).
- **Integration role:** Outbound writer companion to `avuidec.c` for archival/interchange workflows.
- **Risks:** Highly format-constrained; non-supported dimensions hard fail; extradata constants are opaque and brittle.
- **Study notes:** Compare encoder packing against decoder unpacking to verify reversible path assumptions.

## `sources/multimedia/ffmpeg/libavcodec/bethsoftvideo.c`
- **Purpose:** Decoder for Bethesda VID palettized video.
- **Important symbols/config:** Block-type dispatch (`PALETTE_BLOCK`, `VIDEO_*`), optional packet side-data palette handling, simple RLE/copy logic with optional y-offset P-frames.
- **Dependencies:** `bytestream2`, `ff_reget_buffer`, local `bethsoftvideo.h` enums.
- **Integration role:** Legacy game codec decode module with internal reusable frame.
- **Risks:** Palette/frame block ordering assumptions; RLE boundary handling must remain strict to avoid overwrite.
- **Study notes:** Understand `remaining`/line-wrap mechanism and how `VIDEO_I_FRAME` differs in fill semantics.

## `sources/multimedia/ffmpeg/libavcodec/bethsoftvideo.h`
- **Purpose:** Shared block type constants for Bethesda VID demux/decoder logic.
- **Important symbols/config:** `BethsoftVidBlockType` enum (palette/audio/video/eof tags).
- **Dependencies:** None beyond standard C.
- **Integration role:** Keeps magic block IDs centralized.
- **Risks:** Wrong constant values would desync parser/decoder behavior.
- **Study notes:** Use as quick map when reading container packet traces.

## `sources/multimedia/ffmpeg/libavcodec/bfi.c`
- **Purpose:** Decoder for BFI (“Brute Force & Ignorance”) palettized video.
- **Important symbols/config:** Command stream with 4 chain types (normal/back/skip/fill), first-frame palette setup from extradata, persistent backing buffer `bfi->dst`.
- **Dependencies:** `bytestream2`, `ff_get_buffer`, `av_mallocz`.
- **Integration role:** Niche legacy decoder with custom LZ/RLE-like reconstruction.
- **Risks:** Back-reference and length logic are corruption-prone; malformed streams may trigger invalid offsets or frame-size mismatch errors.
- **Study notes:** Trace `code = byte>>6` path and `lentab` scaling; frame copy from contiguous `dst` buffer into padded `AVFrame` stride is important.

## `sources/multimedia/ffmpeg/libavcodec/bgmc.c`
- **Purpose:** Block Gilbert-Moore entropy decoder utility (used by MPEG-4 ALS and possibly other codecs).
- **Important symbols/config:** Large static cumulative frequency tables (`cf_tables_*`), LUT cache system (`ff_bgmc_init/end`, `bgmc_lut_getp`), arithmetic-like decode core (`ff_bgmc_decode`).
- **Dependencies:** `get_bits`, `libavutil` memory/logging helpers.
- **Integration role:** Reusable low-level entropy primitive called by higher-level audio decoders.
- **Risks:** Bit-precision/state math sensitive; any off-by-one in range updates/LUT generation breaks decode correctness silently.
- **Study notes:** Start with `ff_bgmc_decode_init` state (`h/l/v`) then single-symbol update loop; verify with known vectors if modifying.

## `sources/multimedia/ffmpeg/libavcodec/bgmc.h`
- **Purpose:** Public internal header for BGMC decoder helper APIs.
- **Important symbols/config:** Init/free, decode init/end, main decode function signatures.
- **Dependencies:** `get_bits.h`.
- **Integration role:** Interface used by codec modules needing BGMC.
- **Risks:** Caller must maintain decoder state variables consistently across calls.
- **Study notes:** Keep `h/l/v` as persistent state, not local per symbol batch.

## `sources/multimedia/ffmpeg/libavcodec/bink.c`
- **Purpose:** Full Bink video decoder implementation (classic and old `b` variant paths), including Huffman/VLC, block decoding, motion compensation, DCT/residue handling, and frame management.
- **Important symbols/config:** `BinkContext`, bundle system (`Bundle`, `Tree`), block type enums, Huffman tree reader, `read_dct_coeffs`, `read_residue`, two plane decoders (`bink_decode_plane`, `binkb_decode_plane`), init paths (`bink_init_vlcs`, `binkb_calc_quant`).
- **Dependencies:** DSP modules (`binkdsp`, `blockdsp`, `hpeldsp`), VLC tables (`binkdata.h`), threading once-init (`AVOnce`), generic decode infra.
- **Integration role:** Complex production codec module registered as `ff_bink_decoder`; integrates deeply with FFmpeg frame/ref/thread-safe init patterns.
- **Risks:** High complexity and many bitstream-dependent branches; easy regression points include bounds checks, run decoding, motion refs, and quant/index handling; static VLC table init must stay thread-safe.
- **Study notes:** Study in layers: init/version flags -> per-plane bundle refill -> per-block dispatch -> reconstruction path (copy/fill/pattern/DCT/residue). Track differences between modern and legacy (`version == 'b'`) flows.

