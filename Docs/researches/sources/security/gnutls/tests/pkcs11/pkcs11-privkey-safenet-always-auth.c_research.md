# Research: sources/security/gnutls/tests/pkcs11/pkcs11-privkey-safenet-always-auth.c

Source group: `group-026730-452a421e3e2b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnutls/tests/pkcs11/pkcs11-privkey-always-auth.c`
- **Purpose:** Verifies PKCS#11 `CKA_ALWAYS_AUTHENTICATE` behavior through `gnutls_privkey_t`: each sign operation should trigger PIN auth.
- **Important symbols/config:** `pin_called`, `_pin`, `pin_func`, `MOCK_FLAG_ALWAYS_AUTH`, URLs `pkcs11:object=test;type=private` and `pkcs11:object=test`.
- **Dependencies:** GnuTLS PKCS#11 APIs, `pkcs11-mock-ext.h`, dynamic loading via `dlopen/dlsym` to set mock module flags.
- **Integration role:** Regression test for per-operation re-authentication logic in abstract private key signing path.
- **Risks:** `strcpy(pin, _pin)` ignores `pin_max`; test assumes mock exposes `pkcs11_mock_flags`.
- **Study notes:** It first checks object flags (`GNUTLS_PKCS11_OBJ_FLAG_MARK_ALWAYS_AUTH`), then verifies callback invocation on two consecutive `gnutls_privkey_sign_hash` calls.

### `sources/security/gnutls/tests/pkcs11/pkcs11-privkey-export.c`
- **Purpose:** Confirms RSA public parameters from PKCS#11 are consistent whether derived from a private key handle or imported as a public object.
- **Important symbols/config:** `gnutls_pubkey_import_privkey`, `gnutls_pubkey_import_url`, `gnutls_pubkey_export_rsa_raw`, `m1/e1` vs `m2/e2`.
- **Dependencies:** GnuTLS abstract key + PKCS#11 provider (`P11MOCKLIB1` / `libpkcs11mock1`).
- **Integration role:** Guards interoperability of key-export APIs across private/public PKCS#11 object flows.
- **Risks:** Uses `assert` for validation; abrupt exits may hide richer diagnostics in CI.
- **Study notes:** Core invariant is byte-for-byte equality of modulus/exponent across both import paths.

### `sources/security/gnutls/tests/pkcs11/pkcs11-privkey-fork-reinit.c`
- **Purpose:** Tests private key usability after `fork()` when child explicitly calls `gnutls_pkcs11_reinit()`.
- **Important symbols/config:** `HAVE___REGISTER_ATFORK` gate, `gnutls_pkcs11_reinit`, child `gnutls_privkey_sign_hash`.
- **Dependencies:** POSIX `fork/waitpid`; GnuTLS PKCS#11 state management.
- **Integration role:** Validates documented manual recovery path for forked processes.
- **Risks:** No explicit `fork()` error check (`pid == -1`) before parent/child branch.
- **Study notes:** Parent signs pre-fork, child reinitializes PKCS#11 then signs again with inherited `gnutls_privkey_t`.

### `sources/security/gnutls/tests/pkcs11/pkcs11-privkey-fork.c`
- **Purpose:** Validates that a PKCS#11-backed `gnutls_privkey_t` remains usable across `fork()` (without manual reinit).
- **Important symbols/config:** `HAVE___REGISTER_ATFORK`, inherited `key`, child `gnutls_privkey_sign_hash`.
- **Dependencies:** GnuTLS fork handlers + PKCS#11 provider.
- **Integration role:** Regression test for automatic atfork handling in PKCS#11 stack.
- **Risks:** Same missing explicit `pid == -1` handling; relies on platform-specific atfork correctness.
- **Study notes:** Complementary to `...fork-reinit.c`: this one asserts auto behavior; the other asserts manual fallback.

### `sources/security/gnutls/tests/pkcs11/pkcs11-privkey-generate.c`
- **Purpose:** Tests `gnutls_pkcs11_privkey_generate3` and verifies generated object sensitivity flags.
- **Important symbols/config:** `generate_keypair(...)`, `GNUTLS_PKCS11_OBJ_FLAG_MARK_(NOT_)SENSITIVE`, SoftHSM config bootstrap, optional EdDSA branches.
- **Dependencies:** SoftHSM helper (`softhsm.h`), p11-kit `CK_MECHANISM_INFO`, GnuTLS PKCS#11 generation APIs.
- **Integration role:** Ensures generated key metadata matches requested sensitivity policy.
- **Risks:** `system()` calls and fixed PIN; potential logic confusion around `gnutls_pkcs11_token_check_mechanism` branch condition for EdDSA test path.
- **Study notes:** Good reference for end-to-end token setup + key generation + post-generation object-flag inspection.

### `sources/security/gnutls/tests/pkcs11/pkcs11-privkey-pthread.c`
- **Purpose:** Stress-tests concurrent signing (`48` threads) using one PKCS#11-backed `gnutls_privkey_t`.
- **Important symbols/config:** `MAX_THREADS`, `do_thread_stuff`, `start_thread`, pre-thread `fork()` to force PKCS#11 reinit path.
- **Dependencies:** pthreads, GnuTLS abstract signing APIs, PKCS#11 mock provider.
- **Integration role:** Concurrency regression coverage for shared key handles and provider/session handling.
- **Risks:** Shared key object across threads relies on internal locking correctness; test does not assert signature content.
- **Study notes:** Uses join return-value checks to detect per-thread signing failures.

### `sources/security/gnutls/tests/pkcs11/pkcs11-privkey-safenet-always-auth.c`
- **Purpose:** Validates always-auth behavior for Safenet-like modules lacking direct `CKA_ALWAYS_AUTHENTICATE` support.
- **Important symbols/config:** `MOCK_FLAG_SAFENET_ALWAYS_AUTH`, `pin_called`, two-sign call pattern.
- **Dependencies:** PKCS#11 mock extension flags via `dlopen/dlsym`; GnuTLS privkey sign path.
- **Integration role:** Vendor-quirk compatibility regression test.
- **Risks:** Same unchecked `strcpy` into PIN buffer.
- **Study notes:** Mirrors `...always-auth.c` but targets emulated Safenet semantics rather than standard object flag detection.

### `sources/security/gnutls/tests/pkcs11/pkcs11-privkey.c`
- **Purpose:** Ensures `gnutls_certificate_set_x509_key_file2()` can load PKCS#11 key/cert when PIN is passed as parameter.
- **Important symbols/config:** Embedded PEM cert/key fixtures, `mytime()` override, SoftHSM token init + object copy, `gnutls_certificate_set_x509_key_file2(..., PIN, ...)`.
- **Dependencies:** GnuTLS x509 + PKCS#11 APIs, `softhsm.h`, `cert-common`-style inline test materials.
- **Integration role:** End-to-end credential loading path used by higher-level TLS credential setup.
- **Risks:** Uses `system()` and global time hook; disabled on Windows/FIPS due to environment assumptions.
- **Study notes:** Demonstrates migration from in-memory X.509 objects into token objects and then back into credential APIs by URL.

### `sources/security/gnutls/tests/pkcs11/pkcs11-pubkey-import-ecdsa.c`
- **Purpose:** ECDSA-specific entrypoint for generic pubkey-import test logic.
- **Important symbols/config:** Defines `CONFIG_NAME/CONFIG`, includes `pkcs11-pubkey-import.c`, calls `try(0)`, skips on `SOFTHSM_V1`.
- **Dependencies:** Compile-time composition with shared test body.
- **Integration role:** Parameterized variant runner for ECC path.
- **Risks:** Behavior mostly inherited from included C file; local file has minimal independent logic.
- **Study notes:** Pattern shows this test suite’s “include C as template” approach.

### `sources/security/gnutls/tests/pkcs11/pkcs11-pubkey-import-rsa.c`
- **Purpose:** RSA-specific entrypoint for shared pubkey-import test body.
- **Important symbols/config:** `CONFIG_NAME/CONFIG`, includes `pkcs11-pubkey-import.c`, invokes `try(1)`.
- **Dependencies:** Shared implementation file; standard GnuTLS/SoftHSM stack indirectly.
- **Integration role:** Parallel coverage to ECDSA variant.
- **Risks:** Same include-template coupling; mistakes in shared file affect both variants.
- **Study notes:** Useful to compare RSA/ECC behavior under identical workflow.

### `sources/security/gnutls/tests/pkcs11/pkcs11-pubkey-import.c`
- **Purpose:** Tests `gnutls_pubkey_import_privkey` for PKCS#11-backed RSA/ECC keys and verifies sign/verify interoperability.
- **Important symbols/config:** `try(int rsa)`, import fixtures (`server_*` / `server_ecc_*`), `gnutls_privkey_import_pkcs11_url(...pin-value=...)`, verification against both raw cert pubkey and PKCS#11-derived pubkey.
- **Dependencies:** `cert-common.h`, SoftHSM helpers, GnuTLS x509/abstract/pkcs11 APIs.
- **Integration role:** Core shared test logic behind RSA/ECDSA wrappers.
- **Risks:** PIN in URL string; heavy dependence on external SoftHSM binary/module availability.
- **Study notes:** Strong functional check: same signature must verify with two independent pubkey sources.

### `sources/security/gnutls/tests/pkcs11/pkcs11-rsa-pss-privkey-test.c`
- **Purpose:** Verifies PKCS#11 RSA-PSS signing produces signatures that validate via both PKCS#11 and raw pubkey paths.
- **Important symbols/config:** `verify_rsa_pss_presence()`, fixed `sigalgo = GNUTLS_SIGN_RSA_PSS_SHA256`, looped 20 iterations with `gnutls_privkey_sign_data2`.
- **Dependencies:** SoftHSM, `cert-common` RSA-PSS fixtures, mechanism enumeration via `gnutls_pkcs11_token_get_mechanism`.
- **Integration role:** Regression coverage for PSS-specific signing behavior and provider capability gating.
- **Risks:** Mechanism probing uses raw numeric ID (`0xd`) comment-based mapping.
- **Study notes:** Good template for “feature-detect then run deterministic cryptographic interop test.”

### `sources/security/gnutls/tests/pkcs11/pkcs11-token-raw.c`
- **Purpose:** Tests low-level token pointer retrieval (`gnutls_pkcs11_token_get_ptr`) and basic PKCS#11 metadata access.
- **Important symbols/config:** Buffer-size edge cases for `gnutls_pkcs11_token_get_info`, direct calls to `C_GetInfo`/`C_GetTokenInfo`, checks for expected mock versions/fields.
- **Dependencies:** p11-kit `pkcs11.h` structs (`ck_function_list`, `ck_info`, `ck_token_info`), PKCS#11 mock module.
- **Integration role:** Verifies GnuTLS can expose usable raw module handle and slot for advanced callers.
- **Risks:** Assertions encode mock-specific constants; brittle if mock metadata changes.
- **Study notes:** Includes negative-path check (`GNUTLS_E_REQUESTED_DATA_NOT_AVAILABLE`) for invalid token URL.

### `sources/security/gnutls/tests/pkcs11/softhsm.h`
- **Purpose:** Shared helper utilities for locating SoftHSM library/binary and generating per-test SoftHSM config/token storage.
- **Important symbols/config:** `SOFTHSM_URL`, `SOFTHSM_ENV`, `softhsm_lib()`, `softhsm_bin()`, `set_softhsm_conf()`.
- **Dependencies:** Filesystem/process utilities (`access`, `system`, `mkdir`, `setenv`, `remove`).
- **Integration role:** Test infra backbone enabling reproducible token setup across many PKCS#11 tests.
- **Risks:** `system("rm -rf ...")` on constructed path; environment mutation is global and can leak between tests if not isolated.
- **Study notes:** `SOFTHSM_V2` is hard-selected here; v1 path remains for compatibility but is inactive unless macro changes.

### `sources/security/gnutls/tests/pkcs11/tls-neg-pkcs11-key.c`
- **Purpose:** Exercises TLS handshakes using PKCS#11-backed virtual private keys via `gnutls_privkey` APIs over many algorithm/priority scenarios.
- **Important symbols/config:** `test_st tests[]` matrix (TLS1.2/1.3, RSA/ECDSA/EdDSA/RSA-PSS, expected KX/errors), `load_virt_privkey`, `try_with_key`, mechanism checks (`CKM_EDDSA`, `CKM_RSA_PKCS_PSS`).
- **Dependencies:** `eagain-common.h` transport harness macros (`HANDSHAKE`, `HANDSHAKE_EXPECT`), `cert-common.h`, SoftHSM helpers.
- **Integration role:** Broad integration regression for certificate/key compatibility, handshake negotiation, signature algorithm selection.
- **Risks:** Large matrix with many environment assumptions; appears to contain duplicate `static int pin_func(...)` definitions in the shown source (would be compile-breaking if present exactly).
- **Study notes:** Central scenario-driven test in this set; useful for mapping key capability flags to negotiated TLS outcomes.

### `sources/security/gnutls/tests/pkcs11/tls-neg-pkcs11-no-key.c`
- **Purpose:** Confirms handshake downgrades to TLS 1.2 when PKCS#11 key path disables/blocks TLS 1.3 use.
- **Important symbols/config:** Forked client/server over `socketpair`, both set priorities `+VERS-TLS1.3:+VERS-TLS1.2`, explicit post-handshake version assertion (`GNUTLS_TLS1_2`).
- **Dependencies:** `libpkcs11mock2.so` behavior, SoftHSM setup, x509 import/copy to token, standard GnuTLS handshake APIs.
- **Integration role:** Negative negotiation regression validating protocol-version fallback logic with PKCS#11-backed credentials.
- **Risks:** External mock behavior is implicit; test intent depends on provider-specific constraints not visible in-file.
- **Study notes:** Good pattern for in-process client/server negotiation checks with isolated UNIX socket transport.

### `sources/security/gnutls/tests/pkcs11/trust-list-fault.c`
- **Purpose:** ASAN-oriented fault-injection test for cleanup robustness in trust-list PKCS#11 import/remove failure path (issue #1819 context).
- **Important symbols/config:** `P11MOCKLIB5` required env, `P11MOCKLIB5_FAULT=C_GetAttributeValue:70:0`, trust-list APIs `gnutls_x509_trust_list_add_trust_file` and `...remove_trust_file`.
- **Dependencies:** SoftHSM helpers, mock5 fault injector semantics, GnuTLS trust-list/X.509 APIs.
- **Integration role:** Targets memory/resource cleanup on mid-iteration backend failures.
- **Risks:** Highly coupled to exact PKCS#11 call counts; stale comment says “100 times” while `num_certs` is `3`, indicating drift between docs and implementation.
- **Study notes:** Expects specific failure code (`GNUTLS_E_ASN1_TAG_ERROR`) after induced read failure during removal path.

