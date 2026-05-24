# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/dtls/gstdtlscertificate.c

Source group: `group-024264-412ac07445d5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/dtls/README`
- **Purpose:** High-level usage/internals guide for DTLS plugin stack (`dtlssrtpdec`, `dtlssrtpenc`, plus internal helper elements).
- **Important config/symbols:** `connection-id` must match between encoder/decoder; `is-client` selects handshake initiator; `pem` can supply cert+private key; `peer_pem` exposes remote cert after handshake.
- **Dependencies/integration:** Describes composition with `srtpenc/srtpdec`, `dtlsenc/dtlsdec`, `dtlssrtpdemux`, `funnel`; includes Python GStreamer example that creates two endpoints.
- **Risks:** Document explicitly says it may be incomplete/incorrect; operational ordering constraint is critical (RX pipeline before TX in current implementation).
- **Study notes:** Use as orientation only; verify behavior against source (`gstdtls*`) and runtime logs.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/dtls/gstdtlsagent.c`
- **Purpose:** Implements `GstDtlsAgent`, a wrapper around OpenSSL `SSL_CTX` plus certificate binding.
- **Important symbols/config:** `certificate` construct-only property; `_gst_dtls_init_openssl()` one-time OpenSSL init; TLS-SRTP profile hardcoded to `"SRTP_AES128_CM_SHA1_80"`; cipher list `"ALL:!ADH:!LOW:!EXP:!MD5:@STRENGTH"`.
- **Dependencies:** GLib threading primitives; OpenSSL APIs; `GstDtlsCertificate` internals for `X509` and key.
- **Integration role:** Shared context factory used by `GstDtlsConnection`; exports cert PEM and internal `SSL_CTX` handle.
- **Risks:** Legacy OpenSSL branches (<1.1.0) include custom locking callbacks; hardcoded SRTP profile limits negotiation flexibility.
- **Study notes:** Good entry point for global DTLS policy and OpenSSL compatibility handling.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/dtls/gstdtlsagent.h`
- **Purpose:** Public type/API declaration for `GstDtlsAgent`.
- **Important symbols/config:** GObject macros; `GstDtlsAgentContext` opaque pointer typedef; API: `gst_dtls_agent_get_certificate()`, `gst_dtls_agent_get_certificate_pem()`.
- **Dependencies:** Includes `gstdtlscertificate.h` and GStreamer core headers.
- **Integration role:** Contract consumed by `GstDtlsConnection` and DTLS elements creating connections.
- **Risks:** Internal context accessor `_gst_dtls_agent_peek_context()` exposes raw pointer semantics internally.
- **Study notes:** Confirms construction requirement: agent must be created with certificate property.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/dtls/gstdtlscertificate.c`
- **Purpose:** Implements `GstDtlsCertificate` for loading PEM or generating self-signed cert/key.
- **Important symbols/config:** `pem` construct-only property; generated cert uses ECDSA P-256 (`prime256v1`), 1-year validity, random serial/CN; `_gst_dtls_x509_to_pem()` helper.
- **Dependencies:** OpenSSL X509/EVP/BIO/EC APIs, GLib memory/random.
- **Integration role:** Supplies cert/key objects consumed by `GstDtlsAgent` (`SSL_CTX_use_certificate`, `SSL_CTX_use_PrivateKey`).
- **Risks:** Deprecated OpenSSL APIs in compatibility paths (`BN_pseudo_rand`, EC legacy calls); self-signed cert model requires app-level trust/pinning decisions.
- **Study notes:** Key behavior change documented in elements (RSA->ECDSA default) is implemented here.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/dtls/gstdtlscertificate.h`
- **Purpose:** Public/internal declaration for certificate wrapper type.
- **Important symbols/config:** Internal opaque handle typedefs (`GstDtlsCertificateInternalCertificate/Key`), internal getters for raw cert/key.
- **Dependencies:** GLib object system.
- **Integration role:** Bridge between higher-level GObject world and OpenSSL internals.
- **Risks:** Internal getters return raw pointers; misuse can violate ownership/thread assumptions.
- **Study notes:** Minimal public surface; most behavior is in constructor/property path.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/dtls/gstdtlsconnection.c`
- **Purpose:** Core DTLS state machine and I/O engine (`GstDtlsConnection`) around OpenSSL `SSL` + custom BIO.
- **Important symbols/config:** Signals `on-encoder-key`, `on-decoder-key`, `on-peer-certificate`; properties `agent`, `connection-state`, `version`; states enum includes `NEW/CONNECTING/CONNECTED/FAILED/CLOSED`; key export label `"EXTRACTOR-dtls_srtp"`.
- **Dependencies:** `GstDtlsAgent`, `GstDtlsCertificate`, OpenSSL handshake/timeout/key-export, GLib mutex/cond/thread-pool, GStreamer clocks.
- **Integration role:** Shared by `dtlsdec`/`dtlsenc`; performs handshake, certificate callback, SRTP key derivation, close_notify flow, timeout scheduling.
- **Risks:** Complex concurrency around custom BIO buffer and async timeouts; security policy relies on app accepting peer cert via signal callback; MTU fixed to 1200 in BIO ctrl path.
- **Study notes:** This is the highest-value file for debugging handshake stalls, close semantics, and SRTP key negotiation issues.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/dtls/gstdtlsconnection.h`
- **Purpose:** API contract for DTLS connection object.
- **Important symbols/config:** SRTP cipher/auth enums; `GST_DTLS_SRTP_MASTER_KEY_LENGTH` (30); APIs for `start`, `process`, `send`, `check_timeout`, `stop`, `close`, callback wiring.
- **Dependencies:** GStreamer core (`GstFlowReturn`, `GError`, object typing).
- **Integration role:** Used by encoder/decoder elements as transport-independent DTLS engine.
- **Risks:** Header comment says `close` blocks, but implementation behavior should be validated in current code path.
- **Study notes:** Read with `.c` to align behavioral docs vs actual flow/EOS/error semantics.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/dtls/gstdtlsdec.c`
- **Purpose:** `dtlsdec` element: decrypt/process inbound DTLS packets and expose decoded payload via request src pad.
- **Important symbols/config:** Properties `connection-id`, `pem`, `peer-pem`, `decoder-key`, `srtp-cipher`, `srtp-auth`, `connection-state`, `version`; signal `on-key-received`.
- **Dependencies:** `GstDtlsAgent`, `GstDtlsConnection`, certificate module; static global tables for agent and connection caching.
- **Integration role:** RX-side connection owner; creates/stashes connection by ID for matching `dtlsenc`; forwards sticky events to dynamic src.
- **Risks:** Global hash tables + weak refs require careful lifecycle assumptions; connection IDs are single-consumer (fetched then removed by encoder), making ordering sensitive.
- **Study notes:** Explains why pipeline ordering matters in README: decoder publishes connection object that encoder later fetches.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/dtls/gstdtlsdec.h`
- **Purpose:** Type definition and exported helper for `dtlsdec`.
- **Important symbols/config:** Struct fields include agent/connection pointers, src pad mutex, cached peer PEM and key info; `gst_dtls_dec_fetch_connection(id)` exposed.
- **Dependencies:** `gstdtlsagent.h`, `gstdtlsconnection.h`, GStreamer.
- **Integration role:** Provides the connection handoff API consumed by `dtlsenc`.
- **Risks:** Public fetch API implies cross-element coupling via shared global table.
- **Study notes:** Header reveals internal mutable state (`decoder_key`, signal handler ids), useful for lifecycle audits.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/dtls/gstdtlselement.c`
- **Purpose:** Shared one-time plugin API registration helper.
- **Important symbols/config:** `dtls_element_init()` marks `GST_DTLS_TYPE_CONNECTION_STATE` as plugin API type.
- **Dependencies:** `gstdtlselements.h`, `gstdtlsconnection.h`, GLib one-time init.
- **Integration role:** Called by each element registration macro block.
- **Risks:** Minimal; only type visibility bookkeeping.
- **Study notes:** Small but necessary for introspection/stability of enum API.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/dtls/gstdtlselements.h`
- **Purpose:** Common declarations for DTLS plugin elements and shared init.
- **Important symbols/config:** `dtls_element_init()` declaration; register declarations for `dtlsdec`, `dtlsenc`, `dtlssrtpdec`, `dtlssrtpdemux`, `dtlssrtpenc`.
- **Dependencies:** GStreamer headers; optional `config.h`.
- **Integration role:** Included by module source files and `plugin.c`.
- **Risks:** None significant; central include coordination.
- **Study notes:** Quick map of element set exported by this plugin.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/dtls/gstdtlsenc.c`
- **Purpose:** `dtlsenc` element: encrypt outbound data to DTLS and emit DTLS packets via src task queue.
- **Important symbols/config:** Properties `connection-id`, `is-client`, `encoder-key`, `srtp-cipher`, `srtp-auth`, `connection-state`, `version`; signal `on-key-received`; src task loop with internal queue and EOS handling.
- **Dependencies:** Fetches connection from `dtlsdec` via `gst_dtls_dec_fetch_connection`; uses `GstDtlsConnection` send callback to receive generated DTLS packets.
- **Integration role:** TX-side peer to `dtlsdec`; starts handshake on READY->PAUSED; converts upstream EOS into DTLS `close_notify`.
- **Risks:** Tight coupling to decoder-created connection ID and state-ordering; queue/task synchronization complexity can surface flushing/race bugs.
- **Study notes:** Key file for understanding handshake initiation (`is-client`) and upstream/backpressure interaction.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/dtls/gstdtlsenc.h`
- **Purpose:** Type declaration for `dtlsenc`.
- **Important symbols/config:** Struct fields show queue/task synchronization primitives and key/cipher/auth cache.
- **Dependencies:** Agent/connection headers + GStreamer.
- **Integration role:** Internal state contract used by implementation and plugin registration.
- **Risks:** Header exposes mutable struct internals; ABI-sensitive if used externally.
- **Study notes:** Confirms src-only always pad plus requested sink pad model.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/dtls/gstdtlssrtpbin.c`
- **Purpose:** Abstract base bin for DTLS-SRTP encoder/decoder composites.
- **Important symbols/config:** Common properties `connection-id`, `key`, `srtp/srtcp cipher/auth`; setting key/cipher/auth disables DTLS by calling virtual `remove_dtls_element`.
- **Dependencies:** GObject/GStreamer bin, subclass hook.
- **Integration role:** Shared policy layer between `dtlssrtpenc` and `dtlssrtpdec` for DTLS-vs-static-key mode switching.
- **Risks:** Runtime property mutations can tear out DTLS element mid-pipeline; subclass must handle safe removal.
- **Study notes:** Centralizes “manual SRTP config disables DTLS” behavior.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/dtls/gstdtlssrtpbin.h`
- **Purpose:** Abstract bin type and subclass vfunc contract declaration.
- **Important symbols/config:** `dtls_element` pointer in base struct; `remove_dtls_element` vfunc; cached key/cipher/auth state.
- **Dependencies:** GStreamer bin API.
- **Integration role:** Shared parent class for both SRTP wrapper elements.
- **Risks:** Subclasses depend on `dtls_element` lifecycle correctness.
- **Study notes:** Useful for understanding inheritance and property forwarding.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/dtls/gstdtlssrtpdec.c`
- **Purpose:** `dtlssrtpdec` composite RX element (demux + dtlsdec + srtpdec) outputting RTP/RTCP and optional decrypted data.
- **Important symbols/config:** Exposes `pem`, `peer-pem`, `connection-state`, `dtls-version`; handles `srtpdec::request-key`; supports request `data_src` pad from internal `dtlsdec`.
- **Dependencies:** Internal elements `dtlssrtpdemux`, `dtlsdec`, `srtpdec`; DTLS-SRTP base bin.
- **Integration role:** Primary RX public element for DTLS-SRTP usage; maps DTLS-derived key/cipher/auth into `application/x-srtp` caps for srtpdec.
- **Risks:** If DTLS disabled or key unavailable, request-key may fail; dynamic removal of DTLS element uses pad probe and assumes safe graph state transition.
- **Study notes:** Good place to trace how SRTP decoder key caps are constructed from handshake results.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/dtls/gstdtlssrtpdec.h`
- **Purpose:** Type declaration for `dtlssrtpdec`.
- **Important symbols/config:** Struct stores handles to internal `dtls_srtp_demux` and `srtp_dec`.
- **Dependencies:** Inherits from `GstDtlsSrtpBin`.
- **Integration role:** Declares composite element shape used by plugin.
- **Risks:** Minimal in header; lifecycle complexity is in `.c`.
- **Study notes:** Confirms this element is a bin wrapper, not a simple transform.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/dtls/gstdtlssrtpdemux.c`
- **Purpose:** Packet classifier element splitting inbound stream into DTLS vs RTP/RTCP(SRTP/SRTCP) by first-byte heuristic.
- **Important symbols/config:** `PACKET_IS_DTLS(b)` (`0x14..0x3f`), `PACKET_IS_RTP(b)` (`0x80..0xbf`); pads `sink`, `dtls_src`, `rtp_src`.
- **Dependencies:** GStreamer element/pad chain only.
- **Integration role:** Front-end demux in `dtlssrtpdec`.
- **Risks:** First-byte heuristic may drop unexpected/invalid packets silently (warn + drop); no deep validation.
- **Study notes:** Small but security/robustness-relevant due to classification logic.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/dtls/gstdtlssrtpdemux.h`
- **Purpose:** Type declaration for demux element.
- **Important symbols/config:** Struct holds two src pads (`rtp_src`, `dtls_src`).
- **Dependencies:** GStreamer core.
- **Integration role:** Supports factory registration and compile-time type checks.
- **Risks:** None significant at header level.
- **Study notes:** Confirms demux has fixed always pads, no dynamic pad negotiation.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/dtls/gstdtlssrtpenc.c`
- **Purpose:** `dtlssrtpenc` composite TX element combining `srtpenc` + `dtlsenc` + `funnel` (and per-stream `clocksync` for RTP).
- **Important symbols/config:** Properties `is-client`, `connection-state`, `rtp-sync`, `dtls-version`; signal `on-key-set`; dynamic request pads `rtp_sink_%d`, `rtcp_sink_%d`, `data_sink`.
- **Dependencies:** Internal elements `srtpenc`, `dtlsenc`, `funnel`, `clocksync`; enum transformation binds string nicknames to SRTP enum values.
- **Integration role:** Primary TX public element; accepts RTP/RTCP/data inputs, emits unified encrypted output; propagates DTLS-derived key into srtpenc unless user-set key/ciphers override.
- **Risks:** Runtime DTLS removal path relies on pad probe/event trigger; multiple dynamic pads and clocksync instances increase linking/lifecycle edge cases.
- **Study notes:** Best file to understand RTP sync option and key override precedence.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/dtls/gstdtlssrtpenc.h`
- **Purpose:** Type declaration for `dtlssrtpenc`.
- **Important symbols/config:** Struct fields `rtp_sync`, `srtp_enc`, `funnel`; extra function declarations for nick->enum helpers (not implemented in shown source).
- **Dependencies:** Base class header + GStreamer.
- **Integration role:** Compile-time contract for composite encoder.
- **Risks:** Declared helper APIs without visible implementation in provided files may indicate dead/legacy declarations.
- **Study notes:** Check repository-wide references for those helper prototypes.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/dtls/meson.build`
- **Purpose:** Build definition for `gstdtls` plugin library and docs source aggregation.
- **Important symbols/config:** `dtls_sources`, `dtls_headers`; option gating `dtls` with `webrtc` enabled; dependencies `openssl >= 1.0.1` and `libcrypto`.
- **Dependencies:** Meson options and global vars (`gst_dep`, `winsock2`, `plugins_install_dir`).
- **Integration role:** Conditionally builds/install plugin into gst-plugins-bad output set.
- **Risks:** Build disabled if OpenSSL/libcrypto missing; version floor is low and may require compatibility codepaths.
- **Study notes:** Confirms module inclusion set and dependency gating for platform/build troubleshooting.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/dtls/plugin.c`
- **Purpose:** Plugin entrypoint registering DTLS-related elements with GStreamer.
- **Important symbols/config:** `plugin_init()` registers `dtlsenc`, `dtlsdec`, `dtlssrtpdec`, `dtlssrtpenc`, `dtlssrtpdemux`; `GST_PLUGIN_DEFINE` metadata.
- **Dependencies:** `gstdtlselements.h`, GStreamer plugin API.
- **Integration role:** Final assembly point exposing plugin features at runtime.
- **Risks:** Uses `ret |= GST_ELEMENT_REGISTER(...)` pattern; relies on macro return semantics.
- **Study notes:** Quick runtime discovery checklist: if an element is missing, start by confirming plugin load and this registration path.

