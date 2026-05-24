# Research: sources/multimedia/ffmpeg/libavformat/flacenc_header.c

Source group: `group-023553-72b8be94c2f6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/libavformat/flac_picture.c`
- **Purpose:** Parses FLAC `METADATA_BLOCK_PICTURE` blocks and converts them into FFmpeg attached-picture streams.
- **Important symbols/config:** `ff_flac_parse_picture()`, `MAX_TRUNC_PICTURE_SIZE`, `truncate_workaround`, `RETURN_ERROR`, `ff_id3v2_mime_tags`, `ff_id3v2_picture_types`.
- **Dependencies:** Uses bytestream helpers, ID3v2 MIME/type tables, `ff_add_attached_pic()`, `ffio_read_size()`, PNG signature check (`PNGSIG`).
- **Integration role:** Called by FLAC demuxers when picture metadata is encountered; sets `codecpar` fields and stream metadata (`comment`/`title`).
- **Risks:** In-place NUL termination via `((uint8_t*)g.buffer)[-4]` is brittle; truncation workaround reads extra bytes from `s->pb`; malformed lengths can trigger early exits.
- **Study notes:** Good example of defensive metadata parsing plus compatibility hacks for historical muxer bugs.

## `sources/multimedia/ffmpeg/libavformat/flac_picture.h`
- **Purpose:** Public declaration for FLAC picture parsing utility.
- **Important symbols/config:** `ff_flac_parse_picture(...)`, `RETURN_ERROR(code)` macro.
- **Dependencies:** Requires `AVFormatContext`/`AV_INPUT_BUFFER_PADDING_SIZE` contract from `avformat.h`.
- **Integration role:** Shared internal API between FLAC demux logic and picture parser implementation.
- **Risks:** Macro-based control flow (`RETURN_ERROR`) depends on local `ret`/`fail` labels in caller scope.
- **Study notes:** Header documents ownership transfer semantics for `*buf`, which is critical for avoiding double-free.

## `sources/multimedia/ffmpeg/libavformat/flacdec.c`
- **Purpose:** Raw FLAC demuxer: probing, metadata block parsing, packet reading, optional seek support.
- **Important symbols/config:** `FLACDecContext`, `flac_read_header`, `flac_probe`, `flac_seek`, `flac_read_timestamp`, `SEEKPOINT_SIZE`, `found_seektable`.
- **Dependencies:** FLAC parser/metadata helpers, Vorbis comment parser, replaygain export, raw packet reader, picture parser.
- **Integration role:** Registers `ff_flac_demuxer`; creates primary audio stream plus optional chapters/attached pictures/seek index.
- **Risks:** Complex metadata branching; strictness flags alter error behavior; seek quality depends on seektable presence and `AVFMT_FLAG_FAST_SEEK`.
- **Study notes:** Handles “headerless/raw frame” fallback by sniffing sync-like bits and setting time base heuristically.

## `sources/multimedia/ffmpeg/libavformat/flacenc.c`
- **Purpose:** Raw FLAC muxer with metadata/header writing, attached picture handling, and delayed streaminfo rewrite.
- **Important symbols/config:** `FlacMuxerContext`, `write_header` option, `flac_write_picture`, `flac_finish_header`, queued audio packets while waiting for pics.
- **Dependencies:** FLAC header writer (`ff_flac_write_header`), Vorbis comment writer, ID3v2 picture mappings, packet list utilities.
- **Integration role:** Registers `ff_flac_muxer`; ensures one FLAC audio stream plus optional attached picture streams.
- **Risks:** Picture block length capped by 24-bit metadata size; queue flush behavior on memory pressure; header rewrite requires seekable output.
- **Study notes:** Strong example of muxer-side policy validation (duplicate picture type checks, 32x32 PNG icon rule).

## `sources/multimedia/ffmpeg/libavformat/flacenc.h`
- **Purpose:** Declarations for FLAC header writer/shared layout utility.
- **Important symbols/config:** `ff_flac_write_header`, `ff_flac_is_native_layout`.
- **Dependencies:** `AVIOContext`, channel layout constants.
- **Integration role:** Shared between FLAC muxer core and header helper unit.
- **Risks:** Minimal; callers must validate extradata and channel-mask semantics.
- **Study notes:** Splits reusable FLAC-header logic from muxer state machine.

## `sources/multimedia/ffmpeg/libavformat/flacenc_header.c`
- **Purpose:** Writes FLAC stream marker + STREAMINFO block; checks if channel layout is FLAC-native.
- **Important symbols/config:** `ff_flac_write_header()`, hardcoded 8-byte preamble, `ff_flac_is_native_layout()`.
- **Dependencies:** FLAC constants (`FLAC_STREAMINFO_SIZE`), channel-layout macros.
- **Integration role:** Utility used by FLAC muxer during initial header emission and layout tagging decisions.
- **Risks:** Rejects too-small extradata only; assumes extradata is valid STREAMINFO content.
- **Study notes:** Small but central for deterministic FLAC header structure.

## `sources/multimedia/ffmpeg/libavformat/flic.c`
- **Purpose:** Demuxes FLI/FLC/FLX animations, including game-specific variants (Magic Carpet, TFTD with audio chunks).
- **Important symbols/config:** `FlicDemuxContext`, magic constants, `flic_read_header`, `flic_read_packet`, `flic_read_seek`.
- **Dependencies:** Core demux APIs, endian readers, index entry support.
- **Integration role:** Registers `ff_flic_demuxer`; creates video stream and optional PCM-U8 mono audio stream for TFTD files.
- **Risks:** Variant-specific heuristics; chunk skipping trusts sizes; special-case hacks for malformed dimensions.
- **Study notes:** Useful case study in legacy format variance and mixed video/audio chunk parsing.

## `sources/multimedia/ffmpeg/libavformat/flv.h`
- **Purpose:** Shared FLV constants/enums for demuxer/muxer implementations.
- **Important symbols/config:** Tag type enums, codec IDs, frame/audio masks, enhanced-RTMP packet types, AMF data type enum.
- **Dependencies:** None beyond C headers; consumed by FLV encoder/decoder modules.
- **Integration role:** Canonical bit-level contract across FLV read/write paths.
- **Risks:** Protocol evolution pressure (enhanced FLV extensions) can make constants stale if not synchronized.
- **Study notes:** Central reference for interpreting packed FLV header/tag fields.

## `sources/multimedia/ffmpeg/libavformat/flvdec.c`
- **Purpose:** Full FLV/live_FLV/KUX demuxer with AMF metadata parsing, dynamic stream creation, enhanced FLV support, resync logic.
- **Important symbols/config:** `FLVContext`, `flv_read_packet`, `amf_parse_object`, `parse_keyframes_index`, `resync`, `flv_parse_mod_ex_data`, demux options (`flv_metadata`, `flv_full_metadata`, `flv_ignore_prevtag`).
- **Dependencies:** `flv.h`, AMF parsing helpers, side-data APIs for HDR metadata, index utilities, codec parameter update paths.
- **Integration role:** Main ingest path for legacy and enhanced FLV ecosystems; feeds stream creation, extradata updates, and packet side data.
- **Risks:** High parser complexity; many fallback paths; trust/no-trust mode for prev tag sizes and metadata can alter robustness.
- **Study notes:** Key area for compatibility behavior and potential fuzzing focus due to deep nested parsing and resynchronization.

## `sources/multimedia/ffmpeg/libavformat/flvenc.c`
- **Purpose:** FLV muxer supporting legacy FLV plus enhanced FLV codecs/multitrack and metadata/index writing.
- **Important symbols/config:** `FLVContext`, `FLVFlags` (`aac_seq_header_detect`, `no_metadata`, `add_keyframe_index`, etc.), codec tag tables, `flv_write_packet`, `flv_write_codec_header`, `write_metadata`.
- **Dependencies:** `flv.h`, codec-specific config writers (`avcc/hvcc/vvcc/av1c/vpcc`), NAL conversion helpers, side-data metadata handling.
- **Integration role:** Produces FLV output with stream headers, metadata tags, optional keyframe index, optional EOS tags, and midstream extradata refresh.
- **Risks:** Large branching matrix by codec/track mode; strict DTS/PTS assumptions; metadata/keyframe-index rewrite requires seekable output.
- **Study notes:** Critical reference for enhanced FLV packetization and multitrack encoding behavior.

## `sources/multimedia/ffmpeg/libavformat/format.c`
- **Purpose:** Core format lookup/probing/guessing utilities for demuxers and muxers.
- **Important symbols/config:** `av_guess_format`, `av_guess_codec`, `av_find_input_format`, `av_probe_input_format3`, `av_probe_input_buffer2`, ID3-skipping probe logic.
- **Dependencies:** Component registry iterators, URL decomposition, ID3v2 helpers, AVIO probe buffering/rewind.
- **Integration role:** Front door of format auto-detection and output format/codec inference.
- **Risks:** Probe-score ties return `NULL`; low-score detections can mis-detect; probe-size policy affects startup latency/accuracy.
- **Study notes:** Understanding this file is key to diagnosing “wrong demuxer selected” issues.

## `sources/multimedia/ffmpeg/libavformat/framecrcenc.c`
- **Purpose:** Test muxer writing per-packet CRC summaries (and side-data CRC summaries) for regression workflows.
- **Important symbols/config:** `framecrc_write_header`, `framecrc_write_packet`, endian-stable side-data handling paths.
- **Dependencies:** Adler32, packet side-data APIs, shared framehash header writer.
- **Integration role:** Deterministic textual output for codec/format validation in FATE-like tests.
- **Risks:** Side-data coverage is selective; some IAMF side-data types intentionally produce zero CRC.
- **Study notes:** Big-endian normalization logic is notable for cross-platform reproducibility.

## `sources/multimedia/ffmpeg/libavformat/framehash.c`
- **Purpose:** Shared header-writing utility for frame hash/CRC muxers.
- **Important symbols/config:** `ff_framehash_write_header`.
- **Dependencies:** Channel layout description, codec/media type naming, version identifier.
- **Integration role:** Emits consistent stream metadata preamble for hash-based muxers.
- **Risks:** Fails if channel layout description fails; otherwise low complexity.
- **Study notes:** Small foundational helper used by multiple testing muxers.

## `sources/multimedia/ffmpeg/libavformat/frmdec.c`
- **Purpose:** Demuxer for Megalux `.frm` single-frame raw image format.
- **Important symbols/config:** `frm_pix_fmt_tags`, `FrmContext.count`, `frm_read_header`, `frm_read_packet`.
- **Dependencies:** Rawvideo codec params, image buffer size helper.
- **Integration role:** Produces one rawvideo packet then EOF.
- **Risks:** Minimal validation beyond dimensions/format tag; assumes payload size matches computed frame size.
- **Study notes:** Includes BGRA alpha inversion quirk (`0xFF - alpha`) specific to source format semantics.

## `sources/multimedia/ffmpeg/libavformat/fsb.c`
- **Purpose:** Demuxer for FMOD Sample Bank (FSB3/FSB4) audio containers.
- **Important symbols/config:** `fsb_probe`, `fsb_read_header`, version/format switches, codec mapping (PCM/IMA PSX/THP/XMA2), THP coefficient extradata building.
- **Dependencies:** Endian read helpers, extradata alloc helpers, raw packet reading.
- **Integration role:** Converts FSB headers to standard FFmpeg audio stream params and packetization.
- **Risks:** Limited format coverage (`PATCHWELCOME` for unknown versions/formats); many fixed-offset reads.
- **Study notes:** Good example of format-version-specific header interpretation and codec-specific block handling.

## `sources/multimedia/ffmpeg/libavformat/ftp.c`
- **Purpose:** FTP URLProtocol implementation for read/write/seek, directory listing, delete/move over control+data sockets.
- **Important symbols/config:** `FTPContext`, connection state machine (`READY`, `DOWNLOADING`, etc.), commands (`USER/PASS/PASV/EPSV/RETR/STOR/REST/MLSD/NLST`), options (`timeout`, `ftp-user`, `ftp-password`, `ftp-write-seekable`).
- **Dependencies:** URLProtocol APIs, TCP backend, URL parsing/decoding, AVOption system, directory entry helpers.
- **Integration role:** Network transport layer used by FFmpeg I/O subsystem when `ftp://` URLs are opened.
- **Risks:** Server-behavior variability (nonstandard codes, ABOR behavior, passive-mode parsing); reconnection logic is complex; credentials must avoid CRLF.
- **Study notes:** Valuable for understanding FFmpeg protocol abstraction and robust command-response handling.

## `sources/multimedia/ffmpeg/libavformat/fwse.c`
- **Purpose:** Demuxer for Capcom MT Framework sound (`FWSE`) files.
- **Important symbols/config:** `fwse_probe`, `fwse_read_header`, version checks (2/3), channel checks (mono/stereo), codec set to `ADPCM_IMA_MTF`.
- **Dependencies:** PCM demux packet helper (`ff_pcm_read_packet`), endian readers, channel layout helpers.
- **Integration role:** Lightweight header parser + generic packet reader bridge.
- **Risks:** Assumes fixed layout and `start_offset` correctness; limited validation beyond basic bounds.
- **Study notes:** Simple format adapter pattern: parse header then delegate packet reads.

## `sources/multimedia/ffmpeg/libavformat/g722.c`
- **Purpose:** Raw G.722 demuxer setup.
- **Important symbols/config:** `g722_read_header`, fixed params: mono, 16kHz, 4 bits/sample.
- **Dependencies:** Raw demux packet reader (`ff_raw_read_partial_packet`), raw demuxer class.
- **Integration role:** Registers `ff_g722_demuxer` for elementary stream ingestion.
- **Risks:** No payload-level validation; relies on downstream decoder correctness.
- **Study notes:** Canonical minimal raw audio demuxer template.

## `sources/multimedia/ffmpeg/libavformat/g723_1.c`
- **Purpose:** Demuxer for G.723.1 framed bitstreams with frame-size derived from first byte mode bits.
- **Important symbols/config:** `frame_size[4]`, `g723_1_init`, `g723_1_read_packet`, fixed `duration=240` samples/frame.
- **Dependencies:** AVIO byte reads, packet alloc helpers, mono 8kHz stream setup.
- **Integration role:** Converts raw G.723.1 bytestream to packetized frames for decoder consumption.
- **Risks:** Truncated frame handling returns EOF/error after packet alloc; frame size trusts low 2 bits.
- **Study notes:** Demonstrates compact frame-based demux logic with static mode-to-size mapping.

