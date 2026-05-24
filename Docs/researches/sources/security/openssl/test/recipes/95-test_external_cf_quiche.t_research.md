# Research: sources/security/openssl/test/recipes/95-test_external_cf_quiche.t

Source group: `group-027124-2e9b60542091`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/test/recipes/80-test_cipherbytes.t`
- **Purpose:** Recipe wrapper for `cipherbytes_test` (bytes-to-cipherlist parsing/handling).
- **Important symbols/config:** `setup("test_cipherbytes")`, `available_protocols("tls")`, `alldisabled(...)`, `simple_test(..., "bytes_to_cipherlist")`.
- **Dependencies:** `OpenSSL::Test::Simple`, `OpenSSL::Test`, `OpenSSL::Test::Utils`.
- **Integration role:** Gates execution on TLS availability, then dispatches compiled unit-style test binary.
- **Risks/study notes:** Very thin harness; behavior is entirely in `cipherbytes_test`.

### `sources/security/openssl/test/recipes/80-test_cipherlist.t`
- **Purpose:** Runs `cipherlist_test` for cipher selection/list semantics.
- **Important symbols/config:** `openssl_versions()` check skips regression mismatch (`build_version ne library_version`), TLS-availability skip, `simple_test(..., "cipherlist")`.
- **Dependencies:** same test harness modules as above plus version helper.
- **Integration role:** Protects against false negatives in mixed build/runtime regressions.
- **Risks/study notes:** Version mismatch skip can hide issues in regression scenarios by design.

### `sources/security/openssl/test/recipes/80-test_ciphername.t`
- **Purpose:** Executes `ciphername_test`.
- **Important symbols/config:** TLS protocol availability gate; `simple_test("test_ciphername", "ciphername_test")`.
- **Dependencies:** OpenSSL perl test harness.
- **Integration role:** Minimal recipe for cipher naming/lookup test binary.
- **Risks/study notes:** No extra asserts at recipe layer.

### `sources/security/openssl/test/recipes/80-test_cmp_http.t`
- **Purpose:** End-to-end CMP-over-HTTP CLI tests, including local mock server orchestration and CSV-driven test cases.
- **Important symbols/config:** `load_config`, `load_tests`, `start_server`, `stop_server`, `test_cmp_http`; env controls `OPENSSL_CMP_SERVER`, `OPENSSL_CMP_ASPECTS`, `OPENSSL_CMP_CONFIG`, proxy vars, `HARNESS_FAILLOG`.
- **Dependencies:** `openssl cmp` app, local config/CSV files, socket/http/cmp/cms/ecx features; platform restrictions (no Windows/VMS/msys, no cross-compile shell).
- **Integration role:** Large integration harness validating connection, verification, credentials, commands, enrollment behaviors against configurable server profiles.
- **Risks/study notes:** Heavy env/config coupling; parsing of server output and CSV substitution is brittle; process management uses `KILL`, so cleanup/failure diagnostics matter.

### `sources/security/openssl/test/recipes/80-test_cms.t`
- **Purpose:** Comprehensive CMS/SMIME/PKCS7/CAdES interoperability, option semantics, regression, and security bug coverage.
- **Important symbols/config:** Massive test matrices (`@smime_pkcs7_tests`, `@smime_cms_tests`, `@smime_cms_param_tests`, CAdES sets), helper routines (`runner_loop`, `rsapssSaltlen`, `contentType_matches`, `smimeType_matches`, `check_availability`), provider setup (`default`, `legacy`, `fips`), many conditional skips.
- **Dependencies:** `openssl cms/smime/asn1parse` commands, cert corpus under `test/smime-certs` and `80-test_cms_data`, optional algos (DSA/EC/DH/RC2/DES/zlib/PQC/ML-KEM/etc.).
- **Integration role:** Central crypto protocol behavior gate for CMS stack; includes CVE and issue-specific non-crash / error-code checks.
- **Risks/study notes:** Very broad surface; failures can come from provider policy, algorithm disablement, or file fixtures. `plan tests => 37` plus many subtests means fragile if matrix changes without plan updates.

### `sources/security/openssl/test/recipes/80-test_cmsapi.t`
- **Purpose:** Runs `cmsapitest` with fixture cert/key and malformed CMS data.
- **Important symbols/config:** CMS feature skip; single `ok(run(test([...]))`.
- **Dependencies:** `cmsapitest` binary and data files in `80-test_cmsapi_data`.
- **Integration role:** API-level sanity/regression check outside CLI matrix.
- **Risks/study notes:** Single-entry test; deeper coverage lives elsewhere (`80-test_cms.t`).

### `sources/security/openssl/test/recipes/80-test_ct.t`
- **Purpose:** Certificate Transparency test wrapper.
- **Important symbols/config:** sets `CT_DIR` and `CERTS_DIR`, runs `ct_test` via `simple_test(..., "ct", "ec")`.
- **Dependencies:** CT and EC capabilities implied by simple-test feature args.
- **Integration role:** Lightweight entry to CT subsystem tests.
- **Risks/study notes:** Environment-variable path correctness is critical.

### `sources/security/openssl/test/recipes/80-test_dane.t`
- **Purpose:** Validates DANE behavior with `danetest`.
- **Important symbols/config:** EC-required skip; two explicit datasets (`danetest.in`, `dane-cross.in`).
- **Dependencies:** DANE test binary and cert/input fixtures.
- **Integration role:** Covers normal and cross-CA DANE cases.
- **Risks/study notes:** EC gating means disabled builds lose this coverage.

### `sources/security/openssl/test/recipes/80-test_dtls.t`
- **Purpose:** Runs DTLS handshake/regression binary `dtlstest`.
- **Important symbols/config:** skip if all DTLS protocols disabled.
- **Dependencies:** DTLS protocol availability, `apps/server.pem`.
- **Integration role:** Baseline DTLS regression.
- **Risks/study notes:** Single binary test, narrow recipe-layer visibility.

### `sources/security/openssl/test/recipes/80-test_dtls_ccs_reorder.t`
- **Purpose:** Tests DTLS ChangeCipherSpec packet reordering tolerance.
- **Important symbols/config:** `dtls_ccs_reorder_test` with explicit cert/key.
- **Dependencies:** DTLS protocols and test certs.
- **Integration role:** Specific robustness/security behavior in DTLS state machine.
- **Risks/study notes:** Newer test (2026), likely tied to recent bug class.

### `sources/security/openssl/test/recipes/80-test_dtls_mtu.t`
- **Purpose:** MTU behavior test for DTLS with PSK.
- **Important symbols/config:** requires `dtls1_2` and `psk`.
- **Dependencies:** `dtls_mtu_test`.
- **Integration role:** Validates fragmentation/path-MTU handling under PSK.
- **Risks/study notes:** Feature-gated; silently absent in many configs.

### `sources/security/openssl/test/recipes/80-test_dtlsv1listen.t`
- **Purpose:** Runs `dtlsv1listentest` simple wrapper.
- **Important symbols/config:** `simple_test(..., "dh")`.
- **Dependencies:** DH support.
- **Integration role:** Legacy DTLSv1 listen path sanity.
- **Risks/study notes:** Minimal harness.

### `sources/security/openssl/test/recipes/80-test_ocsp.t`
- **Purpose:** Extensive OCSP response validation matrix (valid/invalid responder/cert/hash/signature conditions), plus API and file handling cases.
- **Important symbols/config:** `test_ocsp` helper decodes `.ors` base64 inputs, runs `openssl ocsp` with fixed `-attime`; many subtests for error classes; checks identical input/output file behavior.
- **Dependencies:** OCSP feature, fixture corpus in `test/ocsp-tests`, `ocspapitest`.
- **Integration role:** Core OCSP verification policy regression suite.
- **Risks/study notes:** Exit-code expectations and trust-anchor semantics are subtle; many negative tests rely on exact failure behavior.

### `sources/security/openssl/test/recipes/80-test_pkcs12.t`
- **Purpose:** Broad PKCS#12 format/interoperability/security regression suite including Unicode passphrases, provider/legacy modes, parse behavior, and CVE regressions.
- **Important symbols/config:** locale/codepage handling (`Win32::API`, `LC_ALL`, `OPENSSL_WIN32_UTF8`), numerous `openssl pkcs12/storeutl` invocations, pbmac1 RFC 9579 vectors, CVE-2025/2026 checks with expected failures.
- **Dependencies:** PKCS#12 app/API tests, many fixture files under `80-test_pkcs12_data`, optional DES/RC2/legacy/FIPS.
- **Integration role:** High-value parser hardening and compatibility gate.
- **Risks/study notes:** Very environment-sensitive (Windows locale, provider availability). Many tests grep stderr strings, which can be brittle to wording changes.

### `sources/security/openssl/test/recipes/80-test_policy_tree.t`
- **Purpose:** Policy-tree complexity/pathology validation in cert verify.
- **Important symbols/config:** small chain expected success; large pathological chain expected failure.
- **Dependencies:** EC support and policy tree fixture cert chains.
- **Integration role:** Guards against pathological policy-processing behavior.
- **Risks/study notes:** Binary pass/fail; may miss performance-gradual regressions.

### `sources/security/openssl/test/recipes/80-test_ssl_new.t`
- **Purpose:** Main modern SSL test framework driver using generated `ssl_test` configs.
- **Important symbols/config:** dynamic `.cnf.in` discovery or `SSL_TESTS`, per-config dependency/skip maps (`%conf_dependent_tests`, `%skip`), `test_conf` generation+source-compare+execute flow across `none/default/fips` providers.
- **Dependencies:** `generate_ssl_tests.pl`, `ssl_test`, protocol/feature compile flags, optional FIPS config.
- **Integration role:** Primary configuration-driven TLS/DTLS behavioral regression orchestrator.
- **Risks/study notes:** Hardcoded plan count (`31`) can drift; skip matrix maintenance is crucial as feature set evolves.

### `sources/security/openssl/test/recipes/80-test_ssl_old.t`
- **Purpose:** Legacy `ssl_old_test` coverage for certificate generation flows and classic handshake/ciphersuite matrices.
- **Important symbols/config:** `testss` cert/proxy generation, `testssl` subtests (BIO pairs, auth modes, IPv4/IPv6, ktls, cipher sweeps, security levels, PSK, custom extensions, serverinfo), provider-specific behavior including FIPS config rewriting.
- **Dependencies:** many openssl app commands, cert configs, protocol/algorithm flags.
- **Integration role:** Backward-compat and legacy behavior guard; complements `ssl_test` framework.
- **Risks/study notes:** Complex and stateful file generation; legacy/deprecated by comments, so high maintenance risk.

### `sources/security/openssl/test/recipes/80-test_ssl_test_ctx.t`
- **Purpose:** Unit/integration check for SSL test context parser/logic.
- **Important symbols/config:** single run of `ssl_test_ctx_test` with fixed config file.
- **Dependencies:** parser binary and config fixture.
- **Integration role:** Validates infrastructure used by `ssl_test`.
- **Risks/study notes:** Minimal recipe; failures point to shared config parsing core.

### `sources/security/openssl/test/recipes/80-test_sslcorrupt.t`
- **Purpose:** Runs `sslcorrupttest` for resilience to corrupted TLS records/flows.
- **Important symbols/config:** TLS protocol availability gate.
- **Dependencies:** cert pem files and test binary.
- **Integration role:** Negative robustness check in SSL stack.
- **Risks/study notes:** Single assertion wrapper.

### `sources/security/openssl/test/recipes/80-test_tsa.t`
- **Purpose:** Timestamp Authority request/response generation and verification matrix, including ESSCertID chain cases.
- **Important symbols/config:** helpers `create_tsa_cert`, `create_resp`, `verify_ok`, `verify_fail`; runs in temp `indir "tsa"`; builds CA + TSA certs and validates many success/failure combinations.
- **Dependencies:** `openssl ts`/`req`/`x509`, TSA config `CAtsa.cnf`, fixture `.tsq/.tsr` files.
- **Integration role:** End-to-end TS protocol workflow and certificate-binding validation.
- **Risks/study notes:** State-heavy filesystem workflow; many skip-on-failure branches can mask downstream defects when setup fails.

### `sources/security/openssl/test/recipes/80-test_x509aux.t`
- **Purpose:** Tests X509 AUX trust attributes behavior.
- **Important symbols/config:** EC-required skip; runs `x509aux` with roots/anyEKU/invalid fixtures.
- **Dependencies:** x509aux test binary, cert fixtures.
- **Integration role:** Trust-auxiliary metadata validation.
- **Risks/study notes:** Error message says `test_dane` (copy/paste artifact).

### `sources/security/openssl/test/recipes/81-test_cmp_cli.t`
- **Purpose:** CMP CLI argument parsing/basic flow tests, plus mock-server inline mode check.
- **Important symbols/config:** `@cmp_basic_tests`, `@cmp_server_tests`; `MSYS2_ARG_CONV_EXCL` workaround; verifies output cert equality with `compare_text`.
- **Dependencies:** `openssl cmp`, cmp feature, fixture cert/key.
- **Integration role:** Fast sanity for CLI validation and mock enrollment path.
- **Risks/study notes:** Limited scope vs full HTTP CMP tests; mainly parser/path smoke tests.

### `sources/security/openssl/test/recipes/82-test_ech_client_server.t`
- **Purpose:** Live s_server/s_client ECH integration matrix (success/failure, GREASE, CID behavior, keydir, servername_fatal).
- **Important symbols/config:** `extract_ecl`, `start_ech_client_server`, many scenario-specific command builders, output regex matching (`$winpattern`), timeout alarm.
- **Dependencies:** ECH+EC+ECX+sock+TLS1.3, non-Windows/VMS; uses `shlib_wrap.sh` and openssl apps.
- **Integration role:** Exercises real CLI wire behavior and option interactions for ECH.
- **Risks/study notes:** Process I/O parsing is brittle; contains apparent syntax typo in `wrong_test` (`my $tt="bad-ech",`) worth re-checking in source tree.

### `sources/security/openssl/test/recipes/82-test_ocsp_cert_chain.t`
- **Purpose:** Validates that `s_server -status` serves OCSP responses correctly when chained with intermediate cert, using dynamic random ports.
- **Important symbols/config:** starts `openssl ocsp` responder and `s_server` via `open3`, parses `ACCEPT ...` lines, then `s_client -status`.
- **Dependencies:** ocsp/ec/sock/tls, non-Windows/VMS, wrapper scripts, ocsp test fixtures.
- **Integration role:** End-to-end stapling-style integration between responder/server/client.
- **Risks/study notes:** Port/process synchronization sensitive; relies on stderr/stdout formats.

### `sources/security/openssl/test/recipes/82-test_tfo_cli.t`
- **Purpose:** Tests CLI TCP Fast Open option behavior in `s_server` and `s_client`.
- **Important symbols/config:** toggles `$tfo` in loop; checks for output markers `Listening for TFO` and `Connecting via TFO`; verifies HTTP response content.
- **Dependencies:** tfo, sock, pre-TLS1.3 protocol support; non-Windows/VMS.
- **Integration role:** Ensures CLI option plumbing and runtime TFO behavior.
- **Risks/study notes:** Output-string-dependent assertions; network stack support may vary by host.

### `sources/security/openssl/test/recipes/90-test_asn1_string.t`
- **Purpose:** Wrapper for `asn1_string_test`.
- **Important symbols/config:** `simple_test`.
- **Dependencies:** test binary.
- **Integration role:** ASN.1 string handling regression check.
- **Risks/study notes:** Harness-only.

### `sources/security/openssl/test/recipes/90-test_asn1_time.t`
- **Purpose:** Wrapper for `asn1_time_test`.
- **Important symbols/config:** `simple_test`.
- **Dependencies:** test binary.
- **Integration role:** ASN.1 time parsing/formatting regression.
- **Risks/study notes:** Thin recipe.

### `sources/security/openssl/test/recipes/90-test_async.t`
- **Purpose:** Runs async framework test.
- **Important symbols/config:** `simple_test(..., "async")`.
- **Dependencies:** async feature.
- **Integration role:** Capability-gated async subsystem check.
- **Risks/study notes:** skip behavior hidden inside `simple_test`.

### `sources/security/openssl/test/recipes/90-test_base64_simdutf.t`
- **Purpose:** Tests SIMD/UTF-assisted base64 path via `base64_simdutf_test`.
- **Important symbols/config:** simple wrapper with feature tag `base64_simdutf`.
- **Dependencies:** corresponding test binary/feature.
- **Integration role:** Performance-path correctness guard.
- **Risks/study notes:** Newer test; likely architecture-dependent internals.

### `sources/security/openssl/test/recipes/90-test_bio_base64.t`
- **Purpose:** BIO base64 functionality test wrapper.
- **Important symbols/config:** `simple_test(..., "bio_base64")`.
- **Dependencies:** test binary.
- **Integration role:** BIO layer encoding/decoding regression.
- **Risks/study notes:** No local logic.

### `sources/security/openssl/test/recipes/90-test_bio_enc.t`
- **Purpose:** BIO encryption test wrapper.
- **Important symbols/config:** `simple_test(..., "bio_enc")`.
- **Dependencies:** test binary.
- **Integration role:** BIO crypto stream behavior check.
- **Risks/study notes:** Thin harness.

### `sources/security/openssl/test/recipes/90-test_bio_memleak.t`
- **Purpose:** BIO leak regression test wrapper.
- **Important symbols/config:** `simple_test("bio_memleak_test")`.
- **Dependencies:** test binary.
- **Integration role:** Memory hygiene check for BIO paths.
- **Risks/study notes:** Detailed leak semantics in C test, not recipe.

### `sources/security/openssl/test/recipes/90-test_cert_comp.t`
- **Purpose:** Certificate compression test.
- **Important symbols/config:** skip if `comp` disabled or all compression backends (`brotli/zstd/zlib`) disabled.
- **Dependencies:** `cert_comp_test`, cert dir.
- **Integration role:** Validates cert compression algorithm integration.
- **Risks/study notes:** Feature-matrix sensitive.

### `sources/security/openssl/test/recipes/90-test_constant_time.t`
- **Purpose:** Constant-time primitive checks wrapper.
- **Important symbols/config:** `simple_test("constant_time_test")`.
- **Dependencies:** test binary.
- **Integration role:** Side-channel hardening regression at primitive level.
- **Risks/study notes:** Coverage scope depends on C test vectors.

### `sources/security/openssl/test/recipes/90-test_fatalerr.t`
- **Purpose:** Fatal error handling test under TLS.
- **Important symbols/config:** TLS availability skip; runs `fatalerrtest`.
- **Dependencies:** protocol support, cert fixtures.
- **Integration role:** Ensures robust fatal path behavior.
- **Risks/study notes:** single check.

### `sources/security/openssl/test/recipes/90-test_fipsload.t`
- **Purpose:** Validates direct loading of FIPS provider module symbol.
- **Important symbols/config:** strict platform/build gates (`fips`, `shared`, `dso`, no `asan`, non-AIX/NonStop ia64), loads `providers/fips` with `moduleloadtest`.
- **Dependencies:** shared build and provider artifact presence.
- **Integration role:** Dynamic loader/linking sanity for FIPS module.
- **Risks/study notes:** Highly platform-conditional; useful for packaging/runtime loader regressions.

### `sources/security/openssl/test/recipes/90-test_gmdiff.t`
- **Purpose:** Wrapper for `gmdifftest`.
- **Important symbols/config:** simple test.
- **Dependencies:** binary.
- **Integration role:** Misc regression coverage.
- **Risks/study notes:** No recipe complexity.

### `sources/security/openssl/test/recipes/90-test_ige.t`
- **Purpose:** Tests AES IGE mode legacy behavior.
- **Important symbols/config:** skips when `deprecated-3.0` disabled; runs `igetest`.
- **Dependencies:** deprecated algorithm path enabled.
- **Integration role:** Backward compatibility for deprecated cipher mode.
- **Risks/study notes:** Intentional legacy coverage only.

### `sources/security/openssl/test/recipes/90-test_includes.t`
- **Purpose:** Tests OpenSSL config include mechanics (`.include`, include dirs, equals syntax, provider configs, VMS variants).
- **Important symbols/config:** clears `OPENSSL_CONF_INCLUDE`, sets `OPENSSL_MODULES`, runs `conf_include_test` with multiple configs, optional legacy-provider and VMS branches.
- **Dependencies:** `posix-io`, provider modules, config fixtures.
- **Integration role:** Guards config parser/include semantics used across many tests/apps.
- **Risks/study notes:** OS-specific behavior and path semantics can diverge.

### `sources/security/openssl/test/recipes/90-test_memfail.t`
- **Purpose:** Deterministic malloc-failure injection campaign over multiple binaries.
- **Important symbols/config:** requires `allocfail-tests`; two-phase flow (`count` then iterative `run`), parses `skip: N count M`, sets `OPENSSL_MALLOC_FAILURES`.
- **Dependencies:** memfail-enabled binaries (`handshake-memfail`, `x509-memfail`, etc.), result_dir logs.
- **Integration role:** Hardens error-path cleanup and non-crash guarantees across subsystems.
- **Risks/study notes:** Sensitive to output format changes; note `$test_name` referenced in skip message but not defined in file.

### `sources/security/openssl/test/recipes/90-test_memleak.t`
- **Purpose:** Leak/no-leak behavior check for `memleaktest`.
- **Important symbols/config:** skips under valgrind and macOS; expects first run to fail (leak), second to pass (`freeit`).
- **Dependencies:** sanitizer/leak detection support.
- **Integration role:** Confirms leak detector and fix-path behavior.
- **Risks/study notes:** Environment/tooling-dependent.

### `sources/security/openssl/test/recipes/90-test_overhead.t`
- **Purpose:** Runs `cipher_overhead_test`.
- **Important symbols/config:** single planned test.
- **Dependencies:** test binary.
- **Integration role:** Verifies cipher overhead calculations/assumptions.
- **Risks/study notes:** thin wrapper.

### `sources/security/openssl/test/recipes/90-test_quic_memfail.t`
- **Purpose:** QUIC-specific memory-failure robustness check.
- **Important symbols/config:** requires `quic` and `qlog`, runs `quic_memfail_test`.
- **Dependencies:** QUIC/qlog builds.
- **Integration role:** Error-path resilience for QUIC stack.
- **Risks/study notes:** narrow single test entry.

### `sources/security/openssl/test/recipes/90-test_quicfaults.t`
- **Purpose:** QUIC fault-injection style tests (`quicfaultstest`, `quic_newcid_test`).
- **Important symbols/config:** skip in fuzz builds, requires QUIC.
- **Dependencies:** cert fixtures and test binaries.
- **Integration role:** QUIC protocol robustness and CID handling coverage.
- **Risks/study notes:** intentionally disabled in fuzz configs.

### `sources/security/openssl/test/recipes/90-test_rpk.t`
- **Purpose:** Raw Public Key TLS test (`rpktest`).
- **Important symbols/config:** skips if both TLS1.2 and TLS1.3 disabled.
- **Dependencies:** cert dir and binary.
- **Integration role:** RPK feature interoperability gate.
- **Risks/study notes:** small harness.

### `sources/security/openssl/test/recipes/90-test_secmem.t`
- **Purpose:** Secure memory subsystem test wrapper.
- **Important symbols/config:** `simple_test("secmemtest")`.
- **Dependencies:** binary.
- **Integration role:** core secure allocator behavior check.
- **Risks/study notes:** no recipe logic.

### `sources/security/openssl/test/recipes/90-test_shlibload.t`
- **Purpose:** Shared library load order/reference behavior tests.
- **Important symbols/config:** build/platform gates (`shared`,`dso`, no asan, no AIX/NonStop), runs `shlibloadtest` in four modes.
- **Dependencies:** platform naming via `platform` module, shared libs.
- **Integration role:** dynamic loader correctness for libcrypto/libssl.
- **Risks/study notes:** packaging/runtime linker regressions likely surface here.

### `sources/security/openssl/test/recipes/90-test_srp.t`
- **Purpose:** SRP test wrapper.
- **Important symbols/config:** `simple_test(..., "srp")`.
- **Dependencies:** SRP support.
- **Integration role:** SRP feature regression.
- **Risks/study notes:** minimal harness.

### `sources/security/openssl/test/recipes/90-test_sslapi.t`
- **Purpose:** SSL API regression suite including default and FIPS-mode behavior, plus configurable FIPS module edits.
- **Important symbols/config:** runs `sslapitest`, optional FIPS subtests, edits `fipsmodule.cnf` keys (`tls1-prf-ems-check`, `rsa-pkcs15-pad-disabled`) and include path; runs `ssl_handshake_rtt_test`.
- **Dependencies:** TLS availability, cert/fixture dirs, FIPS provider and config files.
- **Integration role:** API-level TLS behavior and FIPS policy interaction guard.
- **Risks/study notes:** Modifying config text via regex is brittle; environment `OPENSSL_CONF_INCLUDE` side effects matter.

### `sources/security/openssl/test/recipes/90-test_sslbuffers.t`
- **Purpose:** SSL buffer handling test wrapper.
- **Important symbols/config:** requires some TLS protocol; runs `sslbuffertest`.
- **Dependencies:** server cert and test binary.
- **Integration role:** SSL buffering behavior/perf correctness gate.
- **Risks/study notes:** single-case harness.

### `sources/security/openssl/test/recipes/90-test_store.t`
- **Purpose:** Very broad OSSL_STORE loader/use-case coverage for files, URIs, directories, generated key/cert formats, filtering, and subject lookup with rehash dirs.
- **Important symbols/config:** large generated fixture set via `init`, URI helpers (`to_file_uri`, `to_abs_file_uri`), method matrix (`-provider default/legacy`), rehash validation, many option combinations.
- **Dependencies:** many openssl app commands (`storeutl`, `pkcs8`, `pkcs12`, `rehash`, etc.), optional DES/MD5/DSA/EC/legacy, helper from `tconversion.pl`.
- **Integration role:** Primary integration test for store loader flexibility and compatibility.
- **Risks/study notes:** Complex fixture synthesis and platform-specific URI semantics; high maintenance and flakiness potential if app outputs/loader behavior changes.

### `sources/security/openssl/test/recipes/90-test_store_cases.t`
- **Purpose:** Targeted regression cases for store loader edge handling (garbage PKCS#12 and BER indefinite-length PKCS#12 object enumeration).
- **Important symbols/config:** ensures no misleading “maybe wrong password” on garbage file, checks `Total found: 4` for BER sample.
- **Dependencies:** `storeutl`, data fixtures, EC/DES for BER sample.
- **Integration role:** Focused guard against previously observed real-world misbehavior.
- **Risks/study notes:** String-grep checks on stderr/stdout can be message-format brittle.

### `sources/security/openssl/test/recipes/90-test_sysdefault.t`
- **Purpose:** Tests system-default TLS config policy loading and failure/ignore behavior.
- **Important symbols/config:** toggles `OPENSSL_CONF` among `sysdefault*.cnf`, runs `sysdefaulttest` with and without `-f`.
- **Dependencies:** requires TLS1.2 + RSA.
- **Integration role:** Ensures app/library respects and handles system policy configs correctly.
- **Risks/study notes:** Env var mutation between tests is intentional; order matters.

### `sources/security/openssl/test/recipes/90-test_threads.t`
- **Purpose:** Threading and threadpool tests, including FIPS config edge reproduction.
- **Important symbols/config:** selects config (`default` vs `default-and-fips`), runs `threadstest`, `threadpool_test`, then builds merged `thread.cnf` minus `install-status` and runs `threadstest_fips`.
- **Dependencies:** not under valgrind; config files and generated `fipsmodule.cnf`.
- **Integration role:** concurrency safety and provider config thread interactions.
- **Risks/study notes:** manual config file rewriting can break if config format changes.

### `sources/security/openssl/test/recipes/90-test_time_offset.t`
- **Purpose:** Wrapper for `time_offset_test`.
- **Important symbols/config:** simple test.
- **Dependencies:** binary.
- **Integration role:** time-offset utility behavior regression.
- **Risks/study notes:** none at recipe layer.

### `sources/security/openssl/test/recipes/90-test_tls13ccs.t`
- **Purpose:** TLS 1.3 CCS behavior test.
- **Important symbols/config:** requires TLS1.3 and key exchange support (EC or DH), runs `tls13ccstest`.
- **Dependencies:** test binary and certs.
- **Integration role:** TLS1.3 compatibility/hardening for CCS handling.
- **Risks/study notes:** single test entry.

### `sources/security/openssl/test/recipes/90-test_tls13encryption.t`
- **Purpose:** TLS1.3 encryption-path test.
- **Important symbols/config:** similar gating to above; runs `tls13encryptiontest`.
- **Dependencies:** TLS1.3 + EC/DH.
- **Integration role:** protocol encryption behavior check.
- **Risks/study notes:** thin wrapper.

### `sources/security/openssl/test/recipes/90-test_tls13secrets.t`
- **Purpose:** TLS1.3 secrets/export handling test.
- **Important symbols/config:** requires TLS1.3 + shared build + EC/DH.
- **Dependencies:** `tls13secretstest`.
- **Integration role:** key schedule/secret exposure test paths.
- **Risks/study notes:** dependent on shared-lib hooks.

### `sources/security/openssl/test/recipes/90-test_trace_api.t`
- **Purpose:** Trace API test wrapper.
- **Important symbols/config:** `simple_test("trace_api_test")`.
- **Dependencies:** trace API test binary.
- **Integration role:** diagnostics/trace subsystem regression.
- **Risks/study notes:** none in harness.

### `sources/security/openssl/test/recipes/90-test_v3name.t`
- **Purpose:** X.509 v3 name handling test wrapper.
- **Important symbols/config:** `simple_test("v3nametest")`.
- **Dependencies:** test binary.
- **Integration role:** ASN.1/X509 name extension parsing behavior.
- **Risks/study notes:** simple harness.

### `sources/security/openssl/test/recipes/91-test_pkey_check.t`
- **Purpose:** Validates `openssl pkey -check/-pubcheck` against curated positive/negative key files.
- **Important symbols/config:** helpers `pkey_check`, `check_key`; conditional test sets for EC/SM2/DH/DSA; uses expected exit checking.
- **Dependencies:** feature-dependent key fixtures under `test/recipes/91-test_pkey_check_data` (via `data_file`).
- **Integration role:** CLI key validation correctness and failure handling.
- **Risks/study notes:** `plan skip_all` condition requires all four groups non-empty, so some valid partial coverage scenarios are skipped entirely.

### `sources/security/openssl/test/recipes/92-test_engine_stubs.t`
- **Purpose:** Wrapper for `engine_stubs_test`.
- **Important symbols/config:** simple test.
- **Dependencies:** binary.
- **Integration role:** ENGINE compatibility stub behavior in modern builds.
- **Risks/study notes:** likely guards deprecated API stubs.

### `sources/security/openssl/test/recipes/95-test_external_cf_quiche.t`
- **Purpose:** External integration with Cloudflare quiche + BoringSSL checkout, then OpenSSL QUIC client interop.
- **Important symbols/config:** build/run scripts `quiche-build.sh`, `quiche-server.sh`, then `quic_client_test`; reads `server.pid` and terminates server.
- **Dependencies:** `external-tests` enabled, QUIC enabled, non-Windows/VMS, checked-out `cloudflare-quiche/quiche/deps/boringssl`.
- **Integration role:** Real external ecosystem compatibility signal.
- **Risks/study notes:** Environment-heavy and flaky potential (external tree state, process lifecycle, network timing).

