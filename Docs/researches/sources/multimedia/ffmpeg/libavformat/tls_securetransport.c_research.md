# Research: sources/multimedia/ffmpeg/libavformat/tls_securetransport.c

Source group: `group-023575-7510b8b3b0b8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/libavformat/tcp.c`
- **Purpose:** Implements FFmpeg `tcp://` URLProtocol for client connect, server listen/accept, read/write, shutdown, and socket option tuning.
- **Important symbols/config:** `TCPContext` fields (`listen`, `rw_timeout`, `listen_timeout`, `recv_buffer_size`, `send_buffer_size`, `tcp_nodelay`, `tcp_keepalive`, `tcp_mss`), AVOptions table, `customize_fd()`, `tcp_open()`, `ff_tcp_protocol`.
- **Dependencies:** `network.h` helpers (`ff_connect_parallel`, `ff_listen`, `ff_listen_bind`, `ff_accept`, wait/timeout helpers), POSIX/Winsock socket APIs, query-string option parsing.
- **Integration role:** Base transport used by higher protocols (including TLS wrappers); exposes fd and window-size info for upper layers.
- **Risks:** Partial/failed `setsockopt` only warns; option parse from URI can unexpectedly override defaults; platform-specific behavior (`MSG_NOSIGNAL`, `TCP_MAXSEG`, Winsock differences).
- **Study notes:** `listen=1` does single-client accept-on-open; `listen=2` is multi-client listening socket mode. `rw_timeout` also drives open timeout.

### `sources/multimedia/ffmpeg/libavformat/tedcaptionsdec.c`
- **Purpose:** Demuxes TED captions JSON-like format into text subtitle packets.
- **Important symbols/config:** `TEDCaptionsDemuxer`, AVOption `start_time` (ms offset), parser helpers (`parse_string`, `parse_int`, `parse_boolean`), `parse_file()`, `ff_tedcaptions_demuxer`.
- **Dependencies:** `FFDemuxSubtitlesQueue` APIs for packet storage/read/seek; AVIO byte-level reading; `AVBPrint` for string assembly.
- **Integration role:** Converts structured captions to `AV_CODEC_ID_TEXT` subtitle stream with millisecond timebase.
- **Risks:** Strict parser rejects unknown fields/order issues; integer parsing capped against `INT_MAX` logic; malformed escapes/UTF codepoints fail hard.
- **Study notes:** Probe checks presence of expected tags. `startOfParagraph` is parsed but not used for packet semantics here.

### `sources/multimedia/ffmpeg/libavformat/tee.c`
- **Purpose:** Tee pseudo-muxer that fans one encoded input into multiple slave muxers/outputs.
- **Important symbols/config:** `TeeContext`, `TeeSlave`, options `use_fifo`, `fifo_options`, per-slave `onfail`, `select`, `bsfs`, stream mapping and `header_written`.
- **Dependencies:** `tee_common` option parser, `avformat_alloc_output_context2`, `ff_format_output_open`, bitstream filter API (`av_bsf_*`), stream specifier matching.
- **Integration role:** Output-side fanout for packaging/distribution workflows (e.g., write same stream to files/network simultaneously).
- **Risks:** Complex per-slave option parsing; failures can either abort or continue, potentially masking partial delivery; bsf misconfiguration can silently skip due to duplicates.
- **Study notes:** Unmapped input streams emit warnings. `use_fifo` rewrites option flow so real muxer options become `format_opts` for fifo wrapper.

### `sources/multimedia/ffmpeg/libavformat/tee_common.c`
- **Purpose:** Shared parser for bracketed tee slave options prefix (`[k=v:...]url`).
- **Important symbols/config:** `ff_tee_parse_slave_options()`, delimiters `[` `]` and `:`/`]`.
- **Dependencies:** `av_opt_get_key_value`, `AVDictionary`.
- **Integration role:** Reused by both tee muxer and tee protocol to keep option grammar consistent.
- **Risks:** Parsing is strict; malformed option segments abort with dictionary cleanup.
- **Study notes:** Empty `[]` is valid and yields filename right after closing bracket.

### `sources/multimedia/ffmpeg/libavformat/tee_common.h`
- **Purpose:** Declares shared tee parser API.
- **Important symbols/config:** `ff_tee_parse_slave_options(...)`.
- **Dependencies:** `libavutil/dict.h`.
- **Integration role:** Small bridge header used by tee muxer/protocol translation units.
- **Risks:** Minimal; ABI coupling is only function signature.
- **Study notes:** No extra helpers/macros beyond parser declaration.

### `sources/multimedia/ffmpeg/libavformat/teeproto.c`
- **Purpose:** `tee:` output protocol duplicating raw writes to multiple child URL protocols.
- **Important symbols/config:** `TeeContext` child array, `tee_open`, `tee_write`, `tee_close`, child delimiter `|`.
- **Dependencies:** `ff_tee_parse_slave_options`, `ffurl_open_whitelist`, `ffurl_write/close`.
- **Integration role:** Protocol-level fanout (byte stream duplication), distinct from container-aware tee muxer.
- **Risks:** Write errors from any child overwrite success status (`main_ret` becomes latest error); no per-child failure policy.
- **Study notes:** Computes aggregate `is_streamed` and min nonzero `max_packet_size` across children.

### `sources/multimedia/ffmpeg/libavformat/thp.c`
- **Purpose:** Demuxer for THP container (GameCube-era video/audio format).
- **Important symbols/config:** `ThpDemuxContext`, `thp_probe`, `thp_read_header`, `thp_read_packet`.
- **Dependencies:** Big-endian AVIO reads, THP codec IDs (`AV_CODEC_ID_THP`, `AV_CODEC_ID_ADPCM_THP`), internal AVIO maxsize handling.
- **Integration role:** Produces interleaved video/audio packets from frame records and component descriptors.
- **Risks:** Header trust assumptions around component tables; partial frame reads return invalid data; unusual version branches (`0x11000`) with extra field.
- **Study notes:** Packet path alternates video then audio using `audiosize` latch; frame counter increments after audio when present.

### `sources/multimedia/ffmpeg/libavformat/tiertexseq.c`
- **Purpose:** Demuxes Tiertex `.seq` files with buffered video chunk assembly plus PCM audio.
- **Important symbols/config:** fixed constants (`SEQ_FRAME_SIZE`, dimensions, rates), frame buffer ring `TiertexSeqFrameBuffer`, preload in `seq_read_header`.
- **Dependencies:** `ffio_read_size`, AVIO seeking, custom codec IDs (`AV_CODEC_ID_TIERTEXSEQVIDEO`, `PCM_S16BE` audio setup).
- **Integration role:** Converts proprietary frame/buffer operation stream into standard AV packets for decoders.
- **Risks:** Heavy seek-based parsing; invalid offsets/buffer indices can fail; preload of first 100 frames may be costly on damaged/truncated files.
- **Study notes:** Each logical frame may emit video first and audio on next `read_packet` call (`audio_buffer_full` state machine).

### `sources/multimedia/ffmpeg/libavformat/tls.c`
- **Purpose:** Shared TLS/DTLS utility layer for opening underlying transport, URL reads, and DTLS packet detection.
- **Important symbols/config:** `ff_tls_open_underlying`, proxy/env handling (`http_proxy`, `no_proxy`), DTLS option setup (`pkt_size`, `fifo_size`, `connect`, local addr/port), `ff_is_dtls_packet`.
- **Dependencies:** URL helpers (`av_url_split`, `ff_url_join`), network + DNS, option parser, `ffurl_open_whitelist`.
- **Integration role:** Common substrate used by all TLS backend implementations (OpenSSL/GnuTLS/mbedTLS/etc.).
- **Risks:** Proxy decision logic only for non-DTLS and `http://` proxy URLs; host parsing buffer limits; option interactions (`listen` from URI/options).
- **Study notes:** `ff_url_read_all` is central helper for loading key/cert material through FFmpeg URL layer.

### `sources/multimedia/ffmpeg/libavformat/tls.h`
- **Purpose:** Shared TLS/DTLS declarations, option macros, constants, and backend-neutral `TLSShared`.
- **Important symbols/config:** `TLSShared` fields (cert/key/verify/listen/proxy/external socket/DTLS/SRTP/MTU), option macros `TLS_COMMON_OPTIONS`, `FF_TLS_CLIENT_OPTIONS`, DTLS constants and limits.
- **Dependencies:** AVOption system, URLContext, `AVBPrint`.
- **Integration role:** Contract layer across backend files; keeps CLI/API options aligned.
- **Risks:** Macro-based option injection can diverge if backend-specific structures mismatch expected layout.
- **Study notes:** `TLS_VERIFY_DEFAULT` depends on `FF_API_NO_DEFAULT_TLS_VERIFY`.

### `sources/multimedia/ffmpeg/libavformat/tls_gnutls.c`
- **Purpose:** TLS/DTLS protocol backend using GnuTLS, including key/cert load/gen and SRTP material export.
- **Important symbols/config:** `TLSContext`, callbacks (`gnutls_url_pull/push`), `tls_open`, `tls_handshake`, self-signed cert generation, `ff_dtls_export_materials`.
- **Dependencies:** GnuTLS X509/DTLS/SRTP APIs, FF URL callbacks, shared helpers from `tls.c`.
- **Integration role:** One selectable TLS implementation registering `ff_tls_protocol` and `ff_dtls_protocol`.
- **Risks:** Error mapping can collapse diverse failures to `EIO`; DTLS listen path “connects” UDP peer on first packet; cert/key handling permutations are complex.
- **Study notes:** Supports cert/key from files or in-memory PEM buffers; auto-generates self-signed cert for server mode when none provided.

### `sources/multimedia/ffmpeg/libavformat/tls_libtls.c`
- **Purpose:** TLS backend via LibreSSL `libtls` for stream TLS (no DTLS protocol registration here).
- **Important symbols/config:** `TLSContext{TLSShared, struct tls*}`, callback-based transport bridging, `ff_tls_open/read/write/close`.
- **Dependencies:** `libtls` APIs (`tls_init`, `tls_config_*`, `tls_connect_cbs`/`tls_accept_cbs`), shared transport opener.
- **Integration role:** Alternative lightweight backend for platforms shipping libtls.
- **Risks:** Cipher policy forced to `"compat"` (broader compatibility but potentially weaker profile); minimal granular error translation (mostly `EIO`).
- **Study notes:** Verification can be fully disabled via insecure config flags; relies on underlying FF URL context for nonblocking behavior.

### `sources/multimedia/ffmpeg/libavformat/tls_mbedtls.c`
- **Purpose:** TLS/DTLS backend using mbedTLS, including optional DTLS-SRTP key export and key/cert generation.
- **Important symbols/config:** `TLSContext` with mbedTLS state objects, transport callbacks, handshake/error mappers, SRTP export callback path.
- **Dependencies:** mbedTLS SSL/X509/PK/DTLS APIs, optional PSA crypto, shared `ff_tls_open_underlying`.
- **Integration role:** Backend variant used when FFmpeg is built with mbedTLS; registers both TLS and DTLS protocols.
- **Risks:** Several backend-version conditionals; some code paths return generic `EIO`; key/cert read helper appears to assign buffers in a way that warrants close audit.
- **Study notes:** DTLS receive callback filters non-DTLS packets (e.g., STUN) by returning WANT_READ to keep handshake/data flow robust.

### `sources/multimedia/ffmpeg/libavformat/tls_openssl.c`
- **Purpose:** TLS/DTLS backend using OpenSSL, with PEM conversion, self-signed cert generation, hostname verification setup, DTLS handshake loop.
- **Important symbols/config:** `TLSContext` (SSL_CTX/SSL + custom BIO + IO error state), `tls_open`, `dtls_start`, `dtls_handshake`, `ff_dtls_export_materials`.
- **Dependencies:** OpenSSL SSL/X509/BIO APIs, poll/timeouts, shared transport opener.
- **Integration role:** Primary cross-platform backend in many FFmpeg builds; supports TLS and DTLS URLs.
- **Risks:** Mixed legacy/OpenSSL3 code paths; many failure branches depend on proper OpenSSL error queue handling; DTLS timeout/retransmit logic is sensitive.
- **Study notes:** Implements custom BIO bridging to FF URL layer; for TLS client it sets host verification and SNI explicitly.

### `sources/multimedia/ffmpeg/libavformat/tls_schannel.c`
- **Purpose:** Windows SChannel TLS/DTLS backend with SSPI handshake, encryption/decryption buffers, and Windows cert/key import/export helpers.
- **Important symbols/config:** large `TLSContext` (credential/context handles + enc/dec/send buffers), `tls_handshake_loop`, `tls_read/write`, cert store options (`cert_store_subject`, `cert_store_name`), self-signed generation via CNG.
- **Dependencies:** SSPI/SChannel (`AcquireCredentialsHandle`, `InitializeSecurityContext`, `DecryptMessage`, etc.), CryptoAPI/CNG.
- **Integration role:** Native Windows backend replacing external TLS libs when configured.
- **Risks:** High complexity state machine; partial-buffer and renegotiation paths are error-prone; temporary persisted key usage has security/lifecycle caveats.
- **Study notes:** Supports DTLS-SRTP key export via `SECPKG_ATTR_KEYING_MATERIAL` when available.

### `sources/multimedia/ffmpeg/libavformat/tls_securetransport.c`
- **Purpose:** macOS SecureTransport TLS backend.
- **Important symbols/config:** `TLSContext` with `SSLContextRef`, PEM import through `SecItemImport`, callbacks `tls_read_cb`/`tls_write_cb`, handshake loop handling server-auth callback.
- **Dependencies:** Security.framework / CoreFoundation APIs, FF URL I/O.
- **Integration role:** Native Apple TLS backend option.
- **Risks:** Uses private API `SecIdentityCreate`; DTLS not implemented here; certificate-loading path depends on platform import support (`HAVE_SECITEMIMPORT`).
- **Study notes:** Manual trust evaluation path when CA file is provided or verification is enforced.

### `sources/multimedia/ffmpeg/libavformat/tmv.c`
- **Purpose:** Demuxer for 8088flex TMV format (alternating text-mode video chunks and PCM audio).
- **Important symbols/config:** `TMVContext`, feature flags (`TMV_PADDING`, `TMV_STEREO`), probe/header/packet/seek functions.
- **Dependencies:** AVIO packet reads, stream timing setup with derived FPS from audio chunking.
- **Integration role:** Legacy/game-demo format support.
- **Risks:** Minimal header validation; unsupported compression/features hard-fail; packet alternation assumes strict file interleave.
- **Study notes:** `stream_index` toggles each packet, marking all packets keyframes; optional block padding handled on audio half.

### `sources/multimedia/ffmpeg/libavformat/to_upper4.c`
- **Purpose:** Compatibility shim exposing FOURCC uppercase utility by including codec-level implementation header.
- **Important symbols/config:** Only includes `libavcodec/to_upper4.h`.
- **Dependencies:** `libavcodec` header-level symbol.
- **Integration role:** Keeps linkage/source organization compatibility in `libavformat`.
- **Risks:** None beyond include-path/API consistency.
- **Study notes:** No local logic.

### `sources/multimedia/ffmpeg/libavformat/tta.c`
- **Purpose:** Demuxer for TTA (True Audio) streams with seek table CRC checks and packetized frame reads.
- **Important symbols/config:** `TTAContext`, `tta_read_header` CRC/index-building, `tta_read_packet`, `tta_read_seek`.
- **Dependencies:** CRC utilities, ID3v1/APE tag readers, index API (`av_add_index_entry`), seekable AVIO.
- **Integration role:** Produces `AV_CODEC_ID_TTA` audio packets using frame table for accurate seeking/durations.
- **Risks:** Corrupt seek table/header leads to hard fail with CRC check enabled; index disappearance guard in read path indicates fragile assumptions.
- **Study notes:** Frame size is derived from sample rate (`*256/245`), with special handling for shorter last frame.

### `sources/multimedia/ffmpeg/libavformat/ttaenc.c`
- **Purpose:** Muxer for TTA output, building header + seek table + queued frame data + trailing APE tag.
- **Important symbols/config:** `TTAMuxContext` (`seek_table`, packet queue, sample/frame counters), `tta_init/write_header/write_packet/write_trailer`.
- **Dependencies:** dynbuf IO, packet list helpers, CRC, APE tag writer.
- **Integration role:** Encapsulates encoded TTA frames into canonical `.tta` container structure.
- **Risks:** Validates frame durations; multiple nonstandard frame durations are treated as invalid input stream.
- **Study notes:** Audio packets are queued until trailer to emit header/seek table first with final sample counts.

### `sources/multimedia/ffmpeg/libavformat/ttmlenc.c`
- **Purpose:** TTML subtitle muxer supporting paragraph-based packet streams and full-document packet passthrough.
- **Important symbols/config:** `TTMLMuxContext`, `PACKET_TYPE_PARAGRAPH/DOCUMENT`, header/footer templates, `ttml_write_time`, extradata parser for namespacing/pre-body elements.
- **Dependencies:** `libavcodec/ttmlenc` extradata signature, stream metadata (`language`), AVIO output.
- **Integration role:** Serializes subtitle packets to TTML XML text format.
- **Risks:** Strict extradata parsing; document mode rejects multiple packets to avoid invalid multi-root XML.
- **Study notes:** Paragraph mode writes `<p begin=... end=...>` around packet payload and wraps document with generated `<tt><body><div>`.

### `sources/multimedia/ffmpeg/libavformat/ttmlenc.h`
- **Purpose:** Inline helper to classify TTML stream packet model using codec extradata signature.
- **Important symbols/config:** `ff_is_ttml_stream_paragraph_based()`.
- **Dependencies:** `libavcodec/ttmlenc.h` signature constants and `codec_par.h`.
- **Integration role:** Shared decision point used by muxing path to choose paragraph vs document semantics.
- **Risks:** Heuristic is intentionally “not perfect”; depends on presence/format of lavc extradata.
- **Study notes:** Keeps logic cheap and local; avoids heavier content inspection.

