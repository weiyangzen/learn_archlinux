# Research: sources/base-system/curl/lib/vtls/cipher_suite.h

Source group: `group-001352-e660f768c906`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/curl/lib/vtls/apple.c`
- **Purpose**: Implements Apple Security-framework certificate-chain verification (`SecTrust`) for curl’s VTLS layer when `USE_APPLE_SECTRUST` is enabled.
- **Important symbols/config**:
  - `Curl_vtls_apple_verify(...)`: main verifier API.
  - Compile-time gates for API availability: `SUPPORTS_SecTrustEvaluateWithError`, `REQUIRES_SecTrustEvaluateWithError`, `SUPPORTS_SecOCSP`, `HAVE_BUILTIN_AVAILABLE`.
  - Uses `verifyhost` and `no_revoke` from curl SSL config.
- **Dependencies**: CoreFoundation/Security (`SecPolicy*`, `SecTrust*`, `CF*`), curl VTLS config accessors, logging (`infof/failf`), DER callback from backend.
- **Integration role**: Secondary verifier path (notably used by GnuTLS backend on Apple when native CA store is requested and GnuTLS verification fails).
- **Risks**:
  - Behavior differs by OS SDK/min target; runtime/compile-time feature gating is complex.
  - Revocation behavior is policy-sensitive and intentionally avoids “positive response required” strictness.
  - Any DER callback or CF object lifecycle error causes hard verification failure.
- **Study notes**: Track the two evaluation branches (`SecTrustEvaluateWithError` vs legacy `SecTrustEvaluate`) and cleanup path correctness.

---

### FILE: `sources/base-system/curl/lib/vtls/apple.h`
- **Purpose**: Declares Apple SecTrust verification API and cert-DER callback typedef for VTLS consumers.
- **Important symbols/config**:
  - `typedef Curl_vtls_get_cert_der(...)`
  - `Curl_vtls_apple_verify(...)`
  - Guarded by `#ifdef USE_APPLE_SECTRUST`.
- **Dependencies**: Forward declarations for `Curl_cfilter`, `Curl_easy`, `ssl_peer`; relies on curl core `CURLcode`.
- **Integration role**: Thin contract layer used by TLS backends (e.g., GnuTLS) to hand certificate chains into Apple trust verification.
- **Risks**: Callback contract must be respected exactly (index bounds, DER pointer/length ownership expectations).

---

### FILE: `sources/base-system/curl/lib/vtls/cipher_suite.c`
- **Purpose**: Maps cipher suite names (OpenSSL-style and RFC-style) to IANA IDs and back, for backends that need ID lists (mbedTLS/rustls).
- **Important symbols/config**:
  - `Curl_cipher_suite_lookup_id`, `Curl_cipher_suite_walk_str`, `Curl_cipher_suite_get_str`.
  - Compressed table design: `cs_txt`, `CS_ENTRY`, `cs_list[]`, 6-byte packed token indexes.
  - Built only for `USE_MBEDTLS || USE_RUSTLS` (with extra entries under `USE_MBEDTLS`).
- **Dependencies**: curl string helpers (`curl_strnequal`, `curl_msnprintf`), memory compare, compile-time backend feature flags.
- **Integration role**: Shared utility to parse `CURLOPT_SSL_CIPHER_LIST`-style input and produce backend-usable suite IDs.
- **Risks**:
  - Token index/table drift can silently corrupt mappings.
  - Unknown tokens/suites return 0 and are skipped by callers.
  - Separator logic (`-` vs `_`, plus list separators) must match caller expectations.
- **Study notes**: Understand the zip/unzip bit-packing; unit reference mentioned (`tests/unit/unit3205.c`) is key for regression confidence.

---

### FILE: `sources/base-system/curl/lib/vtls/cipher_suite.h`
- **Purpose**: Public VTLS header for cipher-suite mapping helpers.
- **Important symbols/config**:
  - Declarations for lookup/walk/stringify APIs.
  - Guarded by `USE_MBEDTLS || USE_RUSTLS`.
- **Dependencies**: `curl_setup.h`, standard integer types via curl setup.
- **Integration role**: API boundary consumed by backend implementations (notably mbedTLS code path).
- **Risks**: Caller must provide sufficient output buffer (`~64` suggested) and correctly manage pointer walking semantics.

---

### FILE: `sources/base-system/curl/lib/vtls/gtls.c`
- **Purpose**: Full GnuTLS backend implementation for curl VTLS: init/cleanup, handshake, verification, ALPN, session cache, early data, send/recv/shutdown.
- **Important symbols/config**:
  - Backend vtable: `Curl_ssl_gnutls`.
  - Connection path: `gtls_connect_step1` → `cf_gtls_handshake` → `gtls_verifyserver`.
  - Trust setup/cache: `Curl_gtls_client_trust_setup`, shared creds in `multi->proto_hash` with timeout + CAfile matching.
  - Session reuse/0-RTT: `Curl_gtls_ctx_init`, `Curl_gtls_cache_session`, handshake hook on `NEW_SESSION_TICKET`.
  - Verification helpers: `gtls_verify_cert`, `gtls_verify_ocsp_status`, pinning (`pkp_pin_peer_pubkey`), optional Apple SecTrust fallback.
- **Dependencies**: GnuTLS/X509/OCSP APIs, nettle SHA256, curl VTLS internals, session cache subsystem, keylog subsystem, Apple verifier (conditional).
- **Integration role**: One of curl’s core TLS engines; adapts cfilter I/O to GnuTLS transport callbacks and exposes backend capabilities flags.
- **Risks**:
  - Many feature-dependent branches (`TLS1.3`, early data, SRP, Apple native trust, QUIC) increase test matrix complexity.
  - Trust-anchor caching criteria are strict; misconfiguration can bypass cache and hurt performance.
  - Early-data and session-ticket timing is subtle (TLS1.3 cache updates async via handshake messages).
  - Verification combines multiple mechanisms; incorrect flag handling may weaken/over-tighten checks.
- **Study notes**: Focus on state machines (`connecting_state`, `earlydata_state`) and how `io_result` bridges cfilter errors into GnuTLS errno model.

---

### FILE: `sources/base-system/curl/lib/vtls/gtls.h`
- **Purpose**: Declares GnuTLS backend structures and exported helpers.
- **Important symbols/config**:
  - `struct gtls_shared_creds` (refcounted credentials + trust-setup flag + CAfile/time metadata).
  - `struct gtls_ctx` (session, shared creds, SRP creds, I/O status, shutdown flag).
  - APIs for context init, trust setup, verify, session cache, handshake report.
  - `USE_GNUTLS_SRP` macro resolution based on build flags.
- **Dependencies**: GnuTLS types, curl timing (`curltime`), VTLS forward declarations.
- **Integration role**: Shared contract between `gtls.c` and other VTLS components/QUIC integrations.
- **Risks**: Refcount and ownership rules must be followed; misuse can leak or double-free shared credentials.

---

### FILE: `sources/base-system/curl/lib/vtls/hostcheck.c`
- **Purpose**: Implements hostname/certificate wildcard matching used by OpenSSL and Schannel backends.
- **Important symbols/config**:
  - `Curl_cert_hostcheck(...)` public entry.
  - Internal `hostmatch` enforces RFC6125-like wildcard policy with trailing-dot normalization.
  - Rejects wildcard matching on IP literals (`Curl_host_is_ipnum`).
- **Dependencies**: `hostip.h`, `curl_memrchr.h`, optional inet headers.
- **Integration role**: Shared verifier utility for backend CN/SAN host matching behavior.
- **Risks**:
  - Wildcard semantics are security-sensitive; regressions could allow overbroad matches.
  - Pattern normalization and dot-handling must stay aligned with browser-like behavior assumptions.
- **Study notes**: The “at least two dots in wildcard pattern” rule is critical to avoid overly broad `*.tld` matches.

---

### FILE: `sources/base-system/curl/lib/vtls/hostcheck.h`
- **Purpose**: Header for certificate hostname matching helper.
- **Important symbols/config**:
  - `Curl_cert_hostcheck(...)` declaration.
  - Guarded for OpenSSL/Schannel builds.
- **Dependencies**: `curl_setup.h`.
- **Integration role**: Minimal API bridge to backend-specific verification code.
- **Risks**: None beyond API misuse (incorrect length parameters).

---

### FILE: `sources/base-system/curl/lib/vtls/keylog.c`
- **Purpose**: Implements TLS key log file support (`SSLKEYLOGFILE`) for supported backends.
- **Important symbols/config**:
  - `Curl_tls_keylog_open/close/enabled/file_name`.
  - `Curl_tls_keylog_write_line`, `Curl_tls_keylog_write` (NSS key log format style).
  - Active only for OpenSSL/GnuTLS/wolfSSL/rustls builds; stubbed otherwise.
- **Dependencies**: environment variable access, file I/O wrapper (`curlx_fopen`), hex encoding helper (`Curl_hexbyte`).
- **Integration role**: Cross-backend utility used by TLS backends to emit secrets for packet decryption tooling.
- **Risks**:
  - Security-sensitive: writing session secrets to disk.
  - Global static file pointer/name are process-global; thread-safety assumptions rely on simple append usage.
- **Study notes**: Line-length bounds and explicit newline handling are defensive; file buffering differs on Windows vs non-Windows.

---

### FILE: `sources/base-system/curl/lib/vtls/keylog.h`
- **Purpose**: Declares keylog API and size limits used by TLS backends.
- **Important symbols/config**:
  - `KEYLOG_LABEL_MAXLEN`, `CLIENT_RANDOM_SIZE`, `SECRET_MAXLEN`.
  - Function declarations for open/close/status/write.
- **Dependencies**: `curl_setup.h`.
- **Integration role**: Shared interface for backend-specific keylog callbacks.
- **Risks**: Callers must obey secret-size constraints (`<=48`) and provide valid client-random bytes.

---

### FILE: `sources/base-system/curl/lib/vtls/mbedtls.c`
- **Purpose**: Full mbedTLS backend implementation for curl VTLS: TLS setup, cert/key/CRL loading, handshake, ALPN, session cache, send/recv/shutdown.
- **Important symbols/config**:
  - Backend vtable: `Curl_ssl_mbedtls`.
  - Config pipeline: `mbed_load_cacert` / `mbed_load_clicert` / `mbed_load_privkey` / `mbed_load_crl` / `mbed_configure_ssl`.
  - Cipher parsing uses shared mapper (`vtls/cipher_suite.*`) with optional ECJPAKE special-case.
  - Verification callback `mbed_verify_cb` always runs; flags are adjusted based on `verifypeer/verifyhost`.
  - TLS version min/max set by `mbed_set_ssl_version_min_max`; supports 3.2+ baseline with version-conditional behavior.
- **Dependencies**: mbedTLS + PSA crypto APIs, curl VTLS/session-cache/x509 helpers, cipher-suite mapping module.
- **Integration role**: Alternative TLS engine with curl cfilter BIO bridging and capability flags (ALPN, certinfo, cipher lists, optional TLS1.3 suites, pinned key, etc.).
- **Risks**:
  - Heavy compile-time branching by mbedTLS version/features (`3.x` vs `4.x`, FS IO, PEM parse, CRL parse, TLS1.3).
  - PEM blob null-termination quirks require copy/patch logic; mistakes break cert/key loading.
  - `mbedtls_ssl_write` blocked-write semantics are tricky; code tracks `send_blocked_len` to avoid data loss.
- **Study notes**: Session persistence differs by TLS version; TLS1.3 ticket-driven updates are handled during read paths.

---

### FILE: `sources/base-system/curl/lib/vtls/mbedtls.h`
- **Purpose**: Declares exported mbedTLS backend descriptor.
- **Important symbols/config**:
  - `extern const struct Curl_ssl Curl_ssl_mbedtls;`
  - Guarded by `USE_MBEDTLS`.
- **Dependencies**: `curl_setup.h`.
- **Integration role**: Registration point for selecting mbedTLS backend in curl’s VTLS dispatch.
- **Risks**: Minimal; mainly build-configuration coupling.

