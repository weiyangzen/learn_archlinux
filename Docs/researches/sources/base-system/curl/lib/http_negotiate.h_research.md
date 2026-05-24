# Research: sources/base-system/curl/lib/http_negotiate.h

Source group: `group-001339-bccba55b715d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/curl/lib/http2.c`
- **Purpose:** Full HTTP/2 transport implementation for curl’s connection-filter stack (`Curl_cft_nghttp2`), including session lifecycle, stream multiplexing, framing callbacks, flow control, push, upgrade/switch paths, send/recv, keepalive, and shutdown.
- **Important symbols/config:** `cf_h2_ctx` (connection/session state), `h2_stream_ctx` (per-transfer stream state), window/buffer macros (`H2_*`, `HTTP2_HUGE_WINDOW_SIZE`), nghttp2 callbacks (`on_frame_recv`, `on_header`, `on_data_chunk_recv`, etc.), cfilter ops (`cf_h2_connect/send/recv/...`).
- **Dependencies:** Heavy on nghttp2 and curl internals: `cfilters`, `bufq/bufcp`, `uint_hash`, request parser (`h1_req_parser`), header dyn structures, multi scheduler (`Curl_multi_mark_dirty`, `Curl_multi_connchanged`), auth/URL helpers for push.
- **Integration role:** Acts as the HTTP/2 protocol layer between socket/TLS filters and transfer logic; maps `Curl_easy` handles to stream IDs, converts H1 request model to H2 headers, and feeds response headers/body/trailers to upper layers.
- **Risks/edge cases:** Complex state transitions (pause/unpause, GOAWAY, RST, early close), flow-window tuning under rate limits, push stream ownership and handle duplication, partial reads/writes and `CURLE_AGAIN`, and correctness under connection reuse/shutdown races.
- **Study notes:** Focus first on callback-driven control flow (`on_header`/`on_frame_recv` + `cf_h2_recv/send`) and stream hash ownership (`data->mid` ↔ `h2_stream_ctx`) to understand error handling and cleanup paths.

## `sources/base-system/curl/lib/http2.h`
- **Purpose:** Public internal interface for HTTP/2 support when `USE_NGHTTP2` is enabled.
- **Important symbols/config:** `DEFAULT_MAX_CONCURRENT_STREAMS`, upgrade/switch APIs, allocator hooks for nghttp2, stream-error probe `Curl_h2_http_1_1_error`, exported cfilter `Curl_cft_nghttp2`.
- **Dependencies:** `curl_setup.h`, nghttp2 types (indirectly for verbose frame printer).
- **Integration role:** Contract used by other HTTP/connection modules to trigger H2 setup/upgrade and query H2-specific behavior.
- **Risks:** Feature-guarded macros return unsupported errors when nghttp2 is absent; callers must handle compile-time/runtime capability differences.
- **Study notes:** Pair with `http2.c` for actual behavior; header mainly exposes entry points and fallback stubs.

## `sources/base-system/curl/lib/http_aws_sigv4.c`
- **Purpose:** Builds AWS SigV4-compatible Authorization headers (also supports provider variants via `CURLOPT_AWS_SIGV4` syntax).
- **Important symbols/config:** `Curl_output_aws_sigv4`, canonicalization helpers (`canon_path`, `canon_query`, `make_headers`), payload hash logic including S3 `UNSIGNED-PAYLOAD`, provider/region/service parsing, HMAC chain macros.
- **Dependencies:** SHA256/HMAC (`curl_sha256`, `Curl_hmacit`), URL/query/path utilities, dynbuf/slist helpers, request state/headers in `Curl_easy`.
- **Integration role:** Runs during HTTP header generation and populates `data->req.hd_auth` (+ optional date/content-sha256 headers).
- **Risks/edge cases:** Canonicalization strictness (query normalization, duplicate header merge), timestamp/header override behavior, limits (`MAX_QUERY_COMPONENTS`), and service-specific path encoding exceptions (S3 family).
- **Study notes:** Unit-test tagged helpers (`canon_path`, `canon_query`) are key to signature correctness; canonical request/string-to-sign logs are useful for debugging mismatches.

## `sources/base-system/curl/lib/http_aws_sigv4.h`
- **Purpose:** Declares SigV4 header output entry point.
- **Important symbols/config:** `Curl_output_aws_sigv4(struct Curl_easy *data)`.
- **Dependencies:** `dynbuf`, `urldata`, HTTP feature guards.
- **Integration role:** Included by HTTP auth/header assembly code.
- **Risks:** None beyond compile guards; behavior is implemented in `.c`.
- **Study notes:** Minimal interface header.

## `sources/base-system/curl/lib/http_chunks.c`
- **Purpose:** Implements HTTP/1.1 chunked transfer decoding (incoming) and encoding (outgoing), including trailer handling.
- **Important symbols/config:** `Curl_chunker` state machine (`CHUNK_*`), parser core `httpchunk_readwrite`, unencoder `Curl_httpchunk_unencoder`, encoder `Curl_httpchunk_encoder`, chunk size bounds (`CURL_CHUNKED_MINLEN/MAXLEN`).
- **Dependencies:** client writer/reader abstractions (`Curl_cwriter`, `Curl_creader`), dynbuf and bufq, request flags (`http_te_skip`, EOS flags).
- **Integration role:** Plugs into transfer pipeline to transparently decode chunked responses and generate chunked requests when needed.
- **Risks/edge cases:** Malformed chunk/trailer framing, passthrough write failures, partial-EOS handling (`CURLE_PARTIAL_FILE`), and trailer callback abort behavior.
- **Study notes:** Trace the decoder states from `CHUNK_HEX` to `CHUNK_DONE`; this is a classic finite-state parser with strict error transitions.

## `sources/base-system/curl/lib/http_chunks.h`
- **Purpose:** Declares chunked parser state enums, `Curl_chunker` struct, and encoder/decoder APIs.
- **Important symbols/config:** `CHUNK_MAXNUM_LEN`, `ChunkyState`, `CHUNKcode`, `Curl_httpchunk_*` functions, `Curl_httpchunk_add_reader`.
- **Dependencies:** HTTP feature guard + dynbuf.
- **Integration role:** Shared contract between HTTP core and chunked codec implementation.
- **Risks:** Caller misuse of stateful API across transfers can corrupt parsing.
- **Study notes:** Read enum comments; they document parser semantics and expected wire format.

## `sources/base-system/curl/lib/http_digest.c`
- **Purpose:** HTTP Digest auth glue layer: parse server challenge and emit Authorization header.
- **Important symbols/config:** `Curl_input_digest`, `Curl_output_digest`, `Curl_http_auth_cleanup_digest`.
- **Dependencies:** Generic auth backend (`vauth`), per-connection/user credential state in `Curl_easy`.
- **Integration role:** Used by HTTP auth negotiation code for host/proxy digest flows.
- **Risks:** Challenge absence handling (`authp->done = FALSE`) and proxy/non-proxy split; correctness depends on `vauth` routines.
- **Study notes:** This file is orchestration, not crypto; digest math lives in `vauth`.

## `sources/base-system/curl/lib/http_digest.h`
- **Purpose:** Digest auth API declarations.
- **Important symbols/config:** input/output/cleanup function prototypes.
- **Dependencies:** HTTP + digest feature guards.
- **Integration role:** Include point for HTTP auth modules.
- **Risks:** None beyond guard-dependent availability.
- **Study notes:** Minimal header.

## `sources/base-system/curl/lib/http_negotiate.c`
- **Purpose:** SPNEGO/Negotiate HTTP auth state management for host and proxy, including token exchange and optional channel binding.
- **Important symbols/config:** `Curl_input_negotiate`, `Curl_output_negotiate`, `http_auth_nego_reset`, connection states (`GSS_AUTH*`), persistence flags (`noauthpersist`, `havemultiplerequests`).
- **Dependencies:** `vauth` SPNEGO helpers, TLS channel-binding retrieval, credential linking to connection.
- **Integration role:** Drives multi-round Negotiate auth headers (`Authorization: Negotiate ...`) within HTTP request loop.
- **Risks/edge cases:** State reset on failed/restarted handshakes, per-connection credential pinning, platform-specific GSS/SSPI status handling.
- **Study notes:** Follow state transitions (`RECV/SENT/DONE/SUCC`) to understand when headers are emitted or suppressed.

## `sources/base-system/curl/lib/http_negotiate.h`
- **Purpose:** Declares Negotiate auth input/output APIs.
- **Important symbols/config:** `Curl_input_negotiate`, `Curl_output_negotiate`.
- **Dependencies:** HTTP + `USE_SPNEGO` guard.
- **Integration role:** Internal interface for HTTP auth stack.
- **Risks:** Guarded availability.
- **Study notes:** Simple wrapper header.

## `sources/base-system/curl/lib/http_ntlm.c`
- **Purpose:** NTLM HTTP auth handshake handling (Type1/Type2/Type3 messages), for server and proxy auth.
- **Important symbols/config:** `Curl_input_ntlm`, `Curl_output_ntlm`, state machine (`NTLMSTATE_*`), base64 token encode/decode, SSPI init path.
- **Dependencies:** NTLM core generators/parsers (`curl_ntlm_core`, `vauth`), credential/connection state, optional SSPI.
- **Integration role:** Adds or consumes `Authorization: NTLM ...` headers during auth negotiation.
- **Risks/edge cases:** Restart/reject handling, per-connection credential linkage, backend-specific behavior (SSPI/global init), handshake failure mapping to access denied.
- **Study notes:** Distinguish parser path (incoming challenge) from emitter path (outgoing type1/type3), and watch state promotion to `LAST`.

## `sources/base-system/curl/lib/http_ntlm.h`
- **Purpose:** NTLM auth API declarations.
- **Important symbols/config:** `Curl_input_ntlm`, `Curl_output_ntlm`.
- **Dependencies:** HTTP + `USE_NTLM` guard.
- **Integration role:** Internal interface for auth orchestration.
- **Risks:** None beyond compile-time guards.
- **Study notes:** Minimal.

## `sources/base-system/curl/lib/http_proxy.c`
- **Purpose:** HTTP proxy CONNECT setup via cfilter, including CONNECT request construction and protocol-specific subfilter installation (H1/H2) based on ALPN/proxy type.
- **Important symbols/config:** `Curl_http_proxy_create_CONNECT`, `dynhds_add_custom`, `cf_proxy_ctx`, `http_proxy_cf_connect`, `Curl_cf_http_proxy_insert_after`, `Curl_cft_http_proxy`.
- **Dependencies:** HTTP request builder/auth output, proxy/header config, cfilter framework, H1/H2 proxy subfilters, ALPN query APIs.
- **Integration role:** Acts as proxy tunnel setup layer; once CONNECT is established it delegates to installed protocol-specific proxy filter.
- **Risks/edge cases:** Header suppression/override quirks, sensitive header forwarding checks, unsupported negotiated ALPN fallback, and subfilter installation sequencing.
- **Study notes:** Key flow is: connect lower transport -> detect ALPN -> install subfilter -> reconnect subchain.

## `sources/base-system/curl/lib/http_proxy.h`
- **Purpose:** Proxy helper declarations/constants for HTTP CONNECT and proxy cfilter insertion.
- **Important symbols/config:** `enum Curl_proxy_use`, `Curl_http_proxy_create_CONNECT`, `Curl_cf_http_proxy_insert_after`, `PROXY_TIMEOUT`, `IS_HTTPS_PROXY`.
- **Dependencies:** proxy/http feature guards and `urldata`.
- **Integration role:** Shared API for proxy-capable connection setup code.
- **Risks:** Incorrect `proxytype`/http version combinations can mis-shape CONNECT behavior.
- **Study notes:** Mainly configuration/entry points.

## `sources/base-system/curl/lib/httpsrr.c`
- **Purpose:** Parses and stores HTTPS DNS RR (SVCB/HTTPS) parameters (ALPN, hints, ECH, port, etc.), with optional c-ares integration and verbose printing.
- **Important symbols/config:** `Curl_httpsrr_set`, `Curl_httpsrr_from_ares`, `Curl_httpsrr_applicable`, `Curl_httpsrr_cleanup`, ALPN decoder and codepoint handlers.
- **Dependencies:** DNS structs (when `USE_ARES`), ALPN mapping, dynbuf tracing helpers.
- **Integration role:** Supplies connection setup with HTTPS RR metadata (e.g., ALPN preference, alternate endpoint hints).
- **Risks/edge cases:** Malformed RR value lengths, unknown key handling, ownership of duplicated buffers, applicability checks (target/port constraints).
- **Study notes:** `Curl_httpsrr_set` switch is the canonical key semantics map; review alongside RFC 9460 key definitions.

## `sources/base-system/curl/lib/httpsrr.h`
- **Purpose:** Defines HTTPS RR data model and APIs.
- **Important symbols/config:** `Curl_https_rrinfo` fields, SvcParam key code macros (`HTTPS_RR_CODE_*`), applicability/cleanup/dup APIs, optional ares parser.
- **Dependencies:** `USE_HTTPSRR`, optional `<ares.h>`.
- **Integration role:** Shared struct contract between DNS resolver integration and connection logic.
- **Risks:** Caller must manage lifecycle via cleanup/dup semantics.
- **Study notes:** `complete` and `port_set` flags are important for downstream validity checks.

## `sources/base-system/curl/lib/idn.c`
- **Purpose:** Internationalized domain name conversion utilities (Unicode ↔ ASCII/punycode) and hostname normalization for connections.
- **Important symbols/config:** `Curl_idnconvert_hostname`, `Curl_idn_decode`, `Curl_idn_encode`, ASCII detection helpers; backend-specific paths for libidn2, Windows IDN API, Apple ICU/iconv.
- **Dependencies:** platform IDN libraries/APIs, hostname struct ownership conventions.
- **Integration role:** Normalizes non-ASCII hostnames before DNS/connect while preserving display name.
- **Risks/edge cases:** backend differences in normalization/transitional behavior, max-length constraints (platform paths), encoding conversion failures.
- **Study notes:** With libidn2, code tries non-transitional first then transitional fallback; this compatibility behavior matters for legacy domains.

## `sources/base-system/curl/lib/idn.h`
- **Purpose:** IDN API declarations and backend-availability macros.
- **Important symbols/config:** `USE_IDN` define (derived), conversion/helper prototypes, no-op fallback macro for free.
- **Dependencies:** compile-time backend selection.
- **Integration role:** Lets other modules call IDN conversion independent of backend choice.
- **Risks:** Macro fallback (`Curl_idn_decode(x) NULL`) means callers must be guard-aware.
- **Study notes:** Availability is determined at compile time by one of libidn2/win32/apple backends.

## `sources/base-system/curl/lib/if2ip.c`
- **Purpose:** Resolves local interface name to IP address (v4/v6), plus IPv6 scope classification helper.
- **Important symbols/config:** `Curl_if2ip`, `Curl_ipv6_scope`, multiple platform implementations (`getifaddrs`, `ioctl(SIOCGIFADDR)`, stub fallback).
- **Dependencies:** OS networking APIs and `curlx_inet_ntop`.
- **Integration role:** Supports features that bind/select local interfaces (and FTP-related paths per guards).
- **Risks/edge cases:** Platform capability gaps, inability to distinguish some ioctl errors, IPv6 scope-id filtering requirements, interface AF mismatch handling.
- **Study notes:** `getifaddrs` path is most complete (scope-aware for IPv6); other paths degrade behavior.

## `sources/base-system/curl/lib/if2ip.h`
- **Purpose:** Declares interface-to-IP API, IPv6 scope constants, and portability structs for Interix.
- **Important symbols/config:** `IPV6_SCOPE_*`, `if2ip_result_t`, `Curl_if2ip` signature (includes scope args under `USE_IPV6`), `Curl_ipv6_scope`.
- **Dependencies:** build flags for IPv6/platform quirks.
- **Integration role:** Shared contract for callers needing interface-bound address resolution.
- **Risks:** Conditional signature/behavior by build flags can complicate cross-platform call paths.
- **Study notes:** Return enum clearly separates “interface missing” from “interface exists but AF unsupported.”

