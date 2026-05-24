# Research: sources/security/openssl/test/x509_check_cert_pkey_test.c

Source group: `group-027106-7ebe38e0ec79`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/test/verify_extra_test.c`
- **Purpose**: Broad X.509 verification regression suite; covers historic vuln behavior (CVE-2015-1793), self-signed detection, purpose checks, distinguishing IDs, hostname/email/IP matching, and verify-param input validation.
- **Important symbols/config**:
  - File-path globals (`root_f`, `roots_f`, `untrusted_f`, `bad_f`, `req_f`, etc.) populated from `certs-dir`.
  - `test_alt_chains_cert_forgery()` asserts `X509_V_ERR_INVALID_CA` for forged alternate-chain case.
  - `test_multiname_selfsigned()` stress-tests `X509_VERIFY_PARAM_set*/add*` across DNS, RFC822, SMTPUTF8, IP.
  - `test_vpm_input_validation()` verifies strict category validators and custom override hooks (`*_input_validation` callbacks).
  - `do_test_purpose()` checks `X509_STORE_CTX_set_purpose()` outcomes.
- **Dependencies**: OpenSSL X509/X509v3/PEM APIs, `testutil.h` helpers (`load_certs_pem`, `X509_from_strings` style helpers), certificate fixtures on disk.
- **Integration role**: High-signal behavioral safety net for cert-path validation, SAN matching semantics, and purpose filtering.
- **Risks**:
  - Heavy state reuse (`vpm`, `ctx`) means reset hygiene is critical; future edits can introduce test cross-contamination.
  - Expected results depend on fixture cert content and fixed timestamp (`multiname_valid_at`).
- **Study notes**: Good entry point for understanding OpenSSL’s modern name-check APIs and how negative/positive match composition is intended to work.

### `sources/security/openssl/test/versions.c`
- **Purpose**: Tiny helper executable for test tooling to print build-time vs runtime OpenSSL full version strings.
- **Important symbols/config**:
  - `OPENSSL_FULL_VERSION_STR` (compile-time macro).
  - `OpenSSL_version(OPENSSL_FULL_VERSION_STRING)` (runtime library report).
- **Dependencies**: `<openssl/opensslv.h>`, `<openssl/crypto.h>`.
- **Integration role**: Diagnostics utility used by Perl test harness (`OpenSSL::Test::openssl_versions` per comment).
- **Risks**: Minimal; mainly useful for mismatch detection (wrong shared library loaded at runtime).
- **Study notes**: Useful for triaging CI/environment issues around ABI/version skew.

### `sources/security/openssl/test/wpackettest.c`
- **Purpose**: Exhaustive unit tests for `WPACKET` serialization primitives, including classic length-prefixed packets, DER mode, and QUIC varint/sub-packet encodings.
- **Important symbols/config**:
  - Golden byte arrays (`simple*`, `nestedsub`, `simpleder`, `quic*`) define exact expected wire output.
  - Core APIs tested: init variants, max-size limits, sub-packet nesting/closing, flags, allocation/memcpy helpers, DER 2-pass sizing, QUIC vlint encode/decode.
  - QUIC tests gated by `#ifndef OPENSSL_NO_QUIC`.
- **Dependencies**: `internal/packet_quic.h`, `BUF_MEM`, `RAND_bytes`, PACKET decoder for roundtrip checks, `testutil` assertions.
- **Integration role**: Protects low-level encoding contracts used by TLS/QUIC and ASN.1-adjacent packet composition code.
- **Risks**:
  - Subtle state-machine regressions (close/finish ordering, fill-length timing) are easy to introduce.
  - Randomized test (`10000` iterations) increases confidence but can hide flakiness if entropy source/platform behavior changes.
- **Study notes**: This file is effectively executable documentation of `WPACKET` semantics and error conditions.

### `sources/security/openssl/test/x509_acert_test.c`
- **Purpose**: Tests Attribute Certificate (ACERT) parsing/printing, signing/verifying, and IETF attribute syntax decoding/validation behavior.
- **Important symbols/config**:
  - `test_print_acert()`, `test_acert_sign()` drive PEM ACERT workflows.
  - DER fixtures (`attr_syntax_*`) and `ietf_syntax_tests[]` validate `OSSL_IETF_ATTR_SYNTAX` acceptance/rejection.
- **Dependencies**: `<openssl/x509_acert.h>`, PEM/BIO/EVP APIs, command-line ACERT files.
- **Integration role**: Coverage for less-common ACERT and attribute syntax code paths that can regress silently.
- **Risks**:
  - Semantic validity checks are narrow (mostly parse/print and type-homogeneity expectations).
  - Output goes to `stderr`; not asserting on printed content shape.
- **Study notes**: Highlights OpenSSL’s stance that mixed IetfAttrSyntax value types are invalid in these tests.

### `sources/security/openssl/test/x509_check_cert_pkey_test.c`
- **Purpose**: Verifies cert/key and CSR/key consistency checks, plus mixed PEM object counting via `PEM_X509_INFO_read_bio`.
- **Important symbols/config**:
  - Mode selected by arg count: 4 args for key-match test, 2 args for aggregate object-count test.
  - `t` must be `"cert"` or `"req"`; `e` must be `"ok"` or `"failed"`.
- **Dependencies**: PEM parsers, `X509_check_private_key`, `X509_REQ_check_private_key`, `PEM_X509_INFO_read_bio`.
- **Integration role**: Guards CLI/library behavior where users validate key-material alignment and bulk PEM loading.
- **Risks**:
  - Parsing mode is argument-shape sensitive; harness misuse can select unintended test path.
  - Counting logic assumes all desired object types are represented by `x509/crl/x_pkey` fields.
- **Study notes**: Good reference for expected return conventions of cert-vs-CSR private-key checks.

### `sources/security/openssl/test/x509_dup_cert_test.c`
- **Purpose**: Ensures loading the same cert file twice into an `X509_STORE` is accepted (no fatal duplicate handling bug).
- **Important symbols/config**: `test_509_dup_cert()` performs two `X509_load_cert_file()` calls on same file.
- **Dependencies**: `X509_STORE`, lookup/file loader APIs, one or more cert path arguments.
- **Integration role**: Regression guard around store insertion/idempotency behavior for duplicate cert inputs.
- **Risks**: Narrow scope; doesn’t inspect dedup internals or object counts.
- **Study notes**: Useful minimal repro pattern for duplicate-load behavior.

### `sources/security/openssl/test/x509_internal_test.c`
- **Purpose**: Internal X509/X509v3 behavioral tests: extension table ordering, IP parser strictness, purpose registry API, time validation boundaries, ASN.1 decode error paths, AKID strict checks, and duplicate extension detection (known/unknown/dynamic NIDs).
- **Important symbols/config**:
  - Includes internal headers (`crypto/x509.h`, `../crypto/x509/ext_dat.h`, `standard_exts.h`).
  - `a2i_ipaddress_tests[]` is extensive positive/negative corpus.
  - Time-range constants (`MIN_CERT_TIME`, `MAX_CERT_TIME`, UTC bounds) and `cert_test_data[]`.
  - Embedded PEM fixtures reproduce specific GitHub issues.
- **Dependencies**: Internal (non-public) X509 functions (`ossl_x509_check_cert_time`, `ossl_posix_to_asn1_time`), verify context APIs, object/extension APIs.
- **Integration role**: Critical regression net for tricky boundary/security behavior not fully covered by public API tests.
- **Risks**:
  - Tight coupling to internal structures and behavior can break with refactors.
  - Large embedded fixtures make maintenance harder; failures may be noisy to diagnose.
- **Study notes**: Best file for understanding OpenSSL’s cert-time decision matrix and duplicate-extension policy.

### `sources/security/openssl/test/x509_load_cert_file_test.c`
- **Purpose**: Tests loading cert chains/CRLs into `X509_STORE`, retrieval APIs, same-CN coexistence behavior, and memory-failure handling in `X509_STORE_add_cert`.
- **Important symbols/config**:
  - `test_load_cert_file()` checks loaded object counts and object types.
  - `test_load_same_cn_certs()` uses in-memory cert/CRL fixtures sharing CN.
  - `ADD_MFAIL_TEST(test_x509_store_add_mfail)` exercises allocation-failure path.
  - Conditional deprecated API checks under `OPENSSL_NO_DEPRECATED_4_0`.
- **Dependencies**: Store/lookup APIs, helper decoders (`X509_from_strings`, `CRL_from_strings`), memory-failure test harness macros.
- **Integration role**: Verifies store behaves correctly with overlapping subject names and mixed credential types.
- **Risks**:
  - Some checks depend on deprecated object-view APIs, so behavior diverges across build configs.
  - Comment notes deliberate lock omission in single-thread context; not a concurrency test.
- **Study notes**: Good map of old/new store object enumeration APIs (`get0_objects` vs `get1_objects`).

### `sources/security/openssl/test/x509_memfail.c`
- **Purpose**: Memory-failure campaign harness for X509 verification-related operations, with “count” mode and fail-injection mode.
- **Important symbols/config**:
  - `do_x509(allow_failure)` performs parse, pubkey extraction, `ASN1_item_verify` success/failure checks, issuer hash call.
  - `setup_tests()` mode switch by `opmode` (`"count"` vs others), reports skip/count baseline via `TEST_info`.
  - Uses deprecated RSA get/set path when available (guarded by `OPENSSL_NO_DEPRECATED_3_0`).
- **Dependencies**: Alloc-counting (`CRYPTO_get_alloc_counts`), test harness MFAIL orchestration, certificate file input.
- **Integration role**: Supports robust OOM regression testing by separating initialization allocations from workload allocations.
- **Risks**:
  - Coupled to harness protocol (“count” then fail runs); misuse can produce misleading skip counts.
  - Legacy RSA code path differs by build flags.
- **Study notes**: Useful template for designing deterministic allocation-failure tests around crypto workloads.

### `sources/security/openssl/test/x509_req_test.c`
- **Purpose**: Regression test for malformed CSR version handling (issue #5738 / PR #24677).
- **Important symbols/config**:
  - Loads `x509-req-detect-invalid-version.pem` from provided `certdir`.
  - Accepts two success conditions: parse failure at read time, or successful parse but `X509_REQ_verify != 1`.
- **Dependencies**: PEM CSR parser, public-key extraction, CSR verify API, `test_mk_file_path`.
- **Integration role**: Guards against accepting invalid CSR version fields even with a mathematically valid signature.
- **Risks**: Single-case test; broader malformed CSR classes are out of scope.
- **Study notes**: Encodes policy that structural CSR validity is required in addition to signature validity.

### `sources/security/openssl/test/x509_test.c`
- **Purpose**: Mixed X509 regression suite covering TBS cache/signature interactions, `ASN1_item_verify`, extension-list lifecycle, dropping empty SKID/AKID-style config results, RSAES-OAEP SPKI decode behavior, and verification on empty objects.
- **Important symbols/config**:
  - Embedded EC keypair/cert/CRL DER fixtures; digest intentionally set to SHA384 (`signmd`) to exercise cache correctness.
  - `test_drop_empty_cert_keyids()` and `test_drop_empty_csr_keyids()` validate “none” semantics remove extension state.
  - `test_rsaesoaep_spki()` checks provider decode and (if enabled) legacy `d2i_RSA_PUBKEY` remap behavior.
- **Dependencies**: Public and internal X509 APIs (`crypto/x509.h`), CONF/X509V3 extension config machinery, optional deprecated RSA APIs.
- **Integration role**: Cross-cuts certificate/CRL/CSR internals and bridges provider-vs-legacy decoding compatibility.
- **Risks**:
  - Internal-struct access (`x509->cert_info`) raises fragility across internal refactors.
  - Mixed modern/legacy paths can produce config-specific failures.
- **Study notes**: Strong reference for extension stack nullability invariants after deleting/omitting last extension.

### `sources/security/openssl/test/x509_time_test.c`
- **Purpose**: Validates ASN.1/X509 time parsing, formatting, comparison, timeframe checks, weekday/day-of-year conversion, and print formatting (RFC822/ISO8601).
- **Important symbols/config**:
  - `x509_format_tests[]` covers strict accepted/rejected input forms and UTCTime/GeneralizedTime conversion behavior.
  - Deprecated comparison APIs (`X509_cmp_time`, `X509_cmp_timeframe`) tested under `!OPENSSL_NO_DEPRECATED_4_0`.
  - `day_of_week_tests[]` asserts calendar correctness via `ASN1_TIME_to_tm`.
  - Printable-output fixtures for `ASN1_TIME_print_ex`.
- **Dependencies**: ASN.1 time APIs, `internal/nelem.h`, deprecated guards.
- **Integration role**: Prevents regressions in temporal validation logic used throughout cert/CRL checking.
- **Risks**:
  - Some tests use `time(NULL)` and relative offsets; robust but still runtime-clock dependent.
  - Deprecated-path coverage may be absent in some builds.
- **Study notes**: Good canonical source for strict X509 time grammar expectations (no timezone offsets/fractional seconds in accepted X509 set-string path unless explicitly allowed).

### `sources/security/openssl/test/x509aux.c`
- **Purpose**: Roundtrip tests for PEM->DER->PEM-equivalent behavior for normal and trusted (`X509_AUX`) cert objects.
- **Important symbols/config**:
  - Iterates over PEM objects in each input file using low-level `PEM_read_bio`.
  - Switches decoder/encoder pair based on PEM label (`PEM_STRING_X509_TRUSTED` vs normal X509 labels).
  - Verifies 2-pass and 1-pass `i2d_*` encoding, byte-for-byte equality, and `X509_cmp` equality after decode.
  - Special handling for EOF sentinel (`PEM_R_NO_START_LINE`).
- **Dependencies**: PEM core read API, X509/X509_AUX codec functions, test harness arg iteration.
- **Integration role**: Ensures codec stability and compatibility for trusted-cert auxiliary data handling.
- **Risks**:
  - Strict byte-equality assumptions can fail if canonical encoding behavior changes.
  - Reads arbitrary PEM blocks; unexpected object labels are treated as errors.
- **Study notes**: Helpful for understanding where OpenSSL distinguishes plain X509 and trusted-X509 encoding paths.

