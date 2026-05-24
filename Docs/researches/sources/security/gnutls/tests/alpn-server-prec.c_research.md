# Research: sources/security/gnutls/tests/alpn-server-prec.c

Source group: `group-026693-ad4cf34d09ee`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/gnutls/tests/Makefile.am`
- **Purpose:** Central Automake manifest for GnuTLS test build/run orchestration; defines which test binaries/scripts exist, how they link, and when they are enabled.
- **Important symbols/config:** `SUBDIRS`, `TESTS_ENVIRONMENT`, huge `ctests`/`indirect_tests`/`dist_check_SCRIPTS`, `check_PROGRAMS`, `TESTS`, feature gates (`ENABLE_PKCS11`, `HAVE_CMOCKA`, `ENABLE_DANE`, `WINDOWS`, `CROSS_COMPILING`, etc.), shared link vars (`LDADD`, `COMMON_*`), per-test overrides (`*_SOURCES`, `*_LDADD`, `*_CPPFLAGS`, `*_CFLAGS`).
- **Dependencies:** `libgnutls.la`, `libutils.la`, optional libs (`libdane`, `cmocka`, `pthread`, `libdl`, `gnulib`, `NETTLE`, `p11-kit`, `libtasn1`), plus many cert/data/script fixtures in `EXTRA_DIST`.
- **Integration role:** This is the entry point for test matrix composition; all listed C files below are integrated here (directly or through conditional groups).
- **Risks:** High maintenance surface; conditional combinatorics can silently drop coverage; env-var-heavy setup can hide platform-specific failures; duplicated/long lists increase merge-conflict risk.
- **Study notes:** Track tests by category (`tls13/*`, `pkcs11/*`, script-driven indirect tests). When debugging missing tests, start from relevant `if` gate and `check_PROGRAMS`/`TESTS` membership.

## `sources/security/gnutls/tests/aead-cipher-vec.c`
- **Purpose:** Validates vector AEAD APIs (`gnutls_aead_cipher_encryptv2`/`decryptv2`) across multiple ciphers and iovec lengths.
- **Important symbols/config:** `start(name, algo)` builds segmented plaintext/AAD (`giovec_t` arrays), derives key/IV sizes from algorithm metadata, encrypts/decrypts with `iov` count 1 and 2.
- **Dependencies:** `<gnutls/crypto.h>`, `utils.h` (`success`, `fail`, `debug`, `global_init`), GnuTLS AEAD cipher implementations.
- **Integration role:** Regression test for scatter/gather AEAD correctness and API contract (tag sizing, roundtrip success).
- **Risks:** Uses deterministic buffers only (not test vectors), so it checks API behavior more than cryptographic known-answer correctness; no negative/failure-path assertions.
- **Study notes:** FIPS mode gate excludes SIV and ChaCha20-Poly1305 checks, so behavior differs by runtime compliance mode.

## `sources/security/gnutls/tests/alerts.c`
- **Purpose:** Tests alert transmission/receipt semantics via `gnutls_alert_send` and `gnutls_record_recv`.
- **Important symbols/config:** Client sends warning `GNUTLS_A_USER_CANCELED` then fatal `GNUTLS_A_DECRYPT_ERROR`; server expects `GNUTLS_E_WARNING_ALERT_RECEIVED` then `GNUTLS_E_FATAL_ALERT_RECEIVED`.
- **Dependencies:** POSIX `socketpair`/`fork`/`wait`, GnuTLS session/alert APIs, `cert-common.h` server cert/key fixtures, `utils.h` helpers.
- **Integration role:** Verifies alert-layer behavior in live handshake context with explicit priority string (`AES_GCM`, TLS1.2).
- **Risks:** Unix-only (`_WIN32` skip); fork/signal timing may be fragile on unusual runtimes; `ign` parameter is unused (potential leftover API shape).
- **Study notes:** Good reference for interpreting recv-side alert return codes vs `gnutls_alert_get(session)` payload.

## `sources/security/gnutls/tests/alpn-server-prec.c`
- **Purpose:** Confirms `GNUTLS_ALPN_SERVER_PRECEDENCE` makes server preference win over client order.
- **Important symbols/config:** `start()` forks client/server; server sets 2 ALPN protocols with precedence flag; client advertises 3 (including an unknown token); server checks selected protocol matches expected.
- **Dependencies:** POSIX IPC/process APIs, GnuTLS ALPN APIs, anonymous credentials (`GNUTLS_CRD_ANON`), `utils.h`.
- **Integration role:** Protocol negotiation correctness test for ALPN selection policy.
- **Risks:** Skipped on Windows or when ALPN disabled; uses anonymous ciphers and TLS1.0-capable priority string for broad compatibility rather than modern production profile.
- **Study notes:** The four `doit()` scenarios encode precedence cases (same order, reversed order, partial overlap).

## `sources/security/gnutls/tests/anonself.c`
- **Purpose:** Self-contained client/server test for anonymous key exchange plus packetized receive API (`gnutls_record_recv_packet`).
- **Important symbols/config:** Multiple priority profiles (`ANON-DH`, `ANON-ECDH`, TLS1.2/TLS1.3/default), server imports static PKCS#3 DH params and echoes packet payloads.
- **Dependencies:** POSIX sockets/fork/wait, GnuTLS anon/DH/session APIs, `utils.h` (`print_dh_params_info`, `get_timeout`, logging helpers).
- **Integration role:** Exercises anonymous-auth handshake and packet API behavior across protocol versions.
- **Risks:** Anonymous suites are legacy/insecure for real deployments; handshake handling is less retry-tolerant than some other tests; Unix-only.
- **Study notes:** Useful for seeing `gnutls_packet_t` lifecycle (`recv_packet` → `packet_get` → `packet_deinit`).

## `sources/security/gnutls/tests/atfork.c`
- **Purpose:** Verifies internal fork-detection logic in GnuTLS atfork support.
- **Important symbols/config:** Directly includes internal `../lib/atfork.h` and `../lib/atfork.c`; tests `_gnutls_register_fork_handler`, `_gnutls_get_forkid`, `_gnutls_detect_fork` across parent/child/grandchild.
- **Dependencies:** Internal library source, POSIX `fork`/`waitpid`, `utils.h`.
- **Integration role:** White-box regression test for process-fork safety tracking.
- **Risks:** Tight coupling to internal implementation details; non-Windows only; including `.c` directly can drift if internals refactor.
- **Study notes:** This is intentionally not black-box API testing; it validates internal state transitions explicitly.

## `sources/security/gnutls/tests/auto-verify.c`
- **Purpose:** Tests automatic certificate verification APIs (`gnutls_session_set_verify_cert2` and `gnutls_session_set_verify_cert`) for expected fail/pass outcomes.
- **Important symbols/config:** In-memory PEM fixtures for CA/server/client; callback `cert_out_callback` prints path details; three scenarios: hostname mismatch failure, success via typed verify data, success via simplified API.
- **Dependencies:** `<gnutls/gnutls.h>`, `<gnutls/x509.h>`, `eagain-common.h` transport shims/macros (`HANDSHAKE*`, push/pull buffers), `utils.h`.
- **Integration role:** Core verification-path regression, including certificate chain import, key import, and post-handshake status checks.
- **Risks:** Large embedded static cert blobs increase cognitive load; duplicated setup code across test functions; handshake macro semantics must be understood to reason about failures.
- **Study notes:** Compare `gnutls_session_set_verify_cert2` (typed constraints: DNS + key purpose OID) vs `gnutls_session_set_verify_cert` (hostname shortcut).

## `sources/security/gnutls/tests/base64-raw.c`
- **Purpose:** Validates raw base64 encode/decode APIs without PEM headers.
- **Important symbols/config:** `encode`, `encode_new`, `decode_new`; test tables include valid vectors and failure cases (`spaces`, invalid prefix/suffix), expecting `GNUTLS_E_BASE64_DECODING_ERROR` where appropriate.
- **Dependencies:** GnuTLS base64 APIs (`gnutls_base64_*`, `gnutls_pem_base64_encode2` with `NULL` label), `utils.h`.
- **Integration role:** Regression coverage for raw base64 parsing strictness and roundtrip behavior.
- **Risks:** Case-insensitive comparison via `strncasecmp` is acceptable for base64 alphabet but can mask non-canonical casing assumptions in other encodings.
- **Study notes:** Useful contrast with `base64.c` (PEM-framed decoding rules).

## `sources/security/gnutls/tests/base64.c`
- **Purpose:** Tests PEM-style base64 encode/decode with BEGIN/END headers.
- **Important symbols/config:** `encode` and `decode` validate both named header decoding and `NULL`-name decode path; includes malformed-header/data/suffix and a historical leak-oriented short-input case (`leak1` with explicit `pem_size`).
- **Dependencies:** GnuTLS PEM base64 APIs (`gnutls_pem_base64_*`), `utils.h`.
- **Integration role:** Ensures strict PEM framing behavior and robust error handling.
- **Risks:** Header name mismatch handling is subtle (`GNUTLS_E_BASE64_UNEXPECTED_HEADER_ERROR`); malformed binary-ish test inputs can be platform-sensitive if string handling changes.
- **Study notes:** `pem_size` override is important for fuzz-like inputs containing embedded NULs.

## `sources/security/gnutls/tests/buffer.c`
- **Purpose:** Unit test for internal buffer unescape logic (`_gnutls_buffer_unescape`) and buffer memory safety.
- **Important symbols/config:** Table-driven `%xx` cases (`%20`, invalid `%2z`, partial `%`), append NUL terminator explicitly, pop into `gnutls_datum`, compare with expected string.
- **Dependencies:** Internal header `<gnutls_int.h>`, internal buffer APIs (`_gnutls_buffer_*`), `utils.h`.
- **Integration role:** White-box test of low-level utility used by higher-level parsers.
- **Risks:** Internal API coupling can break with refactors; only small ASCII cases covered; no explicit OOM/fault injection.
- **Study notes:** Good minimal example of buffer init/append/unescape/pop/clear lifecycle.

## `sources/security/gnutls/tests/cert-common.h`
- **Purpose:** Shared certificate/key fixture catalog for many tests; provides reusable `gnutls_datum_t` objects for CA chains, server/client certs, algorithm variants, and special-case cert semantics.
- **Important symbols/config:** Recommended “new tests” set centered on `ca3_*`; many named fixtures for RSA/ECC/EdDSA/GOST/PKCS#12/raw public key and niche behaviors (UTF-8 SANs, invalid UTF-8, insecure key sizes, RSA key-usage variants, TLS feature extensions, localhost/IP/IPv6 variants); aliases like `#define server_ca3_cert server_ca3_localhost_cert`.
- **Dependencies:** `<gnutls/gnutls.h>` datum type; consumed by numerous C tests and scripts listed in `Makefile.am`.
- **Integration role:** Canonical test PKI material source enabling deterministic, offline, cross-test credential reuse.
- **Risks:** Extremely large header with embedded private keys (intentionally test-only) and some weak/legacy keys; easy to misuse wrong fixture; heavy maintenance burden and duplication risk.
- **Study notes:** Treat as fixture registry: first choose trust root (`ca3_cert`), then pick endpoint cert by scenario (hostname/IP/algorithm/policy). The top comment’s recommended mapping is the quickest entry point.

