# Research: sources/security/gnutls/tests/slow/test-ciphers-openssl.sh

Source group: `group-026735-6ba9eee3ac49`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnutls/tests/slow/Makefile.am`
- **Purpose:** Defines the Automake build/test wiring for the `tests/slow` suite (tests that are expensive, especially under Valgrind).
- **Important symbols/config:** `check_PROGRAMS`, `TESTS`, `dist_check_SCRIPTS`, `TESTS_ENVIRONMENT`, `AM_CPPFLAGS`, `LDADD`; conditional blocks `ENABLE_MINITASN1`, `HAVE_LIBCRYPTO`, `WINDOWS`.
- **Dependencies:** Internal test utility library (`../libutils.la`), gnulib (`../../gl/libgnu.la`), main GnuTLS library, optional OpenSSL (`$(LIBCRYPTO)`).
- **Integration role:** Registers slow binaries/scripts into `make check`, injects stable env (e.g., `LC_ALL=C`, `GNUTLS_SYSTEM_PRIORITY_FILE`, `OPENSSL_ia32cap=0`) for deterministic behavior.
- **Risks:** Conditional inclusion means coverage varies by build features (OpenSSL/minitasn1/windows), so CI matrix differences can hide regressions.
- **Study notes:** `TEST_EXTENSIONS=.sh` + `SH_LOG_COMPILER=$(SHELL)` indicates shell tests are first-class test targets, not ad-hoc scripts.

### `sources/security/gnutls/tests/slow/README`
- **Purpose:** Declares why this directory exists: tests are “slow” mostly when run under Valgrind.
- **Integration role:** Human-facing classification for test scheduling/expectations.
- **Risks:** Minimal documentation; no per-test runtime rationale.
- **Study notes:** Treat this directory as performance-heavy correctness/robustness checks.

### `sources/security/gnutls/tests/slow/cipher-api-test.c`
- **Purpose:** Validates legal/illegal usage of `gnutls_cipher_*` and `gnutls_aead_cipher_*` APIs, including error-code behavior.
- **Important symbols/config:** `test_cipher_happy`, `test_cipher_invalid_partial`, AEAD invalid-path tests, optional `test_aead_invalid_too_long_encrypt` gated by `SIZE_MAX`/`AES_GCM_ENCRYPT_PLAINTEXT_MAX`; `fork_subtest()` isolation; `check_status()`.
- **Dependencies:** GnuTLS crypto APIs, test harness (`utils.h`: `global_init`, `fail`, `success`, `debug`), POSIX `fork/wait/signal`; skipped on Windows (`exit(77)`).
- **Integration role:** Negative-path robustness tests for API contract enforcement and backend assertion safety.
- **Risks:** Platform-dependent (fork required), long-message test only compiled on large `size_t`; allows child `SIGABRT` (expected for some backend assertions), which may mask nuanced crash causes.
- **Study notes:** `doit()` is the harness entrypoint; cipher set changes in FIPS mode (`gnutls_fips140_mode_enabled()`).

### `sources/security/gnutls/tests/slow/cipher-openssl-compat.c`
- **Purpose:** Cross-validates GnuTLS AEAD output/decryptability against OpenSSL EVP for AES-GCM/CCM and optionally ChaCha20-Poly1305.
- **Important symbols/config:** `cipher_test()` loop over randomized key/nonce/plaintext/AAD; OpenSSL branch for CCM handling (`EVP_CTRL_CCM_*`); OpenSSL-version gates.
- **Dependencies:** GnuTLS AEAD APIs, OpenSSL EVP (`<openssl/evp.h>`), test harness `utils.h`.
- **Integration role:** Interop regression guard between GnuTLS and OpenSSL behavior for common AEAD modes.
- **Risks:** Feature/version divergence (LibreSSL/OpenSSL conditionals) can reduce coverage; heavy randomized loop may be runtime-expensive.
- **Study notes:** Test checks both internal round-trip and OpenSSL decrypt of GnuTLS ciphertext each iteration.

### `sources/security/gnutls/tests/slow/cipher-test.c`
- **Purpose:** Runs GnuTLS built-in self-tests for cipher/digest/mac/pk paths, intended to exercise accelerated code paths.
- **Important symbols/config:** `gnutls_*_self_test(GNUTLS_SELF_TEST_FLAG_ALL, 0)`, `handle_sigill`.
- **Dependencies:** GnuTLS self-test API, test harness `global_init`; POSIX signal handling; Windows skipped (`exit(77)`).
- **Integration role:** Sanity/health gate for crypto primitives with CPU-feature-specific implementations.
- **Risks:** `SIGILL` exits `0`, so illegal-instruction scenarios can be treated as pass (intentional tolerance, but weakens strict failure signal).
- **Study notes:** Shell wrapper drives this with multiple `GNUTLS_CPUID_OVERRIDE` values to vary acceleration paths.

### `sources/security/gnutls/tests/slow/crypto.c`
- **Purpose:** Minimal compile/link/runtime smoke test proving `<gnutls/crypto.h>` alone is sufficient for basic hash use.
- **Important symbols/config:** `gnutls_hash_fast(GNUTLS_DIG_SHA256, "abc", 3, output)`.
- **Dependencies:** GnuTLS global init/deinit + crypto header.
- **Integration role:** API surface regression guard (header completeness + symbol availability).
- **Risks:** Very narrow functional coverage; no output verification beyond return code.
- **Study notes:** Useful as an include-contract test, not cryptographic correctness test.

### `sources/security/gnutls/tests/slow/gendh.c`
- **Purpose:** Verifies DH parameter generation path (`2048`-bit) works end-to-end.
- **Important symbols/config:** `gnutls_dh_params_init`, `gnutls_dh_params_generate2(dh_params, 2048)`.
- **Dependencies:** GnuTLS DH API, test harness `utils.h`.
- **Integration role:** Slow-path coverage for expensive prime generation.
- **Risks:** Runtime-heavy; may be flaky/time-consuming on constrained systems.
- **Study notes:** Good indicator for big-number/randomness integration health.

### `sources/security/gnutls/tests/slow/hash-large.c`
- **Purpose:** Tests hashing/HMAC over very large buffers (at/above 32-bit boundaries) to catch length/overflow issues.
- **Important symbols/config:** `size = UINT_MAX + 64*1024`, mmap-backed read-only buffer, known-answer checks (`SHA256_HASH`, `SHA1_HASH`, `SHA1_MAC`), both one-shot and incremental hashing.
- **Dependencies:** `mmap` (`HAVE_MMAP`), non-FreeBSD branch, GnuTLS hash/HMAC APIs, test harness utilities.
- **Integration role:** Boundary-condition regression test for large-input digest logic and chunked update semantics.
- **Risks:** Skips on many platforms (`exit(77)` paths); relies on mmap/virtual memory availability; signal handlers convert `SIGSEGV/SIGBUS` to skip.
- **Study notes:** Verifies equality of streaming and fast APIs on the same oversized input.

### `sources/security/gnutls/tests/slow/test-ciphers-api.sh`
- **Purpose:** Wrapper that sets `PROG=./cipher-api-test${EXEEXT}` and reuses common cipher test driver logic.
- **Dependencies:** `test-ciphers-common.sh`.
- **Integration role:** Hooks API misuse tests into shared CPUID-override execution matrix.
- **Risks:** Behavior inherits all assumptions/bugs of shared script.
- **Study notes:** Very thin entrypoint; most logic centralized in common script.

### `sources/security/gnutls/tests/slow/test-ciphers-common.sh`
- **Purpose:** Shared execution matrix for cipher-related binaries under different `GNUTLS_CPUID_OVERRIDE` values.
- **Important symbols/config:** Runs default, no-optimization (`0x1`), AESNI/SSSE3/PCLMUL/AVX/SHA_NI/padlock variants; uses `exit_if_non_x86`; optionally checks `lscpu`.
- **Dependencies:** `../scripts/common.sh`, host CPU feature tooling.
- **Integration role:** Expands one test binary into many hardware-feature scenarios to catch backend-specific regressions.
- **Risks:** `VALGRIND` variable is rewritten but not directly used in this script; potential typo in label (`SSEE3` output vs SSSE3).
- **Study notes:** This is the key fan-out layer for CPU-acceleration coverage.

### `sources/security/gnutls/tests/slow/test-ciphers-openssl.sh`
- **Purpose:** Wrapper selecting `cipher-openssl-compat` and delegating execution matrix to shared cipher script.
- **Dependencies:** `test-ciphers-common.sh`.
- **Integration role:** Runs OpenSSL compatibility checks across CPUID override scenarios.
- **Risks:** Inherits matrix-script assumptions; OpenSSL availability gated at build level in `Makefile.am`.
- **Study notes:** Keeps wrapper logic minimal and uniform with other cipher tests.

### `sources/security/gnutls/tests/slow/test-ciphers.sh`
- **Purpose:** Wrapper selecting `cipher-test` self-test binary and reusing shared matrix script.
- **Dependencies:** `test-ciphers-common.sh`.
- **Integration role:** Connects built-in crypto self-tests to CPU feature override coverage.
- **Risks:** Inherits shared-script behavior (including skip logic and environment assumptions).
- **Study notes:** Symmetric structure with the API/OpenSSL wrapper scripts.

### `sources/security/gnutls/tests/slow/test-hash-large.sh`
- **Purpose:** Orchestrates `hash-large` runs under multiple CPUID overrides, including concurrent background runs.
- **Important symbols/config:** `run_test()` helper; feature discovery via `lscpu`; first batch includes default/`0x1`/optional SSSE3+SHA_NI, second batch padlock (`0x200000`, `0x400000`) after `exit_if_non_padlock`.
- **Dependencies:** `../scripts/common.sh`, shell job control/wait, `lscpu`.
- **Integration role:** Ensures large-hash correctness across acceleration-path permutations.
- **Risks:** `for i in "$WAITPID"` uses quoted aggregate string, likely iterates as one token instead of per PID; can weaken/incorrectly execute wait handling.
- **Study notes:** Concurrency is intended to reduce wall-clock time, but wait-loop quoting should be reviewed for correctness.

