# Research: sources/base-system/curl/lib/vtls/vtls_scache.h

Source group: `group-001355-cc6f71b43f70`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/curl/lib/vtls/vtls_scache.h`
- Purpose: Declares curl’s TLS session cache API, peer-key derivation, cache locking, and session object model used by VTLS backends.
- Important symbols/configuration: `CURL_SCACHE_MAX_13_LIFETIME_SEC`, `CURL_SCACHE_MAX_12_LIFETIME_SEC`, `Curl_ssl_peer_key_make/build`, `Curl_ssl_scache_*` APIs, `struct Curl_ssl_session` (ticket bytes, ALPN, TLS version, early data, QUIC TP, expiry).
- Dependencies: `cfilters.h`, `urldata.h`, internal `ssl_peer`, `ssl_primary_config`; gated by `USE_SSL` and optional `USE_SSLS_EXPORT`.
- Integration role: Backend-agnostic contract for storing/reusing TLS sessions and related backend objects across connections/transfers.
- Risks: Heavy ownership/locking contracts are caller-driven; misuse can cause leaks/UAF/races. Session lifetime policies are centralized here but enforcement is backend-specific.
- Study notes: Pay attention to “takes ownership” and “must be locked” comments; they define correctness boundaries more than types do.

## `sources/base-system/curl/lib/vtls/vtls_spack.c`
- Purpose: Implements binary serialization/deserialization of `Curl_ssl_session` for session export/import.
- Important symbols/configuration: Tag IDs (`CURL_SPACK_*`), big-endian helpers (`spack_enc/dec{8,16,32,64}`), field encoders (`spack_encstr16`, `spack_encdata16`), `Curl_ssl_session_pack/unpack`.
- Dependencies: `vtls_scache.h` session struct/lifecycle, `dynbuf`, tracing (`CURL_TRC_SSLS`), `curlx_memdup0`.
- Integration role: Wire format bridge between in-memory session cache objects and external persistence/export callbacks (`USE_SSLS_EXPORT` path).
- Risks: Unknown tag or malformed length hard-fails unpack (`CURLE_READ_ERROR`), so format evolution is strict. Unpack does not explicitly enforce presence of required fields beyond parse success.
- Study notes: Format is compact tagged stream with fixed version byte; no schema negotiation beyond exact version match.

## `sources/base-system/curl/lib/vtls/vtls_spack.h`
- Purpose: Header for session pack/unpack APIs.
- Important symbols/configuration: `Curl_ssl_session_pack`, `Curl_ssl_session_unpack`; enabled only for `USE_SSL && USE_SSLS_EXPORT`.
- Dependencies: Forward-declared `dynbuf`, `Curl_ssl_session`, `Curl_easy`.
- Integration role: Minimal surface used by TLS backends/session export code to convert cache entries to/from bytes.
- Risks: Small API, but correctness depends on caller handling of ownership and buffer validity.
- Study notes: Keep in sync with `vtls_spack.c` tags/version if format changes.

## `sources/base-system/curl/lib/vtls/wolfssl.c`
- Purpose: Full wolfSSL backend implementation for curl VTLS: context creation, handshake state machine, I/O, verification, session reuse/cache, shutdown, and backend registration.
- Important symbols/configuration: Build/version guards (`USE_WOLFSSL`, `LIBWOLFSSL_VERSION_HEX`), feature gates (`OPENSSL_EXTRA`, `HAVE_ALPN`, `WOLFSSL_EARLY_DATA`, `HAVE_WOLFSSL_CTX_GENERATEECHCONFIG`), custom BIO chain (`USE_BIO_CHAIN`), X509 store cache key `MPROTO_WSSL_X509_KEY`, backend vtable `Curl_ssl_wolfssl`.
- Dependencies: wolfSSL APIs, curl connection-filter layer (`Curl_conn_cf_send/recv`), SSL session cache (`vtls_scache`), optional session pack/export path, X.509 parser (`x509asn1` for pinning), DNS HTTPS-RR for ECH.
- Integration role: One concrete `struct Curl_ssl` provider implementing transport-facing TLS behavior and exposing capability flags (ALPN/ECH/CA cache/ciphers/curves/pinning).
- Risks: Many compile-time branches increase combinatorial test surface; behavior differs by wolfSSL build options. Manual state/ownership across handshake/session cache/early-data paths is complex. CA-store sharing logic is subtle and timeout/path-sensitive. Workarounds for known wolfSSL issues can age poorly.
- Study notes: Read in flow order: init (`Curl_wssl_ctx_init`) -> connect state machine (`wssl_connect`) -> handshake (`wssl_handshake`) -> send/recv/shutdown. Track `wssl->io_result` and `connssl->io_need` to understand nonblocking behavior.

## `sources/base-system/curl/lib/vtls/wolfssl.h`
- Purpose: Public internal header for wolfSSL backend types and entry points.
- Important symbols/configuration: `struct wssl_ctx` (`ssl_ctx`, `ssl`, IO/handshake result flags, shutdown/x509-store bits), callback typedefs for setup and session-reuse decisions, exported helpers (`Curl_wssl_ctx_init`, `Curl_wssl_setup_x509_store`, `Curl_wssl_verify_pinned`).
- Dependencies: `USE_WOLFSSL`, `urldata.h`, wolfSSL forward declarations.
- Integration role: Contract between generic VTLS framework and wolfSSL implementation details.
- Risks: `wssl_ctx` state fields are shared across multiple phases; misuse by callers/extensions can corrupt handshake/shutdown logic.
- Study notes: Pair this header with `wolfssl.c` to map lifecycle of each `wssl_ctx` field.

## `sources/base-system/curl/lib/vtls/x509asn1.c`
- Purpose: Lightweight ASN.1/X.509 parser/converter used when backends provide raw certificate blobs but limited structured extraction APIs.
- Important symbols/configuration: Limits (`CURL_ASN1_MAX`, recursion limit), core parser `getASN1Element`, converters (`ASN1tostr`, `OID2str`, `GTime2str`, `UTime2str`), cert parser `Curl_parseX509`, extractor `Curl_extract_certinfo`.
- Dependencies: Enabled for selected TLS backends (gnutls/schannel/mbedtls/wolfssl/rustls), `dynbuf`, base64, curl certinfo plumbing.
- Integration role: Supports certificate info reporting and, for wolfSSL path, public-key extraction for pinning checks.
- Risks: Not a full ASN.1 validator; assumes TLS backend already validated certificate syntax. Hard limits (size/recursion/32-bit OID fields) may reject unusual but valid encodings. Some generic error mapping (e.g., pubkey path) can obscure root cause.
- Study notes: Parser is intentionally permissive/targeted; use it as field extractor, not trust anchor. Unit-test annotations (`@unittest`) mark critical conversion routines.

## `sources/base-system/curl/lib/vtls/x509asn1.h`
- Purpose: Shared ASN.1/X.509 type and API declarations for backends that need cert parsing/extraction.
- Important symbols/configuration: ASN.1 tag constants, `struct Curl_asn1Element`, `struct Curl_X509certificate`, prototypes for `Curl_parseX509`, `Curl_extract_certinfo`, `Curl_verifyhost`.
- Dependencies: Built only for supported TLS backends; depends on `cfilters.h` and `urldata.h`.
- Integration role: Common internal schema for certificate decomposition used by multiple TLS backends.
- Risks: API assumes caller passes valid DER bounds; misuse yields parse failures rather than defensive recovery.
- Study notes: Field layout mirrors RFC 5280 TBSCertificate structure and is consumed directly by `x509asn1.c` logic.

