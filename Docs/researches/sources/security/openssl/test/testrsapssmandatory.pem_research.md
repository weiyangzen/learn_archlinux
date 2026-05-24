# Research: sources/security/openssl/test/testrsapssmandatory.pem

Source group: `group-027104-1f97ce43a730`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/test/test_test.c`
- **Purpose:** Self-tests the `testutil` assertion macros (ints, strings, memory, pointers, `BIGNUM`, skip/info/error output, single-evaluation behavior).
- **Important symbols/config:** `TEST(...)` wrapper + `test_case()`, many `test_*` functions, `setup_tests()` with `ADD_TEST`/`ADD_ALL_TESTS`, `OSSL_NELEM`.
- **Dependencies:** `testutil.h`, OpenSSL BN APIs (`BN_dec2bn`, `BN_hex2bn`, `BN_free`), libc (`strlen`).
- **Integration role:** Guards correctness of the test framework itself; if this fails, many other tests may report misleading results.
- **Risks/study notes:** Heavy dependence on expected boolean return conventions; includes edge cases for NULL handling and long diagnostic output truncation.

### `sources/security/openssl/test/testcrl.pem`
- **Purpose:** Static X.509 CRL fixture.
- **Important data:** PEM-encoded `X509 CRL` block.
- **Dependencies:** Loaded by CRL parsing/validation tests (via X509/PEM loaders).
- **Integration role:** Regression input for CRL decode/path logic.
- **Risks/study notes:** Historical test data; not trust material for production.

### `sources/security/openssl/test/testdsa.pem`
- **Purpose:** DSA private-key fixture.
- **Important data:** PEM `DSA PRIVATE KEY`.
- **Dependencies:** PEM/EVP/DSA loaders.
- **Integration role:** Used where DSA private key import/signing paths are exercised.
- **Risks/study notes:** Legacy algorithm; test-only and likely weak by modern policy.

### `sources/security/openssl/test/testdsapub.pem`
- **Purpose:** Matching DSA public-key fixture.
- **Important data:** PEM `PUBLIC KEY` (DSA).
- **Dependencies:** EVP_PKEY public key decode.
- **Integration role:** Public-key verification and pair-consistency tests.
- **Risks/study notes:** Legacy crypto coverage only.

### `sources/security/openssl/test/testec-p112r1.pem`
- **Purpose:** EC key fixture with explicit EC parameters.
- **Important data:** `EC PARAMETERS` + `EC PRIVATE KEY`, curve P-112r1.
- **Dependencies:** EC key parser and parameter handling.
- **Integration role:** Tests explicit-params parsing (not just named-curve form).
- **Risks/study notes:** Very small curve; for parser behavior, not security strength.

### `sources/security/openssl/test/testec-p256.pem`
- **Purpose:** EC private key fixture (P-256).
- **Important data:** PEM `EC PRIVATE KEY`.
- **Dependencies:** EVP/EC loaders.
- **Integration role:** Common modern EC key test input.
- **Risks/study notes:** Static reusable key; test-only.

### `sources/security/openssl/test/testec-sm2.pem`
- **Purpose:** SM2 private key fixture.
- **Important data:** PEM `SM2 PRIVATE KEY`.
- **Dependencies:** SM2-capable providers and EVP parser.
- **Integration role:** Ensures SM2 key import works in test matrix.
- **Risks/study notes:** Requires algorithm/provider availability.

### `sources/security/openssl/test/testecpub-p256.pem`
- **Purpose:** P-256 public key fixture.
- **Important data:** PEM `PUBLIC KEY`.
- **Dependencies:** EVP public key parsing.
- **Integration role:** Verification paths and public/private key compatibility tests.
- **Risks/study notes:** Fixture alignment with `testec-p256.pem` matters.

### `sources/security/openssl/test/tested25519.pem`
- **Purpose:** Ed25519 private key fixture.
- **Important data:** PKCS#8 PEM `PRIVATE KEY`.
- **Dependencies:** EdDSA support in provider stack.
- **Integration role:** Modern signature-key decode/sign tests.
- **Risks/study notes:** Provider/config-dependent in some builds.

### `sources/security/openssl/test/tested25519pub.pem`
- **Purpose:** Ed25519 public key fixture.
- **Important data:** PEM `PUBLIC KEY`.
- **Dependencies:** EVP public key decode/verify.
- **Integration role:** Ed25519 verification inputs.
- **Risks/study notes:** Must match paired private key where used.

### `sources/security/openssl/test/tested448.pem`
- **Purpose:** Ed448 private key fixture.
- **Important data:** PKCS#8 PEM `PRIVATE KEY`.
- **Dependencies:** Ed448 algorithm availability.
- **Integration role:** Ed448 decode/sign path coverage.
- **Risks/study notes:** Some builds/providers may exclude Ed448.

### `sources/security/openssl/test/tested448pub.pem`
- **Purpose:** Ed448 public key fixture.
- **Important data:** PEM `PUBLIC KEY`.
- **Dependencies:** EVP public key decode.
- **Integration role:** Ed448 verify path coverage.
- **Risks/study notes:** Pair consistency with private fixture is critical.

### `sources/security/openssl/test/testmldsa44.pem`
- **Purpose:** ML-DSA-44 private key fixture (post-quantum signature family).
- **Important data:** Large PKCS#8 `PRIVATE KEY`.
- **Dependencies:** PQC-enabled OpenSSL/provider support.
- **Integration role:** Exercises parsing and key operations for ML-DSA level 44.
- **Risks/study notes:** Very large fixture; fragile to parser/regression changes.

### `sources/security/openssl/test/testmldsa44pub.pem`
- **Purpose:** ML-DSA-44 public key fixture.
- **Important data:** PEM `PUBLIC KEY`.
- **Dependencies:** Same PQC stack as above.
- **Integration role:** Verify/import tests for ML-DSA-44.
- **Risks/study notes:** Ensure exact pairing with private key in tests.

### `sources/security/openssl/test/testmldsa65.pem`
- **Purpose:** ML-DSA-65 private key fixture.
- **Important data:** Very large `PRIVATE KEY` blob.
- **Dependencies:** PQ algorithm/provider enablement.
- **Integration role:** Medium security-level ML-DSA coverage.
- **Risks/study notes:** Size and format increase decode complexity paths.

### `sources/security/openssl/test/testmldsa65pub.pem`
- **Purpose:** ML-DSA-65 public key fixture.
- **Important data:** PEM `PUBLIC KEY`.
- **Dependencies:** PQC decode/verify support.
- **Integration role:** Public-key side of ML-DSA-65 testing.
- **Risks/study notes:** Keep synchronized with private fixture versions.

### `sources/security/openssl/test/testmldsa87.pem`
- **Purpose:** ML-DSA-87 private key fixture.
- **Important data:** Extremely large PEM `PRIVATE KEY`.
- **Dependencies:** PQ provider and memory-heavy decode paths.
- **Integration role:** Highest-level ML-DSA fixture coverage.
- **Risks/study notes:** Stresses memory/length handling in parsers.

### `sources/security/openssl/test/testmldsa87pub.pem`
- **Purpose:** ML-DSA-87 public key fixture.
- **Important data:** PEM `PUBLIC KEY`.
- **Dependencies:** PQ public key parser.
- **Integration role:** Verification/import counterpart for ML-DSA-87.
- **Risks/study notes:** Good target for truncation/corruption negative tests.

### `sources/security/openssl/test/testp7.pem`
- **Purpose:** PKCS#7 fixture containing cert/signature structures.
- **Important data:** PEM `PKCS7` with embedded cert chain/content.
- **Dependencies:** CMS/PKCS7 decode stack.
- **Integration role:** Regression input for PKCS7 parsing/validation.
- **Risks/study notes:** Legacy-format complexity; useful for compatibility tests.

### `sources/security/openssl/test/testreq2.pem`
- **Purpose:** Certificate signing request (CSR) fixture.
- **Important data:** PEM `CERTIFICATE REQUEST`.
- **Dependencies:** X509_REQ parse/verify APIs.
- **Integration role:** CSR decode and extension-field handling tests.
- **Risks/study notes:** Historical/legacy parameters likely intentional.

### `sources/security/openssl/test/testrsa.pem`
- **Purpose:** Small RSA private key fixture.
- **Important data:** PKCS#8 PEM `PRIVATE KEY`.
- **Dependencies:** EVP/RSA parsers.
- **Integration role:** Fast-path RSA tests.
- **Risks/study notes:** Weak size by modern standards; test-only.

### `sources/security/openssl/test/testrsa2048.pem`
- **Purpose:** RSA-2048 private key fixture.
- **Important data:** PEM `PRIVATE KEY`.
- **Dependencies:** EVP/RSA support.
- **Integration role:** More realistic RSA-strength test vector.
- **Risks/study notes:** Static key material must never be reused operationally.

### `sources/security/openssl/test/testrsa2048pub.pem`
- **Purpose:** RSA-2048 public key fixture.
- **Important data:** PEM `PUBLIC KEY`.
- **Dependencies:** EVP public-key loading/verify.
- **Integration role:** Pair for `testrsa2048.pem`.
- **Risks/study notes:** Pair mismatch would silently break many tests.

### `sources/security/openssl/test/testrsa_withattrs.der`
- **Purpose:** Binary DER private key fixture with attributes.
- **Important data:** Non-PEM PKCS#8-like blob (`withattrs`).
- **Dependencies:** DER decoding and attribute-preservation code paths.
- **Integration role:** Ensures DER + attributes are parsed correctly.
- **Risks/study notes:** Binary fixture is hard to diff/review; corruption detection is important.

### `sources/security/openssl/test/testrsa_withattrs.pem`
- **Purpose:** PEM representation of RSA private key with attributes.
- **Important data:** PEM `PRIVATE KEY` with trailing attribute section encoding.
- **Dependencies:** PEM decoder and PKCS#8 attribute handling.
- **Integration role:** Complements DER fixture for format parity testing.
- **Risks/study notes:** Attribute handling bugs can be subtle interoperability issues.

### `sources/security/openssl/test/testrsapss.pem`
- **Purpose:** RSA-PSS private key fixture.
- **Important data:** PKCS#8 `PRIVATE KEY` with PSS algorithm context.
- **Dependencies:** RSA-PSS key parsing and EVP_PKEY operation setup.
- **Integration role:** Tests algorithm-constrained RSA key behavior.
- **Risks/study notes:** Easy to regress when mixing generic RSA and RSA-PSS APIs.

### `sources/security/openssl/test/testrsapssmandatory.pem`
- **Purpose:** RSA-PSS key fixture with mandatory PSS params.
- **Important data:** PKCS#8 with explicit PSS parameter constraints.
- **Dependencies:** Strict RSA-PSS parameter enforcement logic.
- **Integration role:** Validates rejection/acceptance paths for mandatory params.
- **Risks/study notes:** Policy-sensitive; high value for compliance regression tests.

### `sources/security/openssl/test/testrsapub.pem`
- **Purpose:** Small RSA public key fixture.
- **Important data:** PEM `PUBLIC KEY`.
- **Dependencies:** EVP public-key parser.
- **Integration role:** Public-key companion for small RSA tests.
- **Risks/study notes:** Legacy key size only for fast test coverage.

### `sources/security/openssl/test/testsid.pem`
- **Purpose:** Serialized SSL session parameters fixture.
- **Important data:** PEM `SSL SESSION PARAMETERS`, includes cert/session state.
- **Dependencies:** SSL session decode/encode machinery.
- **Integration role:** Session resumption/state parsing regression coverage.
- **Risks/study notes:** Tied to historical protocol/cipher assumptions.

### `sources/security/openssl/test/testutil.h`
- **Purpose:** Central OpenSSL test framework header: registration, assertions, utilities, file parsers, helper loaders.
- **Important symbols/config:** `ADD_TEST`, `ADD_ALL_TESTS`, `ADD_MFAIL_TEST`, extensive `TEST_*` macros, `OPT_TEST_*` CLI scaffolding, `STANZA` parser, fake rand helpers.
- **Dependencies:** Internal headers (`internal/common.h`, `internal/err.h`), OpenSSL core APIs, provider/libctx interfaces.
- **Integration role:** Shared contract for nearly all `test/*.c`; failures or API changes here ripple across test suite.
- **Risks/study notes:** Macro-heavy API (single-evaluation guarantees) is critical; subtle macro/format changes can break diagnostics or semantics globally.

### `sources/security/openssl/test/testx509.pem`
- **Purpose:** X.509 certificate fixture.
- **Important data:** PEM `CERTIFICATE`.
- **Dependencies:** X509 parse/verify APIs.
- **Integration role:** Baseline certificate input across parser/validation tests.
- **Risks/study notes:** Long validity and legacy signature context reflect compatibility scenarios.

### `sources/security/openssl/test/threadpool_test.c`
- **Purpose:** Validates thread support flags, native thread wrappers, and default thread-pool behavior.
- **Important symbols/config:** `test_thread_reported_flags`, `test_thread_native`, `test_thread_internal`, `OSSL_get_thread_support_flags`, `OSSL_set_max_threads`, `ossl_crypto_thread_*`.
- **Dependencies:** Internal threading headers + `openssl/thread.h`, `testutil.h`.
- **Integration role:** Confirms build-time thread macros map to runtime behavior and join/clean semantics.
- **Risks/study notes:** Concurrency tests can be timing/platform-sensitive; double-join behavior is intentionally tested.

### `sources/security/openssl/test/threadstest.c`
- **Purpose:** Broad multi-thread stress suite (locks, atomics, once, TLS keys, provider load/unload races, RCU/RW torture, shared key operations, PEM/X509 store concurrency).
- **Important symbols/config:** `thread_run_test()` harness, `torture_rw_*`, `torture_rcu_*`, `test_multi_*` family, `do_fips` option, `global_lock`, `shared_evp_pkey`.
- **Dependencies:** Large cross-section of OpenSSL (`EVP`, providers, X509, OBJ, RAND, RCU internals), `threadstest.h`, `testutil.h`.
- **Integration role:** High-signal race/regression detector; especially relevant under TSAN.
- **Risks/study notes:** Non-deterministic by nature; sensitive to platform/thread scheduler and build options (`OPENSSL_THREADS`, provider availability, deprecated APIs).

### `sources/security/openssl/test/threadstest.h`
- **Purpose:** Portable test-thread abstraction for OpenSSL tests.
- **Important symbols/config:** `thread_t`, `run_thread()`, `wait_for_thread()` with three paths: no-threads/debug, Windows, pthreads.
- **Dependencies:** Platform threading APIs and `testutil.h`.
- **Integration role:** Keeps thread tests portable and uniform across OS/build modes.
- **Risks/study notes:** In no-thread mode callbacks execute inline, which changes concurrency characteristics.

### `sources/security/openssl/test/threadstest_fips.c`
- **Purpose:** Regression test for thread/FIPS initialization leak scenario.
- **Important symbols/config:** `test_fips_rand_leak`, `thread_fips_rand_fetch`, comment mandates it run first.
- **Dependencies:** `threadstest.h`, `testutil.h`, EVP fetch.
- **Integration role:** Guards initialization-order bug class in default libctx/provider setup.
- **Risks/study notes:** Order-dependent test; can mask issue if default context already initialized.

### `sources/security/openssl/test/time_offset_test.c`
- **Purpose:** Tests ASN.1 UTC/GeneralizedTime parsing and timezone offset comparisons.
- **Important symbols/config:** `tests[]` table, `test_offset()`, `ASN1_TIME_diff`, `ASN1_TIME_cmp_time_t`, fixed reference time (`the_time`/`the_asn1_time`).
- **Dependencies:** ASN1/X509 time APIs, `testutil.h`.
- **Integration role:** Ensures `+/-HHMM` handling and comparison semantics are stable.
- **Risks/study notes:** Boundary/off-by-one second cases are explicitly included; critical for cert validity logic.

### `sources/security/openssl/test/time_test.c`
- **Purpose:** Unit test for `OSSL_TIME` to `timeval` conversion rounding rules.
- **Important symbols/config:** `test_time_to_timeval()`, `ossl_ticks2time`, `ossl_time_to_timeval`, `ossl_time_from_timeval`.
- **Dependencies:** `internal/time.h`, `testutil.h`.
- **Integration role:** Locks down conversion behavior used by timing/timeout code.
- **Risks/study notes:** Verifies nanosecond-to-microsecond round-up semantics; edge rounding is regression-prone.

### `sources/security/openssl/test/timing_load_creds.c`
- **Purpose:** Standalone benchmark tool measuring credential parse cost (cert or private key).
- **Important symbols/config:** CLI flags `-c`, `-d`, `-w{c|p}`; `readx509()`, `readpkey()`, `gettimeofday`/`getrusage` timing.
- **Dependencies:** POSIX APIs (`stat`, `times`/`getrusage`), OpenSSL PEM/X509/EVP, Unix-only guards.
- **Integration role:** Performance diagnostics utility rather than TAP-style unit test.
- **Risks/study notes:** Contains likely bug in `timersub(&end.ru_utime, &start.ru_stime, &elapsed.ru_stime)` (mixes start system time source); results should be treated cautiously.

### `sources/security/openssl/test/tls-max-v11.cnf`
- **Purpose:** OpenSSL config fixture forcing TLS 1.1 only.
- **Important config:** `openssl_conf`, `ssl_conf`, `system_default`, `MinProtocol = TLSv1.1`, `MaxProtocol = TLSv1.1`.
- **Dependencies:** OpenSSL config loader and SSL config module.
- **Integration role:** Drives protocol-boundary tests via config injection.
- **Risks/study notes:** TLS 1.1 is deprecated; fixture is for compatibility/negative testing.

### `sources/security/openssl/test/tls-max-v12.cnf`
- **Purpose:** OpenSSL config fixture forcing TLS 1.2 only.
- **Important config:** Same structure as above, with `MinProtocol = MaxProtocol = TLSv1.2`.
- **Dependencies:** SSL config processing.
- **Integration role:** Deterministic protocol pinning for handshake tests.
- **Risks/study notes:** Useful baseline when TLS 1.3 behavior must be excluded.

