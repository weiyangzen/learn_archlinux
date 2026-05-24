# Research: sources/multimedia/ffmpeg/libavformat/realtextdec.c

Source group: `group-023569-1cbfca5cf3a8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/libavformat/rdt.c`
- **Purpose:** Implements Real RTSP/RDT packet handling: handshake response helpers, SDP parsing hooks, RDT header parsing, and payload dispatch into RealMedia packet parsers.
- **Important symbols/configuration:** `RDTDemuxContext`, `PayloadContext`, `ff_rdt_parse_open/close`, `ff_rdt_parse_header`, `ff_rdt_parse_packet`, `ff_rdt_calc_response_and_checksum`, `rdt_load_mdpr`, `RDT_HANDLER(...)` registrations for Real video/audio live/non-live payload names.
- **Dependencies:** `rtpdec` dynamic payload handler API, RealMedia helpers in `rm.*` (`ff_rm_read_mdpr_codecdata`, `ff_rm_parse_packet`, `ff_rm_retrieve_cache`), bitreader (`get_bits`), base64/md5, AVIO helpers.
- **Integration role:** Bridge between RTSP/RTP transport and RM packet semantics; creates handler instances used by RTP dynamic payload registration.
- **Risks:** Complex header bitfield parsing and special-case status packets are fragile; MLTI/MDPR index math can fail on malformed data; AAC cached-packet path allocates temporary `AVIOContext` and must free correctly.
- **Study notes:** Track `prev_*` keyframe state logic, and how `ASMRuleBook` expands one RTSP stream-set into multiple FFmpeg `AVStream`s for bitrate variants.

### `sources/multimedia/ffmpeg/libavformat/rdt.h`
- **Purpose:** Public internal interface for RDT parsing and Real-specific SDP helpers.
- **Important symbols/configuration:** `RDTDemuxContext` opaque type; APIs for parse context lifecycle, challenge response/checksum, subscribe-rule string builder, header and packet parsing, SDP `a=` line parser.
- **Dependencies:** `avformat.h`, `rtpdec.h`.
- **Integration role:** Contract between RTSP/RTP stack and RDT parser implementation.
- **Risks:** Caller must provide correct stream-set index and buffer sizes (`response[41]`, `chksum[9]`); misuse causes subtle runtime issues.
- **Study notes:** Read alongside `rdt.c` to understand required call order (`open` → `parse_packet` loop → `close`).

### `sources/multimedia/ffmpeg/libavformat/realtextdec.c`
- **Purpose:** Demuxer for RealText subtitle files (`.rt`), parsing SMIL-like tags into subtitle packets.
- **Important symbols/configuration:** `RealTextContext` with `FFDemuxSubtitlesQueue`; `realtext_probe`, `read_ts`, `realtext_read_header`, `ff_realtext_demuxer`.
- **Dependencies:** subtitle queue utilities (`subtitles.h`), text reader helpers, SMIL attribute extraction helpers.
- **Integration role:** Produces one subtitle stream (`AV_CODEC_ID_REALTEXT`) with queued packets and optional `<window>` metadata stored as extradata.
- **Risks:** Timestamp parsing is permissive; malformed repeated `<window>` causes invalid-data error; duration fallback (60s) may misrepresent broken inputs.
- **Study notes:** Key behavior is merge-vs-new-event based on whether chunk starts with `<time`.

### `sources/multimedia/ffmpeg/libavformat/redspark.c`
- **Purpose:** Demuxer for RedSpark (`.rsd`) encrypted-header audio format (ADPCM THP).
- **Important symbols/configuration:** `RedSparkContext.samples_count`; `rol` macro; header decryption in `redspark_probe`/`redspark_read_header`; fixed packet duration 14 in `redspark_read_packet`.
- **Dependencies:** bytestream2 parsing, AVIO big-endian reads, ADPCM THP codec expectations.
- **Integration role:** Converts encrypted container header into standard stream parameters + ADPCM coefficient extradata.
- **Risks:** Header offsets and bounds are strict; invalid sample rate/channel values reject file; assumes 4096-byte header and fixed frame layout.
- **Study notes:** Verify decryption key schedule and coefficient offset math when debugging decode failures.

### `sources/multimedia/ffmpeg/libavformat/replaygain.c`
- **Purpose:** Parses ReplayGain metadata tags and exports normalized values as coded side data.
- **Important symbols/configuration:** `parse_value`, `ff_replaygain_export_raw`, `ff_replaygain_export`; fixed-point scaling (`dB * 100000`, fractional part up to 4 digits).
- **Dependencies:** `AVDictionary`, packet side-data APIs, `AVReplayGain` structure.
- **Integration role:** Utility used by demuxers to convert textual metadata into decoder-consumable side data.
- **Risks:** Non-standard tag formatting may parse partially; overflow checks fall back to sentinel min/default values.
- **Study notes:** Track gain sentinels (`INT32_MIN`) vs peak default (`0`) to understand when side data is omitted.

### `sources/multimedia/ffmpeg/libavformat/replaygain.h`
- **Purpose:** Header exposing ReplayGain export utilities.
- **Important symbols/configuration:** `ff_replaygain_export`, `ff_replaygain_export_raw`.
- **Dependencies:** `AVDictionary`, `AVStream`.
- **Integration role:** Lightweight API boundary for demuxers/parsers.
- **Risks:** Caller must pass decoded units correctly for `_raw`.
- **Study notes:** Pairs directly with `replaygain.c`; no additional state.

### `sources/multimedia/ffmpeg/libavformat/riff.c`
- **Purpose:** Central RIFF/WAV/AVI mapping tables and RIFF metadata conversion map.
- **Important symbols/configuration:** `ff_codec_bmp_tags`, `ff_codec_wav_tags`, optional `ff_codec_bmp_tags_unofficial`, tag list arrays (`ff_riff_codec_tags_list`, `ff_wav_codec_tags_list`), `ff_riff_info_conv`, `ff_codec_wav_guids`.
- **Dependencies:** codec-id/tag infrastructure, build config feature macros.
- **Integration role:** Shared lookup backbone for RIFF demuxers/muxers and related formats.
- **Risks:** Tag order is semantically significant; changing order can alter chosen encoder/decoder mapping.
- **Study notes:** Many “legacy/broken” tags are intentional compatibility behavior, not duplicates to remove.

### `sources/multimedia/ffmpeg/libavformat/riff.h`
- **Purpose:** Internal RIFF utility API for RIFF-based muxers/demuxers.
- **Important symbols/configuration:** chunk helpers (`ff_start_tag`, `ff_end_tag`), WAV/BMP header read/write, codec-tag lists, RIFF INFO read/write, GUID helpers/macros.
- **Dependencies:** AVIO, metadata conversion, internal format structures.
- **Integration role:** Common contract across `riffdec.c`, `riffenc.c`, WAV/AVI/ASF-adjacent code.
- **Risks:** Internal-only; misuse of flags (`FF_PUT_WAV_HEADER_*`) can create non-compliant headers.
- **Study notes:** GUID formatting macros (`FF_PRI_GUID`, `FF_ARG_GUID`) are for diagnostics of extensible WAV subformats.

### `sources/multimedia/ffmpeg/libavformat/riffdec.c`
- **Purpose:** RIFF-side decoding helpers, mainly WAV/BMP header parsing and RIFF INFO metadata reading.
- **Important symbols/configuration:** `ff_get_wav_header`, `parse_waveformatex`, `ff_wav_codec_get_id`, `ff_get_bmp_header`, `ff_read_riff_info`, GUID helpers.
- **Dependencies:** RIFF tag tables/guid tables from `riff.c`, AVIO, channel layout APIs.
- **Integration role:** Reused by WAV/AVI/etc demuxers to normalize codec parameters and metadata.
- **Risks:** Handles many format variants (WAVEFORMAT/EX/EXTENSIBLE/HEAAC); malformed `cbSize` or channel masks can desync parsing.
- **Study notes:** Pay attention to conditional big-endian (`RIFX`) handling and special codec-tag reinterpretations.

### `sources/multimedia/ffmpeg/libavformat/riffenc.c`
- **Purpose:** RIFF-side encoding helpers: chunk writing, WAV/BMP header generation, RIFF INFO metadata output.
- **Important symbols/configuration:** `ff_put_wav_header`, `ff_put_bmp_header`, `ff_parse_specific_params`, `ff_riff_write_info`, GUID write helpers.
- **Dependencies:** codec params, channel layout logic, metadata conversion, RIFF tables/guid mappings.
- **Integration role:** Shared by WAV/AVI/other RIFF muxers.
- **Risks:** Header fields are codec-specific and nuanced (block align, bytes/sec, extensible GUID); wrong values break player compatibility.
- **Study notes:** `waveformatextensible` decision logic is key for >2 channels/high sample rates/E-AC3/DFPWM.

### `sources/multimedia/ffmpeg/libavformat/rka.c`
- **Purpose:** Demuxer for RK Audio (`.rka`).
- **Important symbols/configuration:** `RKAContext` frame counters/sizes; `rka_probe`, `rka_read_header`, indexed frame table parsing, `rka_read_packet`, `rka_read_seek`.
- **Dependencies:** APE tag parser, AVIO/index APIs.
- **Integration role:** Reads fixed-size framed audio packets and exposes seek via built index.
- **Risks:** Duration/frame math depends on header consistency; zero-size frame markers and size table bounds are fragile points.
- **Study notes:** Duration and timestamps are derived from raw sample/bps/channels arithmetic rather than explicit packet PTS.

### `sources/multimedia/ffmpeg/libavformat/rl2.c`
- **Purpose:** Demuxer for RL2 video+audio container.
- **Important symbols/configuration:** fixed video geometry 320x200; extradata layout constants; per-frame chunk tables; `Rl2DemuxContext.index_pos`.
- **Dependencies:** AVIO, index entry APIs, generic demux structures.
- **Integration role:** Builds separate audio/video index entries from chunk tables and interleaves reads by file offset.
- **Risks:** Multiple arrays allocated from `frame_count`; malformed counts/sizes can overflow or produce invalid offsets.
- **Study notes:** Audio PTS basis changes when audio exists (`def_sound_size/rate`), otherwise defaults to video timing constants.

### `sources/multimedia/ffmpeg/libavformat/rm.c`
- **Purpose:** Shared RealMedia constants/tables.
- **Important symbols/configuration:** `ff_rm_metadata` key list, `ff_rm_codec_tags` codec tag mappings.
- **Dependencies:** `rm.h`.
- **Integration role:** Used by both Real demuxer/muxer paths and RDT integration.
- **Risks:** Tag table drives codec recognition; omissions break stream identification.
- **Study notes:** Small but foundational for `rmdec.c`/`rmenc.c`.

### `sources/multimedia/ffmpeg/libavformat/rm.h`
- **Purpose:** Internal API for RealMedia demux/mux shared helpers and `RMStream` lifecycle.
- **Important symbols/configuration:** `RMStream` opaque, `ff_rdt_demuxer` declaration, `ff_rm_read_mdpr_codecdata`, `ff_rm_parse_packet`, `ff_rm_retrieve_cache`.
- **Dependencies:** `avformat`, `internal`.
- **Integration role:** Contract connecting Real container parsing and RDT/RTSP packet adaptation.
- **Risks:** Packet/cache APIs require precise sequencing and stream-specific state ownership.
- **Study notes:** Read with `rmdec.c` to understand cached audio packet model.

### `sources/multimedia/ffmpeg/libavformat/rmdec.c`
- **Purpose:** RealMedia/IVR demux implementation, including MDPR parsing, interleaving handling, packet assembly, indexing, and seek/timestamp support.
- **Important symbols/configuration:** `RMStream` state (slice assembly + audio deinterleaving), `RMDemuxContext`, `rm_read_audio_stream_info`, `ff_rm_read_mdpr_codecdata`, `ff_rm_parse_packet`, `ff_rm_retrieve_cache`, `rm_sync`, `ff_rm_demuxer`, `ff_rdt_demuxer`, `ff_ivr_demuxer`.
- **Dependencies:** `rmsipr` reorder helper, RIFF-like IO primitives, codec tables from `rm.c`.
- **Integration role:** Core Real demux backend reused by file demux (`rm`) and stream demux (`rdt`) paths.
- **Risks:** Very format-fragmented logic (old RA, MLTI, multiple interleavers); many boundary checks needed to avoid buffer misuse.
- **Study notes:** Focus on deinterleaver IDs (`INT4/GENR/SIPR/VBR*`) and video slice reassembly flow.

### `sources/multimedia/ffmpeg/libavformat/rmenc.c`
- **Purpose:** RealMedia muxer implementation.
- **Important symbols/configuration:** `RMMuxContext`, `StreamInfo`, header writer `rv10_write_header`, packet writers (`rm_write_audio`, `rm_write_video`), trailer patch-up.
- **Dependencies:** codec tag mappings, AVIO seeking for header patching.
- **Integration role:** Produces `.rm/.ra` with limited stream-count/codec assumptions.
- **Risks:** Supports only up to 2 streams; packet size caps; many hardcoded Real header fields; non-seekable output gets reduced metadata fidelity.
- **Study notes:** Video path assumes single-packet frame layout (`MAX_PACKET_SIZE` guard) and writes legacy RV10/RV20 style headers.

### `sources/multimedia/ffmpeg/libavformat/rmsipr.c`
- **Purpose:** SIPR-specific reorder logic for RealMedia deinterleaved audio.
- **Important symbols/configuration:** `ff_sipr_subpk_size[4]`, nibble-swap table `sipr_swaps`, `ff_rm_reorder_sipr_data`.
- **Dependencies:** used by `rmdec.c`.
- **Integration role:** Post-processes buffered SIPR subpackets into decoder-expected nibble order.
- **Risks:** Bit/nibble index math is easy to break; assumes exact framing relationship (`sub_packet_h`, `framesize`).
- **Study notes:** Algorithm is intentionally low-level; correctness depends on table fidelity.

### `sources/multimedia/ffmpeg/libavformat/rmsipr.h`
- **Purpose:** SIPR reorder API/header.
- **Important symbols/configuration:** exports subpacket size table and reorder function prototype.
- **Dependencies:** stdint only.
- **Integration role:** Minimal contract consumed by RM demux code.
- **Risks:** Caller must provide validated sizes.
- **Study notes:** Keep synchronized with `rmsipr.c` table semantics.

### `sources/multimedia/ffmpeg/libavformat/rpl.c`
- **Purpose:** Demuxer for RPL/ARMovie container (text-header + chunk catalog).
- **Important symbols/configuration:** `RPLContext` chunk traversal state; textual parsers (`read_line`, `read_int`, `read_fps`); `rpl_read_header`, `rpl_read_packet`.
- **Dependencies:** dictionary metadata, index APIs, string utilities.
- **Integration role:** Parses mixed text/binary structure, creates audio/video streams and index from catalog lines.
- **Risks:** Header parsing relies on rigid line order; unknown codecs are tolerated but may be undecodable; chunk/frame splitting logic is format-specific (notably Escape 124).
- **Study notes:** Audio PTS unit uses bits (`time_base = 1/bit_rate`), not samples.

### `sources/multimedia/ffmpeg/libavformat/rsd.c`
- **Purpose:** Demuxer for GameCube RSD family (`RSD2`..`RSD6`) with multiple audio codec tags.
- **Important symbols/configuration:** `rsd_tags`, `rsd_unsupported_tags`, `rsd_probe`, `rsd_read_header`, codec-specific block/extradata setup, `rsd_read_packet`.
- **Dependencies:** codec-tag lookup, AVIO, generic index flag support.
- **Integration role:** Normalizes several game-audio encodings (PSX ADPCM, THP, RAD IMA, PCM, XMA2) behind one container demuxer.
- **Risks:** Start offset varies by version/codec; unsupported tags explicitly rejected; interleaving path for multichannel THP (`WADP`) is custom.
- **Study notes:** Duration derivation differs by codec and depends on seekable input for file-size-based estimation.

### `sources/multimedia/ffmpeg/libavformat/rso.c`
- **Purpose:** Shared RSO codec-tag tables.
- **Important symbols/configuration:** `ff_codec_rso_tags`, `ff_rso_codec_tags_list`.
- **Dependencies:** `rso.h`, core avformat headers.
- **Integration role:** Shared by RSO demuxer/muxer for id↔codec mapping.
- **Risks:** Only two mappings; ADPCM path currently unsupported in demux/mux logic.
- **Study notes:** Small table but required by both directions.

### `sources/multimedia/ffmpeg/libavformat/rso.h`
- **Purpose:** Internal RSO constants and tag table declarations.
- **Important symbols/configuration:** `RSO_HEADER_SIZE`, extern tag lists.
- **Dependencies:** `internal.h`.
- **Integration role:** Shared header for `rsodec.c`/`rsoenc.c`.
- **Risks:** None significant; mostly declarations.
- **Study notes:** Trailer size patching in muxer relies on `RSO_HEADER_SIZE`.

### `sources/multimedia/ffmpeg/libavformat/rsodec.c`
- **Purpose:** Demuxer for Lego Mindstorms RSO audio.
- **Important symbols/configuration:** `rso_read_header`, codec/tag resolution, mono/st sample setup, duration formula from header size.
- **Dependencies:** RSO tag table, PCM demux helpers for packet/seek.
- **Integration role:** Lightweight header parser delegating payload reading to generic PCM path.
- **Risks:** ADPCM-in-RSO explicitly not implemented; unknown `bps` or tag returns patchwelcome/errors.
- **Study notes:** Uses big-endian 8-byte header and fixed mono output constraints from format.

### `sources/multimedia/ffmpeg/libavformat/rsoenc.c`
- **Purpose:** Muxer for RSO audio.
- **Important symbols/configuration:** `rso_write_header`, `rso_write_trailer`, size patch at EOF, seekable-output requirement.
- **Dependencies:** raw packet writer, RSO constants/tag tables.
- **Integration role:** Writes simple RSO header + raw payload, then patches 16-bit data-size field.
- **Risks:** Non-seekable output unsupported; files >64KiB payload clipped to `0xFFFF` with warning; mono-only.
- **Study notes:** ADPCM output intentionally unimplemented.

### `sources/multimedia/ffmpeg/libavformat/rtmp.h`
- **Purpose:** Shared RTMP constants and handshake digest API declarations.
- **Important symbols/configuration:** default ports, handshake packet size, emulated flash client version constants, `ff_rtmp_calc_digest`, `ff_rtmp_calc_digest_pos`.
- **Dependencies:** `avformat.h`.
- **Integration role:** Common protocol-level definitions used by RTMP/RTMPE components.
- **Risks:** Handshake logic in dependents assumes exact packet size and offsets.
- **Study notes:** Client version constants affect server compatibility behavior.

### `sources/multimedia/ffmpeg/libavformat/rtmpcrypt.c`
- **Purpose:** RTMPE transport wrapper: DH-based key exchange, RC4 stream encryption/decryption, optional HTTP tunneling.
- **Important symbols/configuration:** `RTMPEContext`; static key tables `rtmpe8_keys`/`rtmpe9_keys`; handshake helpers (`ff_rtmpe_gen_pub_key`, `ff_rtmpe_compute_secret_key`, `ff_rtmpe_encrypt_sig`, `ff_rtmpe_update_keystream`); URL protocol `ff_ffrtmpcrypt_protocol`.
- **Dependencies:** `rtmp.h` digest helpers, `rtmpdh` DH utilities, RC4/XTEA/Blowfish from libavutil, `url.h`.
- **Integration role:** Lower-layer encrypted transport used by RTMP implementation.
- **Risks:** Uses legacy cryptography (RC4, custom signature transforms); modifies output buffer in write path; correctness depends on exact handshake sequencing.
- **Study notes:** `handshaked` flag gates when data path becomes encrypted; tunneling switches base protocol to `ffrtmphttp`.

### `sources/multimedia/ffmpeg/libavformat/rtmpcrypt.h`
- **Purpose:** Header for RTMPE handshake/encryption helper APIs.
- **Important symbols/configuration:** prototypes for public key generation, shared-secret setup, signature encryption, keystream update.
- **Dependencies:** `url.h`.
- **Integration role:** Interface consumed by RTMP protocol logic.
- **Risks:** Call ordering is critical for valid session setup.
- **Study notes:** Distinguish “compute secret key” stage from “update keystream” stage.

### `sources/multimedia/ffmpeg/libavformat/rtmpdh.c`
- **Purpose:** Backend-agnostic Diffie-Hellman helper layer for RTMP handshake.
- **Important symbols/configuration:** RFC-style 1024-bit prime constants (`P1024`, `Q1024`), backend abstraction macros (`GMP/GCRYPT/OPENSSL/MBEDTLS`), `FF_DH` lifecycle and key operations.
- **Dependencies:** selected crypto backend via compile-time `config.h`, random seed utilities.
- **Integration role:** Supplies DH key generation/public key serialization/shared-secret computation to RTMPE.
- **Risks:** Security model limited by 1024-bit DH + legacy stack; backend macro complexity increases maintenance risk.
- **Study notes:** Public-key validity check includes Sophie-Germain style constraint (`y^q mod p == 1`) to catch bad/garbage keys.

### `sources/multimedia/ffmpeg/libavformat/rtmpdh.h`
- **Purpose:** DH abstraction types/API declarations with backend-dependent big-number type.
- **Important symbols/configuration:** `FFBigNum` typedef per backend, `FF_DH` struct, DH API prototypes.
- **Dependencies:** crypto backend headers based on config macros.
- **Integration role:** Declares portable DH interface for RTMP crypt code.
- **Risks:** Build portability depends on exactly one supported backend configuration.
- **Study notes:** `FF_DH.length` is stored but actual prime is fixed to 1024-bit constants in implementation.

### `sources/multimedia/ffmpeg/libavformat/rtmpdigest.c`
- **Purpose:** RTMP handshake digest computation utilities.
- **Important symbols/configuration:** `ff_rtmp_calc_digest` (HMAC-SHA256 with optional 32-byte gap skip), `ff_rtmp_calc_digest_pos` (offset derivation).
- **Dependencies:** libavutil HMAC API.
- **Integration role:** Shared primitive used by RTMP and RTMPE handshake logic.
- **Risks:** Gap/offset misuse causes handshake failure; assumes caller-provided lengths/offsets are valid.
- **Study notes:** This file is intentionally minimal and pure-utility; protocol correctness lives in callers.

