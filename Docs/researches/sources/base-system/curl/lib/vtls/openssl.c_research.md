# Research: sources/base-system/curl/lib/vtls/openssl.c

Source group: `group-001353-aab2b0c14853`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/curl/lib/vtls/openssl.c`
**Purpose**  
OpenSSL-family TLS backend implementation for libcurl’s VTLS layer: context/session setup, handshake, cert verification, trust store loading, I/O over curl cfilters, shutdown, session cache integration, and backend capability registration.

**Important symbols / configuration**  
- Backend entrypoint: `const struct Curl_ssl Curl_ssl_openssl`.
- Core state machine: `ossl_connect_step1/2/3`, `ossl_connect`, `ossl_shutdown`, `ossl_close`.
- Context/bootstrap: `Curl_ossl_ctx_init`, `ossl_init_method`, `ossl_init_ssl`, `ossl_set_ssl_version_min_max`.
- Cert/trust handling: `Curl_ssl_setup_x509_store`, `ossl_populate_x509_store`, `ossl_load_trust_anchors`, `Curl_ossl_check_peer_cert`, `ossl_verifyhost`, `verifystatus` (OCSP), `ossl_check_issuer`, `ossl_check_pinned_key`.
- Session reuse/cache: `Curl_ossl_add_session`, `ossl_new_session_cb`, cached X509 store helpers (`ossl_get_cached_x509_store`, etc.).
- Client auth loading paths: PEM/DER/PKCS12/ENGINE/PROVIDER (`client_cert`, `pkcs12load`, `engineload`, `providerload`).
- Compile-time feature matrix via macros: `HAVE_OPENSSL3`, `HAVE_BORINGSSL_LIKE`, `USE_OPENSSL_ENGINE`, `OPENSSL_HAS_PROVIDERS`, `HAVE_SSL_SET1_ECH_CONFIG_LIST`, `OPENSSL_NO_OCSP`, etc.

**Dependencies**  
- Heavy OpenSSL APIs (`SSL_*`, `X509_*`, `OCSP_*`, `OSSL_PROVIDER`, `OSSL_STORE`, BIO).
- curl internals: cfilter transport (`Curl_conn_cf_send/recv`), SSL session cache, DNS HTTPS RR, keylog, hostcheck, tracing/logging, config structs.

**Integration role**  
Implements the `Curl_ssl` vtable contract used by VTLS core. It is the full adapter between curl’s backend-agnostic TLS flow and OpenSSL/LibreSSL/BoringSSL/AWS-LC behavior differences.

**Risks / sharp edges**  
- Very high conditional complexity across TLS libraries and versions; regressions can be backend-specific.
- Security-sensitive branching (verifyhost/verifypeer/verifystatus/ECH/client cert types) is easy to break.
- Ownership/lifetime hazards around `X509`, `SSL_SESSION`, BIO, provider/engine objects.
- Cache correctness risks in shared X509 store invalidation criteria (`CAfile`, timeout, partial-chain setting).

**Study notes**  
- Read with `vtls/vtls.c` to map lifecycle callbacks and state transitions.
- Focus first on: connect steps, cert verification path, and trust-store cache logic.
- Build a macro/feature table (OpenSSL vs BoringSSL vs LibreSSL vs AWS-LC) before modifying behavior.

---

## `sources/base-system/curl/lib/vtls/openssl.h`
**Purpose**  
Public backend header for curl’s OpenSSL VTLS implementation: feature-detection macros, `ossl_ctx` state, and exported backend APIs.

**Important symbols / configuration**  
- `struct ossl_ctx`: owns `SSL_CTX`, `SSL`, BIO method, IO/result flags, store/session flags.
- Backend exports: `Curl_ssl_openssl`, `Curl_ossl_ctx_init`, `Curl_ssl_setup_x509_store`, `Curl_ossl_add_session`, `Curl_ossl_check_peer_cert`, `Curl_ossl_report_handshake`.
- Capability macros: `HAVE_OPENSSL3`, `HAVE_BORINGSSL_LIKE`, `HAVE_KEYLOG_UPSTREAM`, `HAVE_KEYLOG_CALLBACK`, `HAVE_OPENSSL_EARLYDATA`.
- Win32 interoperability workaround: undefines `X509_NAME` and related macros after `<wincrypt.h>`.

**Dependencies**  
- OpenSSL headers (`opensslv.h`, `ossl_typ.h`, `ssl.h`) and curl core types (`urldata.h`).
- Windows crypto headers when `USE_WIN32_CRYPTO`.

**Integration role**  
Defines the stable interface between `openssl.c`, VTLS core, and other users (notably ngtcp2 integration paths mentioned in comments).

**Risks / sharp edges**  
- Macro feature detection drives ABI/behavior; wrong detection can silently disable or miswire features.
- Platform include-order issues on Windows can break OpenSSL type names if undef block is bypassed.

**Study notes**  
- Treat this header as the backend contract; cross-check every declaration with `openssl.c` implementation and `Curl_ssl` vtable usage.

---

## `sources/base-system/curl/lib/vtls/rustls.c`
**Purpose**  
Rustls TLS backend for curl VTLS: rustls config builder, handshake loop, encrypted I/O bridging through cfilters, certificate/CRL/client-auth setup, optional ECH/keylog, and backend registration.

**Important symbols / configuration**  
- Backend entrypoint: `const struct Curl_ssl Curl_ssl_rustls`.
- Backend state: `struct rustls_ssl_backend_data` (`config`, `conn`, buffered plaintext tracking, pending/shutdown flags).
- Core connect/I/O: `cr_connect`, `cr_send`, `cr_recv`, `cr_shutdown`, `cr_close`.
- Config assembly: `cr_init_backend` plus helpers:
  - `init_config_builder` (TLS versions + cipher selection),
  - verifier paths (`init_config_builder_verifier`, `...platform_verifier`, CRL helper),
  - client auth (`init_config_builder_client_auth`),
  - ECH (`init_config_builder_ech`),
  - keylog (`init_config_builder_keylog`).
- Cipher selection helper: `cr_get_selected_ciphers` maps curl cipher strings to rustls suites.

**Dependencies**  
- `rustls.h` FFI API and curl VTLS internals (ALPN helpers, DNS HTTPS RR, keylog, certinfo extraction, cfilters, trace/log).
- File loading via `curlx_fopen`/dynbuf for cert/key/CRL/CA inputs.

**Integration role**  
Alternative `Curl_ssl` backend implementing the same VTLS interface as OpenSSL, with rustls-specific constraints (e.g., TLS 1.2/1.3 only, platform verifier behavior, ECH support path).

**Risks / sharp edges**  
- Partial-send buffering logic (`plain_out_buffered`) must stay coherent across retries to avoid data duplication/loss.
- Feature mismatch with other backends (CA path semantics, CRL limitations with native verifier, pinned key/channel binding not implemented).
- Error translation (`map_error`) is coarse; some rustls failures collapse into generic curl codes.

**Study notes**  
- Track handshake loop invariants (`wants_read/wants_write`, `CURLE_AGAIN` handling) before touching I/O.
- Compare rustls capability flags in `Curl_ssl_rustls` vs OpenSSL backend to understand user-visible option parity gaps.

---

## `sources/base-system/curl/lib/vtls/rustls.h`
**Purpose**  
Minimal header exposing rustls backend registration symbol to VTLS core.

**Important symbols / configuration**  
- `extern const struct Curl_ssl Curl_ssl_rustls;`
- Guarded by `#ifdef USE_RUSTLS`.

**Dependencies**  
- `curl_setup.h` for feature toggles and base definitions.

**Integration role**  
Compile-time hook so VTLS can include/register rustls backend when enabled.

**Risks / sharp edges**  
- Very low in-file risk; most risk is build-configuration consistency (`USE_RUSTLS`).

**Study notes**  
- Use as entry pointer only; all behavior details are in `rustls.c`.

