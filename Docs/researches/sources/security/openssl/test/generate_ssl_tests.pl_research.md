# Research: sources/security/openssl/test/generate_ssl_tests.pl

Source group: `group-027093-b03c3314e8fe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/test/fake_rsaprov.c`
- **Purpose:** Test-only fake provider implementing RSA `KEYMGMT`, `SIGNATURE`, `STORE`, and `DECODER` operations to exercise provider plumbing, selection handling, decoding/export behavior, and store lifecycle edge-cases.
- **Important symbols/config:** Global probes (`has_selection`, `imptypes_selection`, `exptypes_selection`, `query_id`, `key_deleted`), `fake_rsa_query_operation_name` switch, `fake_rsa_keydata.status` states (`IMPORTED/GENERATED/DECODED`), fixed RSA params, fake passphrase flow (`FAKE_PASSPHRASE`), `MAKE_DECODER` macro wiring.
- **Dependencies:** OpenSSL provider core APIs (`OSSL_DISPATCH`, `OSSL_ALGORITHM`), ASN.1 internals, test macros (`TEST_*`), store/object param conventions, provider context helpers.
- **Integration role:** Loaded via `fake_rsa_start()` as builtin `"fake-rsa"`; used by tests to validate fetch/query semantics, decoder selection behavior, callback/export reference handling, and error paths.
- **Risks:** Heavy global mutable state (not thread-safe), fake cryptography/signatures can mask real crypto assumptions, pointer-as-reference patterns are delicate, intentionally permissive behavior may diverge from production providers.
- **Study notes:** Good exemplar of minimal provider operation tables and decoder/export callback choreography in OpenSSL 3.x.

## `sources/security/openssl/test/fake_rsaprov.h`
- **Purpose:** Public test interface for fake RSA provider helpers.
- **Important symbols/config:** `FAKE_PASSPHRASE`, start/finish API, `fake_rsa_key_params()`, store reset API, `fake_rsa_query_operation_name` test toggle.
- **Dependencies:** `openssl/core_dispatch.h` and provider types.
- **Integration role:** Consumed by tests that need deterministic fake provider behavior.
- **Risks:** Global toggle affects all users in-process; reset discipline required between tests.
- **Study notes:** Small contract surface; behavior mostly defined in `.c`.

## `sources/security/openssl/test/fatalerrtest.c`
- **Purpose:** Verifies SSL object behavior after handshake fatal error: subsequent `SSL_read`/`SSL_write` must fail.
- **Important symbols/config:** Deliberate cipher mismatch between client/server; injects plaintext TLS record bytes; uses `create_ssl_ctx_pair/create_ssl_connection`.
- **Dependencies:** SSL test helper library, `SSL_CTX`/`SSL` APIs, error queue handling.
- **Integration role:** Regression test for “fatal error state is sticky” semantics.
- **Risks:** Sensitive to protocol/cipher defaults over time; assumes test cert/key args are valid.
- **Study notes:** Good negative-path TLS state-machine test pattern.

## `sources/security/openssl/test/ffc_internal_test.c`
- **Purpose:** Internal validation/generation tests for FFC (DSA/DH) parameter and key checks using internal APIs.
- **Important symbols/config:** Large fixed vectors (`p/q/g/seed/counter`), tests for FIPS186-2/186-4 generation+validation, public/private key bounds checks, `ossl_ffc_generate_private_key`, copy/mfail paths.
- **Dependencies:** Internal headers (`internal/ffc.h`, `crypto/security_bits.h`), BN/DH/DSA internals, test memory-failure harness.
- **Integration role:** Guards correctness of internal FFC math and policy checks not fully covered via public EVP.
- **Risks:** Internal API coupling (fragile to refactors), expensive big-number operations, conditional coverage depends on `OPENSSL_NO_DSA/DH`.
- **Study notes:** Useful map of expected FFC failure codes and boundary conditions.

## `sources/security/openssl/test/filterprov.c`
- **Purpose:** “Filtering” provider that forwards to default provider except selected operation algorithm subsets, for fetch/query behavior tests.
- **Important symbols/config:** Global dispatch table (`MAX_FILTERS`, `MAX_ALG_FILTERS`), query/unquery accounting (`query_count`, `error`), `filter_provider_set_filter`.
- **Dependencies:** Provider API, default provider loading, provider BIO/provctx internals.
- **Integration role:** Used to simulate constrained algorithm visibility and validate query cache/unquery correctness.
- **Risks:** Single global state prevents safe concurrent multi-instance use; static limits can truncate test intent; relies on exact algorithm-name token matching.
- **Study notes:** Clear example of provider chaining and selective algorithm exposure.

## `sources/security/openssl/test/filterprov.h`
- **Purpose:** Header for filter provider entry points.
- **Important symbols/config:** `filter_provider_init`, `filter_provider_set_filter`, clean-finish checker.
- **Dependencies:** Core dispatch declarations.
- **Integration role:** Shared with tests loading/configuring this provider.
- **Risks:** API implies global state; caller must sequence setup/teardown carefully.
- **Study notes:** Minimal shim around `filterprov.c`.

## `sources/security/openssl/test/fips-alt.cnf`
- **Purpose:** FIPS test config enabling FIPS mode using `fips_mode = true`.
- **Important symbols/config:** Includes `fipsmodule.cnf`; providers section only loads `fips`.
- **Dependencies:** OpenSSL config parser and installed FIPS module config.
- **Integration role:** Alternate config path for tests expecting `EVP_default_properties_is_fips_enabled()` behavior.
- **Risks:** Environment-dependent if included module config missing.
- **Study notes:** Slightly different property mechanism vs `default_properties="fips=yes"`.

## `sources/security/openssl/test/fips-and-base.cnf`
- **Purpose:** Test config loading both FIPS and base providers.
- **Important symbols/config:** `config_diagnostics = 1`; `base` activated; `alg_section` intentionally commented for non-approved test scenarios.
- **Dependencies:** FIPS module config and base provider availability.
- **Integration role:** Used where tests need FIPS plus base algorithms/utilities.
- **Risks:** Commented `alg_section` means not strictly approved mode; can confuse expectations.
- **Study notes:** Distinguishes “module loaded” from “approved property enforcement”.

## `sources/security/openssl/test/fips.cnf`
- **Purpose:** Standard FIPS test config with strict default property `fips=yes`.
- **Important symbols/config:** `config_diagnostics = 1`, `alg_section = evp_properties`, only FIPS provider loaded.
- **Dependencies:** `fipsmodule.cnf`.
- **Integration role:** Baseline config for tests requiring FIPS-approved fetch behavior.
- **Risks:** Fails fast on config issues by design.
- **Study notes:** Canonical test-side FIPS property setup.

## `sources/security/openssl/test/fips_version_test.c`
- **Purpose:** CLI-driven test that checks FIPS provider version predicates.
- **Important symbols/config:** `-config` option for libctx config file; `fips_provider_version_match(libctx, version)` for each argument.
- **Dependencies:** test option parser, `test_get_libctx`, provider load/unload lifecycle.
- **Integration role:** Helper binary used by other scripts/tests (notably SSL test generation).
- **Risks:** Depends on correct config/provider load in environment; argument-less run fails by design.
- **Study notes:** Small but important bridge between config and conditional test templating.

## `sources/security/openssl/test/generate_buildtest.pl`
- **Purpose:** Emits tiny C build-smoke program for a named OpenSSL header/API area.
- **Important symbols/config:** Special-case `RSA`; otherwise guards include with `OPENSSL_NO_<NAME>`.
- **Dependencies:** Perl runtime.
- **Integration role:** Build-system helper ensuring minimal compile viability of headers.
- **Risks:** Very shallow check (compile only, no runtime/API use).
- **Study notes:** Simple generator pattern for broad feature compile coverage.

## `sources/security/openssl/test/generate_ssl_tests.pl`
- **Purpose:** Generates SSL test config files from Perl test definitions/templates.
- **Important symbols/config:** Merges base client/server defaults, handles implicit reuse sections, evaluates input config via `eval`, conditionally sets FIPS-version flags using `fips_version_test`.
- **Dependencies:** OpenSSL Perl test framework, `Text::Template`, `ssltests_base`, template `ssl_test.tmpl`.
- **Integration role:** Core preprocessor for declarative SSL scenario files.
- **Risks:** `eval` on input content is powerful and potentially unsafe outside controlled tree; behavior depends on provider mode flags.
- **Study notes:** Key entry point for understanding how `.cnf` testcases are materialized.

## `sources/security/openssl/test/gmdifftest.c`
- **Purpose:** Validates `OPENSSL_gmtime_adj` and `OPENSSL_gmtime_diff` correctness across large positive/negative offsets.
- **Important symbols/config:** Offset scaling (`x1`, `x1000`, `x1,000,000`), 64-bit `time_t` gating.
- **Dependencies:** OpenSSL time utility APIs.
- **Integration role:** Regression protection for date arithmetic and diff consistency.
- **Risks:** Skipped on 32-bit `time_t`; coverage environment-dependent.
- **Study notes:** Compact arithmetic-invariant test.

## `sources/security/openssl/test/handshake-memfail.c`
- **Purpose:** Two-mode test for TLS handshake under allocation-failure campaigns: one run records alloc counts, another tolerates induced failures.
- **Important symbols/config:** `opmode` arg (`count` vs failure mode), alloc counters via `CRYPTO_get_alloc_counts`, workload is `do_handshake`.
- **Dependencies:** SSL helper library, OpenSSL memory-failure harness infrastructure.
- **Integration role:** Supports automated fault-injection by reporting skip/count windows for harness setup allocations.
- **Risks:** Allocation counts can drift with code changes; includes verbose Doxygen-like comments atypical for test style.
- **Study notes:** Good pattern for “measure then inject” memory-failure tests.

## `sources/security/openssl/test/hexstr_test.c`
- **Purpose:** Tests hex-string encode/decode APIs with separators and buffer-size edge cases.
- **Important symbols/config:** Cases for `:`, `_`, and no separator; `OPENSSL_hexstr2buf[_ex]`, `OPENSSL_buf2hexstr[_ex]`, internal sep variants.
- **Dependencies:** Internal cryptlib helpers and test macros.
- **Integration role:** Regression for string/binary conversion behavior and rejection rules.
- **Risks:** Separator semantics are subtle (`_` intentionally rejected by legacy API).
- **Study notes:** Clear API-difference coverage between “legacy” and `_ex` forms.

## `sources/security/openssl/test/hmactest.c`
- **Purpose:** Extensive low-level HMAC API regression tests (deprecated APIs retained for internal use).
- **Important symbols/config:** RFC-style vectors, context reuse/reinit rules, failure-after-final semantics, context copy tests, chunked-update vectors.
- **Dependencies:** `HMAC_*` legacy APIs, EVP digest APIs, optional MD5, EBCDIC conversion path.
- **Integration role:** Guards compatibility and state-machine correctness of legacy HMAC layer used internally.
- **Risks:** Conditional compilation around MD5/charset can hide paths; static hex buffer in `pt()` is non-reentrant (fine in tests).
- **Study notes:** Useful catalogue of expected `HMAC_CTX` legal/illegal transitions.

## `sources/security/openssl/test/hpke_test.c`
- **Purpose:** Broad HPKE conformance and robustness suite (RFC vectors + randomized matrix + odd/error call coverage).
- **Important symbols/config:** `TEST_BASEDATA/AEADDATA/EXPORTDATA`, `do_testhpke` harness, suite/mode string parsing tests, GREASE API checks, nonce/sequence controls, compressed auth-pub handling.
- **Dependencies:** HPKE APIs, EVP PKEY ops, provider/libctx setup, deterministic vectors and random path tests.
- **Integration role:** Primary regression net for HPKE correctness, API contract validation, and edge-case handling.
- **Risks:** Very large and complex; random branches (`COIN_IS_HEADS`) can vary coverage per run; conditional features (`OPENSSL_NO_ECX/CHACHA`) alter matrix.
- **Study notes:** Best single file for understanding OpenSSL HPKE API usage patterns end-to-end.

## `sources/security/openssl/test/http_test.c`
- **Purpose:** Tests OpenSSL HTTP utility stack: URL parsing, request/response handling, keep-alive behavior, status handling, redirect logic, CRLF-injection rejection.
- **Important symbols/config:** In-memory mock HTTP server callback, special status-prefix path trick, `OSSL_HTTP_transfer/get`, response header limit checks, proxy adaptation test.
- **Dependencies:** HTTP APIs, ASN.1/X509 encoding/decoding, BIO callback mechanics.
- **Integration role:** Security and protocol-behavior regression suite for internal HTTP client helpers used by higher-level features.
- **Risks:** Real-server codepath exists but disabled; mock server assumptions may miss real network quirks.
- **Study notes:** Strong source for request-building and parser hardening expectations.

## `sources/security/openssl/test/ideatest.c`
- **Purpose:** Legacy IDEA cipher mode tests (ECB/CBC/CFB64) using low-level deprecated APIs.
- **Important symbols/config:** Known answer vectors and segmented encrypt/decrypt calls.
- **Dependencies:** IDEA low-level APIs; compiled only when IDEA enabled.
- **Integration role:** Ensures retained legacy implementation behavior matches expected vectors.
- **Risks:** Feature-gated (`OPENSSL_NO_IDEA`); limited to classic mode checks.
- **Study notes:** Minimal KAT-style block cipher regression pattern.

## `sources/security/openssl/test/igetest.c`
- **Purpose:** Tests deprecated AES IGE and bi-IGE modes with vectors plus chaining/garble-behavior properties.
- **Important symbols/config:** Deterministic vectors (`ige_test_vectors`, `bi_ige_test_vectors`), randomized plaintext/keys for propagation tests, corruption matching thresholds.
- **Dependencies:** Deprecated AES low-level APIs, RNG for runtime-generated data.
- **Integration role:** Regression coverage for legacy IGE mode behavior still shipped for compatibility.
- **Risks:** Statistical/threshold-style garble checks can be brittle if implementation changes drastically.
- **Study notes:** Good reference for IGE’s error-propagation characteristics.

## `sources/security/openssl/test/insta.priv.pem`
- **Purpose:** Test RSA private key fixture.
- **Important symbols/config:** PEM-encoded PKCS#1 RSA key.
- **Dependencies:** Used by tests requiring static key material.
- **Integration role:** Input artifact for certificate/signature-related test flows.
- **Risks:** Private key in repo is intentional for tests; must never be reused outside fixtures.
- **Study notes:** Treat as immutable test vector data.

## `sources/security/openssl/test/insta_ca.cert.pem`
- **Purpose:** Test CA certificate fixture.
- **Important symbols/config:** PEM X.509 cert (“Insta Demo CA”).
- **Dependencies:** Paired with other test cert material.
- **Integration role:** Trust/chain or parsing tests.
- **Risks:** Expiration dates and legacy signature algorithm choices can matter in strict validation modes.
- **Study notes:** Static fixture, not production trust anchor.

## `sources/security/openssl/test/invalid-x509.cnf`
- **Purpose:** Deliberately invalid X.509 extension config for negative tests.
- **Important symbols/config:** Invalid values for `issuerSignTool`, `sbgp-*`, `issuingDistributionPoint`.
- **Dependencies:** X509 config parsing/validation code.
- **Integration role:** Ensures parser rejects malformed extension configs.
- **Risks:** None beyond relying on specific validation messages/paths.
- **Study notes:** Useful for boundary/error-case test authoring.

## `sources/security/openssl/test/json_test.c`
- **Purpose:** Script-driven test harness for internal JSON encoder (`ossl_json_*`) including normal serialization and error-state behavior.
- **Important symbols/config:** Opcode mini-VM (`OPK_*`), declarative scripts, expected-output assertions, flags for I-JSON and JSON-SEQ.
- **Dependencies:** `internal/json_enc.h`, BIO memory sinks, test framework.
- **Integration role:** High-coverage regression tool for encoder output, escaping, UTF-8 handling, numeric policies, and error propagation.
- **Risks:** Script table is dense and macro-heavy; easy to introduce subtle expected-output drift.
- **Study notes:** Excellent pattern for compactly expressing many serialization scenarios with one runner.

