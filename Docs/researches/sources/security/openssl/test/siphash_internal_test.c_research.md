# Research: sources/security/openssl/test/siphash_internal_test.c

Source group: `group-027102-5ed68fca52b1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/test/rdcpu_sanitytest.c`
- **Purpose:** Sanity-checks CPU RNG instruction wrappers (`RDRAND`/`RDSEED` on x86, `RNDR`/`RNDRRS` on AArch64).
- **Key symbols/config:** `sanity_check_bytes()`, `OPENSSL_cpuid_setup()`, arch gates `IS_X_86`/`IS_AARCH_64`, capability bits from `OPENSSL_ia32cap_P` and `OPENSSL_armcap_P`.
- **Dependencies:** OpenSSL internal CPU-capability globals, asm-backed RNG byte functions, `testutil` macros.
- **Integration role:** Registers only supported tests at runtime via `setup_tests()`; avoids false failures on unsupported CPUs/builds.
- **Risks/study notes:** Heuristic checks (repeated bytes/zero-runs/failure counts) may be noisy across environments; useful for catching wrong instruction width/path selection.

### `sources/security/openssl/test/recordlentest.c`
- **Purpose:** Validates TLS record length overflow handling for plaintext and encrypted records across TLS 1.2/1.3.
- **Key symbols/config:** `write_record()`, `fail_due_to_record_overflow()`, test IDs `TEST_*_OVERFLOW_*`, constants like `SSL3_RT_MAX_*`.
- **Dependencies:** `ssltestlib` helpers (`create_ssl_ctx_pair`, `create_ssl_connection`), OpenSSL error queue (`ERR_peek_error`).
- **Integration role:** Negative/positive boundary tests ensure correct overflow alerts/reasons and protocol-version-specific limits.
- **Risks/study notes:** Directly crafts wire records, so fragile if record parsing rules/constants change; compile-time skips for disabled protocol/features reduce coverage in slim builds.

### `sources/security/openssl/test/recursive.cnf`
- **Purpose:** Deliberately recursive provider config to exercise config recursion/diagnostic handling.
- **Key symbols/config:** `openssl_conf`, `config_diagnostics = yes`, `[provider_sect] = provider_sect`.
- **Dependencies:** OpenSSL config loader/parser.
- **Integration role:** Fixture for tests expecting recursion detection/failure behavior.
- **Risks/study notes:** Intentionally invalid; should never be used as normal runtime config.

### `sources/security/openssl/test/rpktest.c`
- **Purpose:** Large matrix test for TLS Raw Public Key (RPK) negotiation, auth, failures, and resumption behavior.
- **Key symbols/config:** `test_rpk()` with 2304 combinations, `SSL_CTX_set1_{server,client}_cert_type`, `SSL_add_expected_rpk`, DANE enable calls, PHA/resumption scenarios.
- **Dependencies:** TLS test helpers, DANE internals, cert/key fixture set (RSA/ECDSA/EdDSA), optional TLS1.2/1.3 feature gates.
- **Integration role:** Core coverage for RPK protocol behavior and API validation (`test_rpk_api()`).
- **Risks/study notes:** High combinatorial complexity; copy/paste error risk visible in `setup_tests()` null checks for `cert448/privkey448/cert25519/privkey25519` (checks wrong variables), likely weakening fixture validation.

### `sources/security/openssl/test/rsa_complex.c`
- **Purpose:** Compile-time compatibility check for `<complex.h>` macro `I` vs `<openssl/rsa.h>` identifiers.
- **Key symbols/config:** Conditional includes based on C99 and non-DJGPP.
- **Dependencies:** C compiler/libc headers, OpenSSL RSA headers.
- **Integration role:** Build-sanity sentinel; runtime always returns success.
- **Risks/study notes:** No runtime assertions; only catches compile/include conflicts.

### `sources/security/openssl/test/rsa_mp_test.c`
- **Purpose:** Tests RSA multi-prime parameter setters and bad-input handling for multi-prime key generation.
- **Key symbols/config:** `key2048p3_v1`, `key2048p3_v2`, `ossl_rsa_set0_all_params`, `RSA_generate_multi_prime_key`.
- **Dependencies:** Deprecated low-level RSA APIs, internal RSA helpers (`crypto/rsa.h`), BN utilities.
- **Integration role:** Ensures both legacy and internal parameter-loading paths produce working encrypt/decrypt keys.
- **Risks/study notes:** Uses fixed test vectors and deprecated APIs; memory ownership in set0 APIs is subtle and worth reviewing during changes.

### `sources/security/openssl/test/rsa_sp800_56b_test.c`
- **Purpose:** Validates SP800-56B RSA checks/keygen internals (public exponent, prime ranges, CRT params, keypair consistency).
- **Key symbols/config:** `ossl_rsa_check_*`, `ossl_rsa_sp800_56b_*`, test vectors (`cav_*`), `derive_from_pq` failure table.
- **Dependencies:** Internal RSA headers (`rsa_local.h`), BN/RSA low-level APIs, test framework.
- **Integration role:** Compliance-focused regression suite for standards-constrained RSA validation paths.
- **Risks/study notes:** Internal/private API coverage is valuable but brittle to refactors; many tests mutate key internals directly.

### `sources/security/openssl/test/rsa_test.c`
- **Purpose:** General RSA regression tests: PKCS#1/OAEP encrypt-decrypt, OAEP corruption/truncation handling, security bits, ASN1 octet-string signing, EVP bridge.
- **Key symbols/config:** `test_rsa_simple`, `test_rsa_oaep`, `RSA_security_bits` cases, `RSA_sign_ASN1_OCTET_STRING`, `test_EVP_rsa_legacy_key`.
- **Dependencies:** Deprecated low-level RSA APIs plus EVP signing path.
- **Integration role:** Broad legacy behavior lock-in for RSA semantics and error handling.
- **Risks/study notes:** Mixes old and newer APIs; useful for compatibility but can mask migration gaps if low-level APIs are phased out.

### `sources/security/openssl/test/rsa_x931_test.c`
- **Purpose:** Smoke test for X9.31 RSA key generation with explicit library context/provider setup.
- **Key symbols/config:** `RSA_X931_generate_key_ex`, `ossl_rsa_new_with_ctx`, `test_get_libctx`.
- **Dependencies:** Deprecated/internal RSA APIs, provider loading (`null` provider handling via test helper).
- **Integration role:** Ensures legacy X9.31 path still operational in provider-context builds.
- **Risks/study notes:** Minimal success-only assertion; no negative-path validation.

### `sources/security/openssl/test/run_tests.pl`
- **Purpose:** Main OpenSSL Perl test harness wrapper with environment setup, test selection, parallelization, verbosity/failure-report controls.
- **Key symbols/config:** `HARNESS_*` env handling, CPU/job auto-detection, prep test ordering, `find_matching_tests`, custom `TAP::Parser::OpenSSL`.
- **Dependencies:** Perl TAP/Test::Harness ecosystem, OpenSSL Perl utilities.
- **Integration role:** Central orchestrator for recipe execution, output shaping, and CI-friendly diagnostics.
- **Risks/study notes:** Complex compatibility fallback logic (TAP vs pre-TAP harness) and custom parser behavior can be hard to maintain/debug across Perl versions.

### `sources/security/openssl/test/safe_math_test.c`
- **Purpose:** Verifies overflow-safe arithmetic wrappers for signed/unsigned/`size_t` operations and mul-div helpers.
- **Key symbols/config:** `OSSL_SAFE_MATH_*` macro instantiations, `safe_*` ops, vector tables for expected error flags.
- **Dependencies:** `internal/safe_math.h`, integer limits/types, test framework.
- **Integration role:** Guards arithmetic safety primitives used by security-critical size/count computations.
- **Risks/study notes:** Table-driven expectations are clear; keep in sync if safe-math semantics change (especially div/mod by zero and rounding rules).

### `sources/security/openssl/test/sanitytest.c`
- **Purpose:** Platform/ABI sanity checks (integer model assumptions, NULL representation, enum size, memcmp behavior, sleep timing).
- **Key symbols/config:** `test_sanity_*`, `OSSL_sleep`, optional POSIX signal+timer interruption test.
- **Dependencies:** OpenSSL internal time helpers, system headers/signals.
- **Integration role:** Early warning for unsupported compiler/platform semantics that OpenSSL assumes.
- **Risks/study notes:** Some checks are assumption-heavy (e.g., enum size equals `int`); failures indicate portability boundary issues, not necessarily code regressions.

### `sources/security/openssl/test/secmemtest.c`
- **Purpose:** Tests secure memory allocator lifecycle, accounting, fallback behavior, and clearing-on-free semantics.
- **Key symbols/config:** `CRYPTO_secure_malloc_init/done`, `OPENSSL_secure_malloc/free/clear_free`, `CRYPTO_secure_used`.
- **Dependencies:** Secure memory feature flag (`OPENSSL_NO_SECURE_MEMORY`), OpenSSL allocator internals.
- **Integration role:** Validates sensitive-memory guarantees and historical infinite-loop edge cases.
- **Risks/study notes:** Contains deliberate use-after-free read for verification; safe only because allocator retains arena, but still subtle.

### `sources/security/openssl/test/serverinfo.pem`
- **Purpose:** PEM fixture containing serialized serverinfo extensions (CT and TACK formats).
- **Key symbols/config:** `BEGIN SERVERINFO FOR CT/TACK` blocks.
- **Dependencies:** Consumed by tests parsing serverinfo extension blobs.
- **Integration role:** Static test data for extension parsing/handling.
- **Risks/study notes:** Opaque payload; integrity of encoded bytes is critical to deterministic tests.

### `sources/security/openssl/test/serverinfo2.pem`
- **Purpose:** PEM fixture for “SERVERINFOV2 FOR CT”.
- **Key symbols/config:** `BEGIN SERVERINFOV2 FOR CT`.
- **Dependencies:** Tests for v2 serverinfo handling.
- **Integration role:** Versioned fixture complementing `serverinfo.pem`.
- **Risks/study notes:** Binary-like encoded blob; accidental formatting edits can silently break tests.

### `sources/security/openssl/test/servername_test.c`
- **Purpose:** Tests SNI behavior when set before/after client state and when (incorrectly) set on server side.
- **Key symbols/config:** `get_sni_from_client_hello()` packet parser, `SSL_set_tlsext_host_name`, `SSL_get_servername`.
- **Dependencies:** `ssltestlib` connection helpers, internal `PACKET` parser.
- **Integration role:** Regression coverage for SNI encoding and state-machine behavior.
- **Risks/study notes:** Manual ClientHello parsing depends on record layout assumptions; brittle if handshake framing logic changes.

### `sources/security/openssl/test/sha_test.c`
- **Purpose:** Verifies one-shot SHA APIs (`SHA1/224/256/384/512`) with and without caller-provided output buffer.
- **Key symbols/config:** `test_static_sha_common`, known `abc` digest vectors.
- **Dependencies:** `<openssl/sha.h>`.
- **Integration role:** Basic API contract test (correct digest + return pointer semantics).
- **Risks/study notes:** Narrow scope (single short vector per algorithm); not a full functional/performance suite.

### `sources/security/openssl/test/shibboleth.pfx`
- **Purpose:** Binary PKCS#12 fixture (`.pfx`) for tests needing complex/realistic container input.
- **Key symbols/config:** Opaque ASN.1/PKCS#12 bytes.
- **Dependencies:** PKCS#12 parsing/import tests elsewhere.
- **Integration role:** Corpus-style test artifact.
- **Risks/study notes:** Non-text binary checked into repo; easy to corrupt if edited by wrong tooling.

### `sources/security/openssl/test/shlibloadtest.c`
- **Purpose:** Standalone executable to test dynamic loading/unloading of `libcrypto`/`libssl` and symbol resolution.
- **Key symbols/config:** `TEST_TYPE` modes (`-crypto_first`, `-ssl_first`, `-just_crypto`, `-dso_ref`), `sd_*` abstraction, runtime version checks.
- **Dependencies:** `simpledynamic.h/c`, platform DSO APIs, no normal OpenSSL test framework linkage by design.
- **Integration role:** Validates runtime dynamic linking scenarios and DSO self-reference behavior.
- **Risks/study notes:** Platform-conditional behavior (`DSO_DLFCN`); limited coverage on platforms where `SD_INIT` path is inactive.

### `sources/security/openssl/test/simpledynamic.c`
- **Purpose:** Minimal cross-platform wrapper over dynamic loader primitives (`dlopen/dlsym/dlclose` or Win32 equivalents).
- **Key symbols/config:** `sd_load`, `sd_sym`, `sd_close`, `sd_error`.
- **Dependencies:** `dso_conf.h` platform macros.
- **Integration role:** Shared utility for `shlibloadtest` and similar loader tests.
- **Risks/study notes:** Thin wrapper, but behavior differences (error reporting/flags) are platform-specific.

### `sources/security/openssl/test/simpledynamic.h`
- **Purpose:** Platform abstraction header for dynamic loading types, flags, and function declarations.
- **Key symbols/config:** `SD`, `SD_SYM`, `SD_INIT`, `SD_SHLIB`, `SD_MODULE`, feature gates (`DSO_DLFCN/DSO_WIN32/DSO_VMS`).
- **Dependencies:** `crypto/dso_conf.h`, system loader headers.
- **Integration role:** Compile-time portability layer paired with `simpledynamic.c`.
- **Risks/study notes:** Flag defaults differ by platform; caller expectations must align with loader semantics.

### `sources/security/openssl/test/siphash_internal_test.c`
- **Purpose:** Internal SipHash test vectors for 64-bit and 128-bit outputs, plus update-chunking invariants and API basics.
- **Key symbols/config:** Large `tests[]` vector table, `SipHash_set_hash_size`, `SipHash_Init/Update/Final`.
- **Dependencies:** `crypto/siphash.h` internal API.
- **Integration role:** High-confidence correctness regression for SipHash implementation details.
- **Risks/study notes:** Very vector-heavy; good coverage but maintenance cost if API/struct behavior changes.

### `sources/security/openssl/test/slh_dsa.inc`
- **Purpose:** Shared include with SLH-DSA signature/keygen test vectors and data-struct macros.
- **Key symbols/config:** `SLH_DSA_SIG_TEST_*`/`SLH_DSA_KEYGEN_TEST_ITEM` macros, `SLH_DSA_*_TEST_DATA` structs, ACVP-derived vectors.
- **Dependencies:** Included by SLH-DSA test C files; relies on exact byte vectors.
- **Integration role:** Centralized PQ signature fixture corpus (deterministic and randomized signing cases, keygen fixtures).
- **Risks/study notes:** Huge static data block; review diffs carefully to avoid accidental byte drift.

