# Research: sources/security/gnutls/tests/gnutls_x509_crt_list_import.c

Source group: `group-026697-ea417a391fb5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/gnutls/tests/gnutls_x509_crt_list_import.c`
- **Purpose:** Exercises `gnutls_x509_crt_list_import` behavior for PEM chains: full import, truncated buffer behavior, retry after `GNUTLS_E_SHORT_MEMORY_BUFFER`, and malformed-cert failure.
- **Important symbols/config:** `MAX_CERTS`, `load_list(...)`, `test_st`, `tests[]`, flags like `GNUTLS_X509_CRT_LIST_IMPORT_FAIL_IF_EXCEED`.
- **Dependencies:** GnuTLS X.509 APIs; `cert-common.h` for embedded cert material; `utils.h` (`fail`, `success`, `global_init`).
- **Integration role:** Regression coverage for cert-list parsing semantics and return/value consistency (`max` count vs return code).
- **Risks/notes:** Large static PEM blobs are brittle to edit; retry logic is explicit and useful for API-contract study (in/out `max` semantics).

## `sources/security/gnutls/tests/gnutls_x509_crt_sign.c`
- **Purpose:** End-to-end build/sign/export/verify of an X.509 cert and byte-for-byte comparison against expected PEM.
- **Important symbols/config:** `mytime()` fixes timestamp for deterministic output; `saved_crt_pem` golden output; DN/SAN/EKU setters; `gnutls_x509_crt_sign`.
- **Dependencies:** `cert-common.h` (`key_dat`, `server_ecc_cert`), X.509 and cert verification APIs, `utils.h`.
- **Integration role:** Guards deterministic certificate encoding and correctness of setters + self-sign path.
- **Risks/notes:** Determinism depends on fixed time and key; strict DER/PERM byte checks can break if encoder normalization changes.

## `sources/security/gnutls/tests/gnutls_x509_privkey_import.c`
- **Purpose:** Validates private-key import (PEM + DER-converted), key-type detection, parameter verification, and sign/verify roundtrip.
- **Important symbols/config:** `sign_verify_data`, `load_privkey`, `load_privkey_in_der`, `tests[]` covering RSA/ECDSA/Ed25519 (and DSA if enabled).
- **Dependencies:** `gnutls_x509_privkey_*`, abstract `gnutls_privkey_t`/`gnutls_pubkey_t`, `cert-common.h`.
- **Integration role:** Regression for cross-format key import and operational usability (sign/verify).
- **Risks/notes:** Error-path handling around `exp_key_err` appears effectively unexercised by current table; `signature` lifetime assumptions in failure paths merit caution.

## `sources/security/gnutls/tests/handshake-false-start.c`
- **Purpose:** Tests false-start behavior across KX methods, DH sizes, TLS/DTLS, and call sequences (send/recv/explicit handshake call/bye).
- **Important symbols/config:** `try(...)`, `TEST_*` modes, `GNUTLS_ENABLE_FALSE_START`, `GNUTLS_SFLAGS_FALSE_START`, priority strings.
- **Dependencies:** `eagain-common.h` transport shims/macros (`HANDSHAKE`, buffers), `cert-common.h` certs and DH params.
- **Integration role:** Ensures false-start eligibility logic and application-data interleaving remain correct.
- **Risks/notes:** Matrix is broad but hand-written; fragile if priority syntax or false-start policy changes.

## `sources/security/gnutls/tests/handshake-large-cert.c`
- **Purpose:** Verifies handshake succeeds when server sends a large certificate message.
- **Important symbols/config:** Parent/child via `socketpair`+`fork`; server loads `data/large-cert.pem`; runs TLS 1.2, TLS 1.3, and `NORMAL`.
- **Dependencies:** POSIX sockets/process APIs, GnuTLS handshake/certificate APIs, `utils.h`.
- **Integration role:** Regression for record/handshake fragmentation and large certificate handling.
- **Risks/notes:** Skipped on Win32; fixed `cert_path[256]` and external test file dependency can cause environment fragility.

## `sources/security/gnutls/tests/handshake-large-packet.c`
- **Purpose:** Confirms large (~12KB each) custom extensions can be exchanged repeatedly, creating near-64KB handshake packets.
- **Important symbols/config:** Extension IDs `0xFA..0xFE`, `MAX_SIZE`, `gnutls_session_ext_register`, counters `TLSEXT_TYPE_server_sent/client_received`.
- **Dependencies:** GnuTLS extension callback API, `cert-common.h`, POSIX socketpair/fork harness.
- **Integration role:** Stress/regression for handshake message size handling on both client and server sides.
- **Risks/notes:** Uses global counters and process split; extension ID choices are test-local and nonstandard.

## `sources/security/gnutls/tests/handshake-timeout.c`
- **Purpose:** Validates handshake timeout enforcement (0ms normal, 100ms/1000ms timeout).
- **Important symbols/config:** `gnutls_handshake_set_timeout(session, tmo_ms)`; server intentionally stalls when timeout expected.
- **Dependencies:** anonymous ECDH credentials, Unix socketpair/fork, `utils.h`.
- **Integration role:** Regression for timeout path correctness and `GNUTLS_E_TIMEDOUT` behavior.
- **Risks/notes:** Timing-sensitive by nature; may be flaky under overloaded CI if scheduling delays distort assumptions.

## `sources/security/gnutls/tests/handshake-versions.c`
- **Purpose:** Tests server handling of various ClientHello version fields, including unsupported and odd values.
- **Important symbols/config:** Internal hook `_gnutls_hello_set_default_version`, `HANDSHAKE_EXPECT`, expected errors like `GNUTLS_E_UNSUPPORTED_VERSION_PACKET`.
- **Dependencies:** `eagain-common.h` nonblocking harness, certificate creds from `cert-common.h`.
- **Integration role:** Regression for protocol-version parsing and compatibility behavior.
- **Risks/notes:** Depends on private/internal symbol; more brittle to internal refactors than public-API-only tests.

## `sources/security/gnutls/tests/handshake-write.c`
- **Purpose:** Tests handshake short-circuiting via `gnutls_handshake_set_read_function` and direct forwarding with `gnutls_handshake_write`.
- **Important symbols/config:** `handshake_read_func`, temporary `error_push/error_pull`, later switch back to normal transport; TLS 1.3 key-update path.
- **Dependencies:** `eagain-common.h` (`HANDSHAKE`, `TRANSFER`), certs in `cert-common.h`, GnuTLS key update APIs.
- **Integration role:** Verifies alternative handshake I/O plumbing and manual key-update synchronization.
- **Risks/notes:** Deliberately drops `KEY_UPDATE` in callback then manually updates peer key; good edge-case coverage but subtle state coupling.

## `sources/security/gnutls/tests/hex.c`
- **Purpose:** Exercises hex encode/decode helpers and parsing edge cases.
- **Important symbols/config:** `encode`, `decode`, `decode2`; compares `gnutls_hex_encode2`/`gnutls_hex_decode2`/`gnutls_hex2bin`; test vectors include colon-separated and odd-length hex.
- **Dependencies:** core GnuTLS utility APIs, `utils.h`.
- **Integration role:** Regression for binary/text conversion behavior and error-code expectations.
- **Risks/notes:** Highlights API behavior differences (`hex_decode2` rejects colons while `hex2bin` accepts in this test setup).

## `sources/security/gnutls/tests/hex.h`
- **Purpose:** Small test helper header for constructing `gnutls_datum_t` from hex or string data.
- **Important symbols/config:** inline `SHEX()` (decode hex with assertion), inline `SDATA()` (dup string).
- **Dependencies:** `gnutls_hex_decode2`, `gnutls_strdup`, assertion macro `assert_int_equal` (provided by test framework includes).
- **Integration role:** Convenience utility for other tests needing compact data literals.
- **Risks/notes:** Ownership is caller-side (returned buffers need freeing); relies on external assertion macro visibility.

## `sources/security/gnutls/tests/hostname-check-utf8.c`
- **Purpose:** UTF-8/IDN hostname matching regression tests (RFC 2818-style checks with internationalized names).
- **Important symbols/config:** `pem_inv_utf8_dns` (intentionally problematic UTF-8 SAN context) vs `pem_utf8_dns` (A-label SANs); conditional checks on `IDN2_VERSION_NUMBER`.
- **Dependencies:** GnuTLS X.509 hostname APIs; optional `libidn2`.
- **Integration role:** Ensures no false positives on invalid Unicode handling and correct matches for valid IDN SANs.
- **Risks/notes:** Behavior varies by `libidn2` availability/version; test is skipped if absent.

## `sources/security/gnutls/tests/hostname-check.c`
- **Purpose:** Comprehensive hostname verification regression suite for wildcards, CN/SAN precedence, IP SANs, embedded NUL SAN, URI/SRV SAN interactions, and oversized SAN handling.
- **Important symbols/config:** Large corpus of embedded certs (`wildcards`, `pem1..pem10`, `pem_ips`, `multi_cns`, `dns_uri_and_cn`, `pem_1825_oversized_san`, etc.); uses both `gnutls_x509_crt_check_hostname` and `...check_hostname2` flags.
- **Dependencies:** GnuTLS X.509 parsing + hostname verification logic, `utils.h`.
- **Integration role:** Core regression net for policy-sensitive hostname-matching rules and past bug fixes.
- **Risks/notes:** Very high-value but brittle fixture set; conditional `SUPPORT_COMPLEX_WILDCARDS` changes coverage; protects against insecure fallback-to-CN behavior and wildcard over-acceptance.

