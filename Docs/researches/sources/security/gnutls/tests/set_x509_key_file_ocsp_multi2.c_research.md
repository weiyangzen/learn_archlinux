# Research: sources/security/gnutls/tests/set_x509_key_file_ocsp_multi2.c

Source group: `group-026704-5750c28e4413`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnutls/tests/set_x509_key_file_ocsp.c`
- **Purpose:** Validates server-side OCSP stapling setup via `gnutls_certificate_set_ocsp_status_request_file()` for a single cert/key set.
- **Key symbols/config:** `mytime()` pins test time; embedded DER `_resp`; `check_response()` checks stapled bytes and `gnutls_ocsp_status_request_is_checked()` behavior; `GNUTLS_CERTIFICATE_SKIP_OCSP_RESPONSE_CHECK`.
- **Dependencies/integration:** Uses `cert-common.h` PEM fixtures and `test_cli_serv()` from `utils.h`; exercises TLS 1.2 and 1.3.
- **Risks/study notes:** Hard-coded expiration expectations (`1511689427`) are brittle; intentionally invalid OCSP is accepted for stapling path tests, with verification-side flags reducing false failures.

### `sources/security/gnutls/tests/set_x509_key_file_ocsp_multi2.c`
- **Purpose:** Tests per-certificate OCSP callback assignment in multi-cert credentials using `gnutls_certificate_set_ocsp_status_request_function2()`.
- **Key symbols/config:** `ocsp_func()` allocates/stuffs response; indexes from `gnutls_certificate_set_x509_key_file2()`; three responses (`ocsp_resp1/2/3`), including ECC cert path; bounds check with index `34`.
- **Dependencies/integration:** `GNUTLS_CERTIFICATE_API_V2` required for indexed cert sets; handshake matrix covers TLS 1.2/1.3 and RSA/ECDSA route selection via priority strings.
- **Risks/study notes:** Callback must allocate with GnuTLS allocator and leaks/failure handling matter; correctness depends on cert-selection logic matching requested name/algorithms.

### `sources/security/gnutls/tests/set_x509_key_mem.c`
- **Purpose:** Verifies key/cert mismatch detection for in-memory load API and skip-check flag behavior.
- **Key symbols/config:** `gnutls_certificate_set_x509_key_mem()` expected `GNUTLS_E_CERTIFICATE_KEY_MISMATCH`; `GNUTLS_CERTIFICATE_SKIP_KEY_CERT_MATCH` bypasses strict pairing checks.
- **Dependencies/integration:** Trust anchor from `ca3_cert`; handshake checks both `localhost` and `localhost6` cert chains in one credentials object.
- **Risks/study notes:** Skipping key-cert match can hide config errors; test ensures runtime handshake still works with multi-chain setup.

### `sources/security/gnutls/tests/set_x509_key_utf8.c`
- **Purpose:** Tests API-v2 certificate set loading with UTF-8/IDNA hostnames and retrieval consistency.
- **Key symbols/config:** `import_key()` uses `gnutls_certificate_set_x509_key()` and validates stored raw certs via `gnutls_certificate_get_crt_raw`; `compare()` decodes PEM to DER for exact check.
- **Dependencies/integration:** Requires `HAVE_LIBIDN2`; uses UTF-8 name (`简体中文.εξτρα.com`) and punycode equivalents in `test_cli_serv`.
- **Risks/study notes:** Name matching semantics are subtle (`raw:` case intentionally rejected); fixed time ensures cert validity deterministic.

### `sources/security/gnutls/tests/set_x509_ocsp_multi_cli.c`
- **Purpose:** Tests client-side OCSP response provisioning (`set_ocsp_status_request_file2`) and server retrieval of client-sent OCSP.
- **Key symbols/config:** `check_cli()`/`check_serv()` assert `GNUTLS_SFLAGS_SERV_REQUESTED_OCSP`; validates primary + intermediate response (`get2(...,1,...)`) in TLS 1.3.
- **Dependencies/integration:** Uses OCSP fixtures from `ocsp-common.h`; `_test_cli_serv()` explicitly toggles OCSP request behavior.
- **Risks/study notes:** Mismatch detection (`GNUTLS_E_OCSP_MISMATCH_WITH_CERTS`) is key; test assumes chain order/indexing for expiration queries.

### `sources/security/gnutls/tests/set_x509_ocsp_multi_invalid.c`
- **Purpose:** Exercises invalid/mismatched OCSP handling across multiple cert indexes and behavior with skip-check flag.
- **Key symbols/config:** First OCSP set expected to fail mismatch, then succeeds after adding `GNUTLS_CERTIFICATE_SKIP_OCSP_RESPONSE_CHECK`; tests out-of-range index returns `GNUTLS_E_REQUESTED_DATA_NOT_AVAILABLE`.
- **Dependencies/integration:** Multi-cert API-v2 creds (RSA+ECC), OCSP files per cert index, TLS 1.2/1.3 handshake validation.
- **Risks/study notes:** Demonstrates policy tradeoff: skip-check allows attachment of otherwise mismatched OCSP data; verification flags tuned to avoid unrelated failures.

### `sources/security/gnutls/tests/set_x509_ocsp_multi_pem.c`
- **Purpose:** Verifies PEM OCSP bundle import for one cert index and stapled delivery, including intermediate response on TLS 1.3.
- **Key symbols/config:** `gnutls_certificate_set_ocsp_status_request_file2(..., GNUTLS_X509_FMT_PEM)` with mismatch-then-correct sequence; expiration checks for multiple response slots.
- **Dependencies/integration:** Depends on `ocsp-common.h` fixtures and API-v2 cert indexing.
- **Risks/study notes:** Bundle content/order correctness is critical; test asserts deterministic expiration timestamp (`1509625639`).

### `sources/security/gnutls/tests/set_x509_ocsp_multi_unknown.c`
- **Purpose:** Tests multi-cert OCSP assignment with “unknown” responses, duplicate replacement behavior, and shared intermediate OCSP.
- **Key symbols/config:** Duplicate set on same index expected to succeed; same OCSP on wrong index expected mismatch; later reset and add sub-CA OCSP to both indexes.
- **Dependencies/integration:** API-v2 indexed certs (`localhost`/`localhost6`), TLS 1.2/1.3 path checks with `check_response`.
- **Risks/study notes:** Duplicate semantics are non-obvious (replacement allowed); index/cert mapping errors can silently test wrong stapling branch.

### `sources/security/gnutls/tests/set_x509_pkcs12_key.c`
- **Purpose:** Tests PKCS#12 certificate/key import from file, including missing-file error and post-import handshake.
- **Key symbols/config:** `gnutls_certificate_set_x509_simple_pkcs12_file()` expected `GNUTLS_E_FILE_ERROR` for nonexistent path; skipped in FIPS mode.
- **Dependencies/integration:** Writes `server_ca3_pkcs12_pem` to temp file; validates imported cert via `gnutls_certificate_get_crt_raw()` + DER comparison.
- **Risks/study notes:** FIPS mode bypass indicates algorithm/container constraints; temp file creation/removal is part of test correctness.

### `sources/security/gnutls/tests/setcredcrash.c`
- **Purpose:** Regression test for historical crash when setting same credential type twice on a session.
- **Key symbols/config:** Calls `gnutls_credentials_set(client, GNUTLS_CRD_ANON, ...)` twice after priority setup.
- **Dependencies/integration:** Minimal anonymous-client session lifecycle test (`init`, set priority, set creds, deinit).
- **Risks/study notes:** No handshake coverage; narrowly guards API state-management robustness.

### `sources/security/gnutls/tests/sign-is-secure.c`
- **Purpose:** Verifies security classification APIs for signature algorithms.
- **Key symbols/config:** Macros `CHECK_SECURE_SIG`, `CHECK_INSECURE_SIG`, `CHECK_INSECURE_FOR_CERTS_SIG`; uses `gnutls_sign_is_secure2()` with/without `GNUTLS_SIGN_FLAG_SECURE_FOR_CERTS`.
- **Dependencies/integration:** Iterates `1..GNUTLS_SIGN_MAX`, skips unknown/disabled entries.
- **Risks/study notes:** Behavior gated by `ALLOW_SHA1`; policy regressions in signature security tables are what this catches.

### `sources/security/gnutls/tests/sign-pk-api.c`
- **Purpose:** Tests mapping API `gnutls_sign_supports_pk_algorithm()`.
- **Key symbols/config:** `ALGO_MATCHES` macro checks expected compatibility for RSA, RSA-PSS algorithms and key types.
- **Dependencies/integration:** Pure API contract test, no key material/handshake.
- **Risks/study notes:** Ensures TLS 1.3-era expectations (RSA keys usable for certain PSS signatures; RSA-PSS keys restricted for plain RSA signatures).

### `sources/security/gnutls/tests/sign-verify-data-newapi.c`
- **Purpose:** Validates `sign_data2`/`verify_data2` flow using abstract key APIs across test key matrix.
- **Key symbols/config:** Uses `common_key_tests`; signs `raw_data`, verifies correct/incorrect data; tests `GNUTLS_VERIFY_DISABLE_CA_SIGN` path (issue #754 mention).
- **Dependencies/integration:** `gnutls_privkey_import_x509_raw`, `gnutls_pubkey_import_x509`, `gnutls_pk_to_sign`.
- **Risks/study notes:** Contains duplicate `gnutls_free(signature.data)` call pattern; potential test bug surface for memory hygiene.

### `sources/security/gnutls/tests/sign-verify-data.c`
- **Purpose:** Older API variant test (`gnutls_privkey_sign_data`) with verification via `verify_data2`.
- **Key symbols/config:** Similar matrix to newapi version but digest+flags-driven signing path.
- **Dependencies/integration:** Relies on `common_key_tests` and abstract pubkey verification path.
- **Risks/study notes:** Same double-free pattern appears; useful to compare old/new sign API behavior parity.

### `sources/security/gnutls/tests/sign-verify-deterministic.c`
- **Purpose:** Validates deterministic ECDSA/DSA signatures (RFC 6979 vectors).
- **Key symbols/config:** Test vectors in `tests[]`; `GNUTLS_PRIVKEY_FLAG_REPRODUCIBLE`; compares exact DER signatures.
- **Dependencies/integration:** Uses abstract privkey/pubkey import and verify APIs.
- **Risks/study notes:** In FIPS mode deterministic signing expected to fail (`GNUTLS_E_INVALID_REQUEST`); this branch is explicit and important.

### `sources/security/gnutls/tests/sign-verify-ed25519-rfc8080.c`
- **Purpose:** Tests Ed25519 sign/verify using RFC 8080-style raw key components.
- **Key symbols/config:** `gnutls_privkey_import_ecc_raw(...ED25519...)`, `gnutls_privkey_verify_params`, verify with `GNUTLS_SIGN_EDDSA_ED25519`.
- **Dependencies/integration:** Exercises both pubkey-from-privkey and direct raw pubkey import paths.
- **Risks/study notes:** Uses fixed test vectors; validates parameter parsing and signature pipeline consistency.

### `sources/security/gnutls/tests/sign-verify-ext.c`
- **Purpose:** Tests `gnutls_privkey_import_ext2()` callback-based private key backend.
- **Key symbols/config:** `key_cb_sign_func` delegates to real key with `GNUTLS_PRIVKEY_SIGN_FLAG_TLS1_RSA`; `GNUTLS_PRIVKEY_IMPORT_AUTO_RELEASE`.
- **Dependencies/integration:** Works against `common_key_tests`; verifies hash/data signatures and legacy raw RSA path.
- **Risks/study notes:** Callback only implements hash-sign op (no sign_data2 discrimination), so behavior may differ for algorithms needing richer metadata.

### `sources/security/gnutls/tests/sign-verify-ext4.c`
- **Purpose:** Tests `gnutls_privkey_import_ext4()` with richer callbacks (`sign_data`, `sign_hash`, `info`).
- **Key symbols/config:** `key_cb_info_func` reports PK algo/bits/supported sig; `key_cb_sign_hash_func` handles `GNUTLS_SIGN_RSA_RAW` specially.
- **Dependencies/integration:** Same matrix-driven verification as ext2, including RSA TLS1 raw legacy path.
- **Risks/study notes:** Callback correctness is crucial; wrong `HAVE_SIGN_ALGO` response can break negotiation/runtime selection silently.

### `sources/security/gnutls/tests/sign-verify-newapi.c`
- **Purpose:** Comprehensive sign/verify regression for new abstract APIs (`sign_hash2`, `sign_data2`).
- **Key symbols/config:** Uses valid/invalid precomputed hash datums (SHA1/SHA256), `GNUTLS_VERIFY_ALLOW_SIGN_WITH_SHA1`, plus `GNUTLS_VERIFY_DISABLE_CA_SIGN`.
- **Dependencies/integration:** Imports x509 key/cert, converts to abstract key objects, verifies algorithm mapping via `gnutls_pk_to_sign`.
- **Risks/study notes:** Skips ED25519 in this file; separate test handles it. Good reference for migration from legacy sign APIs.

### `sources/security/gnutls/tests/sign-verify.c`
- **Purpose:** Legacy counterpart of sign/verify-newapi using `sign_hash`/`sign_data`.
- **Key symbols/config:** Same matrix + negative hash checks; includes raw RSA compatibility path (`GNUTLS_PRIVKEY_SIGN_FLAG_TLS1_RSA`).
- **Dependencies/integration:** Same cert/key loading and abstract verification APIs.
- **Risks/study notes:** Useful baseline when evaluating regressions between legacy and new signing APIs.

### `sources/security/gnutls/tests/simple.c`
- **Purpose:** Sanity test for library version checks and algorithm list/name/id mappings.
- **Key symbols/config:** `gnutls_check_version_numeric`, `gnutls_pk_list`, `gnutls_sign_list`, `gnutls_digest_get_id/get_name`.
- **Dependencies/integration:** Pure API metadata test; no network or cert fixtures.
- **Risks/study notes:** Catches table mismatch/registration bugs early; includes unknown-name negative checks.

### `sources/security/gnutls/tests/sni-hostname.sh`
- **Purpose:** End-to-end CLI/SERV test for SNI hostname enforcement and hostname verification behavior.
- **Key symbols/config:** `--sni-hostname-fatal` on server; client permutations of `--sni-hostname` and `--verify-hostname`; time pin via `--attime`.
- **Dependencies/integration:** Uses sample certs under `doc/credentials/x509`; `common.sh` launcher utilities.
- **Risks/study notes:** Time handling adapts to `time_t` width (`2038` boundary); tests both TLS1.2-only and default priority.

### `sources/security/gnutls/tests/sni-resume.sh`
- **Purpose:** Verifies SNI extension handling across cache-based session resumption.
- **Key symbols/config:** Uses `--resume`, `--noticket`, and log scraping for “client did not include SNI extension”.
- **Dependencies/integration:** `gnutls-serv` + `gnutls-cli`, `common.sh`.
- **Risks/study notes:** Relies on server log text stability; can be fragile if messages change.

### `sources/security/gnutls/tests/spki-abstract.c`
- **Purpose:** Tests SPKI parameter retrieval/set via abstract pubkey/privkey APIs.
- **Key symbols/config:** `gnutls_pubkey_get_spki`, `gnutls_privkey_get_spki`, `gnutls_x509_spki_get_rsa_pss_params`, set to SHA1/salt 64 and re-read.
- **Dependencies/integration:** Uses RSA-PSS fixture cert/key from `cert-common.h`.
- **Risks/study notes:** Confirms partial-read API behavior (NULL digest/salt pointer cases).

### `sources/security/gnutls/tests/spki.c`
- **Purpose:** Tests SPKI handling across x509 cert, privkey, and CSR objects.
- **Key symbols/config:** `*_get_spki` and `*_set_spki`; validates RSA-PSS params and rejection of invalid salt (`GNUTLS_E_PK_INVALID_PUBKEY_PARAMS`).
- **Dependencies/integration:** Generates CSR/key in-test; imports fixture cert/key for other branches.
- **Risks/study notes:** Strong coverage of SPKI propagation and validation constraints.

### `sources/security/gnutls/tests/srp.c`
- **Purpose:** Full SRP/SRP-RSA handshake integration tests across groups and protocol priorities.
- **Key symbols/config:** Writes `tpasswd`/`tpasswd.conf` test DBs; `start()` drives socketpair+fork client/server; expected failure for disallowed group (`test9`).
- **Dependencies/integration:** Requires `ENABLE_SRP`; server loads SRP credentials file and optional cert for SRP-RSA.
- **Risks/study notes:** Heavy integration test with many matrix cases; environment-sensitive (fork/socketpair, file IO).

### `sources/security/gnutls/tests/srpbase64.c`
- **Purpose:** Tests SRP-specific base64 encode/decode helpers.
- **Key symbols/config:** `gnutls_srp_base64_encode2/decode2`; structured positive and negative vectors (`GNUTLS_E_BASE64_DECODING_ERROR`).
- **Dependencies/integration:** Compiled only with `ENABLE_SRP`.
- **Risks/study notes:** Ensures strict decoding behavior (e.g., surrounding spaces rejected in tested case).

### `sources/security/gnutls/tests/ssl2-hello.c`
- **Purpose:** Confirms server can parse SSLv2 ClientHello under default protocol handling path.
- **Key symbols/config:** Sends fixed `ssl2_hello` bytes then TLS alert; server expects `GNUTLS_E_FATAL_ALERT_RECEIVED` with `GNUTLS_A_USER_CANCELED`.
- **Dependencies/integration:** Requires `ENABLE_SSL2` and POSIX `socketpair/fork`.
- **Risks/study notes:** Parsing-path regression test; does not prove successful handshake, only that parser reaches alert processing.

### `sources/security/gnutls/tests/ssl30-cert-key-exchange.c`
- **Purpose:** SSL 3.0 key-exchange/cert behavior matrix via helper routines.
- **Key symbols/config:** `try_x509`/`try_x509_cli` with KX variants (`ANON-DH`, `DHE-RSA`, `RSA`) and client-cert modes (`USE_CERT`, `ASK_CERT`).
- **Dependencies/integration:** `common-cert-key-exchange.h` orchestration; gated by `ENABLE_SSL3`.
- **Risks/study notes:** Legacy-protocol coverage only; useful for historical compatibility branches.

### `sources/security/gnutls/tests/ssl30-cipher-neg.c`
- **Purpose:** SSL 3.0 cipher negotiation tests for server/client precedence and explicit cipher forcing.
- **Key symbols/config:** `tests[]` matrix with AES-128-CBC, 3DES-CBC, ARCFOUR-128; `%SERVER_PRECEDENCE`; `not_on_fips` flags.
- **Dependencies/integration:** Uses shared negotiation harness `cipher-neg-common.c`.
- **Risks/study notes:** ARCFOUR cases intentionally excluded on FIPS; validates priority-string negotiation semantics.

### `sources/security/gnutls/tests/ssl30-server-kx-neg.c`
- **Purpose:** SSL 3.0 server-side KX negotiability test matrix under different credential availability.
- **Key symbols/config:** `tests[]` toggles anon/cert/psk creds, DH params, cert types; expected returns like `GNUTLS_E_NO_CIPHER_SUITES`.
- **Dependencies/integration:** Harness from `server-kx-neg-common.c`; gated by `ENABLE_SSL3`.
- **Risks/study notes:** Good map of prerequisite material per KX method; catches credential-selection regressions.

### `sources/security/gnutls/tests/starttls-ftp.sh`
- **Purpose:** Tests `gnutls-cli --starttls-proto ftp` pre-TLS command flow.
- **Key symbols/config:** Uses `socat` + scripted chat transcript; expects CLI exit code `1` in this harness.
- **Dependencies/integration:** `starttls-common.sh` and `starttls-ftp.txt`.
- **Risks/study notes:** Exit-code expectation is harness-specific (simulated server); brittle if CLI exit semantics change.

### `sources/security/gnutls/tests/starttls-ftp.txt`
- **Purpose:** FTP script transcript for STARTTLS negotiation.
- **Key symbols/config:** Responds to `FEAT`, then `AUTH` with `234 ... TLS Negotiation`.
- **Dependencies/integration:** Consumed by `chat` in `starttls-ftp.sh`.
- **Risks/study notes:** Protocol text must match CLI’s command sequence exactly.

### `sources/security/gnutls/tests/starttls-lmtp.sh`
- **Purpose:** Tests LMTP STARTTLS negotiation path in CLI.
- **Key symbols/config:** CLI invoked with `--starttls-proto lmtp`; expected exit `1`.
- **Dependencies/integration:** Uses transcript `starttls-lmtp.txt` via `socat/chat`.
- **Risks/study notes:** Relies on command ordering (`LHLO` then `STARTTLS`) as modeled in transcript.

### `sources/security/gnutls/tests/starttls-lmtp.txt`
- **Purpose:** LMTP server dialogue script for STARTTLS path.
- **Key symbols/config:** Greeting, `LHLO` capability list including `250-STARTTLS`, then `STARTTLS` response.
- **Dependencies/integration:** Used by `starttls-lmtp.sh`.
- **Risks/study notes:** Any formatting mismatch in multiline replies can break parser expectations.

### `sources/security/gnutls/tests/starttls-nntp.sh`
- **Purpose:** Tests NNTP STARTTLS mode in CLI.
- **Key symbols/config:** `--starttls-proto nntp`; expects failure exit `1` in scripted setup.
- **Dependencies/integration:** Transcript `starttls-nntp.txt`.
- **Risks/study notes:** Simulated protocol only; primarily validates STARTTLS state machine up to TLS switch trigger.

### `sources/security/gnutls/tests/starttls-nntp.txt`
- **Purpose:** NNTP script fixture.
- **Key symbols/config:** Initial `200 ...` greeting and `STARTTLS` -> `382 Begin TLS negotiation now`.
- **Dependencies/integration:** Used by `starttls-nntp.sh`.
- **Risks/study notes:** Sensitive to exact token/line endings.

### `sources/security/gnutls/tests/starttls-pop3.sh`
- **Purpose:** Tests POP3 STARTTLS behavior in CLI.
- **Key symbols/config:** `--starttls-proto pop3`; expects code `1`.
- **Dependencies/integration:** Uses `starttls-pop3.txt`.
- **Risks/study notes:** Harness validates protocol preamble parsing more than successful encrypted session completion.

### `sources/security/gnutls/tests/starttls-pop3.txt`
- **Purpose:** POP3 dialogue fixture.
- **Key symbols/config:** Greeting `+OK ...`, `STLS` -> `+OK Begin TLS negotiation now`.
- **Dependencies/integration:** Consumed by `starttls-pop3.sh`.
- **Risks/study notes:** Short fixture, high dependence on exact POP3 tokenization.

### `sources/security/gnutls/tests/starttls-sieve.sh`
- **Purpose:** Tests ManageSieve STARTTLS negotiation handling.
- **Key symbols/config:** CLI `--starttls-proto sieve`; expected exit `1`.
- **Dependencies/integration:** Uses `starttls-sieve.txt`.
- **Risks/study notes:** Script response includes long capability banner; format issues can cause false failures.

### `sources/security/gnutls/tests/starttls-sieve.txt`
- **Purpose:** Sieve protocol chat fixture with STARTTLS capability/transition.
- **Key symbols/config:** Capabilities block plus `STARTTLS` reply.
- **Dependencies/integration:** Used by `starttls-sieve.sh`.
- **Risks/study notes:** Contains a suspicious fragment (`"VERSION" "1.0"r\n`) worth double-checking for typo-induced fragility.

### `sources/security/gnutls/tests/starttls-smtp.sh`
- **Purpose:** Tests SMTP STARTTLS protocol mode in CLI.
- **Key symbols/config:** `--starttls-proto smtp`; expected exit `1`.
- **Dependencies/integration:** Uses `starttls-smtp.txt`; `socat/chat` harness.
- **Risks/study notes:** Depends on EHLO/STARTTLS exchange matching CLI parser exactly.

### `sources/security/gnutls/tests/starttls-smtp.txt`
- **Purpose:** SMTP dialogue fixture.
- **Key symbols/config:** Greeting + multiline `EHLO` capabilities including `250-STARTTLS`; `STARTTLS` returns `220`.
- **Dependencies/integration:** Consumed by `starttls-smtp.sh`.
- **Risks/study notes:** Combined-line script command structure is compact and easy to break when edited.

### `sources/security/gnutls/tests/starttls-xmpp.sh`
- **Purpose:** Tests XMPP STARTTLS upgrade flow in CLI.
- **Key symbols/config:** `--starttls-proto xmpp`; expected exit `1`.
- **Dependencies/integration:** Uses XML transcript `starttls-xmpp.txt`.
- **Risks/study notes:** XML token fragments and escaping are delicate; slight mismatch can invalidate the flow.

### `sources/security/gnutls/tests/starttls-xmpp.txt`
- **Purpose:** XMPP stream/starttls scripted exchange.
- **Key symbols/config:** Matches `<stream:stream` and `<starttls .../>`, replies with `<proceed .../>`.
- **Dependencies/integration:** Used by `starttls-xmpp.sh`.
- **Risks/study notes:** String matching is partial/pattern-like; robustness depends on chat tool behavior.

### `sources/security/gnutls/tests/starttls.sh`
- **Purpose:** Generic STARTTLS success path against `gnutls-serv`.
- **Key symbols/config:** Launches server with anon ECDH, client uses `--starttls` and TLS1.2-only priority.
- **Dependencies/integration:** Uses `launch_server` from `common.sh`; unlike protocol-specific scripts, this expects success.
- **Risks/study notes:** Baseline control test for STARTTLS option behavior.

### `sources/security/gnutls/tests/status-request-ext.c`
- **Purpose:** Ensures server does **not** send status_request extension when no OCSP status exists.
- **Key symbols/config:** Handshake hook on `GNUTLS_HANDSHAKE_SERVER_HELLO` parses extension list and fails on type `5` (status_request).
- **Dependencies/integration:** Fork/socketpair client-server harness; cert creds only, no OCSP configured.
- **Risks/study notes:** Manual parser macros (`SKIP8/SKIP16`) are sensitive to handshake layout assumptions.

### `sources/security/gnutls/tests/status-request-ok.c`
- **Purpose:** Ensures status_request extension and certificate-status message are sent/received when OCSP callback is configured.
- **Key symbols/config:** `status_func()` returns fixed OCSP DER; client hook on `GNUTLS_HANDSHAKE_CERTIFICATE_STATUS`; flags `sent/received` asserted.
- **Dependencies/integration:** TLS1.2 server/client harness with cert creds and `gnutls_certificate_set_ocsp_status_request_function`.
- **Risks/study notes:** Uses large hard-coded OCSP blob; validates handshake-message presence more than OCSP semantic correctness.

