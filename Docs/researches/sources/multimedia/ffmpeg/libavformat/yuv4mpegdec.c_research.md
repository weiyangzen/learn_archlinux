# Research: sources/multimedia/ffmpeg/libavformat/yuv4mpegdec.c

Source group: `group-023578-e03c628bc89e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/libavformat/whip.c`
- **Purpose:** FFmpeg WHIP muxer implementing WebRTC ingestion end-to-end: SDP offer/answer over HTTP, ICE/STUN, DTLS, SRTP setup, RTP packetization, RTCP handling (including NACK/RTX), and session teardown.
- **Important symbols/configuration:** `WHIPContext`, `WHIPState` state machine (`INIT`→`READY`/`FAILED`), STUN constants/attrs, SRTP key sizes, RTP payload types (`H264/OPUS/RTX`), options like `handshake_timeout`, `pkt_size`, `ts_buffer_size`, `rtp_history`, `dtls_active`, `authorization`, `cert_file`, `key_file`.
- **Dependencies:** Internal networking/transport (`http.h`, `network.h`, `tls.h`, `srtp.h`, `rtp.h`), H264 parsing (`h264.h`, `avc.h`, `nal.h`), AVIO/URL protocols, HMAC/CRC/base64/random/time utilities.
- **Integration role:** Registers `ff_whip_muxer`; chains RTP muxers per stream (`ff_rtp_muxer`) and uses callbacks to SRTP-encrypt/send packets on UDP; maps FFmpeg encoded packets into live WebRTC publish flow.
- **Risks/notes:** Strict codec constraints (H264 + stereo 48k Opus), single ICE candidate path, fragile SDP parsing via string scans, consent freshness timeout can hard-fail streams, RTX history is bounded and only for video, and several TODOs (candidate expansion, OPUS timestamp issue). High complexity area for regressions across timing/state transitions.

## `sources/multimedia/ffmpeg/libavformat/wsddec.c`
- **Purpose:** Demuxer for WSD (Wideband Single-bit Data), exposing DSD MSB-first audio stream and metadata.
- **Important symbols/configuration:** `wsd_probe`, `wsd_read_header`, `wsd_to_av_channel_layoyt` channel-map helper, text metadata extraction (`get_metadata`), fixed codec `AV_CODEC_ID_DSD_MSBF`.
- **Dependencies:** raw demux path (`rawdec.h`, `ff_raw_read_partial_packet`), channel layout utilities, SMPTE timecode formatter.
- **Integration role:** `ff_wsd_demuxer` provides stream params and seeks to data offset; packet reading delegated to generic raw partial packet reader.
- **Risks/notes:** Channel assignment mapping is partial and warns on reserved/unsupported assignments; parsing assumes specific header layout/version split; metadata fields are fixed-size and space-padded.

## `sources/multimedia/ffmpeg/libavformat/wtv.h`
- **Purpose:** Shared constants and extern declarations for WTV demuxer/muxer/common code.
- **Important symbols/configuration:** sector constants (`WTV_SECTOR_BITS`, `WTV_BIGSECTOR_BITS`), `WTV_PAD8`, UTF-16LE filename keys, many WTV/ASF GUID externs, `ff_video_guids`.
- **Dependencies:** `riff.h`, `asf.h` for GUID/codec mapping types.
- **Integration role:** Contract header used by `wtv_common.c`, `wtvdec.c`, and `wtvenc.c` for GUID identity and filesystem-like layout semantics.
- **Risks/notes:** GUID correctness is critical; any mismatch breaks chunk detection or stream type resolution.

## `sources/multimedia/ffmpeg/libavformat/wtv_common.c`
- **Purpose:** Central GUID/string table definitions shared by WTV demux and mux paths.
- **Important symbols/configuration:** Concrete values for WTV chunk GUIDs, metadata GUIDs, media/format GUIDs, UTF-16LE table names, `ff_video_guids` codec mapping.
- **Dependencies:** `wtv.h` declarations.
- **Integration role:** Single source of truth for GUID comparisons and root table filenames.
- **Risks/notes:** Pure data file; low algorithmic risk but high interoperability sensitivity if constants drift.

## `sources/multimedia/ffmpeg/libavformat/wtvdec.c`
- **Purpose:** Full WTV demuxer, including custom sector/FAT traversal, chunk parser, stream discovery, metadata parsing, packet extraction, and seeking.
- **Important symbols/configuration:** `WtvFile` virtual file reader over sector chains; `WtvContext` timeline/index state; `parse_chunks` chunk dispatcher for many GUIDs; `parse_media_type` stream codec/type resolution.
- **Dependencies:** WTV common GUIDs, ASF metadata conversions, WAV/BMP codec tag helpers, MPEG-TS descriptor parser, AVIO custom context callbacks.
- **Integration role:** `ff_wtv_demuxer` maps complex WTV container internals into FFmpeg streams/packets with seek support via private index.
- **Risks/notes:** Heavy reliance on malformed-file recovery logic; many “known GUID ignore” branches and partial feature handling (encrypted/scrambled warnings); custom filesystem layer increases boundary/overflow risk.

## `sources/multimedia/ffmpeg/libavformat/wtvenc.c`
- **Purpose:** WTV muxer writing timeline chunks, stream descriptors, metadata tables, FAT-like allocation tables, and root directory structure.
- **Important symbols/configuration:** `WtvContext` mux state (`serial`, index buffers, sync pairs), file index enum (`WTV_*` files), chunk writers (`write_chunk_header`, `write_index`, `write_sync`), root table builder, metadata/tag emitters.
- **Dependencies:** WTV GUID tables, WAV/BMP header writers, codec tag/GUID mapping, MPEG-TS helpers, general mux infra.
- **Integration role:** `ff_wtv_muxer` serializes FFmpeg audio/video packets into Windows TV container format and writes supporting index/metadata side-files.
- **Risks/notes:** Complex trailer finalization with backpatching and FAT depth heuristics; assumptions about stream types and timestamp cadence; errors during trailer can corrupt container structure.

## `sources/multimedia/ffmpeg/libavformat/wv.c`
- **Purpose:** Shared WavPack header parser utility used by demux/mux code.
- **Important symbols/configuration:** `ff_wv_parse_header`, `WvHeader` fields fill, validation of magic and block size (`WV_BLOCK_LIMIT`), sets `initial`/`final` flags.
- **Dependencies:** `wv.h`, little-endian readers, FFmpeg error codes.
- **Integration role:** Canonical parser for WavPack block headers across components.
- **Risks/notes:** Minimal but security-relevant validation point; block size bounds enforcement is key.

## `sources/multimedia/ffmpeg/libavformat/wv.h`
- **Purpose:** Shared WavPack container definitions and parser API declaration.
- **Important symbols/configuration:** `WV_HEADER_SIZE`, block flags, block size limit, `WvHeader` struct, `ff_wv_parse_header` prototype.
- **Dependencies:** stdint types.
- **Integration role:** ABI contract between `wv.c`, `wvdec.c`, and `wvenc.c`.
- **Risks/notes:** Small, stable interface; any struct/flag mismatch affects packet interpretation.

## `sources/multimedia/ffmpeg/libavformat/wvdec.c`
- **Purpose:** WavPack demuxer handling block parsing, multiblock packet assembly, stream parameter derivation, and metadata tag discovery.
- **Important symbols/configuration:** `WVContext`, `wv_read_block_header`, optional metadata sub-block parsing for custom rate/channel mask, `wv_read_packet` concatenating blocks until `FINAL_BLOCK`.
- **Dependencies:** shared WavPack parser (`wv.c/h`), APE tag and ID3v1 readers, channel layout helpers.
- **Integration role:** `ff_wv_demuxer` exposes `.wv` streams to decoder with pts/duration from block indices and sample counts.
- **Risks/notes:** Multichannel/custom-rate parsing depends on seekable input for sub-block scanning; strict consistency checks can reject odd files; careful handling near APE tags avoids bogus packets.

## `sources/multimedia/ffmpeg/libavformat/wvedec.c`
- **Purpose:** Demuxer for Psion `.wve` A-law mono audio.
- **Important symbols/configuration:** `wve_probe` signature checks; fixed format setup in `wve_read_header` (`PCM_ALAW`, 8kHz, mono, 8-bit).
- **Dependencies:** generic PCM read/seek helpers.
- **Integration role:** Lightweight container front-end producing packets via `ff_pcm_read_packet`.
- **Risks/notes:** Very format-specific; minimal validation beyond magic/constant fields.

## `sources/multimedia/ffmpeg/libavformat/wvenc.c`
- **Purpose:** Raw WavPack muxer writing incoming WavPack blocks and finalizing total sample count + APE tag.
- **Important symbols/configuration:** `WvMuxContext.samples`, `wv_write_packet` validates each packet header, `wv_write_trailer` backpatches first block `total_samples` if seekable.
- **Dependencies:** shared WavPack parser and APE tag writer.
- **Integration role:** `ff_wv_muxer` for pass-through or remux of WavPack elementary blocks.
- **Risks/notes:** Assumes packet payloads already valid WavPack blocks; non-seekable outputs cannot backpatch total samples.

## `sources/multimedia/ffmpeg/libavformat/xa.c`
- **Purpose:** Demuxer for Maxis XA ADPCM audio files.
- **Important symbols/configuration:** magic variants (`XA00/XAI0/XAJ0`), `MaxisXADemuxContext` byte tracking, fixed packetization (`15 * channels`) and duration per packet (`28` samples).
- **Dependencies:** ADPCM codec id mapping to `AV_CODEC_ID_ADPCM_EA_MAXIS_XA`.
- **Integration role:** `ff_xa_demuxer` translates simple XA header to FFmpeg audio stream and packet boundaries.
- **Risks/notes:** Uses header `out_size` to stop reads; malformed headers can desync expected packetization.

## `sources/multimedia/ffmpeg/libavformat/xmd.c`
- **Purpose:** Demuxer for Konami XMD ADPCM audio.
- **Important symbols/configuration:** compact probe checks, channel/sample-rate parsing, fixed `block_align = 21 * channels`, duration derived from byte length and 32-sample blocks.
- **Dependencies:** generic PCM packet reader path.
- **Integration role:** `ff_xmd_demuxer` prepares stream metadata; packet reading delegated to `ff_pcm_read_packet`.
- **Risks/notes:** Low complexity; format acceptance score is moderate (`MAX/3`), so false positives should be considered.

## `sources/multimedia/ffmpeg/libavformat/xmv.c`
- **Purpose:** Demuxer for Microsoft XMV (WMV2 video + audio tracks), including per-packet multiplex parsing and stream-on-demand creation.
- **Important symbols/configuration:** `XMVDemuxContext`, per-track packet structs, packet header processor, conversion of XMV WMV2 extradata, interleaved fetch logic across video/audio slices.
- **Dependencies:** WAV codec-tag mapping, custom AVIO reads/seeks, memory allocation helpers, RIFF-related codec ids.
- **Integration role:** `ff_xmv_demuxer` exposes XMV’s packetized structure as normal FFmpeg streams with proper offsets and per-frame packet extraction.
- **Risks/notes:** Several heuristics/workarounds (video size correction by `audio_track_count*4`, 5.1 ADPCM unsupported warning, endian-swapping WMV2 payload words); complex offset math is bug-prone.

## `sources/multimedia/ffmpeg/libavformat/xvag.c`
- **Purpose:** Demuxer for Sony PS3 XVAG audio (primarily PSX ADPCM, with MP3 detection fallback).
- **Important symbols/configuration:** endian autodetect via offset sanity, codec switch (`0x1c` => `ADPCM_PSX`), optional MP3 header sniff (`0xFFFB`) that changes codec/parser behavior.
- **Dependencies:** byte-swap utils, channel sanity via `FF_SANE_NB_CHANNELS`, parser flags via `internal.h`.
- **Integration role:** `ff_xvag_demuxer` creates one audio stream and fixed-size packet reads by `block_align`.
- **Risks/notes:** Endianness heuristic could misclassify edge files; codec coverage limited.

## `sources/multimedia/ffmpeg/libavformat/xwma.c`
- **Purpose:** Demuxer for RIFF/XWMA with WMA codecs, handling fmt/dpds/data chunks, synthetic extradata, and seek index creation from `dpds`.
- **Important symbols/configuration:** `XWMAContext.data_end`, bitrate normalization for WMAv2 corner cases, fake extradata generation for WMAPro/WMAv2 when absent, optional index construction from decoded-byte table.
- **Dependencies:** RIFF parsing, WAV header parser, codec/tag utilities, index entry creation APIs.
- **Integration role:** `ff_xwma_demuxer` converts XAudio2 container into decodable WMA streams with improved duration/seeking behavior.
- **Risks/notes:** Relies on assumptions about block alignment and chunk ordering; synthetic extradata is heuristic but necessary for decoder compatibility.

## `sources/multimedia/ffmpeg/libavformat/yop.c`
- **Purpose:** Demuxer for Psygnosis YOP files carrying paired audio/video data per frame.
- **Important symbols/configuration:** `YopDecContext` with cached video packet, alternating `odd_frame` flag, derived sizes (`palette`, `audio_block_length`, frame payload), custom seek by fixed frame size.
- **Dependencies:** ADPCM IMA APC audio and `AV_CODEC_ID_YOP` video decoder expectations.
- **Integration role:** `ff_yop_demuxer` outputs two streams and alternates packet delivery (audio first, cached video next).
- **Risks/notes:** Tight coupling to frame layout constants (e.g., 920 audio bytes minimum); partial/truncated frame handling can drop cached video packet.

## `sources/multimedia/ffmpeg/libavformat/yuv4mpeg.h`
- **Purpose:** Shared constants for YUV4MPEG demux/mux.
- **Important symbols/configuration:** `Y4M_MAGIC`, `Y4M_FRAME_MAGIC`, `Y4M_FRAME_MAGIC_LEN`.
- **Dependencies:** none beyond include usage.
- **Integration role:** Common token definitions preventing string drift between encoder/decoder.
- **Risks/notes:** Minimal.

## `sources/multimedia/ffmpeg/libavformat/yuv4mpegdec.c`
- **Purpose:** YUV4MPEG (`.y4m`) demuxer parsing stream header/options and frame headers, outputting rawvideo packets with derived PTS.
- **Important symbols/configuration:** header parsers for `W/H/F/A/C/I/X...` tokens, broad pixel-format table, chroma location handling, color range parsing (`XCOLORRANGE`), fixed `packet_size = image_size + frame_magic_len`.
- **Dependencies:** image buffer sizing, AVStream/rawvideo setup, `yuv4mpeg.h` constants.
- **Integration role:** `ff_yuv4mpegpipe_demuxer` maps textual framing protocol to binary frame packets and supports timestamp-based seek via fixed packet size.
- **Risks/notes:** Header parser is strict and can reject uncommon vendor extensions; packet sizing assumes stable per-frame payload size after header parsing.

## `sources/multimedia/ffmpeg/libavformat/yuv4mpegenc.c`
- **Purpose:** YUV4MPEG muxer writing stream header and per-frame `FRAME\n` records for rawvideo or wrapped AVFrame input.
- **Important symbols/configuration:** `yuv4_init` pix_fmt gatekeeping by compliance level, header synthesis (`C...`, `XYSCSS`, `XCOLORRANGE`, interlace flags), planar frame write loop using pixel format descriptor.
- **Dependencies:** frame/pixdesc utilities, mux infra, shared `yuv4mpeg.h`.
- **Integration role:** `ff_yuv4mpegpipe_muxer` enables FFmpeg outputs compatible with mjpegtools/y4m pipelines, including nonstandard high-bit-depth modes under relaxed strictness.
- **Risks/notes:** Many pixel formats are nonstandard and require `-strict -1`; writing assumes non-interleaved planes and matching frame dimensions.

