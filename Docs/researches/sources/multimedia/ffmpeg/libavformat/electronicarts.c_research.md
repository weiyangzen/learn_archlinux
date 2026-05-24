# Research: sources/multimedia/ffmpeg/libavformat/electronicarts.c

Source group: `group-023552-4a1c6d27b16e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/libavformat/dv.c`
- **Purpose:** Core DV demux logic plus raw `.dv/.dif` demuxer frontend.
- **Important symbols/config:** `DVDemuxContext`, `DVPacket`, `avpriv_dv_produce_packet()`, `avpriv_dv_get_packet()`, `dv_extract_audio[_info]()`, `dv_extract_video_info()`, `dv_probe()`, `ff_dv_demuxer`.
- **Dependencies:** `libavcodec/dv_profile.h`, `libavcodec/dv.h`, AVIO/demux internals, timecode helpers.
- **Integration role:** Shared DV packetizer used by raw DV demuxer and potentially other DV containers; dynamically creates audio streams based on in-band AAUX.
- **Risks:** Hardcoded DIF offsets and many DV-format assumptions; explicit FIXME about endianness; 720p split-channel handling is special-case and fragile; timestamp resync heuristic may mask source defects.
- **Study notes:** Audio PTS is kept in audio TB and periodically resynced to video if drift exceeds ~1 frame; probe score intentionally not max to avoid false match vs DV-in-MOV.

### `sources/multimedia/ffmpeg/libavformat/dv.h`
- **Purpose:** Public private-header API for DV demux helpers.
- **Important symbols/config:** Opaque `DVDemuxContext`; `avpriv_dv_init_demux/get_packet/produce_packet`; `ff_dv_ts_reset`.
- **Dependencies:** `avformat.h`.
- **Integration role:** Contract between `dv.c` and other libavformat modules.
- **Risks:** Minimal; ABI-sensitive if struct/API changes.
- **Study notes:** Keep declarations aligned with implementations behind `CONFIG_DV_DEMUXER`.

### `sources/multimedia/ffmpeg/libavformat/dvbsub.c`
- **Purpose:** Probe and register raw DVB subtitle demuxer.
- **Important symbols/config:** `dvbsub_probe()`, `FF_DEF_RAWSUB_DEMUXER(... AV_CODEC_ID_DVB_SUBTITLE ...)`.
- **Dependencies:** `rawdec.h`, endian helpers.
- **Integration role:** Lightweight raw subtitle detection path.
- **Risks:** Heuristic probe (histogram/min-count) may false-positive/false-negative on noisy payloads.
- **Study notes:** Looks for repeated `0x0f` segment starts and expected segment types (0x10–0x14, 0x80).

### `sources/multimedia/ffmpeg/libavformat/dvbtxt.c`
- **Purpose:** Probe raw DVB teletext payloads.
- **Important symbols/config:** `dvbtxt_probe()`, `ff_data_identifier_is_teletext()`, `ff_data_unit_id_is_teletext()`.
- **Dependencies:** `libavcodec/dvbtxt.h`, `rawdec.h`.
- **Integration role:** Enables demuxing teletext streams extracted from TS.
- **Risks:** Strict packet-size pattern check `((buf_size+45)%184)==0` can reject valid-but-fragmented captures.
- **Study notes:** Validates data unit length fixed at `0x2c` per teletext unit layout.

### `sources/multimedia/ffmpeg/libavformat/dvdclut.c`
- **Purpose:** DVD subtitle palette helpers (CLUT conversion + extradata serialization).
- **Important symbols/config:** `ff_dvdclut_palette_extradata_cat()`, `ff_dvdclut_yuv_to_rgb()`.
- **Dependencies:** bprint, colorspace macros (`YUV_TO_RGB1_CCIR`), codecpar extradata helper.
- **Integration role:** Used by DVD subtitle stream setup (`dvdvideodec.c`).
- **Risks:** Lossy YUV→RGB conversion by design; strict CLUT size checks return `EINVAL`.
- **Study notes:** Extradata format is textual `palette: rrggbb,...` expected by DVD subtitle consumers.

### `sources/multimedia/ffmpeg/libavformat/dvdclut.h`
- **Purpose:** Constants + prototypes for DVD CLUT helpers.
- **Important symbols/config:** `FF_DVDCLUT_CLUT_LEN=16`, `FF_DVDCLUT_EXTRADATA_SIZE`.
- **Dependencies:** `libavcodec/codec_par.h`.
- **Integration role:** Shared utility header for DVD subtitle-related demux code.
- **Risks:** Constants must match formatter implementation exactly.
- **Study notes:** Encodes expected fixed-size 16-entry DVD palette.

### `sources/multimedia/ffmpeg/libavformat/dvdvideodec.c`
- **Purpose:** Full DVD-Video demuxer using `libdvdread` (structure) + `libdvdnav` (navigation/playback).
- **Important symbols/config:** `DVDVideoDemuxContext`, `DVDVideoPlaybackState`, options (`angle`, `title`, `pgc`, `chapter_*`, `menu`, `preindex`, `region`, `trim`), `ff_dvdvideo_demuxer`.
- **Dependencies:** External `dvdnav`/`dvdread` APIs, internal MPEG-PS subdemux (`ff_mpegps_demuxer`), `dvdclut` helpers, AC3 parser.
- **Integration role:** Converts DVD NAV events and sectors into stable AVStreams/packets with chapter and subtitle metadata.
- **Risks:** Seeking explicitly marked unreliable; many unsupported paths (`PATCHWELCOME`); heavy state machine complexity; strict domain/PGC checks can terminate playback early; duplicate-stream handling has tricky control flow.
- **Study notes:** Design uses custom IO callback feeding 2048-byte PS blocks into an inner MPEG-PS demuxer; NAV PTM discontinuities trigger subdemux reset and PTS offset correction.

### `sources/multimedia/ffmpeg/libavformat/dvenc.c`
- **Purpose:** DV muxer (assembles full DV frames from DV video + PCM stereo audio streams).
- **Important symbols/config:** `DVMuxContext`, `dv_assemble_frame()`, `dv_inject_audio()`, `dv_inject_metadata()`, `dv_write_pack()`, `ff_dv_muxer`.
- **Dependencies:** DV profile tables, AVFifo, timecode helpers.
- **Integration role:** Produces compliant raw DV streams with embedded AAUX/VAUX/timecode.
- **Risks:** Strict input constraints (codec/rate/channels/profile); frame dropped on tail A/V mismatch; endian FIXME for PCM byte order; limited stream counts.
- **Study notes:** Audio is buffered per stereo pair and interleaved into DIF audio blocks using `audio_shuffle` maps from `AVDVProfile`.

### `sources/multimedia/ffmpeg/libavformat/dxa.c`
- **Purpose:** Demuxer for DXA container (video + optional embedded WAV audio).
- **Important symbols/config:** `DXAContext`, `dxa_read_header()`, `dxa_read_packet()`, tags `NULL/CMAP/FRAM`.
- **Dependencies:** RIFF/WAV header parser (`ff_get_wav_header`), AVIO helpers.
- **Integration role:** Exposes DXA video stream (`AV_CODEC_ID_DXA`) and optional audio stream.
- **Risks:** Per-frame audio chunk estimate `bpc` is heuristic; malformed chunk sizes/tags abort parse.
- **Study notes:** Alternates between audio and video reads via stored offsets (`wavpos`, `vidpos`), preserving palette updates from `CMAP`.

### `sources/multimedia/ffmpeg/libavformat/eacdata.c`
- **Purpose:** Minimal demuxer for EA `.cdata` ADPCM_XAS-style audio.
- **Important symbols/config:** `CdataDemuxContext`, 16-bit header switch (`0x0400/0404/040C/0414`), fixed packet size `76*channels`.
- **Dependencies:** channel layout API, core demux APIs.
- **Integration role:** Raw game-audio ingest path for EA cdata assets.
- **Risks:** Weak probe score and simplistic framing assumptions; no advanced validation of payload content.
- **Study notes:** PTS increments by one per packet in sample-rate timebase.

### `sources/multimedia/ffmpeg/libavformat/electronicarts.c`
- **Purpose:** Main EA multimedia demuxer handling many legacy EA chunked formats (audio/video/alpha variants).
- **Important symbols/config:** `EaDemuxContext`, `process_ea_header()`, `process_audio_header_elements()`, `ea_read_packet()`, option `merge_alpha`.
- **Dependencies:** extensive tag parsing, multiple codec mappings (EA ADPCM families, TGQ/TQI/TGV/MAD/VP6/MP2, etc.).
- **Integration role:** Unified frontend for EA WVE/UV/UV2 and related assets.
- **Risks:** Complex tag/state handling with many undocumented variants; partial-packet VP6A assembly is delicate; unknown revisions fall back to request-sample paths.
- **Study notes:** Detects endianess from chunk-size plausibility; can expose separate alpha stream or merge into VP6A stream.

### `sources/multimedia/ffmpeg/libavformat/epafdec.c`
- **Purpose:** Demuxer for Ensoniq PARIS audio (`.paf/.fap`).
- **Important symbols/config:** `epaf_probe()`, endian-aware header parse, codec switch (16-bit PCM or 8-bit PCM).
- **Dependencies:** generic PCM packet/seek helpers (`ff_pcm_read_packet/seek`).
- **Integration role:** Thin format adapter that maps header fields to standard PCM stream.
- **Risks:** Rejects unsupported codec type 1 (24-bit) with request-sample; strict fixed-header assumptions.
- **Study notes:** After parsing, skips 2024 bytes reserved/header area before audio payload.

### `sources/multimedia/ffmpeg/libavformat/evc.c`
- **Purpose:** Builds `evcC` decoder configuration record for ISOBMFF muxers from EVC NAL units.
- **Important symbols/config:** `EVCDecoderConfigurationRecord`, `evcc_parse_sps()`, `evcc_array_add_nal_unit()`, `evcc_write()`, public `ff_isom_write_evcc()`.
- **Dependencies:** EVC bitstream defs (`libavcodec/evc.h`), Golomb/bitreader, AVIO writer.
- **Integration role:** Shared muxing helper for MP4-like outputs carrying EVC.
- **Risks:** Requires valid SPS/PPS/APS/SEI extraction and at least one SPS; malformed lengths/types fail hard.
- **Study notes:** Accepts already-formed evcC (first byte `1`) passthrough; otherwise parses 4-byte-length-prefixed NAL units.

### `sources/multimedia/ffmpeg/libavformat/evc.h`
- **Purpose:** Inline EVC bitstream helpers + `ff_isom_write_evcc()` declaration.
- **Important symbols/config:** `evc_get_nalu_type()`, `evc_read_nal_unit_length()`.
- **Dependencies:** `libavcodec/evc.h`, AVIO/read macros.
- **Integration role:** Small shared utility header for EVC demux/mux helpers.
- **Risks:** Assumes 4-byte length-prefix format where used.
- **Study notes:** Returns `-1` for malformed NAL header (forbidden_zero_bit set).

### `sources/multimedia/ffmpeg/libavformat/evcdec.c`
- **Purpose:** Raw EVC demuxer that groups NAL units into access units via BSF.
- **Important symbols/config:** `EVCDemuxContext`, option `framerate`, `annexb_probe()`, `evc_frame_merge` BSF in `evc_read_packet()`.
- **Dependencies:** EVC codec defs + bitstream filter framework.
- **Integration role:** Frontend for `.evc` elementary streams feeding decoder-ready AUs.
- **Risks:** Name says Annex B but parser logic is length-prefixed; malformed length fields immediately fail.
- **Study notes:** Reads NAL by NAL, pushes to BSF until AU boundary is emitted (`EAGAIN` loop).

### `sources/multimedia/ffmpeg/libavformat/ffjni.c`
- **Purpose:** Stub include to reuse JNI utility implementation from libavcodec.
- **Important symbols/config:** single include of `libavcodec/ffjni.c`.
- **Dependencies:** cross-library shared source inclusion.
- **Integration role:** Avoids duplicate JNI helper code in libavformat.
- **Risks:** Build coupling to libavcodec internal source layout.
- **Study notes:** No local logic.

### `sources/multimedia/ffmpeg/libavformat/ffmeta.h`
- **Purpose:** Shared constants for ffmetadata text format.
- **Important symbols/config:** `ID_STRING`, `ID_CHAPTER`, `ID_STREAM`.
- **Dependencies:** none.
- **Integration role:** Keeps muxer/demuxer signatures aligned.
- **Risks:** Format compatibility hinges on these exact literals.
- **Study notes:** Versioned header prefix is `;FFMETADATA1` (muxer appends version).

### `sources/multimedia/ffmpeg/libavformat/ffmetadec.c`
- **Purpose:** Demuxer for FFmpeg text metadata files.
- **Important symbols/config:** escaped line readers, `read_chapter()`, `read_tag()`, `ff_ffmetadata_demuxer`.
- **Dependencies:** bprint, dict API, chapter utilities.
- **Integration role:** Imports global/stream/chapter metadata into `AVFormatContext`.
- **Risks:** Parsing is permissive; malformed chapter keys logged but partially recovered.
- **Study notes:** Supports escaping `\` around delimiters/newlines; creates DATA streams for `[STREAM]` sections with codec `FFMETADATA`.

### `sources/multimedia/ffmpeg/libavformat/ffmetaenc.c`
- **Purpose:** Muxer that exports metadata/chapters to text ffmetadata format.
- **Important symbols/config:** `write_escape_str()`, `write_tags()`, `write_header()/write_trailer()`, `ff_ffmetadata_muxer`.
- **Dependencies:** dict iteration, AVIO text output.
- **Integration role:** Round-trip pair with `ffmetadec`.
- **Risks:** No packet payload; metadata-only muxer, relies on proper escaping.
- **Study notes:** Writes global metadata, then per-stream, then chapters with explicit `TIMEBASE/START/END`.

### `sources/multimedia/ffmpeg/libavformat/fifo.c`
- **Purpose:** Pseudo-muxer buffering packets in thread queue and writing via underlying muxer with optional recovery/timeshift.
- **Important symbols/config:** `FifoContext`, `FifoThreadContext`, message queue (`AVThreadMessageQueue`), options (`queue_size`, `attempt_recovery`, `drop_pkts_on_overflow`, `timeshift`, etc.), `ff_fifo_muxer`.
- **Dependencies:** pthreads, thread message API, atomic ops, mux core.
- **Integration role:** Decouples producer timing from output IO reliability; supports failover/reopen behavior.
- **Risks:** Complex concurrency/recovery paths; overflow handling intentionally drops or flushes packets; timestamp-derived `timeshift` depends on valid DTS.
- **Study notes:** Consumer thread can reopen muxer after failures and optionally wait for next keyframe before resuming output.

### `sources/multimedia/ffmpeg/libavformat/file.c`
- **Purpose:** URL protocols for `file:`, `pipe:`, `fd:`, and Android `content:` handling.
- **Important symbols/config:** `FileContext`, protocol option tables, `file_open/read/write/seek`, directory ops, `ff_file_protocol`, `ff_pipe_protocol`, `ff_fd_protocol`, `ff_android_content_protocol`.
- **Dependencies:** POSIX/Win32 fs syscalls, FFmpeg URLProtocol framework, optional JNI for Android.
- **Integration role:** Core IO backend used by most demuxers/muxers.
- **Risks:** Platform-specific behavior differences (`seekable`, fifo detection, blocksize); `follow` mode returns `EAGAIN` on EOF (nonstandard semantics by design).
- **Study notes:** Sets larger write packet sizes for regular files to improve throughput; Android `content:` resolves URI to fd via JNI.

### `sources/multimedia/ffmpeg/libavformat/file_open.c`
- **Purpose:** Local forwarding unit to shared libavutil file-open implementation.
- **Important symbols/config:** includes `libavutil/file_open.c`.
- **Dependencies:** libavutil source internals.
- **Integration role:** Build-time reuse bridge.
- **Risks:** Tight coupling to upstream source file path/API.
- **Study notes:** No standalone logic.

### `sources/multimedia/ffmpeg/libavformat/filmstripdec.c`
- **Purpose:** Demuxer for Adobe Filmstrip (`.flm`) raw RGBA sequences.
- **Important symbols/config:** trailer magic `RAND_TAG`, `FilmstripDemuxContext.leading`, `read_packet()` fixed-frame extraction.
- **Dependencies:** image size validation utils.
- **Integration role:** Simple frame reader with keyframe-only packets.
- **Risks:** Requires seekable input; read_seek math appears to ignore `leading` rows (potential seek inaccuracy).
- **Study notes:** Footer stores frame count/size/fps; packets are RGBA raw frame payloads.

### `sources/multimedia/ffmpeg/libavformat/filmstripenc.c`
- **Purpose:** Muxer for Adobe Filmstrip files.
- **Important symbols/config:** `init()` enforces `AV_PIX_FMT_RGBA`, `write_trailer()` writes Filmstrip footer (`RAND_TAG`).
- **Dependencies:** raw packet writer `ff_raw_write_packet`.
- **Integration role:** Counterpart to filmstrip demuxer.
- **Risks:** Metadata/footer written only at trailer; frame rate derived from stream time_base (comment notes TODO avg_frame_rate).
- **Study notes:** No audio/subtitle support; writes reserved footer fields as zero.

### `sources/multimedia/ffmpeg/libavformat/fitsdec.c`
- **Purpose:** Demuxer for FITS image HDUs (including multiple image extensions).
- **Important symbols/config:** `FITSContext` (`framerate`, `first_image`), `is_image()` HDU parser, `ff_fits_demuxer`.
- **Dependencies:** FITS header parser from `libavcodec/fits.h`, packet append helpers.
- **Integration role:** Emits each image HDU as keyframe packet for FITS decoder.
- **Risks:** Very large dimension/product calculations are guarded but still complex overflow-sensitive logic.
- **Study notes:** Skips non-image HDUs, strips first 80-byte header line from emitted packet as expected by decoder path.

### `sources/multimedia/ffmpeg/libavformat/fitsenc.c`
- **Purpose:** Muxer writing FITS headers + image payload per packet/HDU.
- **Important symbols/config:** `write_image_header()`, `write_keyword_value()`, `FITSContext.first_image`.
- **Dependencies:** AVIO writing; codecpar pixel format interpretation.
- **Integration role:** Encodes gray/RGB(A) 8/16-bit planar images into FITS blocks.
- **Risks:** Limited pixel-format support; header values (e.g., DATAMIN/DATAMAX, BZERO) are hardcoded conventions.
- **Study notes:** Writes `SIMPLE` for first image, `XTENSION=IMAGE` for later HDUs; pads headers to 2880-byte FITS block boundaries.

