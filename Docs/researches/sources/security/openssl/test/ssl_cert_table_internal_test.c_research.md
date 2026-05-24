# Research: sources/security/openssl/test/ssl_cert_table_internal_test.c

Source group: `group-027103-50961f524c04`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/test/slh_dsa_test.c`
- **Purpose:** End-to-end and negative tests for SLH-DSA EVP support (key import/gen, sign/verify, deterministic mode, digest-sign APIs, PEM I/O, validation checks).
- **Important symbols/config:** `slh_dsa_key_from_data`, `slh_dsa_create_keypair`, `do_gen_key`; tests like `slh_dsa_sign_verify_test`, `slh_dsa_keygen_invalid_test`; params such as `OSSL_SIGNATURE_PARAM_DETERMINISTIC`, `...MESSAGE_ENCODING`, `...TEST_ENTROPY`, `OSSL_PKEY_PARAM_SLH_DSA_SEED`.
- **Dependencies:** EVP/OSSL_PARAM/provider/libctx plumbing, `slh_dsa.inc` test vectors, `testutil` harness.
- **Integration role:** Validates provider-facing SLH-DSA behavior and KAT-style expectations before higher-level consumers rely on it.
- **Risks:** Vector coupling (changes in provider encoding or deterministic behavior can break many checks); strict size assumptions and algorithm-name matching.
- **Study notes:** Good map of modern EVP signature flow (`*_message_init`, `fromdata`, key params) plus FIPS property queries (`"?fips=true"` cases).

## `sources/security/openssl/test/slhdsa_parse.py`
- **Purpose:** Converts ACVP SLH-DSA JSON vectors into OpenSSL EVP data test format for keygen/siggen/sigver.
- **Important symbols/config:** `parse_slh_dsa_key_gen`, `parse_slh_dsa_sig_gen`, `parse_slh_dsa_sig_ver`; emits `Ctrl`, `CtrlOut`, `Extended-Test`, `Result = VERIFY_ERROR`.
- **Dependencies:** Python stdlib (`json`, `argparse`, `datetime`); ACVP JSON schema fields (`parameterSet`, `tests`, `hashAlg`, `testPassed`, etc.).
- **Integration role:** Test-data generator feeding `test/recipes/30-test_evp_data/*slh_dsa*.txt`.
- **Risks:** Schema/version drift in ACVP JSON; filtering logic intentionally drops many expensive siggen cases.
- **Study notes:** Coverage-throttling logic (`coverage` set) is key to runtime control.

## `sources/security/openssl/test/sm2_internal_test.c`
- **Purpose:** Internal SM2 encryption/decryption and signing KATs, including deterministic nonce injection via fake RAND.
- **Important symbols/config:** fake RNG hooks (`start_fake_rand`, `restore_rand`, `get_faked_bytes`), `create_EC_group`, `test_sm2_crypt`, `test_sm2_sign`; vectors from GM/T and GB/T annexes.
- **Dependencies:** Internal SM2 APIs (`ossl_sm2_*`), EC low-level APIs, `fake_rand_*` test helpers.
- **Integration role:** Verifies low-level SM2 implementation correctness and edge cases (e.g., missing public key should fail).
- **Risks:** Relies on deprecated/low-level APIs and deterministic test hooks; curve/encoding subtleties can cause fragile failures.
- **Study notes:** Useful reference for assembling explicit EC groups and validating exact `(r,s)` outputs.

## `sources/security/openssl/test/sm3_internal_test.c`
- **Purpose:** Internal SM3 hash KATs for two canonical vectors.
- **Important symbols/config:** `ossl_sm3_init/update/final`; `expected1`, `expected2` from GM/T 0004-2012 examples.
- **Dependencies:** `internal/sm3.h`, `testutil`.
- **Integration role:** Fast regression guard for core SM3 digest logic.
- **Risks:** Minimal coverage (no streaming edge/pathological lengths beyond included vectors).
- **Study notes:** Straightforward baseline for validating SM3 portability changes.

## `sources/security/openssl/test/sm4_internal_test.c`
- **Purpose:** Internal SM4 ECB known-answer and iteration stress test.
- **Important symbols/config:** `ossl_sm4_set_key/encrypt/decrypt`; one-shot expected block and 1,000,000-iteration expected block.
- **Dependencies:** `crypto/sm4.h`, `testutil`.
- **Integration role:** Ensures primitive block transform correctness and inverse consistency.
- **Risks:** ECB-only; does not cover modes/padding/provider wrappers.
- **Study notes:** Good sanity reference for core round function regressions.

## `sources/security/openssl/test/smcont.bin`
- **Purpose:** Binary fixture containing marker strings, large zero regions, and binary payload.
- **Important symbols/config:** Visible markers (`end-crlf1`, `end-lf`, `end-crlf2`) suggest line-ending/content handling tests.
- **Dependencies:** Consumed by other tests/tools as raw file input.
- **Integration role:** Exercises binary-safe processing paths.
- **Risks:** Easy to corrupt via text-mode edits, line-ending normalization, or VCS filters.
- **Study notes:** Treat as opaque binary artifact.

## `sources/security/openssl/test/smcont.txt`
- **Purpose:** Small text fixture for CMS/content handling tests.
- **Important symbols/config:** Single sentence payload.
- **Dependencies:** File-based test readers.
- **Integration role:** Baseline non-empty text content input.
- **Risks:** Trivial but sensitive to accidental whitespace/newline edits if exact comparisons are used.
- **Study notes:** Companion to binary/zero-length fixtures.

## `sources/security/openssl/test/smcont_zero.txt`
- **Purpose:** Empty-content fixture.
- **Important symbols/config:** Intentionally blank file.
- **Dependencies:** File I/O test paths expecting zero-length content.
- **Integration role:** Verifies empty-input behavior.
- **Risks:** Editors may auto-add newline, changing semantics.
- **Study notes:** Keep literally empty.

## `sources/security/openssl/test/sparse_array_test.c`
- **Purpose:** Tests generic sparse array container behavior (set/get/count/iteration/deletion).
- **Important symbols/config:** `DEFINE_SPARSE_ARRAY_OF(char)`, `ossl_sa_char_*` APIs, callbacks `leaf_check_all` / `leaf_delete`.
- **Dependencies:** `crypto/sparse_array.h`, `testutil`.
- **Integration role:** Data-structure correctness guard for internal sparse-index utilities.
- **Risks:** Tests large and extreme indices (`INT_MAX`, `(ossl_uintmax_t)-1`), so portability assumptions matter.
- **Study notes:** `doall` mutation during traversal is explicitly exercised.

## `sources/security/openssl/test/srptest.c`
- **Purpose:** SRP protocol math tests: random positive/negative runs and RFC5054 KAT.
- **Important symbols/config:** `run_srp`, `run_srp_kat`, `check_bn`; SRP primitives (`SRP_Calc_*`, verifier creation).
- **Dependencies:** Deprecated SRP APIs, BIGNUM, RAND.
- **Integration role:** Legacy SRP regression coverage despite deprecation.
- **Risks:** Deprecated API surface; random-path test outputs are nondeterministic except KAT.
- **Study notes:** KAT path is primary deterministic confidence signal.

## `sources/security/openssl/test/ssl_cert_table_internal_test.c`
- **Purpose:** Sanity-check static SSL certificate lookup table consistency.
- **Important symbols/config:** `ssl_cert_info`, `SSL_PKEY_*` indices, `do_test_cert_table`.
- **Dependencies:** Internal headers `ssl_local.h`, `ssl_cert_table.h`.
- **Integration role:** Guards mapping of key type NIDs to auth masks used by handshake/cert selection logic.
- **Risks:** Table/index drift when adding key types.
- **Study notes:** Compact invariant test for internal SSL metadata.

## `sources/security/openssl/test/ssl_ctx_test.c`
- **Purpose:** Validates min/max protocol version setter/getter behavior across TLS/DTLS/QUIC objects.
- **Important symbols/config:** `version_testdata` matrix, `test_set_min_max_version`.
- **Dependencies:** SSL public APIs (`SSL_CTX_set_*_proto_version`, `SSL_set_*_proto_version`).
- **Integration role:** Regression guard for version-policy semantics and protocol-specific ignore/fail rules.
- **Risks:** Compile-time feature guards alter active case set; expected behavior includes “accepted but ignored” cases.
- **Study notes:** Comments explain subtle API contract for cross-protocol version constants.

## `sources/security/openssl/test/ssl_handshake_rtt_test.c`
- **Purpose:** Tests `SSL_get_handshake_rtt()` on client/server states for TLS1.2/TLS1.3 and early-data path.
- **Important symbols/config:** Direct state manipulation via `OSSL_STATEM`/`hand_state`, `ossl_statem_*_write_transition`, `OSSL_sleep(1)`.
- **Dependencies:** Internal SSL state machine headers; `ssltestlib` context/object creation helpers.
- **Integration role:** Validates RTT metric wiring from handshake transitions.
- **Risks:** Time-based assertions can be flaky on unusual platforms/timers; relies on internal state internals.
- **Study notes:** This is an internal-behavior test, not full handshake network timing.

## `sources/security/openssl/test/ssl_old_test.c`
- **Purpose:** Large legacy `ssltest`-style integration tool for handshake interoperability, option parsing, transport modes, extensions, session reuse, timing, and misc SSL behaviors.
- **Important symbols/config:** Extensive CLI flags (`-cipher`, `-ciphersuites`, `-alpn_*`, `-npn_*`, `-sn_*`, `-serverinfo_*`, `-custom_ext`, `-should_negotiate`, `-should_reuse`, `-provider`, `-config`, etc.); key helpers `doit`, `doit_biopair`, `doit_localhost`, ALPN/NPN/custom-ext callbacks.
- **Dependencies:** Broad libssl/libcrypto surface, internal test helpers, optional features (PSK/CT/COMP/DTLS/KTLS/etc.).
- **Integration role:** End-to-end stress harness for many historical and compatibility-sensitive SSL code paths.
- **Risks:** Very large stateful test surface; option interactions and feature-guard permutations are complex and brittle.
- **Study notes:** Best read in phases: option parse → context setup → callback wiring → handshake loops → post-checks.

## `sources/security/openssl/test/ssl_test.c`
- **Purpose:** Config-driven handshake test runner with structured result validation.
- **Important symbols/config:** `SSL_TEST_CTX_create`, `do_handshake`, `check_*` validators (alerts/protocol/NPN/ALPN/certs/CA names/session fields), `num_tests` from config.
- **Dependencies:** `helpers/handshake.h`, `helpers/ssl_test_ctx.h`, OpenSSL CONF modules/provider libctx handling.
- **Integration role:** Main declarative SSL behavior test harness used by generated config cases.
- **Risks:** Failures can stem from config parsing, handshake behavior, or checker strictness; debugging often requires correlating many layers.
- **Study notes:** `check_test()` is the core oracle definition.

## `sources/security/openssl/test/ssl_test.tmpl`
- **Purpose:** Template that generates per-test OpenSSL config sections for `ssl_test`.
- **Important symbols/config:** Emits `server/client/server2/resume-*` sections, plus optional `extra` sub-sections; Perl-style templating variables (`$testname`, `%server`, `%client`, etc.).
- **Dependencies:** Template processing in test generation pipeline.
- **Integration role:** Bridges high-level test case definitions into concrete `ssl_test` config.
- **Risks:** Conditional reuse logic is dense; mistakes can silently map wrong section names.
- **Study notes:** Understanding reuse fallbacks (`reuse_server2`, `reuse_resume_*`) is key.

## `sources/security/openssl/test/ssl_test_ctx_test.c`
- **Purpose:** Unit tests for SSL test-config parser (`SSL_TEST_CTX_create`) and enum/string decoding.
- **Important symbols/config:** Deep equality helpers (`clientconf_eq`, `serverconf_eq`, `testctx_eq`), fixtures for good/default/bad config sections.
- **Dependencies:** `helpers/ssl_test_ctx.h`, `ssl_test_ctx_test.cnf`, OpenSSL CONF.
- **Integration role:** Ensures declarative test framework itself is reliable.
- **Risks:** Parser behavior changes require synchronized expected fixture updates.
- **Study notes:** Good reference for expected defaults and mapping semantics.

## `sources/security/openssl/test/ssl_test_ctx_test.cnf`
- **Purpose:** Input config corpus for `ssl_test_ctx_test.c`.
- **Important symbols/config:** Sections `ssltest_default`, `ssltest_good`, and multiple intentionally invalid sections (`ssltest_unknown_*`, `ssltest_invalid_max_fragment_len`).
- **Dependencies:** OpenSSL CONF parser and SSL_TEST_CTX mapping.
- **Integration role:** Defines parser acceptance/rejection cases.
- **Risks:** Typos in section/key names can invalidate intended coverage.
- **Study notes:** Useful catalog of accepted option spellings and expected invalid patterns.

## `sources/security/openssl/test/sslbuffertest.c`
- **Purpose:** Tests `SSL_free_buffers` / `SSL_alloc_buffers` behavior under active I/O and partial-record states.
- **Important symbols/config:** `checkbuffers`, `test_func` (9 staged scenarios), `test_free_buffers` (4 partial-read edge cases), internal record-layer access (`ssl_local.h`, `record_local.h`).
- **Dependencies:** SSL test helpers for in-memory client/server setup.
- **Integration role:** Guards memory-optimization APIs and safety constraints around buffer lifecycle.
- **Risks:** Internal-structure coupling; behavior may depend on record framing/timing.
- **Study notes:** Distinguishes legal free points vs in-use rejection conditions.

## `sources/security/openssl/test/sslcorrupttest.c`
- **Purpose:** Verifies corrupted TLS application data triggers expected MAC/decryption failure.
- **Important symbols/config:** Custom BIO filter (`bio_f_tls_corrupt_filter`) toggled by `docorrupt`; `setup_cipher_list` restricts to RSA-auth TLS<=1.2 ciphers; checks for `SSL_R_DECRYPTION_FAILED_OR_BAD_RECORD_MAC`.
- **Dependencies:** `ssltestlib` connection helpers, BIO method APIs, ERR queue inspection.
- **Integration role:** Integrity-failure regression test across cipher selections.
- **Risks:** Cipher availability varies by build/provider; not thread-safe BIO method singleton init.
- **Study notes:** Clean pattern for fault-injection via BIO filter layer.

## `sources/security/openssl/test/stack_test.c`
- **Purpose:** Comprehensive tests for OpenSSL stack macros/types (specialized and typed stacks), sorting/find semantics, deep copy, insertion/deletion, and OOM path.
- **Important symbols/config:** `DEFINE_SPECIAL_STACK_OF`, `DEFINE_STACK_OF`; tests `test_int_stack`, `test_uchar_stack`, `test_SS_stack`, `test_SU_stack`, `test_OPENSSL_STRING_deep_copy_mfail`.
- **Dependencies:** `safestack.h`, `testutil`, malloc-failure harness (`MFAIL_*`).
- **Integration role:** Core container API correctness and memory-behavior guard.
- **Risks:** Comparator semantics and sorted/unsorted expectations are subtle; macro-generated APIs can hide type mistakes.
- **Study notes:** Especially useful for understanding `find` vs `find_ex` contracts.

## `sources/security/openssl/test/strtoultest.c`
- **Purpose:** Tests `OPENSSL_strtoul` conversion behavior and endptr/error semantics.
- **Important symbols/config:** `strtoul_tests[]` cases include base autodetect, hex/decimal, ULONG_MAX, negatives, non-numeric, decimal strings; checks `expect_endptr_offset`.
- **Dependencies:** `OPENSSL_strtoul`, platform `ULONG_MAX`.
- **Integration role:** Protects parsing helper behavior used across config/CLI code.
- **Risks:** Platform width differences (32 vs 64-bit) handled via preprocessor but still portability-sensitive.
- **Study notes:** Endptr assertions are as important as numeric value assertions.

## `sources/security/openssl/test/sysdefaulttest.c`
- **Purpose:** Validates system-default SSL config behavior on `SSL_CTX_new(TLS_method())`, with optional expected-failure mode.
- **Important symbols/config:** `global_init` loads config; `-f` option toggles `expect_failure`; checks min/max protocol version (TLS1.2 expected) and empty error queue.
- **Dependencies:** SSL init/config loading path, test option parser.
- **Integration role:** Ensures system policy config is applied (or failure is detectable) at context creation.
- **Risks:** Environment/config-dependent; assumptions about default policy may vary across setups.
- **Study notes:** Useful when diagnosing distro/system OpenSSL policy interactions.

## `sources/security/openssl/test/test.cnf`
- **Purpose:** Generic CA/request test configuration fixture.
- **Important symbols/config:** Sections for `CA_default`, request DN defaults, policies (`policy_match`, `policy_anything`), `reqexts`.
- **Dependencies:** OpenSSL config consumers in test/app flows.
- **Integration role:** Baseline config sample for cert/request-related tests.
- **Risks:** Contains legacy defaults (e.g., `default_md = md5`) suitable for tests but not production guidance.
- **Study notes:** Demonstrates variable expansion and policy section patterns.

## `sources/security/openssl/test/test_asn1_genconf.cnf`
- **Purpose:** Minimal ASN.1 generation config fixture.
- **Important symbols/config:** `asn1=SEQUENCE:seq`; fields with `IMPLICIT`, `EXPLICIT`, `BITWRAP`, `OCT`.
- **Dependencies:** ASN.1 config parser/generator tooling.
- **Integration role:** Targeted fixture for ASN.1 generation tests.
- **Risks:** Tiny config; parser behavior changes are immediately exposed.
- **Study notes:** Compact example of tagging/wrapping directives.

## `sources/security/openssl/test/test_asn1_parse.cnf`
- **Purpose:** ASN.1 parse/config diagnostics fixture for OID section handling.
- **Important symbols/config:** `openssl_conf = openssl_init`, `config_diagnostics = 1`, custom OIDs (`testoid1/2/3`) including edge formatting.
- **Dependencies:** OpenSSL CONF initialization and OID parser.
- **Integration role:** Exercises config-time OID registration and diagnostic behavior.
- **Risks:** `config_diagnostics = 1` intentionally makes parse issues hard-fail.
- **Study notes:** Useful for validating tolerant vs strict config parsing paths.

