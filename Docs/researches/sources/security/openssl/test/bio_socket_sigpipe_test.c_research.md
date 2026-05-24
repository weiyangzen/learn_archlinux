# Research: sources/security/openssl/test/bio_socket_sigpipe_test.c

Source group: `group-027084-55d82b534297`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/test/bio_socket_sigpipe_test.c`
- **Purpose:** Verifies that socket BIO writes can avoid `SIGPIPE` delivery when `MSG_NOSIGNAL` is set, including normal send, kTLS control-message path, and TFO connect path.
- **Important symbols/config:** `sigpipe_seen`, `sigpipe_handler()`, `test_bio_write_triggers_sigpipe(int test)`, `BIO_set_send_flags(..., MSG_NOSIGNAL)`, optional `BIO_set_ktls_ctrl_msg_flag()`, `BIO_C_SET_CONNECT` for TFO.
- **Dependencies:** POSIX sockets/signals (`socketpair`, `sigaction`, `SIGPIPE`), OpenSSL BIO internals, test macros from `testutil.h`.
- **Integration role:** Added as `bio_socket_sigpipe_test` in `build.info` only on non-Windows, non-djgpp, socket-enabled targets; guards regression around SIGPIPE-safe socket BIO behavior.
- **Risks:** Platform variability (`MSG_NOSIGNAL`, `OSSL_TFO_SENDTO`, `OPENSSL_NO_KTLS`) causes many skip paths; handler restore relies on `oldsa` being valid.
- **Study notes:** Good reference for how OpenSSL tests “no signal side effects” rather than strict write return semantics.

### `sources/security/openssl/test/bio_tfo_test.c`
- **Purpose:** Exercises TCP Fast Open behavior through both BIO API and raw fd helpers; success criterion is robust connection behavior even when TFO unsupported.
- **Important symbols/config:** `GOOD_OS` gate, `OPENSSL_NO_TFO`, `test_bio_tfo()`, `test_fd_tfo()`, `BIO_set_tfo[_accept]`, `BIO_connect/BIO_accept_ex`, `OSSL_TFO_SENDTO`.
- **Dependencies:** socket APIs, `internal/bio_tfo.h`, nonblocking accept/connect patterns, `BIO_wait`/`BIO_socket_wait`.
- **Integration role:** Registered as `bio_tfo_test`; validates OpenSSL’s TFO abstraction across supported OSes.
- **Risks:** Timing-sensitive (`BIO_wait` with short deadlines), environment-dependent kernel/TFO policy, expected behavior differs by cookie state and client/server TFO mix.
- **Study notes:** Test is intentionally permissive: “TFO worked” is informational; “connection still works” is pass/fail.

### `sources/security/openssl/test/bn_internal_test.c`
- **Purpose:** Internal BN checks for enhanced primality status and correctness of precomputed small-factor constant.
- **Important symbols/config:** global `BN_CTX *ctx`, `ossl_bn_miller_rabin_is_prime(..., &status)`, `BN_PRIMETEST_PROBABLY_PRIME`, `ossl_bn_get0_small_factors()`, `primes[]` from `bn_prime.h`.
- **Dependencies:** internal BN headers (`crypto/bn.h`, `bn_prime.h`), OpenSSL BN API, `testutil`.
- **Integration role:** Built as `bn_internal_test` (static-link internal test) for low-level math invariants.
- **Risks:** Tied to internal symbols/ABI; failures can indicate subtle architecture-specific arithmetic issues.
- **Study notes:** Complements public BN tests by checking internals not reachable via public API.

### `sources/security/openssl/test/bn_rand_range.h`
- **Purpose:** Generated statistical parameters for `BN_rand_range()` goodness-of-fit and aggregate binomial pass threshold.
- **Important symbols/config:** `rand_range_cases[]` with `{range, iterations, critical}`, `binomial_critical = 29`.
- **Dependencies:** Included by `bntest.c`; generated externally by `statistics/bn_rand_range.py`.
- **Integration role:** Data-only fixture controlling stochastic test strictness.
- **Risks:** Regeneration drift can alter flakiness profile; not hand-edited by design.
- **Study notes:** Critical values encode chi-square thresholds per case; aggregate threshold reduces false alarm probability.

### `sources/security/openssl/test/bntest.c`
- **Purpose:** Main BN regression/functional/stochastic test driver; covers arithmetic, conversion, modular math, GF(2^m), primality, aliasing, constant-time behavior, and many historical bug regressions.
- **Important symbols/config:** global `ctx`; `setup_tests()` dual-mode (default suite vs stanza-file tests); `--stochastic` opt enabling `test_rand_range`; large vector sets (`ModExpTests`, signed/mpi cases); file-driven dispatch via `file_test_run`.
- **Dependencies:** OpenSSL BN/RAND/ERR APIs, internal helpers (`nelem`, `numbers`), `testutil` stanza parser, generated `bn_rand_range.h`.
- **Integration role:** Canonical BN test executable `bntest`; central safety net for arithmetic correctness and previous CVE-class bug patterns.
- **Risks:** Some tests are probabilistic (`test_rand_range`) and can rarely fail by chance; many architecture-specific regression vectors mean cross-platform sensitivity.
- **Study notes:** Key file for understanding BN semantics differences (e.g., truncating division signs, aliasing allowances, modulus constraints for Montgomery ops).

### `sources/security/openssl/test/bntests.pl`
- **Purpose:** Perl oracle script validating `bntests.txt` stanza vectors using `Math::BigInt`.
- **Important symbols/config:** `evaluate()` per stanza type (`Sum`, `LShift`, `Quotient`, `ModExp`, etc.), `EXPECTED_FAILURES`, custom truncated-division emulation to match OpenSSL `BN_div`.
- **Dependencies:** Perl `Math::BigInt`; test vector file format compatible with `bntest.c` file mode.
- **Integration role:** Independent cross-check against non-OpenSSL big integer implementation.
- **Risks:** Semantics mismatches (e.g., floor vs trunc division) require custom handling; script assumes known expected failures count.
- **Study notes:** Useful for debugging vector correctness separate from C implementation bugs.

### `sources/security/openssl/test/build.info`
- **Purpose:** Build manifest for OpenSSL test targets, libraries, feature gates, and per-program source/include/dependency wiring.
- **Important symbols/config:** `PROGRAMS{noinst}`, `SOURCE[...]`, `DEPEND[...]`, extensive `IF[{- ... -}]` feature/target conditionals; entries for `bntest`, `bn_internal_test`, `bio_tfo_test`, `bio_socket_sigpipe_test`, etc.
- **Dependencies:** OpenSSL unified build system metadata syntax; references `../libcrypto`, `../libssl`, `libtestutil.a`, internal helpers.
- **Integration role:** Authoritative registration point deciding which tests compile/run for a build configuration.
- **Risks:** Large conditional graph is fragile; duplicate/stale entries or gate mistakes can silently drop coverage on some platforms.
- **Study notes:** For “why test not built,” this file is the first place to inspect.

### `sources/security/openssl/test/build_wincrypt_test.c`
- **Purpose:** Build-only collision check between Windows CryptoAPI headers and OpenSSL headers/types.
- **Important symbols/config:** includes `windows.h` + `wincrypt.h` before OpenSSL headers on `_WIN32`; emits compile-time message/warning if `X509_NAME` macro behavior changed.
- **Dependencies:** Windows SDK headers, OpenSSL public headers.
- **Integration role:** Early warning for namespace/type conflicts in Windows builds.
- **Risks:** Not a runtime test; only validates compile compatibility.
- **Study notes:** Minimal `main()` intentionally keeps scope to header interaction.

### `sources/security/openssl/test/byteorder_test.c`
- **Purpose:** Validates endian load/store helpers for 16/32/64-bit values and returned pointer advancement.
- **Important symbols/config:** `OPENSSL_load_u{16,32,64}_{le,be}`, corresponding store functions, exact expected constants.
- **Dependencies:** `<openssl/byteorder.h>`, `testutil`.
- **Integration role:** Guards low-level serialization primitives used across crypto/protocol code.
- **Risks:** Small-surface test; won’t catch vectorized/unaligned corner cases beyond provided patterns.
- **Study notes:** Checks both value correctness and API contract (“return next pointer”).

### `sources/security/openssl/test/ca-and-certs.cnf`
- **Purpose:** Test CA/certificate OpenSSL config template for CSR/cert generation and extension scenarios.
- **Important symbols/config:** sections `[req]`, `[userreq]`, `[CA_default]`, extension profiles (`v3_ca`, `v3_ee`, `v3_skid`, `v3_akid`, etc.), env interpolation (`$ENV::CN2`).
- **Dependencies:** OpenSSL config parser and `ca`/`req` tooling behaviors.
- **Integration role:** Fixture config for cert/CA-related tests and scripts.
- **Risks:** Uses legacy digests (`sha1`) in some sections for compatibility testing; path assumptions (`./demoCA`) are environment-sensitive.
- **Study notes:** Good map of SKID/AKID and CA policy combinations used in regression tests.

### `sources/security/openssl/test/ca_internals_test.c`
- **Purpose:** Harness for internal CA DB update path (`do_updatedb`) using CLI-style arguments.
- **Important symbols/config:** `test_do_updatedb()`, `load_index/save_index/rotate_index/free_index`, ASN.1 time parsing via `test_asn1_string_to_time_t`, 64-bit `time_t` skip logic.
- **Dependencies:** `apps.h` internals, `crypto/asn1.h`, test argument framework.
- **Integration role:** Verifies internal CA index expiration/update logic and index rotation side effects.
- **Risks:** Mutates index files on disk; argument count/format strict; behavior depends on `time_t` width.
- **Study notes:** This is command-dispatch style (`do_updatedb` subcommand), not a broad multi-test file.

### `sources/security/openssl/test/casttest.c`
- **Purpose:** Regression vectors for deprecated low-level CAST cipher API (ECB + million-iteration stress).
- **Important symbols/config:** guarded by `#ifndef OPENSSL_NO_CAST`; `cast_test_vector()`, `cast_test_iterations()`, known-answer arrays `c`, `c_a`, `c_b`.
- **Dependencies:** `<openssl/cast.h>`, test macros, deprecated API allowance.
- **Integration role:** Keeps legacy CAST implementation behavior stable for internal/compat use.
- **Risks:** Heavy iteration test costs runtime; only ECB path checked.
- **Study notes:** Explicitly documents that low-level APIs are deprecated but still tested internally.

### `sources/security/openssl/test/cc_dummy.c`
- **Purpose:** Dummy QUIC congestion-control method implementation for tests.
- **Important symbols/config:** `OSSL_CC_DUMMY`, `ossl_cc_dummy_method` vtable, option binding for `OSSL_CC_OPTION_MAX_DGRAM_PAYLOAD_LEN`, fixed unlimited allowance (`SIZE_MAX`).
- **Dependencies:** internal QUIC CC interfaces (`internal/quic_cc.h`, `OSSL_PARAM` APIs).
- **Integration role:** Pluggable fake CC backend used by QUIC test executables (via `build.info` sources like `quic_*_test`).
- **Risks:** Intentionally non-realistic behavior can mask flow-control interactions if used outside targeted tests.
- **Study notes:** Demonstrates expected CC method contract and diagnostic bind/unbind semantics.

### `sources/security/openssl/test/cert_comp_test.c`
- **Purpose:** TLS 1.3 certificate compression tests, including pre-compression at `SSL` vs `SSL_CTX`, preference negotiation, and client-auth path.
- **Important symbols/config:** `test_ssl_cert_comp(test)` (4 modes), `SSL_CTX_set1_cert_comp_preference`, `SSL_CTX_compress_certs`, state callback checks (`TRCCC`/`TRSCC`), compile gates around TLS1.3 + groups + compression libs.
- **Dependencies:** libssl internals (`ssl_local.h`, `ssl_unwrap.h`), test helper handshake scaffolding, cert/key files from input certdir.
- **Integration role:** Ensures compressed certificate path negotiation and usage counters behave correctly.
- **Risks:** Feature-matrix fragile (zlib/brotli/zstd, TLS1.3 availability); typo mismatch in guard macro (`USEABLE/USABLE`) is a maintenance hazard.
- **Study notes:** Includes explicit scenario where pre-compressed cert exists but should not be used due to preference mismatch.

### `sources/security/openssl/test/chacha_internal_test.c`
- **Purpose:** Byte-granular ChaCha20 internal validation plus POWER10 ABI preservation regression test.
- **Important symbols/config:** `test_cha_cha_internal(n)` checks each prefix length; large `ref` keystream; POWER-specific `test_chacha20_p10_fpr_abi()` gated on `OPENSSL_ppccap_P & PPC_BRD31`.
- **Dependencies:** `crypto/chacha.h`, optional PPC arch headers and cpuid setup.
- **Integration role:** Catches boundary overrun/counter handling issues and platform-specific assembly ABI bugs.
- **Risks:** Arch-conditional coverage; POWER ABI test only runs when CPU capability bit is present.
- **Study notes:** The byte-by-byte harness is designed to detect writes beyond requested length.

### `sources/security/openssl/test/cipher_overhead_test.c`
- **Purpose:** Enumerates DTLS-capable ciphers and validates `ssl_cipher_get_overhead()` behavior.
- **Important symbols/config:** `cipher_enabled()` checks availability of cipher/digest or AEAD exception; logs per-cipher `(mac, in, blk, ex)` overhead tuple.
- **Dependencies:** internal `ssl_local.h`, cipher registry (`ssl3_num_ciphers`, `ssl3_get_cipher`), EVP lookup.
- **Integration role:** Internal consistency test for record overhead calculations used in DTLS sizing/path logic.
- **Risks:** Depends on compiled algorithm set; skipped ciphers reduce effective coverage.
- **Study notes:** Linked statically in build because it accesses internal symbols.

### `sources/security/openssl/test/cipherbytes_test.c`
- **Purpose:** Tests parsing of raw ClientHello cipher bytes into cipher and SCSV stacks.
- **Important symbols/config:** `SSL_bytes_to_cipher_list`, tests: empty input, unsupported IDs filtered, mixed valid+SCSV handling.
- **Dependencies:** `SSL_CTX`/`SSL` objects, libssl parsing helpers.
- **Integration role:** Validates robustness of cipher-list decoding path from wire-format bytes.
- **Risks:** Expected names/counts are tied to enabled cipher catalog and protocol support.
- **Study notes:** Distinguishes ordinary ciphers and signaling suites (`TLS_EMPTY_RENEGOTIATION_INFO_SCSV`, `TLS_FALLBACK_SCSV`).

### `sources/security/openssl/test/cipherlist_test.c`
- **Purpose:** Verifies default cipher ordering and `SSL_CTX_set_cipher_list()` behavior (implicit/explicit DEFAULT, clear-all failure, stdname matching).
- **Important symbols/config:** hardcoded `default_ciphers_in_order[]` with compile-time feature guards; fixture with server/client contexts; checks for `SSL_R_NO_CIPHER_MATCH`.
- **Dependencies:** libssl cipher list APIs, OpenSSL error queue, `testutil` fixture macros.
- **Integration role:** Prevents accidental default-priority regressions and API behavior drift.
- **Risks:** Hardcoded order is maintenance-heavy when policy changes; feature macro combinations alter expected list length.
- **Study notes:** Captures policy assertion: default list should already satisfy default security level.

### `sources/security/openssl/test/ciphername_test.c`
- **Purpose:** Cross-validates cipher ID ↔ standard-name ↔ OpenSSL-name mappings.
- **Important symbols/config:** large `cipher_names[]` table (copied from trace source), `SSL_CIPHER_standard_name()`, `OPENSSL_cipher_name()`, `get_std_name_by_id()`.
- **Dependencies:** libssl cipher registry and naming APIs.
- **Integration role:** Detects name mapping regressions and unknown/NULL handling behavior.
- **Risks:** Static mapping table can drift from source-of-truth if new suites added/renamed; some GOST IDs intentionally skipped.
- **Study notes:** Includes explicit negative tests for invalid/NULL input returning `"(NONE)"`.

