# Research: sources/security/openssl/test/context_internal_test.c

Source group: `group-027085-69882edb6045`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/test/clienthellotest.c`
- **Purpose:** Validates ClientHello composition for three cases: session ticket extension inclusion (TLS<=1.2), padding added when needed, and padding omitted when not needed.
- **Important symbols/config:** `TEST_SET_SESSION_TICK_DATA_VER_NEG`, `TEST_ADD_PADDING`, `TEST_PADDING_NOT_NEEDED`; `F5_WORKAROUND_MIN_MSG_LEN/MAX_MSG_LEN`; `SSL_OP_TLSEXT_PADDING`; ALPN filler `alpn_prots`; packet parsing via `PACKET_*`.
- **Dependencies:** `SSL_CTX/SSL/BIO` APIs, internal packet parser (`internal/packet.h`), OpenSSL test macros (`testutil.h`).
- **Integration role:** Regression coverage for handshake extension encoding logic and record sizing behavior across protocol/cipher/group settings.
- **Risks:** Test is size-sensitive (`msglen == 0x200`) and could be brittle if default ClientHello layout changes; TLS feature guards can skip coverage in some builds.
- **Study notes:** Cross-check with ClientHello padding codepath and TLS extension construction internals if this test starts failing after handshake refactors.

### `sources/security/openssl/test/cmactest.c`
- **Purpose:** Exercises deprecated low-level CMAC APIs for correctness, misuse handling, key/cipher reuse, large input handling, and context copy behavior.
- **Important symbols/config:** Static vector table `test[]`; `test_cmac_bad`, `test_cmac_run`, `test_cmac_copy`; `CMAC_Init/Update/Final`; cipher-specific cases (`AES`, optional `DES`, optional `SM4`).
- **Dependencies:** `<openssl/cmac.h>`, `<openssl/evp.h>`, `<openssl/aes.h>`, test harness macros.
- **Integration role:** Ensures legacy CMAC API behavior remains stable for internal/compat users.
- **Risks:** Uses static hex-buffer formatter `pt()` (not thread-safe, fine for single-threaded tests); mutable global test vectors are expanded in-place in `test_cmac_run`.
- **Study notes:** Useful baseline when migrating callers to EVP_MAC/EVP APIs; compare outputs with EVP_MAC CMAC tests.

### `sources/security/openssl/test/cmp_asn_test.c`
- **Purpose:** Unit-tests CMP ASN.1 helper behavior for integer extraction and OCTET STRING copy semantics.
- **Important symbols/config:** `ossl_cmp_asn1_get_int`, `ossl_cmp_asn1_octet_string_set1`; expected overflow sentinel `-2`; fixture handling for source/target aliasing.
- **Dependencies:** CMP test helpers (`helpers/cmp_testlib.h`), ASN.1 core APIs.
- **Integration role:** Guards low-level utility routines used broadly across CMP context/header/message code.
- **Risks:** Relies on specific overflow signaling contract (`-2`), so behavior changes require synchronized test updates.
- **Study notes:** Pair with CMP context tests that use transaction/sender/recipient nonce setters.

### `sources/security/openssl/test/cmp_client_test.c`
- **Purpose:** End-to-end-ish CMP client session tests against a mock server: RR/IR/CR/KUR/P10CR/GENM flows, polling, timeouts, confirmation/error exchanges, PoP modes.
- **Important symbols/config:** `CMP_SES_TEST_FIXTURE`; mock server hooks (`ossl_cmp_mock_srv_*`); `set_simple_trust`; extensive `test_exec_*` variants; status expectations via `OSSL_CMP_PKISTATUS_*`.
- **Dependencies:** CMP client/server APIs, mock server (`cmp_mock_srv.h`), loaded keys/certs/CSR from CLI args, provider/libctx setup.
- **Integration role:** Primary behavioral regression suite for CMP session orchestration and state transitions.
- **Risks:** Strongly status-code-coupled; directly assigns internal field `fixture->cmp_ctx->total_timeout` in one path (tight coupling to internals); many branchy scenarios can hide skipped cases by compile flags.
- **Study notes:** If a session regression appears, map failing test to corresponding `OSSL_CMP_exec_*` implementation and mock server response shaping.

### `sources/security/openssl/test/cmp_ctx_test.c`
- **Purpose:** Broad API contract tests for CMP context setters/getters, reinit semantics, logging/error printing, SAN-extension detection, and callback wiring.
- **Important symbols/config:** Massive macro-generated tests (`DEFINE_SET_GET_BASE_TEST`, `DEFINE_PUSH_BASE_TEST`); `test_CTX_reinit`; log callback tests; conditional blocks for known issue gates.
- **Dependencies:** CMP context internals/public APIs, OpenSSL error queue/logging, optional HTTP callbacks.
- **Integration role:** Acts as a comprehensive contract suite for CMP context state management.
- **Risks:** Macro-heavy test generation is hard to read/debug; some tests intentionally disabled behind `ISSUE_9504_RESOLVED`, indicating known gaps.
- **Study notes:** Start here when changing CMP context ownership/dup semantics (`set0` vs `set1`) to avoid subtle lifetime regressions.

### `sources/security/openssl/test/cmp_hdr_test.c`
- **Purpose:** Tests CMP PKIHeader construction/mutation helpers (pvno, sender/recipient, nonce/time, senderKID, freeText, generalInfo, implicitConfirm, init behavior).
- **Important symbols/config:** `ossl_cmp_hdr_*` APIs, `OSSL_CMP_HDR_get0_*`, `RAND_bytes` seed for nonce material.
- **Dependencies:** CMP header/context APIs plus ASN.1/X509 name helpers.
- **Integration role:** Validates header-level invariants consumed by message creation and verification code.
- **Risks:** Time test depends on `time()/gmtime()/mktime()` conversions and platform quirks (explicit mingw note).
- **Study notes:** Useful companion to `cmp_msg_test.c` when investigating malformed-header failures.

### `sources/security/openssl/test/cmp_msg_test.c`
- **Purpose:** Validates CMP message constructors across body types (IR/CR/KUR/P10CR/RR/GENM/error/poll/certConf/etc.) and basic cert response extraction helpers.
- **Important symbols/config:** `EXECUTE_MSG_CREATION_TEST` macro with ASN.1 encoding validation; `set1_newPkey`; `test_cmp_pkimessage_create` matrix over body types.
- **Dependencies:** CMP message APIs, CSR/cert/key loaders, provider/libctx.
- **Integration role:** Constructor-level regression safety net for CMP message assembly paths.
- **Risks:** Broad success/fail expectations are sensitive to policy changes (e.g., protection requirements); prints error queue in macro, so failures may be noisy but informative.
- **Study notes:** When introducing new PKIBODY behavior, extend `test_cmp_pkimessage_create` expectations first.

### `sources/security/openssl/test/cmp_protect_test.c`
- **Purpose:** Tests CMP protection calculation/application (signature and PBMAC), unprotected-send policy, extraCert insertion, cert-chain build behavior, and X509 store certificate import filtering.
- **Important symbols/config:** `ossl_cmp_calc_protection`, `ossl_cmp_msg_protect`, `verify_signature` helper; cert-chain fixtures (`endentity/root/intermediate`); optional EdDSA and EC blocks.
- **Dependencies:** CMP protect/verify internals, loaded DER messages and PEM cert/key material, X509 chain APIs.
- **Integration role:** Regression coverage for message protection and certificate-chain handling used by CMP client/server.
- **Risks:** Uses real fixture artifacts heavily; failures can stem from fixture drift or algorithm-provider differences; several tests compile out with `OPENSSL_NO_*`.
- **Study notes:** Pair with `cmp_vfy_test.c` to understand protect/verify symmetry and expected failure modes.

### `sources/security/openssl/test/cmp_server_test.c`
- **Purpose:** Exercises CMP server request handling pipeline using a dummy cert-request callback that injects an error, then checks returned ERROR body and encoded error code.
- **Important symbols/config:** `OSSL_CMP_SRV_CTX_init`, `OSSL_CMP_CTX_server_perform`, `process_cert_request` stub raising `dummy_errorCode`.
- **Dependencies:** CMP server/client contexts, loaded request DER, provider/libctx setup.
- **Integration role:** Smoke test for server context initialization and error-path response generation.
- **Risks:** Narrow-path test (single request/error scenario), so positive processing paths depend on other tests/mocks.
- **Study notes:** Good anchor for validating server error mapping from `ERR_raise()` to `errorCode` in PKIStatusInfo.

### `sources/security/openssl/test/cmp_status_test.c`
- **Purpose:** Verifies PKIStatusInfo creation and getters/string mappings/failure-bit checks.
- **Important symbols/config:** `OSSL_CMP_STATUSINFO_new`, `ossl_cmp_pkisi_get_*`, `ossl_cmp_PKIStatus_to_string`, bit loop through `OSSL_CMP_PKIFAILUREINFO_MAX`.
- **Dependencies:** CMP status APIs, ASN.1 UTF8 string handling.
- **Integration role:** Low-level correctness check for status objects used across CMP client/server messaging.
- **Risks:** Depends on exact status string text; wording changes can break tests.
- **Study notes:** Reference for expected failure-info bitmask semantics.

### `sources/security/openssl/test/cmp_vfy_test.c`
- **Purpose:** Comprehensive CMP verification tests: PoP verification, signature/MAC protection validation, sender cert sourcing, expected sender checks, cert-path validation, transaction/nonce checks, and unprotected-message policy callback behavior.
- **Important symbols/config:** `ossl_cmp_msg_check_update`, `OSSL_CMP_validate_cert_path`, `ossl_cmp_verify_popo`; extensive fixtures with trusted/untrusted stores and known DER inputs.
- **Dependencies:** CMP verify code, CRMF internals (`crmf_local.h` for POPO tampering), X509 store/path validation, provider/libctx.
- **Integration role:** Core regression suite for CMP security validation logic.
- **Risks:** Security-critical expectations are strict; many negative tests disabled under `FUZZING_BUILD_MODE_UNSAFE_FOR_PRODUCTION`, reducing coverage in fuzz builds.
- **Study notes:** Start here for any CMP signature/MAC trust-chain regression triage.

### `sources/security/openssl/test/cms-examples.pl`
- **Purpose:** Extracts RFC4134 S/MIME examples and runs CLI-based CMS interoperability checks (reencode, verify, digest, envelope decrypt, encryptedData decrypt, cert extraction).
- **Important symbols/config:** `@test_list` drives per-file actions; extraction parser for `rfc4134.txt`; helper subs `run_*`; `cmp_files` binary compare.
- **Dependencies:** Perl `MIME::Base64`, external `openssl cms` executable, RFC input text in working dir.
- **Integration role:** Historical interoperability harness for documented CMS examples.
- **Risks:** Likely bug: declares `$badttest` but uses `$badtest` everywhere else; global vars mostly undeclared (no `use strict`) increase typo risk. Depends on filesystem layout and legacy paths.
- **Study notes:** If modernizing, add `strict/warnings`, fix typo, and convert to TAP-style harness with explicit exit codes.

### `sources/security/openssl/test/cmsapitest.c`
- **Purpose:** API-level CMS tests for encrypt/decrypt (CBC/GCM for enveloped content), add cert behavior, DER decode paths, EncryptedData behavior, AEAD rejection in EncryptedData, and IV-too-long robustness.
- **Important symbols/config:** `test_encrypt_decrypt`, `test_d2i_CMS_bio_NULL`, `read_all`, `test_CMS_set1_key_mem_leak`, `test_cms_aesgcm_iv_too_long`.
- **Dependencies:** CMS/X509/PEM/BIO APIs, internal CMS structures (`cms_local.h`), CLI-provided cert/key/test files.
- **Integration role:** Regression coverage for public CMS APIs and selected historical bug classes (decode robustness, parameter init failures).
- **Risks:** Includes large embedded DER blob (hard to maintain/review); tests depend on exact CMS error reason (`CMS_R_CIPHER_PARAMETER_INITIALISATION_ERROR`).
- **Study notes:** Good target when changing CMS EnvelopedData/EncryptedData internals or cipher parameter handling.

### `sources/security/openssl/test/conf_include_test.c`
- **Purpose:** Tests OpenSSL config `.include` behavior, module load effects, numeric/env retrieval edge cases, overflow handling, and provider activation via config.
- **Important symbols/config:** `change_path` (chdir to config dir), `test_load_config`, `test_check_null_numbers`, `test_check_overflow`, optional `test_available_providers`.
- **Dependencies:** `CONF`/`NCONF` APIs, module loader, env APIs, provider/libctx APIs, platform-specific `chdir`.
- **Integration role:** Ensures config parser and module/provider integration behaves consistently across platforms.
- **Risks:** Changes process working directory globally; relies on platform env APIs and conditionals; option parsing has intentional fall-through at `OPT_TEST_PROV` (works but easy to misread).
- **Study notes:** If tests become flaky, inspect cwd assumptions and relative include paths first.

### `sources/security/openssl/test/confdump.c`
- **Purpose:** Small utility program that loads an OpenSSL config file and prints each section/key/value pair.
- **Important symbols/config:** `dump_section`, `NCONF_get_section_names`, `NCONF_get_section`.
- **Dependencies:** CONF and stack APIs, error printing.
- **Integration role:** Developer/debug helper, not a full harness test case.
- **Risks:** Minimal argument validation (`argv[1]` assumed present); runtime utility quality is basic.
- **Study notes:** Handy for inspecting resolved config contents during parser/module troubleshooting.

### `sources/security/openssl/test/constant_time_test.c`
- **Purpose:** Validates correctness of constant-time boolean/select/compare helpers across `unsigned`, `size_t`, `uint32_t`, `uint64_t`, signed int, and 8-bit variants.
- **Important symbols/config:** `CONSTTIME_TRUE/FALSE` masks; test vectors near boundaries (`INT_MIN/MAX`, `SIZE_MAX`, `UINT64_MAX`); functions from `internal/constant_time.h`.
- **Dependencies:** Internal constant-time primitives, OpenSSL test macros.
- **Integration role:** Core safety regression suite for constant-time utility semantics used in cryptographic code.
- **Risks:** Functional tests do not measure timing leakage, only logical outputs; still essential but not sufficient for side-channel assurance.
- **Study notes:** Combine with assembly/perf/timing analysis when modifying constant-time primitives.

### `sources/security/openssl/test/context_internal_test.c`
- **Purpose:** Internal library-context tests: swapping default `OSSL_LIB_CTX` and toggling config diagnostics flag.
- **Important symbols/config:** `OSSL_LIB_CTX_set0_default`, `OSSL_LIB_CTX_get0_global_default`, `OSSL_LIB_CTX_set/get_conf_diagnostics`.
- **Dependencies:** Internal cryptlib context APIs and test harness.
- **Integration role:** Guards process/thread default-context behavior relied on by many subsystems.
- **Risks:** Focused scope; doesn’t deeply exercise multithread interactions.
- **Study notes:** Relevant when touching global/default libctx mechanics or config diagnostics propagation.

