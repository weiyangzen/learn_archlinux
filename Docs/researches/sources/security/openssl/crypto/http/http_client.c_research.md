# Research: sources/security/openssl/crypto/http/http_client.c

Source group: `group-026878-0171ee032eb4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/crypto/http/build.info`
- **Purpose**: Build wiring for OpenSSL HTTP support inside `libcrypto`.
- **Important symbols/config**:
  - Always compiles `http_lib.c` into `../../libcrypto`.
  - Compiles `http_client.c` and `http_err.c` only when `http` is not disabled (`IF[{- !$disabled{http} -}]`).
- **Dependencies/integration role**:
  - Ensures URL/parsing helpers in `http_lib.c` are available broadly, while active HTTP client/error-string logic is feature-gated.
- **Risks/study notes**:
  - Feature behavior differs significantly with `OPENSSL_NO_HTTP`; downstream code must handle missing client-path functionality at build time.

## `sources/security/openssl/crypto/http/http_client.c`
- **Purpose**: Core HTTP transport engine for OpenSSL, with blocking/non-blocking request/response exchange, redirect handling, ASN.1-aware response validation, and proxy CONNECT support.
- **Important symbols/configuration**:
  - `struct ossl_http_req_ctx_st`: full transfer/session state (BIOs, buffers, headers, timeouts, keep-alive, expected content type, redirect URL).
  - State machine constants `OHS_*` drive all I/O phases (`WRITE_*`, `FIRSTLINE`, `HEADERS`, `ASN1_*`, `STREAM`, error paths).
  - Limits: `HTTP_VERSION_MAX_REDIRECTIONS` (50), max response length/header lines (`max_resp_len`, `max_hdr_lines`).
  - HTTP behavior: request line uses HTTP/1.0; supports status `200`, `301`, `302`; preserves ≥400 response bodies for diagnostics.
- **Dependencies**:
  - OpenSSL BIO/ERR/ASN1/EVP/CMP/TRACE stacks; socket BIO connect path when sockets enabled.
  - Optional TLS wrapping via callback `OSSL_HTTP_bio_cb_t`.
- **Integration role**:
  - Low-level API: `OSSL_HTTP_REQ_CTX_*`.
  - High-level API: `OSSL_HTTP_open`, `OSSL_HTTP_set1_request`, `OSSL_HTTP_exchange`, `OSSL_HTTP_get`, `OSSL_HTTP_transfer`, `OSSL_HTTP_close`, `OSSL_HTTP_proxy_connect`.
  - Used by other protocols/components in OpenSSL that fetch or post ASN.1 payloads over HTTP(S) (e.g., PKI workflows).
- **Risks**:
  - Complex state machine; subtle retry/timeout/partial-read bugs are easy to introduce.
  - Header/body parsing is strict; malformed server behavior can hard-fail exchanges.
  - Redirect policy is intentionally constrained (no POST redirect, HTTPS→HTTP blocked), which may break permissive real-world endpoints.
  - Proxy and keep-alive semantics depend on server/proxy compliance; interoperability edge cases likely.
- **Study notes**:
  - Read in order: `OSSL_HTTP_set1_request` → `OSSL_HTTP_REQ_CTX_exchange`/`_nbio` → `OSSL_HTTP_exchange`.
  - Focus on transitions around `OHS_HEADERS_ERROR`, `OHS_ASN1_HEADER`, and redirect handling for correctness reasoning.

## `sources/security/openssl/crypto/http/http_err.c`
- **Purpose**: Generated registration of HTTP error reason strings for OpenSSL’s error queue.
- **Important symbols/configuration**:
  - `HTTP_str_reasons[]`: mapping from `HTTP_R_*` reason codes to human-readable strings.
  - `ossl_err_load_HTTP_strings()`: idempotent loader guarded by `OPENSSL_NO_ERR`.
- **Dependencies/integration role**:
  - Tied to `ERR_LIB_HTTP`; supports diagnostics emitted throughout HTTP parsing/transport code.
- **Risks/study notes**:
  - Generated file (`mkerr.pl`); manual edits are overwritten.
  - Any new `HTTP_R_*` constants must be regenerated here to keep diagnostics complete.

## `sources/security/openssl/crypto/http/http_lib.c`
- **Purpose**: URL parsing and proxy-selection utility layer for OpenSSL HTTP code.
- **Important symbols/configuration**:
  - `OSSL_parse_url()`: generic URL decomposition (`scheme`, `user`, `host`, `port`, `path`, `query`, `fragment`), including IPv6 literal handling.
  - `OSSL_HTTP_parse_url()`: HTTP/HTTPS-specific validation and default-port resolution (`80`/`443`).
  - `OSSL_HTTP_adapt_proxy()` + `use_proxy()`: applies `http_proxy`/`https_proxy` and `no_proxy`/`OPENSSL_*` env logic.
- **Dependencies**:
  - ERR/BIO helpers, internal `ossl_safe_getenv`, ctype utilities, optional socket host constants.
- **Integration role**:
  - Feeds connection setup in `http_client.c` (`OSSL_HTTP_open`, proxy parsing/selection).
- **Risks**:
  - `no_proxy` matching is substring-based with boundary checks; still worth scrutinizing for hostname edge cases.
  - URL parser is strict (path/port validation), so non-conforming but tolerated URLs elsewhere may fail here.
- **Study notes**:
  - Good first entry point for understanding accepted URL/proxy forms before tracing transport behavior in `http_client.c`.

