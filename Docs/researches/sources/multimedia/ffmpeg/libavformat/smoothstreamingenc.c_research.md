# Research: sources/multimedia/ffmpeg/libavformat/smoothstreamingenc.c

Source group: `group-023574-db2abce8acc5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/libavformat/sierravmd.c`
- **Purpose:** Demuxes Sierra VMD game media into FFmpeg audio/video packets.
- **Important symbols/config:** `VMD_HEADER_SIZE`, `BYTES_PER_FRAME_RECORD`, `vmd_frame`, `VmdDemuxContext`, `vmd_probe`, `vmd_read_header`, `vmd_read_packet`.
- **Dependencies:** Uses `AVIO` I/O, `ffio_read_size/ffio_limit`, codec IDs (`VMDVIDEO`, `INDEO3`, `VMDAUDIO`), channel layout helpers.
- **Integration role:** Registers `ff_vmd_demuxer`; builds stream metadata + frame table, then emits indexed packets with stored PTS/offset.
- **Risks/study notes:** Index/table math and chunk size trust are key attack surfaces; custom Indeo3 path writes payload differently; audio PTS/timebase logic is format-specific and worth cross-checking.

## `sources/multimedia/ffmpeg/libavformat/siff.c`
- **Purpose:** Demuxer for Beam Software SIFF variants (`VBV1` video+audio, `SOUN` audio-only).
- **Important symbols/config:** `SIFFTags`, `VBFlags`, `SIFFContext`, parsers `siff_parse_vbv1` and `siff_parse_soun`.
- **Dependencies:** AVIO chunk parsing, `ffio_limit`, packet allocation, mono PCM defaults for audio stream creation.
- **Integration role:** `ff_siff_demuxer` probes SIFF, parses headers, alternates emission of audio/video payloads per frame flags.
- **Risks/study notes:** Stateful packet split (`curstrm`, `sndsize`, `pktsize`) is fragile on malformed input; timestamp model is simplistic (fixed 12 fps video base, audio duration by bytes).

## `sources/multimedia/ffmpeg/libavformat/smacker.c`
- **Purpose:** Demuxer for Smacker (`SMK2`/`SMK4`) video with up to 7 audio tracks.
- **Important symbols/config:** `SmackerContext`, palette tables, `frm_size/frm_flags`, audio flag enum (`SMK_AUD_*`), seek handler.
- **Dependencies:** AVIO, index API (`av_add_index_entry`), palette side-channel packaging, codec IDs for Smacker/Bink audio modes.
- **Integration role:** `ff_smacker_demuxer` parses global frame tables, then per-frame dispatches audio chunks before video, preserving palette updates.
- **Risks/study notes:** Palette delta parser and per-part size checks are critical; seek resets palette/audio PTS state, so decoder behavior depends on receiving key/palette-bearing frames correctly.

## `sources/multimedia/ffmpeg/libavformat/smjpeg.c`
- **Purpose:** Shared SMJPEG codec-tag mapping table definitions.
- **Important symbols/config:** `ff_codec_smjpeg_video_tags`, `ff_codec_smjpeg_audio_tags`.
- **Dependencies:** `AVCodecTag` mapping infra.
- **Integration role:** Reused by both `smjpegdec.c` and `smjpegenc.c` for tag↔codec resolution.
- **Risks/study notes:** Supported codec set is intentionally narrow (MJPEG + specific audio formats).

## `sources/multimedia/ffmpeg/libavformat/smjpeg.h`
- **Purpose:** Shared SMJPEG constants/chunk tags and extern declarations.
- **Important symbols/config:** `SMJPEG_MAGIC`, chunk tags (`SMJPEG_SND`, `SMJPEG_VID`, `SMJPEG_SNDD`, `SMJPEG_VIDD`, etc.).
- **Dependencies:** `internal.h` for `MKTAG`.
- **Integration role:** Common contract between SMJPEG mux/demux modules.
- **Risks/study notes:** Magic/tag constants define on-disk ABI; any mismatch breaks compatibility.

## `sources/multimedia/ffmpeg/libavformat/smjpegdec.c`
- **Purpose:** Demuxes Loki SDL Motion JPEG files.
- **Important symbols/config:** `SMJPEGContext` stream indices; header chunk loop (`TXT`, `SND`, `VID`, `HEND`), packet chunk loop (`SNDD`, `VIDD`, `DONE`).
- **Dependencies:** shared SMJPEG tag tables, AVIO big/little-endian reads.
- **Integration role:** `ff_smjpeg_demuxer` builds at most one audio + one video stream, then emits timestamped packets.
- **Risks/study notes:** Rejects multiple A/V streams; limited validation for payload `size` beyond `av_get_packet` behavior.

## `sources/multimedia/ffmpeg/libavformat/smjpegenc.c`
- **Purpose:** Muxes SMJPEG files.
- **Important symbols/config:** `SMJPEGMuxContext.duration`, `smjpeg_write_header/packet/trailer`.
- **Dependencies:** codec tag lookup (`ff_codec_get_tag`), metadata iteration, seekable output patching.
- **Integration role:** `ff_smjpeg_muxer` writes SMJPEG header chunks, per-packet chunk records, and final `DONE`.
- **Risks/study notes:** Duration/timestamps are 32-bit fields; non-seekable outputs cannot backpatch global duration.

## `sources/multimedia/ffmpeg/libavformat/smoothstreamingenc.c`
- **Purpose:** Live Smooth Streaming fragmenter + manifest writer built atop ISMV fragments.
- **Important symbols/config:** `SmoothStreamingContext`, `OutputStream`, `Fragment`, options (`window_size`, `lookahead_count`, `min_frag_duration`, `remove_at_exit`).
- **Dependencies:** chained muxing (`ff_ismv_muxer`), URL protocol I/O, filesystem ops (`mkdir`, rename/unlink/rmdir), UUID parsing for `tfxd`.
- **Integration role:** `ff_smoothstreaming_muxer` creates per-bitrate fragment dirs, writes fragments and `Manifest`, prunes old fragments.
- **Risks/study notes:** Crash/interruption can leave partially updated files; bitrate auto-detection path renames dirs late; many seek/rename assumptions require reliable filesystem semantics.

## `sources/multimedia/ffmpeg/libavformat/smush.c`
- **Purpose:** Demuxes LucasArts Smush (`ANIM`/`SANM`) files.
- **Important symbols/config:** `SMUSHContext.version`, header parsing for palettes/frame counts/audio descriptors, packet scan by chunk tags (`FRME`, `Bl16`, `Wave`).
- **Dependencies:** endian-aware chunk parsing, optional extradata palette packing for old format.
- **Integration role:** `ff_smush_demuxer` creates SANM video stream and optional VIMA audio stream.
- **Risks/study notes:** Format variants differ significantly; robust chunk skipping is essential to avoid desync on unknown tags.

## `sources/multimedia/ffmpeg/libavformat/sol.c`
- **Purpose:** Demuxes Sierra SOL audio files.
- **Important symbols/config:** SOL format flags (`SOL_DPCM`, `SOL_16BIT`, `SOL_STEREO`), helper selectors for codec/type/channels.
- **Dependencies:** PCM/raw packet helpers (`ff_pcm_read_seek`), simple header parse.
- **Integration role:** `ff_sol_demuxer` exposes one audio stream and reads fixed-size packets.
- **Risks/study notes:** Minimal header validation; `MAX_SIZE` packeting is transport-driven, not frame-aware.

## `sources/multimedia/ffmpeg/libavformat/sox.h`
- **Purpose:** Shared SoX native format constants.
- **Important symbols/config:** `SOX_FIXED_HDR`, `SOX_TAG`.
- **Dependencies:** tag macros.
- **Integration role:** Used by both SoX muxer/demuxer for header size/tag checks.
- **Risks/study notes:** `SOX_FIXED_HDR` math is central to header sanity checks.

## `sources/multimedia/ffmpeg/libavformat/soxdec.c`
- **Purpose:** Demuxes SoX native `.sox` streams (LE/BE PCM S32).
- **Important symbols/config:** `sox_probe`, `sox_read_header`, header/comment parsing, sample-rate double handling.
- **Dependencies:** `intfloat` conversion for stored sample rate, PCM generic packet/seek callbacks.
- **Integration role:** `ff_sox_demuxer` extracts metadata, validates header geometry, configures PCM stream parameters.
- **Risks/study notes:** Fractional sample rates are truncated with warning; malformed comment/header sizes are primary corruption vector.

## `sources/multimedia/ffmpeg/libavformat/soxenc.c`
- **Purpose:** Muxes SoX native format in PCM S32 LE/BE.
- **Important symbols/config:** `SoXContext.header_size`, padded comment handling, trailer sample-count backpatch.
- **Dependencies:** raw packet writer (`ff_raw_write_packet`), `av_double2int`.
- **Integration role:** `ff_sox_muxer` writes fixed header + optional comment, then raw PCM payload.
- **Risks/study notes:** Accurate sample count requires seekable output; codec restricted to `pcm_s32le/be`.

## `sources/multimedia/ffmpeg/libavformat/spdif.c`
- **Purpose:** Shared utility for IEC 61937 byte-swapping.
- **Important symbols/config:** `ff_spdif_bswap_buf16`.
- **Dependencies:** `av_bswap16`.
- **Integration role:** Used by SPDIF mux/demux paths for 16-bit word endian conversion.
- **Risks/study notes:** Performance-critical loop; correctness directly affects payload validity.

## `sources/multimedia/ffmpeg/libavformat/spdif.h`
- **Purpose:** Common IEC 61937 constants/types/API.
- **Important symbols/config:** sync words, `BURST_HEADER_SIZE`, `IEC61937DataType` enum, MPEG packet offset table.
- **Dependencies:** `AVFormatContext`/packet APIs.
- **Integration role:** Shared contract across SPDIF demux/mux and probe helpers.
- **Risks/study notes:** Data type mappings govern frame spacing and codec detection correctness.

## `sources/multimedia/ffmpeg/libavformat/spdifdec.c`
- **Purpose:** Demuxes IEC 61937 compressed payload bursts from S/PDIF-like streams.
- **Important symbols/config:** `spdif_get_offset_and_codec`, `ff_spdif_probe`, `ff_spdif_read_packet`.
- **Dependencies:** AC3/AAC parser helpers, syncword scanning, byte swap utility.
- **Integration role:** `ff_spdif_demuxer` extracts compressed audio frames (AC3/EAC3/DTS/MPEG/AAC) into codec-specific packets.
- **Risks/study notes:** Relies on burst offset math to skip padding; codec changes midstream are rejected; replay/probe robustness depends on sync search quality.

## `sources/multimedia/ffmpeg/libavformat/spdifenc.c`
- **Purpose:** Muxes compressed audio into IEC 61937 bursts for S/PDIF transport.
- **Important symbols/config:** `IEC61937Context`, codec-specific `spdif_header_*` functions, options `spdif_flags`, `dtshd_rate`, `dtshd_fallback_time`.
- **Dependencies:** codec bitstream parsing (AC3/DTS/AAC/TrueHD), dynamic HD buffering, shared bswap utility.
- **Integration role:** `ff_spdif_muxer` picks encapsulation strategy per codec, emits preamble + payload + zero padding to fixed burst period.
- **Risks/study notes:** DTS-HD/TrueHD paths are complex and timing-sensitive; overflow yields fallback/core-only behavior; malformed input syncwords are hard-fail.

## `sources/multimedia/ffmpeg/libavformat/srtdec.c`
- **Purpose:** Demuxes SubRip (`.srt`) text subtitles.
- **Important symbols/config:** `SRTContext` queue, `get_event_info`, `add_event`, probe timestamp pattern.
- **Dependencies:** shared subtitle queue/text reader (`subtitles.c`), side-data for subtitle positioning.
- **Integration role:** `ff_srt_demuxer` parses whole file into queued timed packets and supports seeking via generic subtitle helpers.
- **Risks/study notes:** Heuristic handling of standalone numeric lines can misclassify edge-case text; robust for common malformed numbering.

## `sources/multimedia/ffmpeg/libavformat/srtenc.c`
- **Purpose:** Muxes subtitle packets to SubRip text.
- **Important symbols/config:** `SRTContext.index`, timestamp formatter, optional position side-data export (`X1/X2/Y1/Y2`).
- **Dependencies:** expects `TEXT` or `SUBRIP` packets with valid `pts/duration`.
- **Integration role:** `ff_srt_muxer` serializes events in numbered SRT blocks.
- **Risks/study notes:** Packets with missing timestamps are dropped with warning; no charset/newline/BOM options implemented.

## `sources/multimedia/ffmpeg/libavformat/srtp.c`
- **Purpose:** SRTP/SRTCP crypto implementation (AES-CTR + HMAC-SHA1) for RTP payloads.
- **Important symbols/config:** `ff_srtp_set_crypto`, key derivation labels, `ff_srtp_encrypt`, `ff_srtp_decrypt`, ROC/sequence handling.
- **Dependencies:** libavutil AES/HMAC/base64, RTP header parsing macros.
- **Integration role:** Core crypto engine used by SRTP protocol wrapper and RTP stack.
- **Risks/study notes:** Replay protection is explicitly TODO; only selected crypto suites supported; strict HMAC mismatch rejection.

## `sources/multimedia/ffmpeg/libavformat/srtp.h`
- **Purpose:** SRTP context and API declarations.
- **Important symbols/config:** `SRTPContext` key material, ROC/index state, encrypt/decrypt setup functions.
- **Dependencies:** AES/HMAC forward declarations.
- **Integration role:** Shared interface between protocol and crypto implementation.
- **Risks/study notes:** State fields (`seq_largest`, `roc`, `rtcp_index`) must remain synchronized per stream direction.

## `sources/multimedia/ffmpeg/libavformat/srtpproto.c`
- **Purpose:** URL protocol wrapper adding SRTP encryption/decryption over RTP transport.
- **Important symbols/config:** AVOptions (`srtp_out_suite/params`, `srtp_in_suite/params`), `SRTPProtoContext`.
- **Dependencies:** RTP URL protocol backend, SRTP crypto helpers.
- **Integration role:** `ff_srtp_protocol` exposes `srtp://...` URLs with transparent secure read/write.
- **Risks/study notes:** Decrypt failures trigger read retry loop; packet size overhead budget (`-14`) is hard-coded and security params must be valid base64 blobs.

## `sources/multimedia/ffmpeg/libavformat/stldec.c`
- **Purpose:** Demuxes Spruce STL text subtitle format.
- **Important symbols/config:** `get_pts` parser for `hh:mm:ss:ff` style, probe skipping comments/BOM.
- **Dependencies:** subtitle queue helpers.
- **Integration role:** `ff_stl_demuxer` parses line-based events into timed subtitle packets (timebase 1/100).
- **Risks/study notes:** Single-line payload model; comments and preamble handling are permissive but format-specific.

## `sources/multimedia/ffmpeg/libavformat/subfile.c`
- **Purpose:** URL protocol exposing a byte-range subview of another URL/file.
- **Important symbols/config:** options `start`/`end`, `SubfileContext.pos`, bounded read/seek logic.
- **Dependencies:** ffurl protocol abstraction, AVOptions.
- **Integration role:** `ff_subfile_protocol` allows `subfile:` URLs for slice-based access without copying.
- **Risks/study notes:** Requires seekability for some operations; end/start validation prevents negative/empty windows.

## `sources/multimedia/ffmpeg/libavformat/subtitles.c`
- **Purpose:** Shared subtitle demux utilities: text decoding, event queueing, sorting, dedup, seek.
- **Important symbols/config:** `FFTextReader`, BOM/UTF16→UTF8 conversion, `FFDemuxSubtitlesQueue`, `ff_subtitles_queue_finalize/seek`.
- **Dependencies:** AVPacket APIs, AVBPrint, AVIO helper contexts.
- **Integration role:** Backbone used by many subtitle demuxers (`srt`, `subviewer`, `stl`, etc.) for consistent packetized output.
- **Risks/study notes:** UTF16 conversion returns 0 on invalid sequences; dedup compares full text+timing; seek logic handles overlapping subtitle durations.

## `sources/multimedia/ffmpeg/libavformat/subtitles.h`
- **Purpose:** Public internal header for subtitle helper types/functions.
- **Important symbols/config:** queue sort modes, UTF type enum, inline `ff_subtitles_next_line`, all helper prototypes.
- **Dependencies:** `avformat`, `AVBPrint`, internal IO context.
- **Integration role:** Compile-time contract for subtitle demuxers and shared helpers.
- **Risks/study notes:** API assumes callers manage queue lifecycle and parsing invariants correctly.

## `sources/multimedia/ffmpeg/libavformat/subviewer1dec.c`
- **Purpose:** Demuxer for SubViewer v1 subtitles.
- **Important symbols/config:** script marker probe, `[DELAY]` handling, event parsing from `[hh:mm:ss]`.
- **Dependencies:** shared subtitle queue.
- **Integration role:** `ff_subviewer1_demuxer` emits subtitle packets with inferred durations from next timestamp.
- **Risks/study notes:** Very format-specific parser; malformed lines can leave duration `-1` until finalize.

## `sources/multimedia/ffmpeg/libavformat/subviewerdec.c`
- **Purpose:** Demuxer for SubViewer subtitles (v2-style timestamps and headers).
- **Important symbols/config:** BOM handling, `read_ts` with variable millisecond precision, metadata/header capture into extradata.
- **Dependencies:** subtitle queue + AVBPrint.
- **Integration role:** `ff_subviewer_demuxer` parses `[INFORMATION]` blocks plus timed multiline subtitle events.
- **Risks/study notes:** Timestamp precision inference is strict; style lines ignored except as header metadata.

## `sources/multimedia/ffmpeg/libavformat/supdec.c`
- **Purpose:** Demuxer for raw HDMV PGS (`.sup`) subtitle streams.
- **Important symbols/config:** `SUP_PGS_MAGIC`, fixed header parse (PTS/DTS), packet length from segment header.
- **Dependencies:** AVIO packet append APIs.
- **Integration role:** `ff_sup_demuxer` outputs key subtitle packets with 90 kHz timebase.
- **Risks/study notes:** Assumes packet begins with `PG` marker; DTS `0` treated as unset due common real-world files.

## `sources/multimedia/ffmpeg/libavformat/supenc.c`
- **Purpose:** Muxer for raw PGS SUP subtitles.
- **Important symbols/config:** segment splitting logic by internal segment length (`AV_RB16(data+1)+3`), writes `PG`+PTS/DTS per segment.
- **Dependencies:** simple AVIO write path.
- **Integration role:** `ff_sup_muxer` serializes HDMV PGS subtitle packets to SUP stream format.
- **Risks/study notes:** Rejects trailing extra bytes and malformed segment lengths; timestamps truncated to 32-bit fields.

## `sources/multimedia/ffmpeg/libavformat/svag.c`
- **Purpose:** Demuxer for Konami PS2 SVAG ADPCM audio.
- **Important symbols/config:** `Svag` probe, header fields (`size`, `sample_rate`, `channels`, `align`), fixed data start at `0x800`.
- **Dependencies:** ADPCM-PSX codec mapping.
- **Integration role:** `ff_svag_demuxer` sets one audio stream and reads `block_align` packets.
- **Risks/study notes:** Strict sanity checks on sample rate/channels/align prevent obvious corrupt headers.

## `sources/multimedia/ffmpeg/libavformat/svs.c`
- **Purpose:** Demuxer for Square SVS ADPCM-PSX audio.
- **Important symbols/config:** `SVS\0` probe, `pitch`→sample-rate conversion (`48000 * pitch / 4096`), fixed stereo/block size.
- **Dependencies:** channel layout helpers, audio duration helper.
- **Integration role:** `ff_svs_demuxer` reads fixed 8192-byte chunks (`32*256`) as packets.
- **Risks/study notes:** Probe is low-confidence (`MAX/3`); final short packet clears corrupt flag for graceful EOF behavior.

## `sources/multimedia/ffmpeg/libavformat/swf.c`
- **Purpose:** Shared SWF video codec tag mapping.
- **Important symbols/config:** `ff_swf_codec_tags` (FLV1, Flash Screen Video, VP6 variants).
- **Dependencies:** codec tag infra.
- **Integration role:** Used by SWF muxer/demuxer for codec identification.
- **Risks/study notes:** Codec coverage limited to legacy SWF-embedded video formats.

## `sources/multimedia/ffmpeg/libavformat/swf.h`
- **Purpose:** SWF shared constants/tag IDs and helpers.
- **Important symbols/config:** tag enum (`TAG_*`), shape flags, object IDs, dummy size/duration constants.
- **Dependencies:** `internal.h`.
- **Integration role:** Central constants for SWF parsing/muxing code.
- **Risks/study notes:** Tag IDs are protocol ABI; wrong IDs produce unreadable files.

## `sources/multimedia/ffmpeg/libavformat/swfdec.c`
- **Purpose:** Demuxer for SWF container with optional zlib-compressed body (`CWS`).
- **Important symbols/config:** `SWFDecContext`, `get_swf_tag`, zlib refill path, dynamic stream creation from tag types.
- **Dependencies:** zlib (optional), FLV tag semantics, palette/rawvideo handling for bitmap tags.
- **Integration role:** `ff_swf_demuxer` scans SWF tags and emits audio/video/image packets for embedded stream content.
- **Risks/study notes:** Highly tag-driven and stateful; malformed length fields can desync parsing; compressed SWF requires build-time zlib support.

## `sources/multimedia/ffmpeg/libavformat/swfenc.c`
- **Purpose:** Muxer for SWF/AVM2 with audio/video embedding.
- **Important symbols/config:** `SWFEncContext`, tag writer helpers (`put_swf_tag/end_tag`), matrix/rect bit-packing, audio FIFO.
- **Dependencies:** codec tag mapping, bit writer, FIFO utilities, FLV frame type flags.
- **Integration role:** `ff_swf_muxer` and `ff_avm2_muxer` generate SWF tags/frames for supported codecs (MP3 + FLV/VP6/FlashSV/PNG/MJPEG).
- **Risks/study notes:** Strict codec/sample-rate constraints; SWF frame count/player limits (16000) are tracked; streamed/non-seekable outputs cannot patch header sizes fully.

## `sources/multimedia/ffmpeg/libavformat/takdec.c`
- **Purpose:** Demuxer for raw TAK audio with metadata/CRC handling.
- **Important symbols/config:** `TAKDemuxContext`, metadata loop (`STREAMINFO`, `LAST_FRAME`, `MD5`, `END`), `tak_check_crc`.
- **Dependencies:** TAK bitstream parser (`libavcodec/tak.h`), APE tag parser, raw demux helpers.
- **Integration role:** `ff_tak_demuxer` parses metadata, configures stream/extradata, then emits raw packets (bounded by last-frame metadata when present).
- **Risks/study notes:** CRC mismatch can be tolerated or fatal depending on `error_recognition`; metadata-driven `data_end` logic changes packet reading behavior significantly.

