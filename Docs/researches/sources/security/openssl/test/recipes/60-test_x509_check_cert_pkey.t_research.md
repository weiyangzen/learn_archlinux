# Research: sources/security/openssl/test/recipes/60-test_x509_check_cert_pkey.t

Source group: `group-027122-6a18835d759a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/test/recipes/20-test_enc.t`
- **Purpose:** End-to-end CLI `openssl enc` coverage across listed cipher commands, including base64 mode, PBKDF2 salt-length behavior, and `-skeyuri` key source parity.
- **Key symbols/config:** Dynamic cipher discovery via `openssl list -cipher-commands`; provider wiring `-provider-path ... -provider default` (+ `legacy` unless disabled); test plan scales with cipher count.
- **Dependencies/integration:** Uses `OpenSSL::Test` harness (`run`, `app`, `srctop_file`, `bldtop_dir`), filesystem temp artifacts, and `File::Compare`.
- **Risks/study notes:** Relies on runtime cipher inventory and build features (`legacy`, `deprecated`); explicit negative tests (`wrong saltlen`) are important regression guards for KDF parameter handling.

### `sources/security/openssl/test/recipes/20-test_enc_more.t`
- **Purpose:** Additional `enc` matrix from `openssl enc -list`, validating encrypt modifies plaintext and decrypt restores it.
- **Key symbols/config:** Filters unsupported/legacy ciphers; derives plaintext from copied test recipe file.
- **Dependencies/integration:** Same provider model as above (default + optional legacy), OpenSSL test harness helpers.
- **Risks/study notes:** Coverage depends on platform/build cipher availability; `compare_text != 0` check catches accidental pass-through/no-op encryption bugs.

### `sources/security/openssl/test/recipes/20-test_kdf.t`
- **Purpose:** Known-answer tests for `openssl kdf` across TLS1-PRF, HKDF, PBKDF2, SCRYPT, SSHKDF, SSKDF.
- **Key symbols/config:** Large `@kdf_tests` vectors with expected hex outputs; conditional inclusion by `disabled(...)`.
- **Dependencies/integration:** CLI output parser `compareline()` asserts first stdout line equals expected (uppercased).
- **Risks/study notes:** Sensitive to output formatting changes; strong regression value for option aliasing (`-digest` vs `-kdfopt digest:`).

### `sources/security/openssl/test/recipes/20-test_legacy_okay.t`
- **Purpose:** Sanity check that core commands work and invalid property query fails.
- **Key symbols/config:** Three tests: `rand`, `dgst -sha256`, and expected failure with `-propquery foo=1`.
- **Dependencies/integration:** Minimal `OpenSSL::Test` harness usage.
- **Risks/study notes:** Small but useful smoke test for property query filtering path.

### `sources/security/openssl/test/recipes/20-test_mac.t`
- **Purpose:** Comprehensive MAC CLI validation (`openssl mac`) including HMAC/GMAC/KMAC/CMAC/SipHash/Poly1305, key input methods, binary output mode, failure cases, and FIPS key-size checks.
- **Key symbols/config:** `@mac_tests`, `@mac_fail_tests`; helper subs `compareline` and `comparefile`; env-driven key tests (`keyenv`, `keyenvhex`), stdin key feed (`keystdin`).
- **Dependencies/integration:** Uses `Storable::dclone`, file IO for temp binary vectors, optional FIPS config/version gating.
- **Risks/study notes:** Leaves temp files intentionally; first-line error matching can be brittle to message wording changes.

### `sources/security/openssl/test/recipes/20-test_nocache.t`
- **Purpose:** Ensures MAC listing works in default and `nocache-and-default.cnf` configurations.
- **Key symbols/config:** Writes `listout.txt`, counts lines matching `MAC`.
- **Dependencies/integration:** `OPENSSL_CONF` override, CLI `openssl list -mac-algorithms`.
- **Risks/study notes:** Very coarse assertion (`>1` matches) may miss subtle provider/content regressions.

### `sources/security/openssl/test/recipes/20-test_passwd.t`
- **Purpose:** Verifies `openssl passwd` outputs for MD5/APR1/AIXMD5/SHA-crypt (5/6), including deterministic salt/round vectors.
- **Key symbols/config:** `@sha_tests` and `@sha_high_rounds_tests`; high-round tests skipped without `cached-fetch`.
- **Dependencies/integration:** Regex and exact-line comparisons via helper subs.
- **Risks/study notes:** High-round tests are performance/memory sensitive; useful for boundary behavior (minimum rounds normalization).

### `sources/security/openssl/test/recipes/20-test_pkeyutl.t`
- **Purpose:** Broad `pkeyutl` CLI exercise: sign/verify/encrypt/decrypt, EdDSA/rawin semantics, RSA verifyrecover, SM2 options, KEM encap/decap compatibility.
- **Key symbols/config:** Reusable `tsignverify` subtest; many `SKIP` gates by algorithm and platform; explicit failure-path checks via custom `exit_checker`.
- **Dependencies/integration:** Uses cert/key fixtures in `test/certs`, compares outputs with `File::Compare`.
- **Risks/study notes:** Large surface area means feature-gated coverage varies heavily by build; tests capture important behavioral contracts around raw input and KEM legacy CLI compatibility.

### `sources/security/openssl/test/recipes/20-test_prime.t`
- **Purpose:** Smoke coverage for `openssl prime -in` across multiple input content types and error-like scenarios.
- **Key symbols/config:** Ten `ok(run(...))` invocations, including non-existent file case.
- **Dependencies/integration:** Depends on data files under test data dir.
- **Risks/study notes:** It validates command completion more than semantic output correctness.

### `sources/security/openssl/test/recipes/20-test_rand_config.t`
- **Purpose:** Validates random/DRBG configuration via temporary `OPENSSL_CONF` and confirms both listing and instantiation.
- **Key symbols/config:** `@rand_tests` vectors (HASH/HMAC/CTR-DRBG and optional ARIA), dynamic config file synthesis.
- **Dependencies/integration:** `openssl list --random-instances` plus `openssl rand -writerand`.
- **Risks/study notes:** String containment assertions can be sensitive to formatting/wording updates.

### `sources/security/openssl/test/recipes/20-test_speed.t`
- **Purpose:** Option-parsing and basic execution coverage for `openssl speed` using `-testmode` to keep runtime bounded.
- **Key symbols/config:** Positive and negative option tests (`-multi`, `-mb`, `-misalign`, `-async_jobs`, invalid algorithms).
- **Dependencies/integration:** Build-feature and OS skip conditions.
- **Risks/study notes:** Good CLI robustness net; not a performance benchmark.

### `sources/security/openssl/test/recipes/20-test_spkac.t`
- **Purpose:** Tests SPKAC generation and verification with default digest and explicit SHA256.
- **Key symbols/config:** MD5 path conditional on `disabled("md5")`; overall requires RSA.
- **Dependencies/integration:** Uses `openssl spkac` with RSA test key.
- **Risks/study notes:** Narrow scope but covers digest-selection and parse/verify path.

### `sources/security/openssl/test/recipes/25-test_configutl.t`
- **Purpose:** Regression tests for `openssl configutl` output normalization against expected files.
- **Key symbols/config:** Test file list (`escapes`, whitespace, order, variables); `includes.cnf` explicitly excluded/commented.
- **Dependencies/integration:** Requires `tconversion.pl` and `cmp_text`.
- **Risks/study notes:** Tight text comparisons catch subtle parser/serializer changes.

### `sources/security/openssl/test/recipes/25-test_crl.t`
- **Purpose:** CRL conversion and CLI feature tests (`fingerprint`, `hash`, stdin piping, UTF-8 name rendering).
- **Key symbols/config:** `tconversion` subtest; explicit DER/PEM mismatch failure; compare to expected UTF-8 output.
- **Dependencies/integration:** Uses `crltest` binary and fixture CRLs.
- **Risks/study notes:** Includes both success and negative-format checks, useful for parsing hardening.

### `sources/security/openssl/test/recipes/25-test_d2i.t`
- **Purpose:** ASN.1 decode hardening tests (including CVE-2016-2108 and CVE-2016-7053 cases).
- **Key symbols/config:** `d2i_test` invocations over malformed/edge DER vectors.
- **Dependencies/integration:** Feature-gated CMS test.
- **Risks/study notes:** Security-focused regression coverage for decoder type handling and padding/tag validation.

### `sources/security/openssl/test/recipes/25-test_eai_data.t`
- **Purpose:** EAI/IDN certificate SAN/otherName verification and matching semantics.
- **Key symbols/config:** Compares SAN text outputs; verifies chain and email/hostname behavior with ASCII/UTF8 permutations.
- **Dependencies/integration:** Uses dedicated cert chains in `25-test_eai_data`; custom exit-code check for expected verify failure mode.
- **Risks/study notes:** Guards against otherName misparse/type-confusion regressions.

### `sources/security/openssl/test/recipes/25-test_pkcs7.t`
- **Purpose:** PKCS#7 conversion and extraction checks, plus malformed input handling.
- **Key symbols/config:** `tconversion` for p7/p7d; `crl2pkcs7` + `pkcs7 -print_certs`.
- **Dependencies/integration:** Fixtures under `test/certs` and data expected output.
- **Risks/study notes:** Includes malformed sample acceptance path behavior check.

### `sources/security/openssl/test/recipes/25-test_pkcs8.t`
- **Purpose:** PKCS#8 transformation/regression tests across PBKDF2/scrypt/PBE1 salt lengths and SM2/SM4/SM3 path.
- **Key symbols/config:** In-place infile/outfile conversion safety; ASN.1 offset checks for salt OCTET STRING lengths; provider requirements for legacy PBE1.
- **Dependencies/integration:** Conditional blocks for `scrypt`, `legacy/des`, `sm2/sm3/sm4`; `ok_nofips` and `is_nofips`.
- **Risks/study notes:** Offset-based ASN.1 checks are precise but may break if encoding layout changes.

### `sources/security/openssl/test/recipes/25-test_req.t`
- **Purpose:** Massive coverage for `openssl req` CSR/cert generation, verification, algorithm variants, extension handling, and RFC-ish extension behaviors.
- **Key symbols/config:** Many subtests (RSA/DSA/ECDSA/EdDSA/SM2/ML-DSA/SLH-DSA), `-addext` duplicate/error semantics, `run_conversion`, and helper cert generation/verification functions.
- **Dependencies/integration:** Relies on `test.cnf`, `ca-and-certs.cnf`, `tconversion.pl`, and extensive fixture keys/certs.
- **Risks/study notes:** High complexity; strong integration/regression net but sensitive to feature toggles and strict-mode policy behavior.

### `sources/security/openssl/test/recipes/25-test_rusext.t`
- **Purpose:** Confirms Cyrillic rendering behavior with `x509 -nameopt` (`esc_msb`, `utf8`, default).
- **Key symbols/config:** Compares generated text to expected files.
- **Dependencies/integration:** Uses `grfc.pem` and `25-test_rusext_data`.
- **Risks/study notes:** Textual output comparison can fail on formatting changes; good i18n regression check.

### `sources/security/openssl/test/recipes/25-test_sid.t`
- **Purpose:** Session ID conversion test via `sess_id` app.
- **Key symbols/config:** Single `tconversion` subtest; requires EC.
- **Dependencies/integration:** Minimal harness + fixture `testsid.pem`.
- **Risks/study notes:** Narrow functional smoke coverage.

### `sources/security/openssl/test/recipes/25-test_verify.t`
- **Purpose:** Exhaustive `openssl verify` behavior matrix: trust/purpose/EKU, chain building, name constraints, policies, auth levels, providers/FIPS, URI store forms, and CVE regression hooks.
- **Key symbols/config:** Central helper `verify(...)`; 217 tests with many positive/negative assertions and custom exit-check blocks.
- **Dependencies/integration:** Heavy dependence on curated cert corpus in `test/certs`, provider configs, and environment toggles.
- **Risks/study notes:** Core security/integration suite; large matrix increases maintenance cost but catches subtle PKIX semantics regressions.

### `sources/security/openssl/test/recipes/25-test_verify_store.t`
- **Purpose:** Verifies `-CAstore` behavior with cert-only and mixed-content files through req/x509 generation and verify steps.
- **Key symbols/config:** Helper wrappers `verify`, `req`, `x509`; constructs `CAobjects` bundle with extra object types.
- **Dependencies/integration:** Uses local generated files plus `ca-and-certs.cnf`.
- **Risks/study notes:** Good store-loader robustness test against mixed PEM content.

### `sources/security/openssl/test/recipes/25-test_x509.t`
- **Purpose:** Broad `openssl x509` CLI and extension-display regression suite, including conversions, trust decorations, date handling, `-multi`, signing workflows, and OSSL_STORE error diagnostics.
- **Key symbols/config:** Extensive `cert_contains` assertions for many extension OIDs/print formats; helper `test_errors`; explicit start/end-date tests.
- **Dependencies/integration:** `tconversion.pl`, many fixtures/configs, time parsing utilities.
- **Risks/study notes:** Very high output-format sensitivity; valuable for preventing regressions in certificate text rendering and option semantics.

### `sources/security/openssl/test/recipes/30-test_acvp.t`
- **Purpose:** Runs ACVP test binary under FIPS config.
- **Key symbols/config:** Skips when no FIPS or `acvp-tests` disabled.
- **Dependencies/integration:** `acvp_test` + `test/fips.cnf`.
- **Risks/study notes:** Single-point integration smoke for ACVP support path.

### `sources/security/openssl/test/recipes/30-test_aesgcm.t`
- **Purpose:** Simple wrapper invoking `aesgcmtest`.
- **Key symbols/config:** `simple_test("test_aesgcm", "aesgcmtest", "aesgcm")`.
- **Dependencies/integration:** OpenSSL simple test harness.
- **Risks/study notes:** Thin dispatcher; logic resides in C test binary/data.

### `sources/security/openssl/test/recipes/30-test_defltfips.t`
- **Purpose:** Validates default/FIPS config loading and bad-module-mac handling for `defltfips_test`.
- **Key symbols/config:** Environment `OPENSSL_CONF`, `OPENSSL_CONF_INCLUDE`; multiple config variants.
- **Dependencies/integration:** Gated by `autoload-config`, `fips`, `fips-post`.
- **Risks/study notes:** Config path/environment interactions are regression-prone; this file is a key guard.

### `sources/security/openssl/test/recipes/30-test_ech.t`
- **Purpose:** Runs ECH functional test.
- **Key symbols/config:** Requires `ech`, `tls1_3`, `ec`, `ecx`.
- **Dependencies/integration:** `ech_test` with cert directory input.
- **Risks/study notes:** Coverage availability tightly tied to build capabilities.

### `sources/security/openssl/test/recipes/30-test_ech_corrupt.t`
- **Purpose:** Runs ECH corruption/negative tests.
- **Key symbols/config:** Also requires `tls1_2` due to mixed-version test case semantics.
- **Dependencies/integration:** `ech_corrupt_test` with cert directory.
- **Risks/study notes:** Important for malformed ECH handling; skip logic indicates nuanced protocol-version interactions.

### `sources/security/openssl/test/recipes/30-test_evp.t`
- **Purpose:** Master EVP algorithm/KDF/MAC/PKEY vector runner across provider configs and feature matrix.
- **Key symbols/config:** Dynamic test file lists (`@files`, `@defltfiles`) gated by many `disabled(...)` flags; default vs FIPS config loops; error-output sanity checks.
- **Dependencies/integration:** `evp_test` binary + numerous `test/evp*.txt` vectors; provider configs.
- **Risks/study notes:** Central crypto regression backbone; breadth is excellent but makes failure triage complex.

### `sources/security/openssl/test/recipes/30-test_evp_byname.t`
- **Purpose:** Wrapper for `evp_byname_test`.
- **Key symbols/config:** Minimal setup + `simple_test`.
- **Dependencies/integration:** Simple harness only.
- **Risks/study notes:** Thin orchestration layer.

### `sources/security/openssl/test/recipes/30-test_evp_extra.t`
- **Purpose:** Runs `evp_extra_test` variants, including config-driven properties and non-default libctx, plus `evp_extra_test2`.
- **Key symbols/config:** Conditional config-autoload branch with `OPENSSL_CONF`.
- **Dependencies/integration:** Uses `test/default-for-evptest.cnf`.
- **Risks/study notes:** Good targeted coverage for property/config interaction in EVP extra paths.

### `sources/security/openssl/test/recipes/30-test_evp_fetch_prov.t`
- **Purpose:** Tests algorithm fetch behavior under different provider load/config/property query combinations.
- **Key symbols/config:** Structured `@testdata` matrix across digest/cipher types; expected fetch-fail scenarios encoded via args.
- **Dependencies/integration:** `evp_fetch_prov_test`, optional FIPS scenarios.
- **Risks/study notes:** Critical for property query semantics; environment/reset handling (`OPENSSL_CONF`) matters.

### `sources/security/openssl/test/recipes/30-test_evp_kdf.t`
- **Purpose:** Wrapper for `evp_kdf_test`.
- **Key symbols/config:** `simple_test`.
- **Dependencies/integration:** C test binary.
- **Risks/study notes:** No Perl-side logic beyond invocation.

### `sources/security/openssl/test/recipes/30-test_evp_libctx.t`
- **Purpose:** Validates EVP behavior in various library contexts/configs (default, legacy, FIPS).
- **Key symbols/config:** Conditional test count based on `no_fips`/`no_legacy`.
- **Dependencies/integration:** `evp_libctx_test` with config files.
- **Risks/study notes:** Useful guard for provider/libctx isolation semantics.

### `sources/security/openssl/test/recipes/30-test_evp_pkey_dhkem.t`
- **Purpose:** Wrapper for DHKEM EVP PKEY tests.
- **Key symbols/config:** Skips on no-EC builds.
- **Dependencies/integration:** `evp_pkey_dhkem_test`.
- **Risks/study notes:** Capability-gated smoke wrapper.

### `sources/security/openssl/test/recipes/30-test_evp_pkey_dparam.t`
- **Purpose:** Wrapper for `evp_pkey_dparams_test`.
- **Key symbols/config:** `simple_test` only.
- **Dependencies/integration:** C unit binary.
- **Risks/study notes:** Thin runner.

### `sources/security/openssl/test/recipes/30-test_evp_pkey_provided.t`
- **Purpose:** Runs provided-key EVP PKEY test with recipe-local data dir.
- **Key symbols/config:** Passes recipe path to test binary.
- **Dependencies/integration:** `evp_pkey_provided_test`.
- **Risks/study notes:** Path argument correctness is the main harness concern.

### `sources/security/openssl/test/recipes/30-test_evp_skey.t`
- **Purpose:** Wrapper for `evp_skey_test`.
- **Key symbols/config:** `simple_test`.
- **Dependencies/integration:** C test binary.
- **Risks/study notes:** Minimal orchestration.

### `sources/security/openssl/test/recipes/30-test_evp_xof.t`
- **Purpose:** Wrapper for `evp_xof_test`.
- **Key symbols/config:** `simple_test`.
- **Dependencies/integration:** C test binary.
- **Risks/study notes:** Minimal orchestration.

### `sources/security/openssl/test/recipes/30-test_hpke.t`
- **Purpose:** Runs HPKE test binary.
- **Key symbols/config:** Skips when EC is disabled.
- **Dependencies/integration:** `hpke_test`.
- **Risks/study notes:** Capability-gated smoke coverage.

### `sources/security/openssl/test/recipes/30-test_libctx_config.t`
- **Purpose:** Validates library-context config isolation/interaction via two TLS config files.
- **Key symbols/config:** Single test invoking `libctx_config_test`.
- **Dependencies/integration:** Depends on config parsing and provider infrastructure.
- **Risks/study notes:** Small but important config behavior regression guard.

### `sources/security/openssl/test/recipes/30-test_lms.t`
- **Purpose:** Runs LMS algorithm tests in default and (if new enough) FIPS provider.
- **Key symbols/config:** FIPS version gate `>=3.6.0`.
- **Dependencies/integration:** `lms_test`, `fips_version_test`, `fips-and-base.cnf`.
- **Risks/study notes:** Version gating avoids false failures on older FIPS modules.

### `sources/security/openssl/test/recipes/30-test_ml_dsa.t`
- **Purpose:** ML-DSA key conversion tests plus `ml_dsa_test` runtime checks, including optional FIPS path.
- **Key symbols/config:** Nine `tconversion` subtests for 44/65/87 variants; FIPS version gate `>=3.5.0`.
- **Dependencies/integration:** Uses dedicated ML-DSA test keys in `test/`.
- **Risks/study notes:** Good coverage of format conversions and provider support drift.

### `sources/security/openssl/test/recipes/30-test_pairwise_fail.t`
- **Purpose:** Validates FIPS pairwise/KAT failure injection paths for multiple key types.
- **Key symbols/config:** Per-algorithm skip/version gates (RSA/EC/DSA/EdDSA/ML-DSA/SLH-DSA/ML-KEM).
- **Dependencies/integration:** `pairwise_fail_test` + `fips_version_test`.
- **Risks/study notes:** Security-critical self-test failure handling regression suite.

### `sources/security/openssl/test/recipes/30-test_pbelu.t`
- **Purpose:** Wrapper for password-based encryption lookup/unit test (`pbelutest`).
- **Key symbols/config:** `simple_test`.
- **Dependencies/integration:** C test binary.
- **Risks/study notes:** Thin harness.

### `sources/security/openssl/test/recipes/30-test_pkey_meth_kdf.t`
- **Purpose:** Wrapper for legacy pkey method KDF tests.
- **Key symbols/config:** `simple_test`.
- **Dependencies/integration:** `pkey_meth_kdf_test`.
- **Risks/study notes:** Thin harness.

### `sources/security/openssl/test/recipes/30-test_prov_config.t`
- **Purpose:** Provider configuration loading tests (default and optional FIPS).
- **Key symbols/config:** Tests recursive and pathed config includes.
- **Dependencies/integration:** `prov_config_test` + config files.
- **Risks/study notes:** Validates config graph handling and provider bootstrapping.

### `sources/security/openssl/test/recipes/30-test_provider_status.t`
- **Purpose:** Checks provider status API behavior for null/base/default/legacy/FIPS.
- **Key symbols/config:** Conditional legacy and FIPS tests.
- **Dependencies/integration:** `provider_status_test`, `fips.cnf`.
- **Risks/study notes:** Basic but useful sanity checks across provider lifecycle/status reporting.

### `sources/security/openssl/test/recipes/30-test_slh_dsa.t`
- **Purpose:** Runs SLH-DSA tests in default and (version-gated) FIPS mode.
- **Key symbols/config:** FIPS gate `>=3.5.0`.
- **Dependencies/integration:** `slh_dsa_test`, `fips-and-base.cnf`.
- **Risks/study notes:** Ensures PQ signature integration continuity across providers.

### `sources/security/openssl/test/recipes/40-test_rehash.t`
- **Purpose:** Tests `openssl rehash` across normal, readonly files, empty directory, and readonly directory conditions.
- **Key symbols/config:** `prepare()` explodes PEM bundles into per-object files for hashing.
- **Dependencies/integration:** Uses `indir`, file perms, globbing source PEMs.
- **Risks/study notes:** Permission semantics vary by platform/user (root skip logic included).

### `sources/security/openssl/test/recipes/60-test_x509_acert.t`
- **Purpose:** Runs attribute certificate parser/validation test binary.
- **Key symbols/config:** EC-required skip gate.
- **Dependencies/integration:** `x509_acert_test` with multiple AC fixtures.
- **Risks/study notes:** Focused regression coverage for ACERT support.

### `sources/security/openssl/test/recipes/60-test_x509_check_cert_pkey.t`
- **Purpose:** Checks cert/key matching and `PEM_X509_INFO_read` behavior for cert/key/CSR inputs.
- **Key symbols/config:** `src_file` helper; DSA/EC conditional blocks.
- **Dependencies/integration:** `x509_check_cert_pkey_test` binary and test cert/key corpus.
- **Risks/study notes:** Good validation of mixed PEM parsing and key association correctness.

### `sources/security/openssl/test/recipes/60-test_x509_dup_cert.t`
- **Purpose:** Wrapper for certificate duplication semantics test.
- **Key symbols/config:** Single invocation with `leaf.pem`.
- **Dependencies/integration:** `x509_dup_cert_test`.
- **Risks/study notes:** Minimal harness.

### `sources/security/openssl/test/recipes/60-test_x509_load_cert_file.t`
- **Purpose:** Tests loading cert chain and CRL through dedicated loader test.
- **Key symbols/config:** Single test with chain + CRL fixture.
- **Dependencies/integration:** `x509_load_cert_file_test`.
- **Risks/study notes:** Basic loader-path guard.

### `sources/security/openssl/test/recipes/60-test_x509_req.t`
- **Purpose:** Runs `x509_req_test` against cert directory fixtures.
- **Key symbols/config:** Single test.
- **Dependencies/integration:** `x509_req_test` binary.
- **Risks/study notes:** Thin wrapper.

### `sources/security/openssl/test/recipes/60-test_x509_store.t`
- **Purpose:** Validates CApath trust store behavior with `openssl rehash` + `verify`.
- **Key symbols/config:** Local `verify` helper using `-CApath`; subset of broader verify logic.
- **Dependencies/integration:** Requires platform support for `rehash`.
- **Risks/study notes:** Good integration check for hashed-directory trust model.

### `sources/security/openssl/test/recipes/60-test_x509_time.t`
- **Purpose:** Wrapper for X.509 time handling test binary.
- **Key symbols/config:** `simple_test`.
- **Dependencies/integration:** `x509_time_test`.
- **Risks/study notes:** Thin harness.

### `sources/security/openssl/test/recipes/61-test_bio_addr.t`
- **Purpose:** BIO address API test.
- **Key symbols/config:** Skips if sockets disabled.
- **Dependencies/integration:** `bio_addr_test`.
- **Risks/study notes:** Capability-gated wrapper.

### `sources/security/openssl/test/recipes/61-test_bio_eof.t`
- **Purpose:** Wrapper for BIO EOF behavior tests.
- **Key symbols/config:** `simple_test`.
- **Dependencies/integration:** `bio_eof_test`.
- **Risks/study notes:** Thin harness.

### `sources/security/openssl/test/recipes/61-test_bio_meth.t`
- **Purpose:** Wrapper for BIO method tests.
- **Key symbols/config:** `simple_test`.
- **Dependencies/integration:** `bio_meth_test`.
- **Risks/study notes:** Thin harness.

### `sources/security/openssl/test/recipes/61-test_bio_prefix.t`
- **Purpose:** Validates prefix BIO text behavior against expected outputs under multiple arg sets.
- **Key symbols/config:** `%input_result` map, dynamic args loaded from `.pl` files, custom line comparator `cmp_line`.
- **Dependencies/integration:** `bio_prefix_text` test binary + data fixtures.
- **Risks/study notes:** Text diff quality is high (diagnostic line-level output), but format-sensitive.

### `sources/security/openssl/test/recipes/61-test_bio_pw_callback.t`
- **Purpose:** Tests BIO password callback handling with encrypted private key input.
- **Key symbols/config:** Passes `-keyfile` fixture to test binary.
- **Dependencies/integration:** `bio_pw_callback_test`.
- **Risks/study notes:** Narrow functional path but important for key-loading UX/security.

### `sources/security/openssl/test/recipes/61-test_bio_readbuffer.t`
- **Purpose:** Tests read-buffer behavior on DER/PEM and stdin conversion path.
- **Key symbols/config:** Generates DER from PEM before invoking tests.
- **Dependencies/integration:** `bio_readbuffer_test` + `openssl x509` conversions.
- **Risks/study notes:** Covers both internal BIO reader and app stdin path.

### `sources/security/openssl/test/recipes/61-test_bio_socketsigpipe.t`
- **Purpose:** Ensures socket BIO handles SIGPIPE-related behavior safely.
- **Key symbols/config:** Skips on Windows/DJGPP/no-sock.
- **Dependencies/integration:** `bio_socket_sigpipe_test`.
- **Risks/study notes:** Platform-specific stability guard.

### `sources/security/openssl/test/recipes/65-test_cmp_asn.t`
- **Purpose:** CMP ASN.1 unit test wrapper.
- **Key symbols/config:** Skip on no-CMP.
- **Dependencies/integration:** `cmp_asn_test`.
- **Risks/study notes:** Thin harness.

### `sources/security/openssl/test/recipes/65-test_cmp_client.t`
- **Purpose:** CMP client integration tests under none/default/FIPS configs.
- **Key symbols/config:** Shared `@basic_cmd` with server/client cert/key fixtures.
- **Dependencies/integration:** `cmp_client_test`, provider configs.
- **Risks/study notes:** Validates config/provider interactions in CMP client flows.

### `sources/security/openssl/test/recipes/65-test_cmp_ctx.t`
- **Purpose:** CMP context API/unit test wrapper.
- **Key symbols/config:** Skip on no-CMP.
- **Dependencies/integration:** `cmp_ctx_test`.
- **Risks/study notes:** Minimal orchestration.

### `sources/security/openssl/test/recipes/65-test_cmp_hdr.t`
- **Purpose:** CMP header handling test wrapper.
- **Key symbols/config:** Skip on no-CMP.
- **Dependencies/integration:** `cmp_hdr_test`.
- **Risks/study notes:** Minimal orchestration.

### `sources/security/openssl/test/recipes/65-test_cmp_msg.t`
- **Purpose:** CMP message handling tests under none/default/FIPS configs.
- **Key symbols/config:** Shared command args include keys/certs/pkcs10 DER fixture.
- **Dependencies/integration:** `cmp_msg_test`.
- **Risks/study notes:** Useful integration check for provider-dependent CMP operations.

### `sources/security/openssl/test/recipes/65-test_cmp_protect.t`
- **Purpose:** CMP message protection verification tests (RSA/EdDSA/PBM/protected-unprotected cases), with config variants.
- **Key symbols/config:** Skip on Windows shared builds; large fixture set.
- **Dependencies/integration:** `cmp_protect_test`, default/FIPS configs.
- **Risks/study notes:** Security-relevant coverage for protection validation paths.

### `sources/security/openssl/test/recipes/65-test_cmp_server.t`
- **Purpose:** CMP server-side handling tests under none/default/FIPS.
- **Key symbols/config:** Requires CMP and EC.
- **Dependencies/integration:** `cmp_server_test`.
- **Risks/study notes:** Integration smoke for server behavior with protected request fixture.

### `sources/security/openssl/test/recipes/65-test_cmp_status.t`
- **Purpose:** CMP status API/unit test wrapper.
- **Key symbols/config:** Skip on no-CMP.
- **Dependencies/integration:** `cmp_status_test`.
- **Risks/study notes:** Minimal harness.

### `sources/security/openssl/test/recipes/65-test_cmp_vfy.t`
- **Purpose:** CMP verification behavior tests with multiple message/cert combinations and config modes.
- **Key symbols/config:** Requires CMP and EC; optional FIPS run.
- **Dependencies/integration:** `cmp_vfy_test` + extensive fixture set.
- **Risks/study notes:** Important integrity/authentication-path regression coverage.

### `sources/security/openssl/test/recipes/66-test_ossl_store.t`
- **Purpose:** OSSL_STORE loader test with mixed inputs (RSA file, SM2 cert path, data dir).
- **Key symbols/config:** Single invocation passing directory and fixture parameters.
- **Dependencies/integration:** `ossl_store_test`.
- **Risks/study notes:** Store loader path correctness depends on URI/path handling across file types.

### `sources/security/openssl/test/recipes/70-test_asyncio.t`
- **Purpose:** Async TLS I/O test wrapper.
- **Key symbols/config:** Skips when all TLS protocols disabled.
- **Dependencies/integration:** `asynciotest` using server cert/key.
- **Risks/study notes:** Concurrency/asynchronous path smoke coverage.

### `sources/security/openssl/test/recipes/70-test_bad_dtls.t`
- **Purpose:** DTLS negative-path test wrapper.
- **Key symbols/config:** Skip on no-DTLS1.
- **Dependencies/integration:** `bad_dtls_test`.
- **Risks/study notes:** Thin but security-relevant malformed-flow coverage.

### `sources/security/openssl/test/recipes/70-test_certtypeext.t`
- **Purpose:** TLS proxy-based tests for client/server cert type extension handling in TLS 1.2.
- **Key symbols/config:** `TLSProxy::Proxy` with `certtype_filter`; injects bogus cert type extension values; tests verify/no-verify combinations.
- **Dependencies/integration:** Requires `module`, `sock`, `tls1_2`; uses proxy harness and server PEM.
- **Risks/study notes:** Packet mutation tests are high value for extension parsing robustness.

### `sources/security/openssl/test/recipes/70-test_clienthello.t`
- **Purpose:** Runs ClientHello parsing/processing test.
- **Key symbols/config:** Skips if no TLS or if `no-ec` with TLS1.3 due to padding assumptions.
- **Dependencies/integration:** `clienthellotest`.
- **Risks/study notes:** Captures protocol parser regressions; skip note documents known constraint.

### `sources/security/openssl/test/recipes/70-test_comp.t`
- **Purpose:** TLSProxy mutation suite for ClientHello compression method field across TLS1.2 and TLS1.3 expectations.
- **Key symbols/config:** Enumerated test types (`MULTIPLE_COMPRESSIONS`, etc.), expected outcomes (success/decode_error/illegal_parameter), filter `add_comp_filter`.
- **Dependencies/integration:** Requires module/sock and TLS versions; uses proxy alert introspection.
- **Risks/study notes:** Strong protocol compliance guard for compression semantics and alert correctness.



