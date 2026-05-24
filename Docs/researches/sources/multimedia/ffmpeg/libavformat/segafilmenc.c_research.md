# Research: sources/multimedia/ffmpeg/libavformat/segafilmenc.c

Source group: `group-023573-77ed1183a69f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/libavformat/sapdec.c`
- **Purpose:** SAP (RFC 2974) demuxer that listens for UDP SAP announcements, extracts SDP, opens an internal SDP demuxer, and forwards RTP media packets.
- **Key symbols/config:** `SAPState` (`ann_fd`, `sdp_ctx`, `hash`, `sdp`, `eof`), default announce host `224.2.127.254`, default port `9875`, MIME check for `application/sdp`.
- **Dependencies:** FFmpeg network/url stack (`ff_network_init`, `ffurl_open_whitelist`, `ffurl_read`), SDP demuxer (`av_find_input_format("sdp")`, `avformat_open_input`), `poll()` for async deletion notice handling.
- **Integration role:** Acts as control-plane bootstrap: SAP announces session; actual media parsing is delegated to nested SDP/RTP contexts.
- **Risks/quirks:** Deletion handling matches only SAP hash (comment notes source IP should also be checked); limited SAP validation; malformed announcements can loop until valid packet arrives.
- **Study notes:** Good example of “demuxer chaining” (`sap` -> `sdp` -> RTP payload demuxers) and dynamic stream propagation when `AVFMTCTX_NOHEADER`.

### `sources/multimedia/ffmpeg/libavformat/sapenc.c`
- **Purpose:** SAP muxer that creates RTP chain outputs per stream and periodically multicasts SAP+SDP announcements.
- **Key symbols/config:** `SAPState` (`ann`, `ann_size`, `ann_fd`, `last_time`), options in URL query: `announce_port`, `same_port`, `ttl`, `announce_addr`; sends deletion announcement on close by setting SAP delete bit.
- **Dependencies:** RTP chain mux (`ff_rtp_chain_mux_open`), SDP generation (`av_sdp_create`), UDP announce socket via `ffurl_open_whitelist`.
- **Integration role:** Output-side companion to `sapdec`; orchestrates media RTP endpoints + out-of-band session announcement packet.
- **Risks/quirks:** Fixed announcement buffer size (`8192`); fails if SDP exceeds packet max size; periodic announce every 5s tied to packet writes.
- **Study notes:** Watch interplay between per-stream RTP contexts and global SAP packet lifecycle; title metadata is propagated into first SDP context.

### `sources/multimedia/ffmpeg/libavformat/sauce.c`
- **Purpose:** Shared SAUCE metadata parser for text/art-related demuxers, reading trailing 128-byte SAUCE block and optional comments block.
- **Key symbols/config:** `ff_sauce_read(avctx, fsize, got_width, get_height)`, macro `GET_SAUCE_META`, width/height derivation from `(datatype,filetype,t1,t2)`.
- **Dependencies:** AVIO seek/read, metadata dict APIs (`av_dict_set`), stream codecpar update.
- **Integration role:** Utility called by demuxers needing SAUCE metadata and file-size trimming.
- **Risks/quirks:** Returns `-1` for many non-SAUCE conditions (soft-fail style); assumes stream 0 exists when setting dimensions; comment block allocation scales with `nb_comments`.
- **Study notes:** Important for understanding how FFmpeg separates reusable metadata readers from container demuxers.

### `sources/multimedia/ffmpeg/libavformat/sauce.h`
- **Purpose:** Public internal header exposing `ff_sauce_read`.
- **Key symbols/config:** Function contract documents `fsize` reduction and optional width/height extraction behavior.
- **Dependencies:** `AVFormatContext` only.
- **Integration role:** Small glue API for demuxers that parse SAUCE side metadata.
- **Risks/quirks:** Doc comment says “got_width set if SAUCE reported height” (wording mismatch vs variable name/behavior).
- **Study notes:** Minimal header; behavior details are in `sauce.c`.

### `sources/multimedia/ffmpeg/libavformat/sbcdec.c`
- **Purpose:** Raw SBC demuxer registration only.
- **Key symbols/config:** `ff_sbc_demuxer`, extensions `sbc,msbc`, `raw_codec_id = AV_CODEC_ID_SBC`.
- **Dependencies:** Generic raw audio helpers (`ff_raw_audio_read_header`, `ff_raw_read_partial_packet`, `FFRawDemuxerContext`).
- **Integration role:** Thin wrapper plugging SBC into the generic raw demux path.
- **Risks/quirks:** No format-level validation beyond extension/probing behavior of raw demux path.
- **Study notes:** Useful baseline for “minimal demuxer” structure.

### `sources/multimedia/ffmpeg/libavformat/sbgdec.c`
- **Purpose:** Demuxes SBaGen script files by parsing DSL-like text, expanding timed synth events, and encoding interval graph into `FFWAVESYNTH` extradata.
- **Key symbols/config:** Large parser/generator pipeline: `parse_script` -> `expand_script` -> `generate_intervals` -> `encode_intervals`; options `sample_rate`, `frame_size`, `max_file_size`; many synth/fade/timestamp structs.
- **Dependencies:** AVBPrint whole-file read, custom lexer/parser, timestamp math, stream generation with synthetic packets (`sbg_read_packet` emits tiny control packets).
- **Integration role:** Front-end script compiler feeding the `ffwavesynth` decoder rather than carrying PCM data directly.
- **Risks/quirks:** Multiple unimplemented script features return `AVERROR_PATCHWELCOME` (`immediate`, `preprogrammed`, `waveXX`, some synth types); mixed NOW/absolute timing has warning and timezone sensitivity.
- **Study notes:** Complex but self-contained; good case study in container-as-control-language design inside libavformat.

### `sources/multimedia/ffmpeg/libavformat/sccdec.c`
- **Purpose:** Demuxes Scenarist SCC caption text into EIA-608 subtitle packets.
- **Key symbols/config:** `SCCContext` with `FFDemuxSubtitlesQueue`; `scc_probe` checks header `Scenarist_SCC V1.0`; `convert()` parses hex nibbles; mid-line split logic on control words.
- **Dependencies:** Subtitle text helpers (`ff_text_*`, `ff_subtitles_*`), queue finalization/read packet common path.
- **Integration role:** Converts line-oriented SCC transcript into timestamped binary caption triplets (`0xfc + cc bytes`).
- **Risks/quirks:** Time conversion uses `fs * 33ms` approximation; special handling around `9420`/`942f`/`942c` transitions is heuristic and format-specific.
- **Study notes:** Demonstrates subtitle demux pre-queue model where full file is parsed in header phase.

### `sources/multimedia/ffmpeg/libavformat/sccenc.c`
- **Purpose:** Writes EIA-608 subtitle packets into Scenarist SCC text format.
- **Key symbols/config:** `SCCContext` tracks previous timestamp fields and line state (`inside`, `n`); writes file preamble and timestamped hex words.
- **Dependencies:** AVIO text output, packet parsing of `0xfc` triplets.
- **Integration role:** Inverse of `sccdec`, serializer from CC packet stream to SCC script.
- **Risks/quirks:** Drops packets without PTS; frame number computed by `pts_ms/33`; line grouping behavior depends on timestamp changes and payload content.
- **Study notes:** Good paired read with `sccdec` for round-trip behavior and timestamp quantization.

### `sources/multimedia/ffmpeg/libavformat/scd.c`
- **Purpose:** Experimental demuxer for Square Enix SCD audio container with multiple tracks.
- **Key symbols/config:** `SCDHeader`, `SCDOffsetTable`, `SCDTrackHeader`, IDs for PCM/OGG/MP3/MS_ADPCM; strict compliance gate requires `-strict experimental`.
- **Dependencies:** Big-endian table parsing, stream metadata injection (`start`, `loop_start`, `loop_end`), per-track round-robin read.
- **Integration role:** Maps table-driven proprietary structure into multiple FFmpeg streams and packets.
- **Risks/quirks:** Only version 3 accepted; only PCM/MP3 handled meaningfully; others request sample; possible odd MP3 sample-rate workaround (`+1`) is game-specific.
- **Study notes:** Read with attention to offset-table reading and how unknown fields are preserved/ignored pragmatically.

### `sources/multimedia/ffmpeg/libavformat/sctp.c`
- **Purpose:** URLProtocol backend for SCTP sockets (`sctp://host:port?...`) with optional stream-id framing.
- **Key symbols/config:** `SCTPContext` options: `listen`, `timeout`, `listen_timeout`, `max_streams`; custom `ff_sctp_recvmsg`/`ff_sctp_send` wrappers using ancillary data.
- **Dependencies:** System SCTP headers/APIs, FFmpeg network helpers (`ff_socket`, `ff_listen_connect/bind`), `poll`.
- **Integration role:** Transport layer for protocols needing SCTP; exposes socket as FFmpeg URL protocol.
- **Risks/quirks:** On error path often collapses to generic `EIO`; stream-id mode prepends 2 bytes and enforces size>=2; limited event subscription/handling.
- **Study notes:** Important for understanding FFmpeg protocol abstraction and blocking/nonblocking wait model.

### `sources/multimedia/ffmpeg/libavformat/sdns.c`
- **Purpose:** Demuxer for Xbox SDNS files, exposing data as XMA1 frames.
- **Key symbols/config:** `sdns_probe` validates magic and sane sample rate/channels; fixed packet size `2048`; seeks data start to `0x1000`.
- **Dependencies:** Channel layout defaults, extradata construction (`8 + 20 * ((channels+1)/2)`), generic packet read.
- **Integration role:** Thin parser that synthesizes codec extradata needed by downstream XMA decoder.
- **Risks/quirks:** Hardcoded block alignment and header offsets assume canonical file layout.
- **Study notes:** Good example of demuxer that mostly manufactures decoder configuration.

### `sources/multimedia/ffmpeg/libavformat/sdp.c`
- **Purpose:** SDP generator for RTP outputs (`av_sdp_create`, `ff_sdp_write_media`) with codec-specific `rtpmap/fmtp` formatting.
- **Key symbols/config:** Many extradata converters (`extradata2psets`, `_hevc`, `_av1`, `xiph_extradata2config`, `latm_context2config`), session-level writer, destination/TTL parsing.
- **Dependencies:** RTP payload mapping (`ff_rtp_get_payload_type`), codec extradata parsers (AVC/HEVC/AV1/Xiph), network address resolution.
- **Integration role:** Central glue between muxer stream codec params and standards-compliant SDP text.
- **Risks/quirks:** Sensitive to extradata correctness/size; many codec branches return `ENOSYS/INVALIDDATA` for unsupported conditions; sizable string-assembly surface.
- **Study notes:** Critical file for RTP/SAP/RTSP interoperability; codec branch behavior strongly affects client compatibility.

### `sources/multimedia/ffmpeg/libavformat/sdr2.c`
- **Purpose:** SDR2 demuxer producing one H.264 video stream + one mono PCM stream.
- **Key symbols/config:** Fixed first payload offset `FIRST=0xA8`; injects hardcoded SPS/PPS `header[24]` into first video packet.
- **Dependencies:** Simple binary parsing, packet slicing by per-chunk `next` field.
- **Integration role:** Adapts proprietary interleaved chunk stream into standard FFmpeg packet streams.
- **Risks/quirks:** Hardcoded H.264 header may mismatch some files; limited integrity checks; assumptions on chunk structure (`next > 52`).
- **Study notes:** Compact legacy-format demuxer with custom bootstrap behavior.

### `sources/multimedia/ffmpeg/libavformat/sdsdec.c`
- **Purpose:** Demuxer for MIDI Sample Dump Standard (SDS) sample transfers.
- **Key symbols/config:** `SDSContext` chooses unpacker (`byte2_read/byte3_read/byte4_read`) by bit depth; codec output `PCM_U32LE`; packetized SysEx framing checks.
- **Dependencies:** 7-bit packed sample decoding, SDS 3-byte period decode macro, fixed 120-byte payload blocks.
- **Integration role:** Converts MIDI SysEx dump packets into linear PCM sample packets.
- **Risks/quirks:** Minimal validation beyond framing markers; no checksum verification beyond skipping checksum byte.
- **Study notes:** Useful for understanding packed MIDI sample representations and FFmpeg demux decode staging.

### `sources/multimedia/ffmpeg/libavformat/sdxdec.c`
- **Purpose:** Sample Dump eXchange (SDX) demuxer for mono PCM.
- **Key symbols/config:** Scans header for `0x1a` marker, reads depth and sample rate, maps depth to unsigned PCM codec IDs.
- **Dependencies:** Generic PCM packet/seek helpers (`ff_pcm_read_packet`, `ff_pcm_read_seek`).
- **Integration role:** Header parser + configuration setup; data path delegated to PCM helpers.
- **Risks/quirks:** Rigid header assumptions; supports only 8/16/24/32-bit depths.
- **Study notes:** Another “thin demuxer over common PCM backend” pattern.

### `sources/multimedia/ffmpeg/libavformat/seek.c`
- **Purpose:** Core seeking/index infrastructure used by many demuxers (`av_seek_frame`, `avformat_seek_file`, binary/generic search, index management).
- **Key symbols/config:** `ff_add_index_entry`, `ff_index_search_timestamp`, `ff_seek_frame_binary`, `ff_gen_search`, `ff_read_frame_flush`, `ff_configure_buffers_for_index`.
- **Dependencies:** Stream index arrays in `FFStream`, demuxer callbacks (`read_seek`, `read_seek2`, `read_timestamp`), AVIO seek/read.
- **Integration role:** Shared engine that mediates between container-specific capabilities and API-level seek semantics.
- **Risks/quirks:** Complex edge-case logic for keyframes, relative timestamps, sparse indexes, and fallback paths; correctness depends heavily on demuxer callback quality.
- **Study notes:** High-value file for debugging seek bugs; understand callback precedence and flag semantics first.

### `sources/multimedia/ffmpeg/libavformat/segafilm.c`
- **Purpose:** Demuxer for Sega FILM/CPK, parsing FILM/FDSC/STAB headers and sample table.
- **Key symbols/config:** `FilmDemuxContext`, `film_sample` table with per-sample stream/offset/pts/keyframe; codec mapping to Cinepak/raw video and PCM/ADX audio.
- **Dependencies:** Big-endian chunk parsing, index entry creation for video (`av_add_index_entry`), per-sample packet reads.
- **Integration role:** Converts chunked game-media file with shared sample table into interleaved FFmpeg packets.
- **Risks/quirks:** Format version branching (Lemmings special case); rawvideo only supports specific bpp assumptions; sample count drives memory use.
- **Study notes:** Strong example of explicit sample-table demuxing and derived audio/video duration counters.

### `sources/multimedia/ffmpeg/libavformat/segafilmenc.c`
- **Purpose:** Muxer for Sega FILM/CPK; writes payload first, then constructs and backfills FILM/FDSC/STAB header at trailer time.
- **Key symbols/config:** `FILMOutputContext` with dyn-buf `header`; `film_write_packet` appends STAB entries; `film_write_header` finalizes/chunk-writes reserved header.
- **Dependencies:** Dynamic AVIO buffer, `ff_format_shift_data` for header insertion, codec constraints (Cinepak/rawvideo + PCM/ADX audio).
- **Integration role:** Reverse path of `segafilm.c`, enabling export to game container.
- **Risks/quirks:** Requires RGB24 for video; Sega Cinepak packet-size rewriting is format-specific and fragile if upstream packets are unusual.
- **Study notes:** Good reference for muxers that cannot know header fields until all packets are seen.

### `sources/multimedia/ffmpeg/libavformat/segment.c`
- **Purpose:** Generic segment muxer (`segment`, `stream_segment`) that splits output by time/frame/clock and writes optional list manifests (flat/csv/m3u8/ffconcat).
- **Key symbols/config:** `SegmentContext` (many options), segment lifecycle (`segment_start/end`), list handling (`segment_list_open`, entries linked list), stream selection (`reference_stream`).
- **Dependencies:** Child mux context cloning/chaining, packet timestamp rescaling/reset logic, file IO/rename behavior, AVOptions parser.
- **Integration role:** Core infrastructure behind FFmpeg’s non-HLS-specific segmentation workflows and list generation.
- **Risks/quirks:** Large option surface with interacting constraints; keyframe-based split behavior can surprise users; clocktime splitting and timestamp resets are easy misconfigure.
- **Study notes:** Focus on split condition in `seg_write_packet` and how `reference_stream` governs cut points; list mode differences matter operationally.

### `sources/multimedia/ffmpeg/libavformat/serdec.c`
- **Purpose:** Demuxer for SER astronomical raw video files.
- **Key symbols/config:** `SERDemuxerContext` (`framerate` option), color/depth/endian -> pixel format mapping, fixed header length processing and frame count usage.
- **Dependencies:** Rawvideo stream setup, image buffer size calc (`av_image_get_buffer_size`), sequential packet reads.
- **Integration role:** Exposes SER frames as rawvideo packets with configured time base.
- **Risks/quirks:** Unsupported `color_id` returns patchwelcome; end-of-data computed from header frame count and packet size, so malformed headers can truncate/overrun logical stream.
- **Study notes:** Straightforward parser; pixel format mapping table is the critical compatibility area.

### `sources/multimedia/ffmpeg/libavformat/sga.c`
- **Purpose:** Demuxer for Digital Pictures SGA game media, handling sectorized mixed audio/video packets.
- **Key symbols/config:** `SGADemuxContext` with internal sector buffer/state machine; packet type dispatch (`0xA*` audio, `0xC*/0xE7` video), optional sector headers detection.
- **Dependencies:** Incremental buffer assembly, custom packet extraction, lazy stream creation (`SGA_VIDEO`, `PCM_SGA` codecs).
- **Integration role:** Converts nonstandard CD-sector framing into FFmpeg packet streams with inferred timing.
- **Risks/quirks:** Complex parser with many heuristics (`sga_probe`, header/left logic); recoverable `EAGAIN` parsing loops; seek implementation resets state but returns failure (`-1`).
- **Study notes:** High-risk legacy parser; excellent target for fuzzing and defensive boundary-review.

### `sources/multimedia/ffmpeg/libavformat/shortendec.c`
- **Purpose:** Probe + raw demux registration for Shorten (`.shn`) audio.
- **Key symbols/config:** `shn_probe` parses initial Golomb-coded fields to validate `internal_ftype`, channels, blocksize; demuxer uses raw audio helpers.
- **Dependencies:** `GetBitContext`, shorten Golomb readers from libavcodec, generic raw demux path.
- **Integration role:** Ensures plausible SHN signature/params before handing stream to raw packet reader and decoder.
- **Risks/quirks:** No timestamps/seek support (`AVFMT_NOTIMESTAMPS`, no bin/gen/byte seek flags); probe relies on bit parsing from limited buffer.
- **Study notes:** Simple but useful probe-hardening example using constrained semantic checks beyond magic bytes.

