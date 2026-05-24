# Research: sources/security/openssl/test/recipes/04-test_provider_default_search_path.t

Source group: `group-027121-fc123cac80d6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/test/recipes/00-prep_fipsmodule_cnf.t`
- **Purpose:** Prepares `test/fipsmodule.cnf` by running `openssl fipsinstall` against built FIPS provider.
- **Key symbols/config:** `disabled("fips")` gate; `platform->dso('fips')`; `-pedantic -defer_tests -provider_name fips -section_name fips_sect`.
- **Integration/risk/study notes:** Prerequisite for later FIPS config verification tests; failures usually indicate missing FIPS build artifacts or `openssl` app/provider path issues.

### `sources/security/openssl/test/recipes/01-test_abort.t`
- **Purpose:** Verifies harness catches process abort behavior via `aborttest`.
- **Key symbols/config:** Skips under `OSSL_USE_VALGRIND`; expects `run(test(["aborttest"])) == 0`.
- **Integration/risk/study notes:** Protects test framework behavior, not crypto logic; intentionally inverted success semantics can be confusing.

### `sources/security/openssl/test/recipes/01-test_fipsmodule_cnf.t`
- **Purpose:** Sanity-checks generated `fipsmodule.cnf` with `fipsinstall -verify`.
- **Key symbols/config:** FIPS-only gate; resolves module path via `platform->dso('fips')`.
- **Integration/risk/study notes:** Depends on prep test output; catches bad/missing module integrity metadata early.

### `sources/security/openssl/test/recipes/01-test_sanity.t`
- **Purpose:** Minimal smoke test (`sanitytest`) for harness/toolchain.
- **Key symbols/config:** `simple_test("test_sanity", "sanitytest")`.
- **Integration/risk/study notes:** Early pipeline tripwire; low diagnostic depth.

### `sources/security/openssl/test/recipes/01-test_symbol_presence.t`
- **Purpose:** Developer-oriented ABI consistency checks: duplicate static symbols and shared-library export vs ordinal list consistency.
- **Key symbols/config:** Platform skips (`nonstop`, `darwin`, `aix`), requires `nm`; uses `mkdef.pl` + `util/lib*.num`; massages symbol lists then diff-merges.
- **Integration/risk/study notes:** Strong ABI guardrail; brittle across toolchain `nm` output formats, so platform skips are expected. Useful for release engineering and symbol hygiene.

### `sources/security/openssl/test/recipes/01-test_test.t`
- **Purpose:** Self-test for test infrastructure executable `test_test`.
- **Key symbols/config:** `simple_test`.
- **Integration/risk/study notes:** Verifies harness plumbing.

### `sources/security/openssl/test/recipes/02-test_byteorder.t`
- **Purpose:** Runs byte-order correctness tests in `byteorder_test`.
- **Key symbols/config:** `simple_test`.
- **Integration/risk/study notes:** Low-level portability check.

### `sources/security/openssl/test/recipes/02-test_errstr.t`
- **Purpose:** Validates `openssl errstr` system-error and OpenSSL reason-string behavior across errno values.
- **Key symbols/config:** Skips cross-compile/MSYS/MSWin32/no-err/no-autoerrinit; constants `ERR_SYSTEM_FLAG`, `ERR_LIB_OFFSET`; helper funcs `split_error`, `match_any`, `match_opensslerr_reason`, `match_syserr_reason`.
- **Integration/risk/study notes:** Sensitive to libc/perl strerror differences; intentionally broad platform exceptions. Good reference for expected fallback format `reason(n)` and whitespace trimming behavior.

### `sources/security/openssl/test/recipes/02-test_internal_context.t`
- **Purpose:** Runs internal context API test binary.
- **Key symbols/config:** `simple_test("context_internal_test")`.
- **Integration/risk/study notes:** Internal API regression coverage.

### `sources/security/openssl/test/recipes/02-test_internal_ctype.t`
- **Purpose:** Internal ctype helper regression test.
- **Key symbols/config:** `simple_test("ctype_internal_test")`.
- **Integration/risk/study notes:** Platform-neutral internal utility guard.

### `sources/security/openssl/test/recipes/02-test_internal_exts.t`
- **Purpose:** Internal extension handling test.
- **Key symbols/config:** `simple_test("ext_internal_test")`.
- **Integration/risk/study notes:** Basic wiring around internal extension code.

### `sources/security/openssl/test/recipes/02-test_internal_keymgmt.t`
- **Purpose:** Tests internal keymgmt behavior using a certificate input.
- **Key symbols/config:** Sets `OPENSSL_MODULES` to `bldtop/test`; executes `keymgmt_internal_test`.
- **Integration/risk/study notes:** Relies on test module directory layout and provider loading.

### `sources/security/openssl/test/recipes/02-test_internal_provider.t`
- **Purpose:** Exercises internal provider interactions with dedicated config.
- **Key symbols/config:** `OPENSSL_MODULES=bldtop/test`, `OPENSSL_CONF=test/provider_internal_test.cnf`.
- **Integration/risk/study notes:** Ensures config-driven internal provider setup works.

### `sources/security/openssl/test/recipes/02-test_lhash.t`
- **Purpose:** Runs low-level hash-table implementation tests.
- **Key symbols/config:** `simple_test("lhash_test")`.
- **Integration/risk/study notes:** Core data-structure correctness.

### `sources/security/openssl/test/recipes/02-test_list.t`
- **Purpose:** Runs `list_test` executable.
- **Key symbols/config:** Single `ok(run(test(["list_test"])))`.
- **Integration/risk/study notes:** Basic list utility/behavior coverage.

### `sources/security/openssl/test/recipes/02-test_localetest.t`
- **Purpose:** Checks locale-sensitive behavior (including Turkish locale edge case).
- **Key symbols/config:** Skips VMS/Windows; runs `evp_pkey_ctx_new_from_name` + `localetest` under `LANG=C` and `LANG=tr_TR.UTF-8`.
- **Integration/risk/study notes:** Guards against locale-dependent parsing/case-folding bugs.

### `sources/security/openssl/test/recipes/02-test_mem_alloc.t`
- **Purpose:** Tests allocation-failure behavior under memory-failure harnessing.
- **Key symbols/config:** Skips valgrind; sets `OPENSSL_TEST_MFAIL_DISABLE=1`, sanitizer `allocator_may_return_null=true`.
- **Integration/risk/study notes:** Ensures deterministic behavior under sanitizers and malloc-failure simulation.

### `sources/security/openssl/test/recipes/02-test_mem_alloc_custom_fns.t`
- **Purpose:** Same as previous but for custom memory function pathways.
- **Key symbols/config:** Same env controls; runs `mem_alloc_custom_fns_test`.
- **Integration/risk/study notes:** Important for `CRYPTO_set_mem_functions`-style integration safety.

### `sources/security/openssl/test/recipes/02-test_ordinals.t`
- **Purpose:** Validates ordinal file monotonic/sanity rules (`libcrypto.num`, `libssl.num`).
- **Key symbols/config:** `testordinals()` parses tokenized lines, handles `?`/`?+`, qualifiers, `NOEXIST`.
- **Integration/risk/study notes:** ABI/version-script hygiene check; catches malformed ordinal edits.

### `sources/security/openssl/test/recipes/02-test_priority_queue.t`
- **Purpose:** Runs QUIC priority queue tests.
- **Key symbols/config:** Skips if `disabled("quic")`.
- **Integration/risk/study notes:** QUIC-only dependency gate.

### `sources/security/openssl/test/recipes/02-test_sparse_array.t`
- **Purpose:** Sparse-array container tests.
- **Key symbols/config:** `simple_test("sparse_array_test")`.
- **Integration/risk/study notes:** Internal container correctness.

### `sources/security/openssl/test/recipes/02-test_stack.t`
- **Purpose:** Stack container tests.
- **Key symbols/config:** `simple_test("stack_test")`.
- **Integration/risk/study notes:** Core utility coverage.

### `sources/security/openssl/test/recipes/02-test_strtoul.t`
- **Purpose:** Tests numeric conversion routine behavior (`strtoultest`).
- **Key symbols/config:** Explicit `setup("strotoultest")`; one test.
- **Integration/risk/study notes:** Typo in setup label (`strotoultest`) is likely historical; worth confirming naming consistency.

### `sources/security/openssl/test/recipes/02-test_time.t`
- **Purpose:** Time utility tests.
- **Key symbols/config:** `simple_test("time_test")`.
- **Integration/risk/study notes:** Date/time edge regressions.

### `sources/security/openssl/test/recipes/02-test_windows_registry.t`
- **Purpose:** Verifies `openssl version -d/-m` pulls directory defaults from Windows registry key.
- **Key symbols/config:** Windows-only; derives `HKLM\SOFTWARE\OpenSSL-<major.minor>-<context>`; queries `OPENSSLDIR` and `MODULESDIR`.
- **Integration/risk/study notes:** Registry parsing is brittle; likely typo risk in stripping `MODULESSDIR` vs `MODULESDIR` in output cleanup.

### `sources/security/openssl/test/recipes/03-test_evp_extra_ml_kem.t`
- **Purpose:** Extra EVP-level ML-KEM tests incl. `-test-rand` mode.
- **Key symbols/config:** Skips if `disabled('ml-kem')`.
- **Integration/risk/study notes:** PQC feature-gated; checks deterministic/randomized paths.

### `sources/security/openssl/test/recipes/03-test_exdata.t`
- **Purpose:** `ex_data` API tests.
- **Key symbols/config:** `simple_test("exdatatest")`.
- **Integration/risk/study notes:** Object metadata extension safety.

### `sources/security/openssl/test/recipes/03-test_fipsinstall.t`
- **Purpose:** Comprehensive functional/negative test matrix for `openssl fipsinstall`.
- **Key symbols/config:** FIPS-only; helper file mutators (`replace_line_file*`, `find_line_file`); many SKIPs by features (`fips-post`, `dh`, `dsa`, `ml-kem`, version tests).
- **Integration/risk/study notes:** Central FIPS installer integrity/compliance gate. **Notable code risk:** final `foreach my $cp (@commandline)` incorrectly reads `@commandline[0/1]` each loop, so per-option checks may not iterate intended pairs.

### `sources/security/openssl/test/recipes/03-test_internal_asn1.t`
- **Purpose:** Internal ASN.1 routines regression test.
- **Key symbols/config:** `simple_test("asn1_internal_test")`.
- **Integration/risk/study notes:** Low-level parsing/encoding internal correctness.

### `sources/security/openssl/test/recipes/03-test_internal_asn1_dsa.t`
- **Purpose:** DSA-specific internal ASN.1 test.
- **Key symbols/config:** `simple_test("asn1_dsa_internal_test")`.
- **Integration/risk/study notes:** Covers DSA ASN.1 internals separately.

### `sources/security/openssl/test/recipes/03-test_internal_bn.t`
- **Purpose:** Internal big-number implementation test.
- **Key symbols/config:** Skips on Windows shared builds.
- **Integration/risk/study notes:** Platform/linkage-sensitive internal symbol/export behavior.

### `sources/security/openssl/test/recipes/03-test_internal_chacha.t`
- **Purpose:** ChaCha internal implementation test.
- **Key symbols/config:** Third `simple_test` arg `"chacha"` (feature tag).
- **Integration/risk/study notes:** Symmetric primitive internals.

### `sources/security/openssl/test/recipes/03-test_internal_curve448.t`
- **Purpose:** Internal curve448/X448 routines test.
- **Key symbols/config:** Skip if `disabled("ecx")`.
- **Integration/risk/study notes:** ECX feature gate.

### `sources/security/openssl/test/recipes/03-test_internal_ec.t`
- **Purpose:** Internal EC routines test.
- **Key symbols/config:** Skip if `disabled("ec")`.
- **Integration/risk/study notes:** Core elliptic-curve internal coverage.

### `sources/security/openssl/test/recipes/03-test_internal_ffc.t`
- **Purpose:** Internal finite-field cryptography tests.
- **Key symbols/config:** `simple_test("ffc_internal_test")`.
- **Integration/risk/study notes:** Shared math substrate for DSA/DH.

### `sources/security/openssl/test/recipes/03-test_internal_mdc2.t`
- **Purpose:** Internal MDC2 test.
- **Key symbols/config:** Feature tag `"mdc2"`.
- **Integration/risk/study notes:** Legacy algorithm internal path.

### `sources/security/openssl/test/recipes/03-test_internal_ml_dsa.t`
- **Purpose:** Internal ML-DSA test binary wrapper.
- **Key symbols/config:** Skip if `disabled("ml-dsa")`.
- **Integration/risk/study notes:** PQ signature internals.

### `sources/security/openssl/test/recipes/03-test_internal_ml_kem.t`
- **Purpose:** Internal ML-KEM test wrapper.
- **Key symbols/config:** Skip condition checks `disabled("ml-kem")` but message says EC unsupported.
- **Integration/risk/study notes:** Minor message mismatch; functional gate still correct.

### `sources/security/openssl/test/recipes/03-test_internal_modes.t`
- **Purpose:** Internal block/stream mode primitive test.
- **Key symbols/config:** `simple_test("modes_internal_test")`.
- **Integration/risk/study notes:** Crypto mode engine internals.

### `sources/security/openssl/test/recipes/03-test_internal_namemap.t`
- **Purpose:** Internal algorithm namemap registry test.
- **Key symbols/config:** `simple_test("namemap_internal_test")`.
- **Integration/risk/study notes:** Affects fetch/property matching robustness.

### `sources/security/openssl/test/recipes/03-test_internal_poly1305.t`
- **Purpose:** Internal Poly1305 test.
- **Key symbols/config:** Feature tag `"poly1305"`.
- **Integration/risk/study notes:** MAC primitive internals.

### `sources/security/openssl/test/recipes/03-test_internal_rsa_sp800_56b.t`
- **Purpose:** Internal RSA SP800-56B checks.
- **Key symbols/config:** Skip on Windows shared builds.
- **Integration/risk/study notes:** Compliance-sensitive RSA path.

### `sources/security/openssl/test/recipes/03-test_internal_siphash.t`
- **Purpose:** Internal SipHash test.
- **Key symbols/config:** Feature tag `"siphash"`.
- **Integration/risk/study notes:** Hash primitive internals.

### `sources/security/openssl/test/recipes/03-test_internal_sm2.t`
- **Purpose:** Internal SM2 test.
- **Key symbols/config:** Feature tag `"sm2"`.
- **Integration/risk/study notes:** China algorithm implementation internals.

### `sources/security/openssl/test/recipes/03-test_internal_sm3.t`
- **Purpose:** Internal SM3 test.
- **Key symbols/config:** `simple_test("sm3_internal_test", "sm3")`.
- **Integration/risk/study notes:** Hash primitive internals.

### `sources/security/openssl/test/recipes/03-test_internal_sm4.t`
- **Purpose:** Internal SM4 test.
- **Key symbols/config:** Feature tag `"sm4"`.
- **Integration/risk/study notes:** Block cipher internals.

### `sources/security/openssl/test/recipes/03-test_internal_ssl_cert_table.t`
- **Purpose:** Internal SSL cert table structure test.
- **Key symbols/config:** `simple_test("ssl_cert_table_internal_test")`.
- **Integration/risk/study notes:** TLS cert selection metadata integrity.

### `sources/security/openssl/test/recipes/03-test_internal_x509.t`
- **Purpose:** Internal X.509 routines test.
- **Key symbols/config:** `simple_test("x509_internal_test")`.
- **Integration/risk/study notes:** Certificate parsing/logic internals.

### `sources/security/openssl/test/recipes/03-test_params_api.t`
- **Purpose:** Parameter API tests (`OSSL_PARAM` style).
- **Key symbols/config:** `simple_test("params_api_test")`.
- **Integration/risk/study notes:** Core provider-param interoperability.

### `sources/security/openssl/test/recipes/03-test_property.t`
- **Purpose:** Tests property system and user-defined property behavior.
- **Key symbols/config:** Runs `property_test` and `user_property_test`.
- **Integration/risk/study notes:** Important for fetch/selection semantics.

### `sources/security/openssl/test/recipes/03-test_ui.t`
- **Purpose:** UI subsystem test wrapper.
- **Key symbols/config:** `simple_test("uitest", "ui")`.
- **Integration/risk/study notes:** CLI/password prompting support layer.

### `sources/security/openssl/test/recipes/04-test_asn1_decode.t`
- **Purpose:** ASN.1 decode tests.
- **Key symbols/config:** `simple_test("asn1_decode_test")`.
- **Integration/risk/study notes:** Decoder correctness baseline.

### `sources/security/openssl/test/recipes/04-test_asn1_encode.t`
- **Purpose:** ASN.1 encode tests.
- **Key symbols/config:** `simple_test("asn1_encode_test")`.
- **Integration/risk/study notes:** Encoder stability.

### `sources/security/openssl/test/recipes/04-test_asn1_parse.t`
- **Purpose:** Validates `openssl asn1parse` generation paths via OID/genconf.
- **Key symbols/config:** `OPENSSL_CONF=test_asn1_parse.cnf`; runs 4 app invocations.
- **Integration/risk/study notes:** CLI/config parser interop check.

### `sources/security/openssl/test/recipes/04-test_asn1_stable_parse.t`
- **Purpose:** Confirms malformed entries in “stable” ASN.1 config section are not parsed.
- **Key symbols/config:** Passes custom config path to `asn1_stable_parse_test`.
- **Integration/risk/study notes:** Hardening against malformed config acceptance.

### `sources/security/openssl/test/recipes/04-test_asn1_string_table.t`
- **Purpose:** ASN.1 string table behavior test.
- **Key symbols/config:** `simple_test`.
- **Integration/risk/study notes:** String-type handling correctness.

### `sources/security/openssl/test/recipes/04-test_bio_callback.t`
- **Purpose:** BIO callback test wrapper.
- **Key symbols/config:** `simple_test("bio_callback_test")`.
- **Integration/risk/study notes:** BIO event/callback correctness.

### `sources/security/openssl/test/recipes/04-test_bio_core.t`
- **Purpose:** BIO core test wrapper.
- **Key symbols/config:** `simple_test("bio_core_test")`.
- **Integration/risk/study notes:** I/O abstraction core behaviors.

### `sources/security/openssl/test/recipes/04-test_bio_dgram.t`
- **Purpose:** Datagram BIO tests.
- **Key symbols/config:** `simple_test("bio_dgram_test")`.
- **Integration/risk/study notes:** UDP-style BIO path coverage.

### `sources/security/openssl/test/recipes/04-test_bio_tfo.t`
- **Purpose:** BIO TCP Fast Open behavior tests.
- **Key symbols/config:** skip unless `enable-tfo`; `simple_test("bio_tfo_test")`.
- **Integration/risk/study notes:** Feature-flagged networking behavior.

### `sources/security/openssl/test/recipes/04-test_conf.t`
- **Purpose:** Tests config parser output against golden dumps.
- **Key symbols/config:** `confdump` over mapped inputs; `compare_text` with CRLF normalization; cross-compile skip.
- **Integration/risk/study notes:** Strong parser regression check for variable modes and oversized lines.

### `sources/security/openssl/test/recipes/04-test_encoder_decoder.t`
- **Purpose:** Exercises encoder/decoder stack across default and FIPS contexts; includes EC/FIPS and decoder property query scenarios.
- **Key symbols/config:** `no_fips` gate; key fixtures (`ee-key.pem`, `ca-pss-key.pem`); optional `md5` and `ec` dependent subtests.
- **Integration/risk/study notes:** Integrates provider config, key serialization, and propquery behavior in realistic combinations.

### `sources/security/openssl/test/recipes/04-test_encoder_decoder_legacy.t`
- **Purpose:** Legacy encoder/decoder compatibility test.
- **Key symbols/config:** requires `!disabled("deprecated")`; sets `OPENSSL_MODULES` and `OPENSSL_CONF`.
- **Integration/risk/study notes:** Ensures deprecated paths still function when enabled.

### `sources/security/openssl/test/recipes/04-test_err.t`
- **Purpose:** Generic error subsystem test wrapper.
- **Key symbols/config:** `simple_test("errtest")`.
- **Integration/risk/study notes:** Error API baseline.

### `sources/security/openssl/test/recipes/04-test_hexstring.t`
- **Purpose:** Hex-string parsing/format test.
- **Key symbols/config:** `simple_test("hexstr_test")`.
- **Integration/risk/study notes:** Input validation utility coverage.

### `sources/security/openssl/test/recipes/04-test_membio.t`
- **Purpose:** Memory BIO behavior tests.
- **Key symbols/config:** `simple_test("membio_test")`.
- **Integration/risk/study notes:** In-memory I/O correctness.

### `sources/security/openssl/test/recipes/04-test_nodefltctx.t`
- **Purpose:** Ensures operation with null provider in default libctx (no implicit default algorithms).
- **Key symbols/config:** sets `OPENSSL_CONF=test/null.cnf`; runs `nodefltctxtest`.
- **Integration/risk/study notes:** Important for explicit-context/provider isolation behavior.

### `sources/security/openssl/test/recipes/04-test_param_build.t`
- **Purpose:** Parameter builder API tests.
- **Key symbols/config:** `simple_test("param_build_test")`.
- **Integration/risk/study notes:** Construction-side `OSSL_PARAM` safety.

### `sources/security/openssl/test/recipes/04-test_params.t`
- **Purpose:** General params API tests.
- **Key symbols/config:** `simple_test("params_test")`.
- **Integration/risk/study notes:** Param get/set interoperability.

### `sources/security/openssl/test/recipes/04-test_params_conversion.t`
- **Purpose:** Tests native type conversion using `params_conversion_test`.
- **Key symbols/config:** drives with `native_types.txt`.
- **Integration/risk/study notes:** Type-bridge regression guard.

### `sources/security/openssl/test/recipes/04-test_pem_read_depr.t`
- **Purpose:** Deprecated PEM-reading behavior tests.
- **Key symbols/config:** skipped in `no-deprecated`.
- **Integration/risk/study notes:** Compatibility coverage for legacy readers.

### `sources/security/openssl/test/recipes/04-test_pem_reading.t`
- **Purpose:** Extensive PEM parser acceptance/rejection matrix for cert and DSA key inputs plus mixed-file behavior.
- **Key symbols/config:** expected maps `%cert_expected`/`%dsa_expected`; uses `openssl x509`/`pkey`; includes `pemtest`.
- **Integration/risk/study notes:** High-value parser hardening test; captures boundary conditions (line length, whitespace, comments, padding).

### `sources/security/openssl/test/recipes/04-test_provfetch.t`
- **Purpose:** Provider fetch behavior test wrapper.
- **Key symbols/config:** `simple_test("provfetchtest")`.
- **Integration/risk/study notes:** Fetch selection core behavior.

### `sources/security/openssl/test/recipes/04-test_provider.t`
- **Purpose:** Provider loading/listing tests including explicit test module path.
- **Key symbols/config:** `provider_test`, then `provider_test -loaded`; optional `openssl list -provider p_minimal`.
- **Integration/risk/study notes:** Confirms both C API and CLI provider views.

### `sources/security/openssl/test/recipes/04-test_provider_default_search_path.t`
- **Purpose:** Validates provider default search path behavior without config side-effects.
- **Key symbols/config:** forces `OPENSSL_CONF` to devnull.
- **Integration/risk/study notes:** Prevents accidental provider preload masking issues.

### `sources/security/openssl/test/recipes/04-test_provider_fallback.t`
- **Purpose:** Tests provider fallback logic in clean no-config environment.
- **Key symbols/config:** `OPENSSL_CONF=devnull`.
- **Integration/risk/study notes:** Confirms fallback initialization paths.

### `sources/security/openssl/test/recipes/04-test_provider_pkey.t`
- **Purpose:** Provider-backed pkey operations fallback/selection test.
- **Key symbols/config:** `OPENSSL_CONF=devnull`.
- **Integration/risk/study notes:** Isolates provider resolution from config.

### `sources/security/openssl/test/recipes/04-test_punycode.t`
- **Purpose:** Punycode handling tests.
- **Key symbols/config:** `simple_test("punycode_test")`.
- **Integration/risk/study notes:** IDNA-related utility coverage.

### `sources/security/openssl/test/recipes/04-test_upcalls.t`
- **Purpose:** Upcall interface test wrapper.
- **Key symbols/config:** `simple_test("upcallstest")`.
- **Integration/risk/study notes:** Provider/core callback crossing behavior.

### `sources/security/openssl/test/recipes/05-test_aes_wrap.t`
- **Purpose:** AES key-wrap algorithm test.
- **Key symbols/config:** `simple_test("aeswrap_test", "aeswrap")`.
- **Integration/risk/study notes:** Newer test (2026); validates dedicated wrap primitive path.

### `sources/security/openssl/test/recipes/05-test_bf.t`
- **Purpose:** Blowfish low-level API test.
- **Key symbols/config:** skip if `deprecated-3.0` disabled.
- **Integration/risk/study notes:** Legacy API preservation check.

### `sources/security/openssl/test/recipes/05-test_cast.t`
- **Purpose:** CAST low-level API test.
- **Key symbols/config:** same deprecated gate.
- **Integration/risk/study notes:** Legacy cipher coverage.

### `sources/security/openssl/test/recipes/05-test_cmac.t`
- **Purpose:** CMAC primitive tests.
- **Key symbols/config:** `simple_test("cmactest", "cmac")`.
- **Integration/risk/study notes:** MAC algorithm correctness.

### `sources/security/openssl/test/recipes/05-test_des.t`
- **Purpose:** DES primitive tests.
- **Key symbols/config:** `simple_test("destest", "des")`.
- **Integration/risk/study notes:** Legacy cipher correctness.

### `sources/security/openssl/test/recipes/05-test_hmac.t`
- **Purpose:** HMAC primitive tests.
- **Key symbols/config:** `simple_test("hmactest")`.
- **Integration/risk/study notes:** Core MAC functionality.

### `sources/security/openssl/test/recipes/05-test_idea.t`
- **Purpose:** IDEA cipher tests.
- **Key symbols/config:** `simple_test("ideatest", "idea")`.
- **Integration/risk/study notes:** Optional/legacy cipher path.

### `sources/security/openssl/test/recipes/05-test_pbe.t`
- **Purpose:** PKCS5 PBE behavior test requiring legacy provider.
- **Key symbols/config:** skip if `legacy` disabled; sets `OPENSSL_CONF=default-and-legacy.cnf`.
- **Integration/risk/study notes:** Ensures old PBE flows still available when legacy provider loaded.

### `sources/security/openssl/test/recipes/05-test_rand.t`
- **Purpose:** RAND/DRBG status and CLI output tests, including provider-based deterministic output check.
- **Key symbols/config:** runs `rand_test`, optional FIPS rand config, `drbgtest`, `rand_status_test`; `openssl rand` length checks and `p_ossltest` expected hex output.
- **Integration/risk/study notes:** Mixes app-level and library tests; catches provider routing and output-size parsing regressions.

### `sources/security/openssl/test/recipes/05-test_rc2.t`
- **Purpose:** RC2 tests.
- **Key symbols/config:** `simple_test("rc2test", "rc2")`.
- **Integration/risk/study notes:** Legacy cipher path.

### `sources/security/openssl/test/recipes/05-test_rc4.t`
- **Purpose:** RC4 tests.
- **Key symbols/config:** `simple_test("rc4test", "rc4")`.
- **Integration/risk/study notes:** Legacy stream cipher path.

### `sources/security/openssl/test/recipes/05-test_rc5.t`
- **Purpose:** RC5 tests.
- **Key symbols/config:** `simple_test("rc5test", "rc5")`.
- **Integration/risk/study notes:** Optional/legacy cipher path.

### `sources/security/openssl/test/recipes/06-test_algorithmid.t`
- **Purpose:** Verifies AlgorithmIdentifier/SPKI consistency for cert chains and pubkeys.
- **Key symbols/config:** dynamic cert/key sets based on `ec/dsa/ecx` availability; runs `algorithmid_test -x509` and `-spki`.
- **Integration/risk/study notes:** Validates encoding/algorithm OID linkage across cert and key parsing.

### `sources/security/openssl/test/recipes/06-test_rdcpu_sanity.t`
- **Purpose:** CPU capability sanity test requiring static build support.
- **Key symbols/config:** skip if `disabled("static")`.
- **Integration/risk/study notes:** Platform/build-mode dependent; guards low-level CPU feature probes.

### `sources/security/openssl/test/recipes/07-test_bio_comp.t`
- **Purpose:** Compression BIO tests.
- **Key symbols/config:** requires at least one of `zlib`, `brotli`, `zstd`.
- **Integration/risk/study notes:** Feature matrix-sensitive integration test.

### `sources/security/openssl/test/recipes/10-test_bn.t`
- **Purpose:** Big-number arithmetic vector tests plus default `bntest`.
- **Key symbols/config:** data files `bnexp/bnmod/bnmul/bnshift/bnsum/bngcd`.
- **Integration/risk/study notes:** Arithmetic correctness baseline with fixed vectors.

### `sources/security/openssl/test/recipes/10-test_exp.t`
- **Purpose:** Generic exponentiation tests.
- **Key symbols/config:** `simple_test("exptest")`.
- **Integration/risk/study notes:** Math engine regression coverage.

### `sources/security/openssl/test/recipes/15-test_dh.t`
- **Purpose:** DH algorithm tests.
- **Key symbols/config:** `simple_test("dhtest", "dh")`.
- **Integration/risk/study notes:** Core DH behavior.

### `sources/security/openssl/test/recipes/15-test_dsa.t`
- **Purpose:** DSA algorithm and key conversion tests (dsa/pkey tool paths).
- **Key symbols/config:** DSA feature gate; imports `tconversion.pl`; runs `dsatest`, `dsa_no_digest_size_test`, conversion subtests.
- **Integration/risk/study notes:** Good combined algorithm+CLI conversion regression suite.

### `sources/security/openssl/test/recipes/15-test_dsaparam.t`
- **Purpose:** Validates DSA parameter files (`valid` must pass, `invalid` must fail) and in-place infile==outfile behavior.
- **Key symbols/config:** data glob from recipe data dirs; `openssl pkeyparam -check`; `openssl dsaparam` roundtrip compare.
- **Integration/risk/study notes:** Strong parameter validation corpus coverage.

### `sources/security/openssl/test/recipes/15-test_ec.t`
- **Purpose:** EC/ECX conversions, core `ectest`, and FIPS/non-FIPS key loading behavior checks.
- **Key symbols/config:** `tconversion.pl` heavy use; conditional SM2/ECX subtests; FIPS property-query behavior (`?fips!=yes`).
- **Integration/risk/study notes:** Broad EC integration test across APIs, formats, and provider policies.

### `sources/security/openssl/test/recipes/15-test_ecdsa.t`
- **Purpose:** ECDSA algorithm test wrapper.
- **Key symbols/config:** `simple_test("ecdsatest", "ec")`.
- **Integration/risk/study notes:** Signature primitive sanity.

### `sources/security/openssl/test/recipes/15-test_ecparam.t`
- **Purpose:** Thorough EC parameter loading/checking for valid/noncanonical/invalid sets; conversion stability; FIPS policy behavior.
- **Key symbols/config:** helper subs `checkload`, `checkcompare`, `check_identical`; uses `ecparam` and `pkeyparam`; FIPS subtest checks non-FIPS curves.
- **Integration/risk/study notes:** High-value parameter parser/validator regression net, including no-garble infile/outfile scenarios.

### `sources/security/openssl/test/recipes/15-test_gendh.t`
- **Purpose:** Tests DH key/param generation modes and private-length boundaries.
- **Key symbols/config:** uses `genpkey` with group/fips186 options and `priv_len` edge cases.
- **Integration/risk/study notes:** Validates option-level constraints and safe defaults.

### `sources/security/openssl/test/recipes/15-test_gendhparam.t`
- **Purpose:** Matrix test for DH/DHX param-generation option combinations and expected output fragments.
- **Key symbols/config:** `@testdata` table; `compareline()` checks output content or expected errors.
- **Integration/risk/study notes:** Option-compatibility oracle; helps prevent CLI semantic drift.

### `sources/security/openssl/test/recipes/15-test_gendsa.t`
- **Purpose:** DSA param/key generation CLI test suite including legacy and FIPS-context behavior.
- **Key symbols/config:** many `genpkey/dsaparam/gendsa` paths; FIPS-mode conditional on provider version.
- **Integration/risk/study notes:** Broad behavioral coverage; includes expected fail cases and provider policy shifts over versions.

### `sources/security/openssl/test/recipes/15-test_genec.t`
- **Purpose:** Large EC key/param generation matrix across curves, encodings (`named_curve`/`explicit`), output formats, plus explicit-only curve handling.
- **Key symbols/config:** curve lists built from feature flags (`ec2m`, `sm2`); helper pass/fail wrappers; base-provider serializer check.
- **Integration/risk/study notes:** One of the strongest EC CLI compatibility suites; expensive but catches broad regressions.

### `sources/security/openssl/test/recipes/15-test_genpkey.t`
- **Purpose:** Verifies `openssl genpkey -help` works for enabled algorithms.
- **Key symbols/config:** dynamic alg list by disabled flags.
- **Integration/risk/study notes:** CLI discoverability/option-table smoke test.

### `sources/security/openssl/test/recipes/15-test_genrsa.t`
- **Purpose:** RSA key-generation behavior tests, lower-bound search, exponent validation, encryption/decryption roundtrip, and FIPS restrictions.
- **Key symbols/config:** binary search for minimum accepted key bits; checks bad exponents/unknown propquery; FIPS subtests with provider config.
- **Integration/risk/study notes:** Rich operational test; dynamic minimum-bit search avoids hardcoding platform-dependent constraints.

### `sources/security/openssl/test/recipes/15-test_gensm2.t`
- **Purpose:** Ensures `genpkey -algorithm EC -curve SM2` and `-algorithm SM2` yield correctly encoded SM2 keys.
- **Key symbols/config:** `pipe(genpkey -> asn1parse)` with regex against ASN.1 structure.
- **Integration/risk/study notes:** Encoding compatibility guard for SM2 key generation modes.

### `sources/security/openssl/test/recipes/15-test_lms_codecs.t`
- **Purpose:** LMS public-key codec and verify test vectors across multiple parameter sets.
- **Key symbols/config:** per-alg PEM↔DER↔TEXT comparisons and `pkeyutl -verify -rawin`.
- **Integration/risk/study notes:** PQ hash-based signature codec correctness with deterministic fixture matching.

### `sources/security/openssl/test/recipes/15-test_ml_dsa_codecs.t`
- **Purpose:** Extensive ML-DSA codec, sign/verify, seed-retention policy, text form, DER consistency/mismatch, and AES-wrap roundtrip tests.
- **Key symbols/config:** algs `44/65/87`; formats matrix (`seed-priv`, `priv-only`, etc.); provider params `ml-dsa.retain_seed`, `prefer_seed`, format controls.
- **Integration/risk/study notes:** Very high-value PQC integration suite; validates import consistency checks and policy toggles thoroughly.

### `sources/security/openssl/test/recipes/15-test_ml_kem_codecs.t`
- **Purpose:** Extensive ML-KEM codec, encap/decap deterministic vector checks, seed-retention controls, text forms, and import PCT behavior tests.
- **Key symbols/config:** algs `512/768/1024`; same format matrix; provider params `ml-kem.retain_seed`, `prefer_seed`, `import_pct_type`.
- **Integration/risk/study notes:** Key guard against KEM serialization/decapsulation regressions and import consistency-policy bugs.

### `sources/security/openssl/test/recipes/15-test_mp_rsa.t`
- **Purpose:** Multi-prime RSA generation/check/encrypt/decrypt validation for several `(primes,bits)` combinations via both legacy and EVP paths.
- **Key symbols/config:** `run_mp_tests(evp)`; uses `pkeyutl`/`rsautl` depending on deprecation.
- **Integration/risk/study notes:** Ensures uncommon multiprime RSA path remains functional and interoperable.

### `sources/security/openssl/test/recipes/15-test_out_option.t`
- **Purpose:** Validates CLI `-out` path handling for valid/invalid destinations and null device behavior.
- **Key symbols/config:** directory-path fail checks; random nonexistent-dir path; cross-compile guard for devnull.
- **Integration/risk/study notes:** Hardens file-output error handling; includes cleanup hook.

### `sources/security/openssl/test/recipes/15-test_pkey.t`
- **Purpose:** Tests `openssl pkey` encryption/decryption, in-place file handling, public key extraction, DER conversion, and text output semantics.
- **Key symbols/config:** subtests for AES256, 3DES traditional, Ed25519 pub handling, DER roundtrip, `-text/-noout`.
- **Integration/risk/study notes:** Strong app-level behavior suite for common operator workflows.

### `sources/security/openssl/test/recipes/15-test_rsa.t`
- **Purpose:** RSA core test plus conversion subtests for `pkey` and `rsa` commands, with optional X9.31/PVK coverage.
- **Key symbols/config:** `run_rsa_tests($cmd)` with feature-gated subtests; `tconversion.pl`.
- **Integration/risk/study notes:** Broad RSA CLI compatibility and format conversion regression coverage.

### `sources/security/openssl/test/recipes/15-test_rsaoaep.t`
- **Purpose:** RSA OAEP encrypt/decrypt behavior, digest/mgf mismatch failures, randomness property, and FIPS key-size security-check enforcement.
- **Key symbols/config:** conditional FIPS provider args; compares plaintext and ciphertext files.
- **Integration/risk/study notes:** Security-policy-sensitive test; validates both correctness and expected rejection cases.

### `sources/security/openssl/test/recipes/15-test_rsapss.t`
- **Purpose:** RSA-PSS signing/verification option behavior (`saltlen`, `mgf1_md`, bounds), plus RSA-PSS key generation.
- **Key symbols/config:** many `openssl dgst` sigopt combinations; verifies expected failures and successes.
- **Integration/risk/study notes:** Useful for nuanced PSS policy semantics and CLI option interactions.

### `sources/security/openssl/test/recipes/15-test_rsax931.t`
- **Purpose:** Tests RSA X9.31 padding sign/verify including wrong-digest and wrong-padding negative paths.
- **Key symbols/config:** `pkeyutl` with `pad-mode:x931`; also signs with OAEP then verifies with X9.31 to ensure fail.
- **Integration/risk/study notes:** Confirms strict padding-mode behavior and digest support constraints.

### `sources/security/openssl/test/recipes/15-test_sha.t`
- **Purpose:** SHA algorithm test wrapper.
- **Key symbols/config:** `simple_test("sha_test")`.
- **Integration/risk/study notes:** Digest baseline coverage.

### `sources/security/openssl/test/recipes/20-test_app.t`
- **Purpose:** Basic CLI app invocation behavior with help/version/invalid args.
- **Key symbols/config:** checks `openssl`, `help`, `-help`, `--help`, `-version`, etc.
- **Integration/risk/study notes:** Top-level CLI smoke test.

### `sources/security/openssl/test/recipes/20-test_app_ech.t`
- **Purpose:** Exercises `openssl ech` command for config generation/manipulation and invalid usage handling.
- **Key symbols/config:** requires `ech`, `tls1_3`, `ec`, `ecx`; uses `with({exit_checker => sub { shift == 1 }})` for expected failures.
- **Integration/risk/study notes:** Good command-surface regression suite; includes edge-case argument handling and file aggregation paths.

### `sources/security/openssl/test/recipes/20-test_cli_fips.t`
- **Purpose:** FIPS-mode CLI integration test: algorithm listings and signing/verification behavior with FIPS vs non-FIPS keys for EC/RSA/DSA.
- **Key symbols/config:** requires `fips` + `fips-securitychecks`; helpers `pubfrompriv`, `tsignverify`; toggles `OPENSSL_CONF` between FIPS/default.
- **Integration/risk/study notes:** High-level policy enforcement test; validates property-query escape hatch (`?fips!=yes`) behavior explicitly.

### `sources/security/openssl/test/recipes/20-test_cli_list.t`
- **Purpose:** Verifies `openssl list -skey-managers` output includes multiple secret key managers in default and (if supported) FIPS contexts.
- **Key symbols/config:** FIPS provider version gate `>=3.6.0`; parses `listout.txt`.
- **Integration/risk/study notes:** Tracks newer `skeymgmt` exposure in CLI output.

### `sources/security/openssl/test/recipes/20-test_dgst.t`
- **Purpose:** Very broad `openssl dgst` coverage: signing/verification across key types, mmap failure behavior, provider-based digest output, HMAC key-source variants, XOF handling.
- **Key symbols/config:** helper subs `tsignverify`, `tsignverify_sha512`; many subtests with feature gates (`rsa/dsa/ec/ecx/ml-dsa/module`); checks stderr in no-fallback mmap case.
- **Integration/risk/study notes:** High integration value across CLI, provider, and algorithm layers; especially useful for edge-case option semantics.

### `sources/security/openssl/test/recipes/20-test_dhparam.t`
- **Purpose:** Tests `dhparam` CLI read/generate/format/type behavior (PKCS3 vs X9.42), FIPS restrictions, stdin path, and in-place file safety.
- **Key symbols/config:** helper `checkdhparams`; validates generator/value/bit lengths and recommended private length; many subtests.
- **Integration/risk/study notes:** Comprehensive DH param CLI correctness suite with both legacy and policy-sensitive scenarios.

### `sources/security/openssl/test/recipes/20-test_dhparam_check.t`
- **Purpose:** Corpus-driven validity checks for DH/DHX parameter files via both `dhparam -check` and `pkeyparam -check`; confirms named-group recognition in textual output.
- **Key symbols/config:** `@valid/@invalid` globs; helper `contains()` on captured output.
- **Integration/risk/study notes:** Strong parser/validator regression net for parameter ingestion and group detection.

