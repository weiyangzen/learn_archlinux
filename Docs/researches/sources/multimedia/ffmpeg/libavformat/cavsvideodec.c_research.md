# Research: sources/multimedia/ffmpeg/libavformat/cavsvideodec.c

Source group: `group-023549-4dd410d87530`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/libavformat/brstm.c`
- **Purpose:** Demuxer for Nintendo BRSTM plus BFSTM/BCSTM variants; parses headers/chunks and outputs audio packets (PCM planar or Nintendo THP ADPCM).
- **Important symbols/config:** `BRSTMDemuxContext` (block geometry, ADPC table, endian flag), `probe`/`probe_bfstm`, `read_header`, `read_packet`, `read_seek`; `FFInputFormat ff_brstm_demuxer` and `ff_bfstm_demuxer`.
- **Dependencies:** AVIO readers (`avio_rb/rl*`, `ffio_read_size`), packet helpers (`av_new_packet`, `av_get_packet`), ADPCM table assembly via `bytestream_put_*`.
- **Integration role:** Registers two input formats sharing one parser path with format-specific branches (`bfstm` name check, INFO/DATA chunk layout differences).
- **Risks:** Complex offset arithmetic (`h1offset`, `toffset`, `start`) is sensitive to malformed files; ADPC chunk is mandatory for THP and hard-fails if missing; block/sample adjustment logic on last block can regress if touched.
- **Study notes:** Trace one BRSTM and one BFSTM sample through `read_header` to verify endian handling and ADPC population behavior.

### `sources/multimedia/ffmpeg/libavformat/c93.c`
- **Purpose:** Demuxer for Interplay C93 video with optional embedded VOC-like audio packets.
- **Important symbols/config:** `C93DemuxContext` (512 block directory, per-block frame offsets, audio stream lazy creation), `C93_HAS_PALETTE`, `C93_FIRST_FRAME`.
- **Dependencies:** `voc.h` (`ff_voc_get_packet`), AVIO seeks into block-indexed layout, stream creation via `avformat_new_stream`.
- **Integration role:** Video stream is declared at header parse; audio stream appears only when audio packet payload (`datasize > 42`) is encountered.
- **Risks:** Heavy trust in on-disk offsets; frequent `avio_seek` means poor support on non-seekable I/O; assumes stream index `1` for audio once created.
- **Study notes:** Verify packet alternation (`next_pkt_is_audio`) and keyframe signaling only for first frame.

### `sources/multimedia/ffmpeg/libavformat/cache.c`
- **Purpose:** `cache:` URL protocol that wraps another protocol and stores read data in a temp file with logical↔physical mapping for repeat seeks/reads.
- **Important symbols/config:** `CacheContext`, `CacheEntry`, AVL tree map (`av_tree_*`), option `read_ahead_limit`.
- **Dependencies:** POSIX file ops (`lseek/read/write/unlink`), FFmpeg URL API (`ffurl_read/seek/open_whitelist`), AVOptions/AVClass.
- **Integration role:** Acts as transport layer to compensate non-seekable or expensive backends by serving future reads from local cache.
- **Risks:** No background fill; partial write/add_entry failures can leave cache sparse; seek fallback may read large amounts when `read_ahead_limit < 0`.
- **Study notes:** Follow `cache_seek` branches for `AVSEEK_SIZE`, forward-seek emulation, and EOF resolution path.

### `sources/multimedia/ffmpeg/libavformat/caf.c`
- **Purpose:** Shared CAF codec-tag table and exported tag-list pointer.
- **Important symbols/config:** `ff_codec_caf_tags[]`, `ff_caf_codec_tags_list[]`.
- **Dependencies:** `AVCodecID`/`MKTAG` mapping.
- **Integration role:** Used by CAF demuxer/muxer for tag↔codec resolution.
- **Risks:** `lpcm` maps to many PCM codec IDs; actual endianness/float interpretation must be handled elsewhere.
- **Study notes:** Treat as authoritative CAF tag registry for this subsystem.

### `sources/multimedia/ffmpeg/libavformat/caf.h`
- **Purpose:** Header exposing CAF shared codec-tag symbols.
- **Important symbols/config:** extern declarations for `ff_codec_caf_tags` and `ff_caf_codec_tags_list`.
- **Dependencies:** `internal.h` for `AVCodecTag` declarations.
- **Integration role:** Contract between `caf.c` and CAF demux/mux implementations.
- **Risks:** Minimal; breakage only if symbol names/types drift.
- **Study notes:** Small but central include for CAF code reuse.

### `sources/multimedia/ffmpeg/libavformat/cafdec.c`
- **Purpose:** Core Audio Format demuxer parsing CAF chunks (`desc`, `data`, `kuki`, `pakt`, `chan`, `info`) and producing audio packets with timing/skip metadata.
- **Important symbols/config:** `CafContext` counters/state, `read_desc_chunk`, `read_kuki_chunk` (AAC/ALAC/FLAC/Opus special handling), `read_pakt_chunk`, `read_packet`, `read_seek`.
- **Dependencies:** MOV helpers (`ff_mov_get_lpcm_codec_id`, `ff_mov_read_esds`, `ff_mov_read_chan`), FLAC parser, MP4 descriptor length reader.
- **Integration role:** Main CAF ingest path; computes stream duration/index for CBR and VBR; emits `AV_PKT_DATA_SKIP_SAMPLES` for priming/remainder.
- **Risks:** Many codec-specific cookie parsers with strict assumptions; malformed chunk sizes can trigger invalid-data exits; Opus cookie path is partly synthetic.
- **Study notes:** Distinguish CBR (`bytes_per_packet && frames_per_packet`) vs indexed VBR flow; inspect how `pakt` drives duration and seeking.

### `sources/multimedia/ffmpeg/libavformat/cafenc.c`
- **Purpose:** CAF muxer writing CAF header/chunks and finalizing packet table for variable packet/frame sizes.
- **Important symbols/config:** `CAFContext` (`data` offset, duration accumulator, `pakt_buf`), `samples_per_packet`, `codec_flags`, `put_variable_length_num`.
- **Dependencies:** CAF tag table, MOV channel writer, metadata dictionary iteration.
- **Integration role:** Produces seekable CAF with `desc`, optional `chan/kuki/info`, `data`, and optional trailing `pakt`.
- **Risks:** Non-seekable outputs reject variable packet/frame sizes; `pakt` assembly depends on accurate `pkt->duration`; AAC/Opus explicitly unsupported here.
- **Study notes:** Review trailer math (`valid_frames`, `remainder_frames`, priming subtraction) for off-by-one risks.

### `sources/multimedia/ffmpeg/libavformat/cavsvideodec.c`
- **Purpose:** Raw CAVS/AVS video probe + generic rawvideo demuxer registration.
- **Important symbols/config:** Start-code constants, profile checks (`CAVS_PROFILE_JIZHUN`, `CAVS_PROFILE_GUANGDIAN`), `FF_DEF_RAWVIDEO_DEMUXER`.
- **Dependencies:** `avpriv_find_start_code`, raw demux macro framework.
- **Integration role:** Lightweight format detector to route `.avs` raw elementary streams to CAVS decoder.
- **Risks:** Probe heuristics may reject unusual but valid streams (strict profile/startcode constraints).
- **Study notes:** Focus on probe scoring rule `seq*9 <= pic*10` and slice ordering checks.

### `sources/multimedia/ffmpeg/libavformat/cbs.c`
- **Purpose:** libavformat-specific compilation unit for coded-bitstream core by including `libavcodec/cbs.c` with lavf-prefixed configuration.
- **Important symbols/config:** Inclusion model (`#include "libavcodec/cbs.c"`), controlled by macros in `cbs.h`.
- **Dependencies:** Shared coded-bitstream implementation from libavcodec.
- **Integration role:** Reuses CBS logic in lavf namespace/config context.
- **Risks:** Include-based code sharing can be fragile under macro/config mismatch.
- **Study notes:** Read together with `cbs.h` to understand feature toggles.

### `sources/multimedia/ffmpeg/libavformat/cbs.h`
- **Purpose:** Macro configuration shim for building CBS variants in libavformat.
- **Important symbols/config:** `CBS_PREFIX lavf_cbs`, feature flags (`CBS_APV`, `CBS_AV1` from config; many others disabled).
- **Dependencies:** `config.h`, `libavcodec/cbs.h`.
- **Integration role:** Controls which CBS parsers get compiled for lavf and symbol namespacing.
- **Risks:** Wrong config mapping can silently drop support.
- **Study notes:** Feature coverage here is intentionally narrow (APV/AV1).

### `sources/multimedia/ffmpeg/libavformat/cbs_apv.c`
- **Purpose:** Pulls in APV CBS implementation into lavf build.
- **Important symbols/config:** Includes `cbs.h`, then `libavcodec/cbs_apv.c`.
- **Dependencies:** APV CBS source in libavcodec.
- **Integration role:** Enables APV bitstream parsing support where lavf needs it.
- **Risks:** Same include-driven coupling risk as other CBS wrappers.
- **Study notes:** No local logic; behavior lives in imported source.

### `sources/multimedia/ffmpeg/libavformat/cbs_av1.c`
- **Purpose:** Pulls in AV1 CBS implementation with selected OBU feature disables.
- **Important symbols/config:** `CBS_AV1_OBU_TILE_LIST 0`, `CBS_AV1_OBU_METADATA 0`, `CBS_AV1_OBU_PADDING 0`.
- **Dependencies:** AV1 CBS core from libavcodec.
- **Integration role:** AV1 bitstream helper for lavf with reduced OBU handling surface.
- **Risks:** Disabled OBU types can limit acceptance/rewriting of certain bitstreams.
- **Study notes:** Important to verify downstream callers don’t require those disabled OBUs.

### `sources/multimedia/ffmpeg/libavformat/cdg.c`
- **Purpose:** Demuxer for CD+G (CD Graphics) fixed-size packets.
- **Important symbols/config:** `CDG_PACKET_SIZE` (24), probe checks command byte mask, packet PTS from byte position.
- **Dependencies:** Generic packet read (`av_get_packet`), simple stream setup.
- **Integration role:** Emits one video packet per CDG command packet at 300 Hz timebase.
- **Risks:** Keyframe heuristic is simplistic and data-pattern dependent.
- **Study notes:** Duration estimation derives from file size only; warn path when size unavailable.

### `sources/multimedia/ffmpeg/libavformat/cdxl.c`
- **Purpose:** Demuxer for Commodore CDXL interleaved video/audio chunks with optional runtime options for fallback rates.
- **Important symbols/config:** `CDXLDemuxContext`, probe header sanity checks, options `sample_rate` and `frame_rate`.
- **Dependencies:** AVOptions, channel-layout helpers, dynamic stream creation under `AVFMTCTX_NOHEADER`.
- **Integration role:** Alternates returning video then audio from each chunk (`read_chunk` state), lazily creates streams once parameters known.
- **Risks:** Many computed sizes from header fields; malformed values can overflow/underrun without strict checks (some checks exist); seek is effectively unsupported (`read_seek` returns `-1`).
- **Study notes:** Understand chunk layout math: `current_size = header + audio + palette + image + padding`.

### `sources/multimedia/ffmpeg/libavformat/chromaprint.c`
- **Purpose:** Muxer that consumes PCM s16 audio packets and outputs Chromaprint fingerprints.
- **Important symbols/config:** `ChromaprintMuxContext`, options `silence_threshold`, `algorithm`, `fp_format` (`raw/compressed/base64`), global mutex around context allocation/free.
- **Dependencies:** external `chromaprint` library API, FFmpeg AVOption/mux framework, thread mutex utilities.
- **Integration role:** Terminal analysis muxer (not media container); writes fingerprint on trailer.
- **Risks:** Library-version-gated behavior (silence threshold requires newer Chromaprint and certain algorithm); only mono/stereo and sample rate ≥ 1000 allowed.
- **Study notes:** `write_packet` assumes 16-bit PCM input (`pkt->size / 2` samples).

### `sources/multimedia/ffmpeg/libavformat/cinedec.c`
- **Purpose:** Demuxer for Phantom Cine files, mapping file metadata/setup to rawvideo stream and indexed frame offsets.
- **Important symbols/config:** `CineDemuxContext` (`pts`, `maxsize`), CFA/compression enums, metadata setters, frame index build from image-offset table.
- **Dependencies:** BMP header constants, pixel format selection, dictionary metadata API.
- **Integration role:** Builds complete frame index at header parse; packet reads seek directly to per-frame offsets and return keyframes.
- **Risks:** Highly format-struct dependent with many fixed skips; unsupported compression/CFA/bit-depth combinations hard-fail; partial reads trigger `maxsize` clipping heuristic.
- **Study notes:** Validate how vertical orientation is encoded via extradata string `"BottomUp"`.

### `sources/multimedia/ffmpeg/libavformat/codec2.c`
- **Purpose:** Demuxer/muxer for `.c2` files plus raw codec2 demuxer with manual mode.
- **Important symbols/config:** `Codec2Context` (`mode`, `frames_per_packet`), magic/version checks, mode tables for `frame_size`/`block_align`/bitrate, options including mandatory raw `mode`.
- **Dependencies:** `libavcodec/codec2utils.h`, PCM seek helper (`ff_pcm_read_seek`), raw mux helper.
- **Integration role:** Bridges codec2 bitstream packets to FFmpeg audio stream semantics at 8 kHz mono.
- **Risks:** Manual mapping tables must stay aligned with codec2 library definitions; raw demuxer unusable without user `-mode`.
- **Study notes:** Performance/latency tradeoff driven by `frames_per_packet`.

### `sources/multimedia/ffmpeg/libavformat/codecstring.c`
- **Purpose:** Builds MIME/RFC6381-like codec strings from `AVCodecParameters`.
- **Important symbols/config:** `ff_make_codec_str`, special handlers for VP9, H264, HEVC, AV1, LCEVC, AAC, MP2/3, AC3/EAC3.
- **Dependencies:** parsers/helpers (`ff_isom_get_vpcc_features`, `ff_av1_parse_seq_header`, `ff_lcvec_parse_config_record`, NAL RBSP extraction).
- **Integration role:** Used when exporting codec identifiers (e.g., manifests, MIME metadata).
- **Risks:** Extradata format assumptions are strict; HEVC string derivation scans for SPS start code and may fail for unusual encapsulations.
- **Study notes:** Distinguish “webm common names” path vs strict RFC/3GPP paths.

### `sources/multimedia/ffmpeg/libavformat/concat.c`
- **Purpose:** URL protocols `concat:` and `concatf:` to present multiple resources as one continuous byte stream.
- **Important symbols/config:** `concat_nodes`/`concat_data`, separator `"|"`, `concat_open/read/seek/close`, `concatf_open` list-file parser.
- **Dependencies:** FFmpeg URL I/O and whitelist controls, dynamic allocation helpers.
- **Integration role:** Transport-level concatenation for any demuxer reading from URLContext.
- **Risks:** Requires known sub-resource sizes (`ffurl_size`); one failing node aborts; seek math across node boundaries must stay consistent.
- **Study notes:** `concatf` trims whitespace lines and opens each listed URL with inherited whitelist/blacklist.

### `sources/multimedia/ffmpeg/libavformat/concatdec.c`
- **Purpose:** Script-driven virtual concatenation demuxer (`ffconcat version 1.0`) with per-file in/out points, metadata, stream mapping, and seeking.
- **Important symbols/config:** `ConcatContext`, `ConcatFile`, `ConcatStream`, parser table `syntax[]`, options `safe`, `auto_convert`, `segment_time_metadata`.
- **Dependencies:** Nested demuxers (`avformat_open_input` per segment), optional BSF injection (`h264_mp4toannexb`), timestamp rescaling utilities.
- **Integration role:** High-level editorial concatenation at packet/timestamp level (unlike byte-level `concat:` protocol).
- **Risks:** Complex timestamp offsetting and duration inference; safe mode blocks some directives; mismatch between stream layouts across files requires careful mapping.
- **Study notes:** Key flow is `concat_parse_script` → `open_file`/`match_streams` → `concat_read_packet` with `delta` timestamp rebasing.

### `sources/multimedia/ffmpeg/libavformat/crcenc.c`
- **Purpose:** Testing muxer that outputs Adler-32 checksum over packet payloads.
- **Important symbols/config:** `CRCState.crcval`, `crc_init`, `crc_write_packet`, `crc_write_trailer`.
- **Dependencies:** `av_adler32_update`, text output via `avio_printf`.
- **Integration role:** Regression/testing tool for deterministic data validation.
- **Risks:** Not cryptographic integrity; ignores timestamps/container semantics.
- **Study notes:** Output is single line `CRC=0x...`.

### `sources/multimedia/ffmpeg/libavformat/crypto.c`
- **Purpose:** `crypto:` nested URL protocol implementing AES-128-CBC decrypt/read and encrypt/write.
- **Important symbols/config:** `CryptoContext` buffers/state, AVOptions (`key/iv`, per-direction key/iv), `MAX_BUFFER_BLOCKS`, PKCS#7 padding handling.
- **Dependencies:** `libavutil/aes`, nested protocol I/O (`ffurl_open_whitelist/read/write/seek`), AVOption parsing.
- **Integration role:** Transparent encrypted transport wrapper around another URL.
- **Risks:** Fixed block size assumptions; read-side padding trust (no explicit padding validation bounds); seek in decrypt mode is expensive and block-boundary sensitive; write mode is forced streamed (no random access).
- **Study notes:** Seek logic rewinds one block to reconstruct IV chain, then decrypt-discards to target offset.

### `sources/multimedia/ffmpeg/libavformat/dash.c`
- **Purpose:** DASH template substitution utility code (identifier parsing and string fill for segment/manifest names).
- **Important symbols/config:** `dash_read_tmpl_id`, `ff_dash_fill_tmpl_params`, `DASHTmplId` handling for `$RepresentationID$`, `$Number$`, `$Bandwidth$`, `$Time$`, `$$`.
- **Dependencies:** string helpers (`av_strstart`, `av_strlcpy`), logging, snprintf format assembly.
- **Integration role:** Shared helper used by DASH muxing components for generating output names from templates.
- **Risks:** Format-tag parser intentionally limited (single-digit zero-padded width); malformed tags degrade to warning + literal copying.
- **Study notes:** `$Time$` uses `int64` formatting path and different default format type.

### `sources/multimedia/ffmpeg/libavformat/dash.h`
- **Purpose:** Public header for DASH template IDs and fill helper API.
- **Important symbols/config:** `DASHTmplId` enum and `ff_dash_fill_tmpl_params` declaration.
- **Dependencies:** `avformat.h` for common types.
- **Integration role:** Interface boundary for other lavf DASH-related modules.
- **Risks:** Minimal; correctness depends on corresponding `dash.c`.
- **Study notes:** Enum includes explicit `UNDEFINED = -1`, used in parser fallback logic.

