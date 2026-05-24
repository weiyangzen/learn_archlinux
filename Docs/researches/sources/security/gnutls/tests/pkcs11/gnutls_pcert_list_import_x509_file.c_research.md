# Research: sources/security/gnutls/tests/pkcs11/gnutls_pcert_list_import_x509_file.c

Source group: `group-026729-41901a04414c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnutls/tests/pkcs11/distrust-after.c`
- **Purpose:** Verifies that PKCS#11 trust-module attribute `CKA_NSS_SERVER_DISTRUST_AFTER` affects chain validation by key purpose.
- **Key symbols/config:** `test(provider,purpose,succeeds)`, `chain_pem`, `PIN`, `CONFIG=softhsm-distrust-after.config`, uses `GNUTLS_KP_TLS_WWW_SERVER` vs `GNUTLS_KP_EMAIL_PROTECTION`.
- **Dependencies:** GnuTLS PKCS#11/X.509 trust list APIs, `pkcs11/softhsm.h`, env `P11MOCKLIB3`.
- **Integration role:** Regression test for trust override behavior from mock module (`pkcs11-mock3`), including trusted-vs-distrusted purpose-specific outcomes.
- **Risks/study notes:** Relies on `system()` token init and env setup; asserts specific status flag (`GNUTLS_CERT_SIGNER_NOT_FOUND`) for failure mode.

### `sources/security/gnutls/tests/pkcs11/eddsa-ecpoint-encodings.c`
- **Purpose:** Ensures Ed25519 public key import accepts raw/DER BIT STRING/DER OCTET STRING ECPoint encodings and normalizes output.
- **Key symbols/config:** `_gnutls_pubkey_import_ecc_eddsa` (internal), `ECPOINT_RAW_DATA`, `ed25519_params_der`.
- **Dependencies:** `gnutls/abstract.h`, `gnutls_pubkey_export_ecc_raw`, test helpers (`hexprint`, `success`, `fail`).
- **Integration role:** Guards parser compatibility for PKCS#11/ASN.1 key material encodings.
- **Risks/study notes:** Depends on private symbol declaration (ABI-internal test); direct `memcmp` on exported bytes.

### `sources/security/gnutls/tests/pkcs11/gnutls_pcert_list_import_x509_file.c`
- **Purpose:** Tests `gnutls_pcert_list_import_x509_file()` sorting/chain assembly from PKCS#11 URL and plain file input.
- **Key symbols/config:** `load_chain()` writes certs out of order; `comp_cert()` compares against `nc_good2[]`; short-buffer probe expected.
- **Dependencies:** SoftHSM helpers, `../test-chains.h`, GnuTLS pcert API.
- **Integration role:** Validates high-level pcert import behavior consistency across URI/file backends.
- **Risks/study notes:** Hardcoded expected size (`5`); relies on object labels and specific chain fixture ordering.

### `sources/security/gnutls/tests/pkcs11/gnutls_x509_crt_list_import_url.c`
- **Purpose:** Tests `gnutls_x509_crt_list_import_url()` chain sorting and login flag behavior.
- **Key symbols/config:** First call without login expects `GNUTLS_E_REQUESTED_DATA_NOT_AVAILABLE`; second with `GNUTLS_PKCS11_OBJ_FLAG_LOGIN` succeeds.
- **Dependencies:** SoftHSM setup, `nc_good2[]` chain fixtures.
- **Integration role:** Coverage for URL import API and protected-object access semantics.
- **Risks/study notes:** Similar setup to pcert test; failure expectation is tightly coupled to object privacy flags.

### `sources/security/gnutls/tests/pkcs11/list-objects.c`
- **Purpose:** CLI tool to list PKCS#11 objects under a URL, optionally filtering by type.
- **Key symbols/config:** options `-o` (override p11-kit module config), `-t all|privkey`, env `GNUTLS_PIN` triggers login.
- **Dependencies:** GnuTLS PKCS#11 object-list API, p11-kit override API.
- **Integration role:** Utility-style test helper for object enumeration and URL export.
- **Risks/study notes:** `mod` allocated via `strdup` never freed; minimal input validation on URL semantics.

### `sources/security/gnutls/tests/pkcs11/list-tokens.c`
- **Purpose:** CLI tool to enumerate token URLs via internal `_gnutls_pkcs11_token_get_url()` under different initialization paths.
- **Key symbols/config:** options `-m/-a/-t/-s/-d/-p/-v` to exercise manual/auto/trusted loading, key ops, verification side effects.
- **Dependencies:** Internal GnuTLS symbol `_gnutls_pkcs11_token_get_url`, p11-kit overrides, `cert-common.h`.
- **Integration role:** Behavioral probe for token discovery + implicit initialization interactions.
- **Risks/study notes:** Uses private API; test intent includes side-effectful operations (verification/private-key import) before enumeration.

### `sources/security/gnutls/tests/pkcs11/long-label.c`
- **Purpose:** Confirms token initialization works with labels longer than 32 characters.
- **Key symbols/config:** long label string in `gnutls_pkcs11_token_init`, scans URLs for percent-encoded prefix.
- **Dependencies:** SoftHSM, optional `P11MOCKLIB4`.
- **Integration role:** Regression for label-length handling in token init/URL export paths.
- **Risks/study notes:** Match checks only partial encoded label substring; platform-gated out on Windows.

### `sources/security/gnutls/tests/pkcs11/os-locking-ok.c`
- **Purpose:** Validates fallback behavior when module init with `CKF_OS_LOCKING_OK` gets `CKR_CANT_LOCK`.
- **Key symbols/config:** Loads provider and trust list from SoftHSM URL; paired with `pkcs11-mock4`.
- **Dependencies:** SoftHSM, trust list APIs, env `P11MOCKLIB4`.
- **Integration role:** Ensures robust module initialization strategy in GnuTLS.
- **Risks/study notes:** Pass/fail inferred indirectly (trust list operations succeeding), not by explicit init-arg inspection in this file.

### `sources/security/gnutls/tests/pkcs11/pkcs11-cert-import-url-exts.c`
- **Purpose:** Tests trust-module extension override via `GNUTLS_PKCS11_OBJ_FLAG_OVERWRITE_TRUSTMOD_EXT` on cert import.
- **Key symbols/config:** compares normal vs overridden cert objects, checks CA status and key usage.
- **Dependencies:** `P11MOCKLIB1`/`libpkcs11mock1`, fixed time function.
- **Integration role:** High-level API coverage for trust extension overlay.
- **Risks/study notes:** Expects exact keyusage bitmask; correctness depends on mock extension payload.

### `sources/security/gnutls/tests/pkcs11/pkcs11-cert-import-url4-exts.c`
- **Purpose:** Same extension-override validation as above, but through low-level `gnutls_pkcs11_obj_list_import_url4`.
- **Key symbols/config:** `plist` vs `plist2` with/without overwrite flag, then `gnutls_x509_crt_import_pkcs11`.
- **Dependencies:** Same mock trust module path as previous test.
- **Integration role:** Confirms low-level object import path applies trust-module extension rules consistently.
- **Risks/study notes:** Assumes exactly one returned object; tight coupling to mock object set.

### `sources/security/gnutls/tests/pkcs11/pkcs11-chainverify.c`
- **Purpose:** End-to-end chain verification against CA copied into PKCS#11 token across many fixtures.
- **Key symbols/config:** iterates `chains[]`, time override (`then`), purpose `vdata`, expected verify flags/results.
- **Dependencies:** SoftHSM, `../test-chains.h`, trust-list iteration APIs.
- **Integration role:** Core regression suite for PKCS#11-backed trust evaluation semantics.
- **Risks/study notes:** Large stateful loop; behavior sensitive to fixture validity windows and expected status constants.

### `sources/security/gnutls/tests/pkcs11/pkcs11-combo.c`
- **Purpose:** Tests trust list behavior when combining trusted PKCS#11 module CAs with additional in-memory CA.
- **Key symbols/config:** `ca_list[]` with same DN variants, extra CA from `v1_root_check`, issuer extraction + verification.
- **Dependencies:** SoftHSM, trust list APIs, time override.
- **Integration role:** Validates trust source merging and issuer lookup behavior.
- **Risks/study notes:** Uses complex historical cert fixtures; same-DN ambiguity is deliberate and brittle if lookup policy changes.

### `sources/security/gnutls/tests/pkcs11/pkcs11-ec-privkey-test.c`
- **Purpose:** Ensures PKCS#11 ECDSA signing yields properly encoded positive `r,s` integers and verifies across key import paths.
- **Key symbols/config:** `_gnutls_decode_ber_rs_raw`, repeated sign/verify loop (100 iterations), cert+privkey+pubkey object copy.
- **Dependencies:** SoftHSM, ECC cert fixtures from `cert-common.h`.
- **Integration role:** Regression for ECDSA signature DER correctness and PKCS#11 key operability.
- **Risks/study notes:** Checks top-byte sign bit in raw `r,s`; uses internal decode helper.

### `sources/security/gnutls/tests/pkcs11/pkcs11-eddsa-privkey-test.c`
- **Purpose:** Validates PKCS#11 Ed25519/Ed448 signing + verification and mechanism availability detection.
- **Key symbols/config:** `verify_eddsa_presence()` scanning mechanism `0x1057` (CKM_EDDSA), `test()` loop (20 iterations).
- **Dependencies:** SoftHSM, EdDSA cert/key fixtures, PKCS#11 key import/export APIs.
- **Integration role:** Coverage for modern EdDSA private-key flows over PKCS#11.
- **Risks/study notes:** Mechanism constant hardcoded; URI reuse in pubkey import sections appears intentionally broad but not type-distinguishing.

### `sources/security/gnutls/tests/pkcs11/pkcs11-get-exts.c`
- **Purpose:** Tests `gnutls_pkcs11_obj_get_exts()` and parsing of returned extension entries.
- **Key symbols/config:** expects 2 OIDs (`2.5.29.19`, `2.5.29.15`), validates basic constraints + key usage.
- **Dependencies:** mock module 1 with cert-extension objects, x509-ext parsing helpers.
- **Integration role:** API-level validation for extracting trust-module certificate extensions.
- **Risks/study notes:** Order-dependent assertions on extension list.

### `sources/security/gnutls/tests/pkcs11/pkcs11-get-issuer.c`
- **Purpose:** Exercises issuer lookup APIs (`get_issuer`, `get_issuer_by_dn`) over PKCS#11 trust list.
- **Key symbols/config:** selects chain `"verisign.com v1 ok"` from fixture table, tests copy and non-thread-safe modes.
- **Dependencies:** SoftHSM, `test-chains.h`, time override.
- **Integration role:** Validates issuer resolution and repeated-call stability/leak behavior.
- **Risks/study notes:** Depends on fixture name lookup; non-thread-safe mode intentionally reused to catch resource issues.

### `sources/security/gnutls/tests/pkcs11/pkcs11-get-raw-issuer-exts.c`
- **Purpose:** Tests `gnutls_pkcs11_get_raw_issuer()` with trust-module extension override flag.
- **Key symbols/config:** imports cert, fetches raw issuer DER with overwrite flag, re-imports and checks CA/keyusage.
- **Dependencies:** mock trust module 1, fixed time.
- **Integration role:** Low-level raw issuer retrieval path consistency with extension-override semantics.
- **Risks/study notes:** Uses equality check against original cert to ensure override changed output.

### `sources/security/gnutls/tests/pkcs11/pkcs11-import-url-privkey.c`
- **Purpose:** Verifies private-key object listing/import works even when module misbehaves on sensitive attribute reads.
- **Key symbols/config:** `MOCK_FLAG_BROKEN_GET_ATTRIBUTES` toggled via `dlsym(pkcs11_mock_flags)`, `gnutls_pkcs11_obj_list_import_url4(...PRIVKEY)`.
- **Dependencies:** mock module 1 + `dlopen/dlsym`, `pkcs11-mock-ext.h`.
- **Integration role:** Robustness test for tolerant private-key discovery.
- **Risks/study notes:** Non-Windows-only fault injection branch; assumes symbol visibility from module.

### `sources/security/gnutls/tests/pkcs11/pkcs11-import-with-pin.c`
- **Purpose:** Tests PIN acquisition from URI `pin-value` and `pin-source` for protected private key import.
- **Key symbols/config:** four subtests (wrong/right pin-value, wrong/right pin-source), expected `GNUTLS_E_PKCS11_PIN_ERROR`.
- **Dependencies:** SoftHSM, temp-file helpers, signing check for successful imports.
- **Integration role:** Validates credential sourcing behavior of `gnutls_privkey_import_pkcs11_url`.
- **Risks/study notes:** Writes PIN in plaintext temp file; cleanup relies on temp tracking.

### `sources/security/gnutls/tests/pkcs11/pkcs11-is-known.c`
- **Purpose:** Exercises `gnutls_pkcs11_crt_is_known` matching semantics (exact, DN/issuer+serial, key compare, trusted retrieval flags).
- **Key symbols/config:** `ca_list`, `same_dn_cert_str`, `same_issuer_cert_str`, `intermediate_str`, multiple flag combinations.
- **Dependencies:** SoftHSM, trust list APIs, time override.
- **Integration role:** Deep regression for known-cert matching rules and flag implications.
- **Risks/study notes:** Commented-out distrusted-path tests indicate backend variance (p11-kit behavior differences).

### `sources/security/gnutls/tests/pkcs11/pkcs11-mechanisms.c`
- **Purpose:** Checks mechanism enumeration and consistency of `token_get_mechanism` vs `token_check_mechanism`.
- **Key symbols/config:** loops until `GNUTLS_E_REQUESTED_DATA_NOT_AVAILABLE`, negative mechanism probes (`-1`, `-3`) must fail.
- **Dependencies:** `HAVE___REGISTER_ATFORK` gate, mock module 1.
- **Integration role:** Sanity test for PKCS#11 mechanism discovery API correctness.
- **Risks/study notes:** File header comment mentions fork/reinit but code focuses on mechanisms (comment drift).

### `sources/security/gnutls/tests/pkcs11/pkcs11-mock-ext.h`
- **Purpose:** Shared fault/behavior flags for PKCS#11 mock modules.
- **Key symbols/config:** `MOCK_FLAG_BROKEN_GET_ATTRIBUTES`, `MOCK_FLAG_ALWAYS_AUTH`, `MOCK_FLAG_SAFENET_ALWAYS_AUTH`.
- **Dependencies:** Included by mock module and tests.
- **Integration role:** Enables targeted behavior injection without changing core mock logic.
- **Risks/study notes:** Bit assignments are API contract between tests and mock implementation.

### `sources/security/gnutls/tests/pkcs11/pkcs11-mock.c`
- **Purpose:** Full mock PKCS#11 provider implementing broad Cryptoki surface with deterministic objects/mechanisms.
- **Key symbols/config:** global `pkcs11_mock_flags`, fixed object handles/classes, mock cert/pubkey/ext blobs, single-session model.
- **Dependencies:** p11-kit PKCS#11 headers, `pkcs11-mock.h/ext.h`.
- **Integration role:** Primary controllable backend for many PKCS#11 tests (trust exts, private key behavior, always-auth, mechanism queries).
- **Risks/study notes:** Simplified semantics (single slot/session, fixed data) intentionally diverge from real HSM behavior; good for deterministic regression, not fidelity/perf.

### `sources/security/gnutls/tests/pkcs11/pkcs11-mock.h`
- **Purpose:** Constants, typedefs, and function macros backing `pkcs11-mock.c`.
- **Key symbols/config:** object handle IDs, token metadata constants, operation enum `PKCS11_MOCK_CK_OPERATION`, `session_ptr_st`.
- **Dependencies:** `config.h`, p11-kit PKCS#11 headers.
- **Integration role:** Central ABI/config definition for mock module behavior and state tracking.
- **Risks/study notes:** Hardcoded constants heavily shape test expectations (labels, sizes, IDs).

### `sources/security/gnutls/tests/pkcs11/pkcs11-mock2.c`
- **Purpose:** Wrapper module around SoftHSM that hides `CKM_RSA_PKCS_PSS`.
- **Key symbols/config:** intercepts `C_GetFunctionList`, overrides only `C_GetMechanismInfo`.
- **Dependencies:** `dlopen` SoftHSM (`softhsm_lib()`), p11-kit PKCS#11 ABI.
- **Integration role:** Fault-injection module for mechanism filtering scenarios.
- **Risks/study notes:** Constructor exits `77` if SoftHSM unavailable; narrowly scoped override.

### `sources/security/gnutls/tests/pkcs11/pkcs11-mock3.c`
- **Purpose:** Wrapper around SoftHSM injecting `CKA_NSS_SERVER_DISTRUST_AFTER` attribute.
- **Key symbols/config:** `DISTRUST_AFTER "230314000000Z"`, intercepts `C_GetAttributeValue`.
- **Dependencies:** p11-kit/pkcs11x for NSS attribute constant, SoftHSM delegation.
- **Integration role:** Backend for distrust-after purpose-sensitive chain validation tests.
- **Risks/study notes:** Attribute-template shuffling logic is subtle; correctness depends on preserving non-overridden attributes and return codes.

### `sources/security/gnutls/tests/pkcs11/pkcs11-mock4.c`
- **Purpose:** Wrapper that returns `CKR_CANT_LOCK` on first `C_Initialize` when lock flags request OS locking.
- **Key symbols/config:** `LOCK_FLAGS`, `first` static guard, asserts init-arg expectations.
- **Dependencies:** SoftHSM delegation.
- **Integration role:** Fault-injection for init fallback path (`CKF_OS_LOCKING_OK` handling).
- **Risks/study notes:** Assertion-heavy behavior can abort if caller changes init-args contract.

### `sources/security/gnutls/tests/pkcs11/pkcs11-mock5.c`
- **Purpose:** Generic fault-injection wrapper over SoftHSM controlled by `P11MOCKLIB5_FAULT`.
- **Key symbols/config:** rule format `"FUNC:CALL:ERR"`, `MAX_FAULTS`, wrappers for `C_Initialize`, `C_Finalize`, `C_GetAttributeValue`.
- **Dependencies:** SoftHSM delegation, env-driven parser.
- **Integration role:** Extensible negative-path backend for targeted PKCS#11 error simulation.
- **Risks/study notes:** Current limitations are explicit: one rule per function, limited wrapped functions.

### `sources/security/gnutls/tests/pkcs11/pkcs11-obj-get-pk-algorithm.c`
- **Purpose:** Tests `gnutls_pkcs11_obj_get_pk_algorithm` for error handling and valid RSA result on private key object.
- **Key symbols/config:** null-parameter checks, expected `GNUTLS_PK_RSA`, non-zero `bits`.
- **Dependencies:** mock module 1, object import with login and PIN callback.
- **Integration role:** API contract regression for PK algorithm discovery from PKCS#11 objects.
- **Risks/study notes:** Gated by `HAVE___REGISTER_ATFORK`; expects specific mock private key type.

### `sources/security/gnutls/tests/pkcs11/pkcs11-obj-import.c`
- **Purpose:** Validates PKCS#11 certificate object import/export/info queries against SoftHSM-stored cert.
- **Key symbols/config:** `gnutls_pkcs11_obj_export3`, `gnutls_pkcs11_obj_export`, `gnutls_pkcs11_obj_get_info` variants, fixed ID-hex assertion.
- **Dependencies:** SoftHSM + `server_cert` fixture.
- **Integration role:** Broad coverage of object metadata and raw export APIs.
- **Risks/study notes:** Hardcoded expected ID hex ties test to fixture content and token object-id derivation behavior.

### `sources/security/gnutls/tests/pkcs11/pkcs11-obj-raw.c`
- **Purpose:** Tests `gnutls_pkcs11_obj_get_ptr` low-level handle extraction and direct Cryptoki operations with returned handles.
- **Key symbols/config:** retrieves module/session/object/slot, then calls `C_GetInfo`, `C_GetTokenInfo`, `C_SignInit/C_Sign`.
- **Dependencies:** mock module 1, cryptoki structs (`ck_function_list` etc.).
- **Integration role:** Validates bridge from GnuTLS object wrapper to raw PKCS#11 handles.
- **Risks/study notes:** Uses internal-ish low-level handle path; assumes mock object `"test"` exists and supports RSA sign.

### `sources/security/gnutls/tests/pkcs11/pkcs11-pin-func.c`
- **Purpose:** Minimal unit check for `gnutls_pkcs11_set_pin_function`/`gnutls_pkcs11_get_pin_function`.
- **Key symbols/config:** sets callback+userdata, retrieves and asserts identity.
- **Dependencies:** GnuTLS PKCS#11 API only.
- **Integration role:** Sanity guard for PIN callback registration plumbing.
- **Risks/study notes:** No teardown needed; pure in-process API contract test.

