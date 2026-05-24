# Research: sources/multimedia/ffmpeg/libavformat/iamf_writer.c

Source group: `group-023556-0532d5d49741`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/libavformat/http.c`
- **Purpose:** Core FFmpeg HTTP/HTTPS/HTTP-proxy protocol implementation for client I/O, optional server/listen mode, redirects, auth, reconnection, cookies, ICY metadata, range/seek, and chunked POST.
- **Important symbols/configuration:** `HTTPContext` (full state), `http_options[]` (AVOptions like `reconnect_*`, `seekable`, `multiple_requests`, `listen`, `max_redirects`, `send_expect_100`, cookie/ICY knobs), `http_open_cnx*()`, `http_connect()`, `http_read_header()`, `http_read_stream()`, `http_seek_internal()`, protocol objects `ff_http_protocol`, `ff_https_protocol`, `ff_httpproxy_protocol`.
- **Dependencies:** `URLContext`/`ffurl_*` transport APIs, `httpauth.*`, `network.*`, `av_dict`, `av_opt`, time/parsing helpers; optional zlib path (`CONFIG_ZLIB`) for gzip/deflate.
- **Integration role:** Shared transport substrate for many demuxers/muxers; supports persistent connections and request reuse (`ff_http_do_new_request2`), lower-layer protocol delegation (`tcp`, `tls`), and status/error mapping via `ff_http_averror`.
- **Risks/quirks:** Very stateful parser and retry/redirect loops; easy to regress on corner cases (401/407 retries, chunked EOF semantics, range math, proxy auth). Cookie parsing is permissive and nontrivial. `Expect: 100-continue` behavior depends on auth heuristics. Potentially suspicious assignment: `cur_proxy_auth_type = s->auth_state.auth_type` (likely intended proxy state).
- **Study notes:** Trace request lifecycle: `http_open` → `http_open_cnx` → `http_connect` → `http_read_header` → `http_read/http_seek`. Then inspect specialized branches: reconnect policy, redirect cache, and listen/handshake server mode.

## `sources/multimedia/ffmpeg/libavformat/http.h`
- **Purpose:** Public/semipublic declarations for HTTP helper APIs used across libavformat.
- **Important symbols/configuration:** `HTTP_HEADERS_SIZE`, `ff_http_init_auth_state`, `ff_http_do_new_request(2)`, `ff_http_averror`, `ff_http_get_new_location`.
- **Dependencies:** `url.h` and `AVDictionary` users.
- **Integration role:** Small bridge header for reusing HTTP connections and auth state from other protocols/components.
- **Risks/quirks:** API looks simple but relies on internal `HTTPContext` invariants; misuse can break persistent connections.

## `sources/multimedia/ffmpeg/libavformat/httpauth.c`
- **Purpose:** HTTP auth parser/generator for Basic and Digest authentication.
- **Important symbols/configuration:** `ff_http_auth_handle_header`, `ff_http_auth_create_response`, digest helpers (`make_digest_auth`, `choose_qop`), `DigestParams` updates via `Authentication-Info`.
- **Dependencies:** base64, MD5, random seed, key-value parser (`ff_parse_key_value`), URL decode.
- **Integration role:** Consumed by `http.c` and `httpproxy` path to handle 401/407 challenge-response loops.
- **Risks/quirks:** Digest implementation is RFC2617-era and MD5-only; explicitly does not support `auth-int`. Comment notes quoted-string escaping TODO, so unusual credentials/realm chars may be fragile.
- **Study notes:** Validate challenge parsing order and stale nonce handling; check how `nc/cnonce` are formed and reused per request.

## `sources/multimedia/ffmpeg/libavformat/httpauth.h`
- **Purpose:** Types and prototypes for HTTP auth state shared across HTTP transport code.
- **Important symbols/configuration:** `HTTPAuthType`, `DigestParams`, `HTTPAuthState`, function prototypes for header handling/response creation.
- **Dependencies:** None heavy; pure struct/interface header.
- **Integration role:** Embedded twice in `HTTPContext` (origin + proxy auth).
- **Risks/quirks:** Fixed-size buffers for nonce/realm/etc. require careful parser bounds discipline.

## `sources/multimedia/ffmpeg/libavformat/hxvs.c`
- **Purpose:** Demuxer for HXVS/HXVT IP camera container carrying H.264/H.265 video plus A-law audio.
- **Important symbols/configuration:** Tags `HXVS/HXVT/HXVF/HXAF/HXFI`, `hxvs_probe`, stream creation helpers, `hxvs_build_index` (parses tail RAP table), `ff_hxvs_demuxer`.
- **Dependencies:** AVIO read helpers, demux core (`AVStream`, index entry APIs), parser flagging (`AVSTREAM_PARSE_FULL`).
- **Integration role:** Adds format support for proprietary camera recordings (`.264`, `.265`) with indexing when seekable.
- **Risks/quirks:** Assumes fixed `HXFI_TABLE_SIZE`; damaged tail index degrades seeking. Audio payload strips 4-byte fake prefix. Timestamp/index assumptions rely on vendor-specific framing.
- **Study notes:** Verify packet framing and timestamp behavior against real files, especially when `HXFI` missing or partially corrupt.

## `sources/multimedia/ffmpeg/libavformat/iamf.c`
- **Purpose:** Shared IAMF constants/tables and teardown helpers.
- **Important symbols/configuration:** Channel-layout maps (`ff_iamf_scalable_ch_layouts`, `ff_iamf_expanded_scalable_ch_layouts`, `ff_iamf_sound_system_map`), free/uninit helpers for IAMF object graphs.
- **Dependencies:** libavutil IAMF/channel-layout APIs, codec parameter free routines.
- **Integration role:** Central data used by IAMF parser, demux reader, and mux writer.
- **Risks/quirks:** Correctness depends on table/spec alignment; mismatches affect layout validation/serialization across the stack.

## `sources/multimedia/ffmpeg/libavformat/iamf.h`
- **Purpose:** Internal IAMF model definitions used by demux/mux/parser layers.
- **Important symbols/configuration:** OBU type enum, `IAMFCodecConfig`, `IAMFAudioElement`, `IAMFMixPresentation`, `IAMFParamDefinition`, `IAMFContext`, sound-system enums/maps, inline lookup helpers.
- **Dependencies:** libavutil IAMF/channel layout types, codec IDs/parameters.
- **Integration role:** Shared in-memory contract across `iamf_parse`, `iamf_reader`, `iamf_writer`, `iamfdec`, `iamfenc`.
- **Risks/quirks:** Lookup helpers are linear scans; fine for small descriptor sets, but assumptions on uniqueness must hold.

## `sources/multimedia/ffmpeg/libavformat/iamf_parse.c`
- **Purpose:** Descriptor/OBU parsing for IAMF bitstreams into `IAMFContext`.
- **Important symbols/configuration:** Per-codec config parsers (`opus/aac/flac/ipcm`), `codec_config_obu`, `audio_element_obu`, `mix_presentation_obu`, `param_parse`, `ff_iamf_parse_obu_header`, `ff_iamfdec_read_descriptors`.
- **Dependencies:** bitstream helpers (`get_bits`, LEB128), MP4/AAC/FLAC helpers, channel-layout ops, IAMF allocation APIs.
- **Integration role:** Front-loads IAMF metadata before packet demuxing; creates codecpar templates and parameter definitions for runtime packet parsing.
- **Risks/quirks:** High complexity with many validation branches; malformed OBU length/LEB values can trigger underread/overread edge paths. Some unknown fields are skipped, so forward-compat behavior depends on robust size handling.
- **Study notes:** Follow data ownership carefully (`audio_element->element` vs `celement`) and verify duration/subblock consistency checks in `param_parse`.

## `sources/multimedia/ffmpeg/libavformat/iamf_parse.h`
- **Purpose:** Public prototypes for IAMF OBU header parsing and descriptor ingest.
- **Important symbols/configuration:** `ff_iamf_parse_obu_header`, `ff_iamfdec_read_descriptors`.
- **Dependencies:** `avio.h`, `iamf.h`.
- **Integration role:** Shared entry points used by probe/demux logic.
- **Risks/quirks:** Header parser returns multiple coupled outputs (`obu_size`, `start_pos`, trimming), so callers must strictly honor bounds math.

## `sources/multimedia/ffmpeg/libavformat/iamf_reader.c`
- **Purpose:** Runtime IAMF packet reader that consumes OBUs and emits `AVPacket`s with IAMF side data.
- **Important symbols/configuration:** `ff_iamf_read_packet`, `audio_frame_obu`, `parameter_block_obu`, `ff_iamf_read_deinit`, `IAMFDemuxContext` side-data caches (`mix/demix/recon`).
- **Dependencies:** IAMF parse state/context, AVPacket side-data APIs, AVIO helpers.
- **Integration role:** Used by demuxers (e.g., raw IAMF demuxer) after descriptor stage to decode frame/parameter OBUs incrementally.
- **Risks/quirks:** Parameter blocks mutate cached side data until temporal delimiter resets; wrong ordering in stream can propagate stale params. Extensive dynamic allocation per block/frame path.
- **Study notes:** Check interaction between `parameter_block_obu` and packet emission timing; this defines which frame gets which parameter side data.

## `sources/multimedia/ffmpeg/libavformat/iamf_reader.h`
- **Purpose:** Reader-side context/type and function declarations for IAMF demux utility layer.
- **Important symbols/configuration:** `IAMFDemuxContext`, `ff_iamf_read_packet`, `ff_iamf_read_deinit`.
- **Dependencies:** AVPacket/AVFormat/AVIO and internal `iamf.h`.
- **Integration role:** Lightweight interface used by `iamfdec.c` and potentially other IAMF-capable demuxers.
- **Risks/quirks:** Carries ownership-sensitive cached parameter blobs; deinit must always run on failure paths.

## `sources/multimedia/ffmpeg/libavformat/iamf_writer.c`
- **Purpose:** IAMF mux-side construction of descriptors, parameter blocks, and audio-frame OBUs.
- **Important symbols/configuration:** config collection (`ff_iamf_add_audio_element`, `ff_iamf_add_mix_presentation`), descriptor writers, `ff_iamf_write_parameter_blocks`, `ff_iamf_write_audio_frame`, codec extradata adaptation and roll-distance logic.
- **Dependencies:** AVStreamGroup IAMF params, channel-layout tables from `iamf.c`, bit writers, packet side-data APIs.
- **Integration role:** Core serialization engine behind IAMF muxer (`iamfenc.c`), translating FFmpeg stream-group metadata + packet side data into compliant IAMF OBUs.
- **Risks/quirks:** Many spec-rule checks (layout legality, required demix/recon, parameter consistency). AAC write path in codec config currently `AVERROR_PATCHWELCOME`, limiting muxing completeness for AAC descriptors.
- **Study notes:** Trace two phases: descriptor emission at header/trailer and per-packet OBU emission; understand how zero-size packet updates codec extradata.

## `sources/multimedia/ffmpeg/libavformat/iamf_writer.h`
- **Purpose:** Prototypes for IAMF mux helper API.
- **Important symbols/configuration:** add-element/mix, write descriptors, write parameter blocks, write audio frame.
- **Dependencies:** AVFormat, AVIO, AVPacket, `iamf.h`.
- **Integration role:** Thin contract between muxer front-end and IAMF serialization backend.
- **Risks/quirks:** Call ordering matters (must build context before descriptor/frame writes).

## `sources/multimedia/ffmpeg/libavformat/iamfdec.c`
- **Purpose:** Raw IAMF demuxer front-end wiring probe/header/packet/close around shared IAMF reader/parser utilities.
- **Important symbols/configuration:** `iamf_probe`, `iamf_read_header`, `iamf_read_packet`, `ff_iamf_demuxer`.
- **Dependencies:** `iamf_parse`, `iamf_reader`, stream-group APIs.
- **Integration role:** Converts parsed IAMF metadata into FFmpeg streams + IAMF stream groups, then delegates packet parsing.
- **Risks/quirks:** Probe is structure-driven and may be conservative on fragmented/corrupt inputs. Stream-group ownership transfer requires careful cleanup (handled via reader deinit).
- **Study notes:** Good entry point for understanding full demux flow because it orchestrates descriptor parsing then runtime packet reading.

## `sources/multimedia/ffmpeg/libavformat/iamfenc.c`
- **Purpose:** Raw IAMF muxer front-end: validates input streams/groups and delegates writing to IAMF writer helpers.
- **Important symbols/configuration:** `IAMFMuxContext`, `iamf_init`, `iamf_write_header`, `iamf_write_packet`, `iamf_write_trailer`, `ff_iamf_muxer`, codec tag table.
- **Dependencies:** IAMF writer/context, mux core, stream-group metadata.
- **Integration role:** Enforces mux constraints (supported codecs/channels/group composition), emits descriptors at start, writes OBUs per packet, and optionally rewrites descriptors at trailer after extradata updates.
- **Risks/quirks:** Strict validation can reject marginal but decodable inputs. Trailer rewrite requires seekable output; otherwise late extradata changes are not persisted in descriptors.
- **Study notes:** Inspect `update_extradata` trigger (`pkt->size == 0`) and descriptor rewrite path for live vs file outputs.

## `sources/multimedia/ffmpeg/libavformat/icecast.c`
- **Purpose:** Icecast output protocol shim built on top of FFmpeg HTTP protocol.
- **Important symbols/configuration:** `IcecastContext`, AVOptions (`ice_*`, `legacy_icecast`, `tls`, `content_type`, `password`), `icecast_open/write/close`, protocol object `ff_icecast_protocol`.
- **Dependencies:** `ffurl_open_whitelist` to underlying HTTP(S), AVBPrint for header assembly, URL parsing.
- **Integration role:** Converts `icecast://` URL + options into authenticated HTTP PUT/SOURCE upload with Icecast-specific headers.
- **Risks/quirks:** Security hardening against CR/LF header injection in `cat_header`. Requires mountpoint path; defaults can silently fall back (`audio/mpeg`) if `content_type` omitted. Legacy mode toggles important HTTP behavior (`SOURCE`, expect-100 handling).
- **Study notes:** Main logic is option translation to HTTP dictionary; useful example of protocol layering over `http.c`.

