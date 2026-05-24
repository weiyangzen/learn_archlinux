# Research: sources/security/gnutls/tests/common-cert-key-exchange.h

Source group: `group-026694-df94e4afc7f3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnutls/tests/cert-reencoding.sh`
- **Purpose:** Regression test for client-side DER re-encoding/certificate-chain handling during real TLS handshake against `openssl s_server`.
- **Important symbols/config:** `CLI`, `OPENSSL`, `TESTDATE`/`EPOCHTESTDATE`, temp cert/key files, `launch_bare_server`, `GNUTLS --attime`, `-Verify 1 -verify_return_error`.
- **Dependencies:** `scripts/common.sh` (`GETPORT`, server helpers), external `openssl`, `gnutls-cli`.
- **Integration role:** End-to-end interoperability test (GnuTLS client vs OpenSSL server) with fixed-time validation and embedded PEM fixtures.
- **Risks/study notes:** Heavily fixture-driven and date-sensitive; failures may reflect cert-time semantics or OpenSSL behavior changes, not only DER logic.

### `sources/security/gnutls/tests/cert-repro-20170915.h`
- **Purpose:** Stores large repro cert/key PEM blobs for a specific historical certificate bug testcase.
- **Important symbols/config:** `client_cert_repro_pem`, `client_key_repro_pem`, `server_key_repro_pem`, `server_cert_repro_pem`, and `gnutls_datum_t` wrappers (`server_repro_key`, etc.).
- **Dependencies:** Requires `gnutls_datum_t` consumer code in companion tests.
- **Integration role:** Test vector header; no logic, only deterministic inputs.
- **Risks/study notes:** Huge static literals are hard to audit; corruption or formatting edits can silently break downstream tests.

### `sources/security/gnutls/tests/cert-status.c`
- **Purpose:** Verifies behavior of `GNUTLS_CERT_IGNORE`, `GNUTLS_CERT_REQUEST`, `GNUTLS_CERT_REQUIRE` across TLS versions.
- **Important symbols/config:** `start()`, `server(...status, expected)`, priority strings (`TLS1.0`, `TLS1.2`, `TLS1.3`, `NORMAL`), expected errors (`GNUTLS_E_NO_CERTIFICATE_FOUND`, `GNUTLS_E_CERTIFICATE_REQUIRED`).
- **Dependencies:** `utils.h`, `cert-common.h`, process model (`fork`, `socketpair`).
- **Integration role:** Behavioral contract test for certificate-request semantics and version-specific error mapping.
- **Risks/study notes:** Error codes differ by protocol version; this file documents intended compatibility behavior.

### `sources/security/gnutls/tests/cert.c`
- **Purpose:** Fuzz-like corpus test: import/print many DER certs and compare actual import result to expected `.err` code.
- **Important symbols/config:** `CERT_DIR` (`certs-interesting`), `getnextcert()`, `GNUTLS_X509_CRT_FLAG_IGNORE_SANITY`, `gnutls_x509_crt_print`.
- **Dependencies:** filesystem corpus under `srcdir`, `gnutls_load_file`.
- **Integration role:** Protects parser robustness/regression behavior against known malformed/edge certs.
- **Risks/study notes:** Directory iteration portability (`d_type`) and corpus quality determine coverage.

### `sources/security/gnutls/tests/cert_verify_inv_utf8.c`
- **Purpose:** Tests certificate verification and hostname matching with invalid/edge UTF-8 name encodings.
- **Important symbols/config:** `mytime()` fixed timestamp, dual `gnutls_certificate_set_key` registrations, `test_cli_serv_expect`, `test_cli_serv_vf`, `raw:` name handling.
- **Dependencies:** `cert-common.h`, `utils.h`, `libidn2` gate (`HAVE_LIBIDN2`).
- **Integration role:** IDN/UTF-8 validation path regression test.
- **Risks/study notes:** IDN library availability changes skip behavior; hostname normalization rules are subtle and security-sensitive.

### `sources/security/gnutls/tests/certificate_set_x509_crl.c`
- **Purpose:** Regression for historical CRL credential API bug.
- **Important symbols/config:** `gnutls_certificate_set_x509_crl_mem` expected to return `1`; then `gnutls_x509_crl_import` and `gnutls_certificate_set_x509_crl`.
- **Dependencies:** Embedded CRL PEM; core X.509/credentials APIs.
- **Integration role:** Ensures both CRL-loading paths remain functional.
- **Risks/study notes:** Minimal assertions; mainly checks API non-failure and expected count semantics.

### `sources/security/gnutls/tests/certtool-pkcs11.sh`
- **Purpose:** Integration test for PKCS#11 flows: writing CA cert/key to token, verifying certs, generating certs with token objects.
- **Important symbols/config:** `P11TOOL`, `CERTTOOL`, token discovery via `--list-tokens`, functions `write_ca_cert`, `write_ca_privkey`, `generate_cert_with_key`.
- **Dependencies:** SoftHSM setup (`testpkcs11.softhsm`), test cert fixtures, optional valgrind.
- **Integration role:** Exercises command-line tools over PKCS#11 URLs and login/PIN handling.
- **Risks/study notes:** Environment-sensitive (token init, module config, non-Windows); failure logs routed to `verify-pkcs11.debug`.

### `sources/security/gnutls/tests/certuniqueid.c`
- **Purpose:** Verifies issuer/subject unique ID extraction from DER cert and short-buffer semantics.
- **Important symbols/config:** `gnutls_x509_crt_get_issuer_unique_id`, `..._subject_unique_id`, expected `GNUTLS_E_SHORT_MEMORY_BUFFER`, `expectedId`.
- **Dependencies:** Embedded DER blob; X.509 parser.
- **Integration role:** API contract test for rare X.509 unique identifier fields.
- **Risks/study notes:** Uses fixed binary sample; good for regression, limited for broader ASN.1 variation.

### `sources/security/gnutls/tests/cfg-test.sh`
- **Purpose:** Validates `dumpcfg` output for many certtool template files against fixtures.
- **Important symbols/config:** `DUMPCFG`, `TEMPLATES` list, per-template diff with `fixtures/templates/*.exp`.
- **Dependencies:** `scripts/common.sh` for `create_testdir`; template and expected-output trees.
- **Integration role:** Guards parser/normalizer stability of config template interpretation.
- **Risks/study notes:** Golden-output tests are sensitive to formatting-only changes.

### `sources/security/gnutls/tests/chainverify-unsorted.c`
- **Purpose:** Tests trust-list verification with sorted/unsorted/mixed chains and flag behavior.
- **Important symbols/config:** `GNUTLS_VERIFY_ALLOW_UNSORTED_CHAIN`, `GNUTLS_VERIFY_ALLOW_BROKEN`, `GNUTLS_X509_CRT_LIST_FAIL_IF_UNSORTED`, `not_flags`.
- **Dependencies:** Embedded VeriSign chain fixtures, trust-list APIs.
- **Integration role:** Confirms chain sorting policy handling and importer/validator interaction.
- **Risks/study notes:** Uses old real-world cert chains and fixed time; validity/path assumptions are tied to timestamp override.

### `sources/security/gnutls/tests/chainverify.c`
- **Purpose:** Broad chain-verification matrix using `test-chains.h` vectors and expected verification statuses.
- **Important symbols/config:** `mytime()` override, per-chain `verify_flags`, optional `purpose` OID path via `gnutls_x509_trust_list_verify_crt2`.
- **Dependencies:** `test-chains.h`, `utils.h`, X.509 trust-list APIs.
- **Integration role:** Core regression suite comparing `gnutls_x509_crt_list_verify` vs trust-list verification outputs.
- **Risks/study notes:** Large dependency on external vector table correctness; skips certain cases in FIPS mode.

### `sources/security/gnutls/tests/cipher-alignment.c`
- **Purpose:** Ensures cipher backend interactions tolerate/require expected buffer alignments during TLS record crypto.
- **Important symbols/config:** custom `_gnutls_crypto_register_cipher` for `GNUTLS_CIPHER_AES_128_CBC`, `myaes_encrypt/decrypt` alignment checks, TLS client/server echo.
- **Dependencies:** nettle AES/CBC, `eagain-common` style transport via `socketpair`/`fork`.
- **Integration role:** Low-level crypto ABI safety check via real handshake/data flow.
- **Risks/study notes:** Relies on internal registration symbol; brittle if crypto provider plumbing changes.

### `sources/security/gnutls/tests/cipher-listings.sh`
- **Purpose:** Verifies `gnutls-cli --list` ciphersuite listings remain stable for selected legacy protocol profiles.
- **Important symbols/config:** `check()` function, priority strings, compare against `data/listings-*`, FIPS skip.
- **Dependencies:** `gnutls-cli`, `sed`, `diff`, expected listing files.
- **Integration role:** Regression for `gnutls_priority_get_cipher_suite_index`/listing output.
- **Risks/study notes:** Output normalization strips headings and protocol suffixes; still susceptible to legitimate listing evolution.

### `sources/security/gnutls/tests/cipher-neg-common.c`
- **Purpose:** Shared helper to run negotiation test cases and assert negotiated cipher/group/session description.
- **Important symbols/config:** `test_case_st`, `try()`, `HANDSHAKE`, `gnutls_cipher_get`, `gnutls_group_get`, optional `desc` validation.
- **Dependencies:** `cert-common` cert blobs, push/pull buffer helpers (`server_push`, etc.), FIPS mode checks.
- **Integration role:** Reusable core for multiple cipher-negotiation test files.
- **Risks/study notes:** Assumes deterministic negotiation under provided priorities; shared helper bugs affect many tests.

### `sources/security/gnutls/tests/cipher-padding.c`
- **Purpose:** Tests `gnutls_cipher_encrypt3/decrypt3` padding behavior, size computation, overflow handling, and bad-padding rejection.
- **Important symbols/config:** `GNUTLS_CIPHER_PADDING_PKCS7`, `CLAMP`, `SIZE_MAX` overflow check, expected `GNUTLS_E_DECRYPTION_FAILED`.
- **Dependencies:** Symmetric crypto API only; no handshake layer.
- **Integration role:** Direct unit/regression for block-cipher padding API semantics.
- **Risks/study notes:** Uses one algorithm (`AES-128-CBC`); useful baseline but not cross-algorithm coverage.

### `sources/security/gnutls/tests/ciphersuite-name.c`
- **Purpose:** Verifies ciphersuite name reporting via `gnutls_ciphersuite_get` for TLS 1.3 and TLS 1.2.
- **Important symbols/config:** `start(test_name, prio, expected_name)`, expected names like `TLS_AES_256_GCM_SHA384`.
- **Dependencies:** `cert-common.h`, `eagain-common.h`, in-memory client/server handshake.
- **Integration role:** Public API output stability test for negotiated suite names.
- **Risks/study notes:** Priority strings tightly constrain negotiation; failures often indicate naming/selection regressions.

### `sources/security/gnutls/tests/client-fastopen.c`
- **Purpose:** Tests `gnutls_transport_set_fastopen()` behavior in client path for TLS 1.2 and TLS 1.3.
- **Important symbols/config:** `run(name, prio)`, TCP loopback listener, `client(...connect_addr...)` with fastopen transport setup.
- **Dependencies:** POSIX sockets/fork/signals, `cert-common.h`, `gnutls/socket.h`.
- **Integration role:** Transport-layer integration test for TFO-enabled handshake path.
- **Risks/study notes:** Kernel/socket-stack support and timing (`usleep`) can introduce flakiness.

### `sources/security/gnutls/tests/client-secrets.h`
- **Purpose:** Autogenerated golden vectors for TLS 1.3 client traffic secrets across scenarios (normal/small/empty/explicit, multiple epochs).
- **Important symbols/config:** arrays of `struct secret` keyed by encryption level (`EARLY`, `HANDSHAKE`, `APPLICATION`) and send/recv secret blobs.
- **Dependencies:** Consumed by tests validating key-export callbacks or secret-logging correctness.
- **Integration role:** Deterministic expected outputs for sensitive key schedule checks.
- **Risks/study notes:** Must stay in sync with generator/test assumptions; any handshake transcript change invalidates vectors.

### `sources/security/gnutls/tests/client-sign-md5-rep.c`
- **Purpose:** Confirms client rejects server handshake advertising MD5 signature algorithm.
- **Important symbols/config:** hardcoded `tls1_hello` trace, expected client error `GNUTLS_E_UNSUPPORTED_SIGNATURE_ALGORITHM`, explicit alert send.
- **Dependencies:** custom faux server over `socketpair`, `cert-common.h`.
- **Integration role:** Negative security regression for deprecated signature algorithms.
- **Risks/study notes:** Byte-level trace is brittle; parser/protocol updates may require fixture refresh.

### `sources/security/gnutls/tests/client_dsa_key.c`
- **Purpose:** Tests TLS 1.2 client authentication using DSA key when DSA signatures are explicitly enabled.
- **Important symbols/config:** compile gate `ENABLE_DSA`, priorities with `+SIGN-DSA-SHA1`, server verify flag `GNUTLS_VERIFY_ALLOW_SIGN_WITH_SHA1`.
- **Dependencies:** `cert-common.h`, helper `test_cli_serv_cert`.
- **Integration role:** Legacy algorithm interoperability regression.
- **Risks/study notes:** SHA-1/DSA policies vary by build/FIPS/security level; behavior can be policy-gated.

### `sources/security/gnutls/tests/cmocka-common.h`
- **Purpose:** Small adapter header for cmocka-based tests.
- **Important symbols/config:** includes cmocka headers, defines `USE_CMOCKA`, then includes `eagain-common.h`.
- **Dependencies:** `cmocka` availability.
- **Integration role:** Shared compile-time bridge to reuse EAGAIN test harness in cmocka suites.
- **Risks/study notes:** Minimal logic; chiefly a build/plumbing dependency point.

### `sources/security/gnutls/tests/common-cert-key-exchange.c`
- **Purpose:** Shared handshake helpers for testing certificate key-exchange combinations (X.509/rawpk, TLS/DTLS, success/failure paths).
- **Important symbols/config:** `try_with_key_fail`, `try_with_rawpk_key_fail`, `try_with_key_ks`, `dtls_try_with_key_mtu`, global `server_priority`.
- **Dependencies:** `eagain-common.h` transport macros (`HANDSHAKE*`), `common-cert-key-exchange.h`, cert fixtures (`pkcs3`, keys).
- **Integration role:** Core reusable engine behind many key-exchange tests.
- **Risks/study notes:** Complex helper state; mismatch between helper assumptions and caller expectations can mask root cause.

### `sources/security/gnutls/tests/common-cert-key-exchange.h`
- **Purpose:** Macro/API layer to simplify invoking `common-cert-key-exchange.c` helpers.
- **Important symbols/config:** macros `try_x509`, `try_rawpk`, `try_x509_cli`, DTLS variants; flags `USE_CERT`, `ASK_CERT`.
- **Dependencies:** `cert-common.h`, gnutls types, implementation file functions.
- **Integration role:** Standardizes test call patterns and reduces boilerplate.
- **Risks/study notes:** Macro-heavy interface can obscure actual parameter wiring and certificate-type selection.

### `sources/security/gnutls/tests/common-key-tests.h`
- **Purpose:** Shared table of key/cert test vectors across public-key algorithms.
- **Important symbols/config:** `struct _key_tests_st`, `common_key_tests[]` entries for RSA/DSA/ECDSA/RSA-PSS/EdDSA, expected digest/sign algo flags.
- **Dependencies:** `cert-common.h`, `gnutls/abstract.h`, build-time alg gates (e.g., `ENABLE_DSA`).
- **Integration role:** Centralized vector source for key import/signature capability tests.
- **Risks/study notes:** Algorithm-specific expectations (digest/sign flags) are policy-sensitive and may differ in constrained modes.

### `sources/security/gnutls/tests/conv-utf8.c`
- **Purpose:** CMocka unit tests for internal UTF-8↔UCS-2 conversion helpers.
- **Important symbols/config:** internal symbols `_gnutls_utf8_to_ucs2`, `_gnutls_ucs2_to_utf8`; macros `UTF8_MATCH`, `UTF16_MATCH`, fail cases.
- **Dependencies:** `cmocka`, internal conversion functions (non-public API).
- **Integration role:** Validates encoding correctness and rejection of malformed sequences.
- **Risks/study notes:** Tests internal functions directly; API refactors may require symbol exposure adjustments.

### `sources/security/gnutls/tests/crl-basic.c`
- **Purpose:** Validates CRL parsing APIs: signature algorithm/OID, revoked cert count/serial/time, update fields.
- **Important symbols/config:** `crl_list[]` fixtures, `gnutls_x509_crl_get_*` calls, optional DSA fixture under `ENABLE_DSA`.
- **Dependencies:** embedded CRL PEM samples, X.509 CRL API.
- **Integration role:** Baseline CRL reader regression suite.
- **Risks/study notes:** Fixed epoch expectations and hardcoded serial bytes; good for regression, narrow sample diversity.

### `sources/security/gnutls/tests/crl_apis.c`
- **Purpose:** Exercises CRL construction/sign/export/import APIs and compares exported output to golden PEM.
- **Important symbols/config:** `generate_crl(skip_optional)`, `append_crt`, `append_aki`, `sign_crl`, golden blobs `saved_crl*`, fixed `mytime`.
- **Dependencies:** `cert-common.h` CA/cert fixtures, CRL mutation/sign APIs.
- **Integration role:** High-value API contract test for CRL writer path (including minimal/optional fields).
- **Risks/study notes:** Golden-output assertions are strict and format-sensitive; timestamp control is essential for deterministic bytes.

