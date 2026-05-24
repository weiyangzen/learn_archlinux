# Research: sources/security/gnutls/tests/send-data-before-handshake.c

Source group: `group-026703-5210e9566ff9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnutls/tests/resume.c`
- **Purpose:** Exhaustive session resumption test matrix (DB cache + tickets) across TLS 1.2/1.3, auth modes, ALPN/SNI/cipher/EMS/early-start variations.
- **Key symbols/config:** `struct params_res`, `resume_tests[]`, `SESSIONS=3`, ticket modes (`ST_NONE/ST_ALL/ST_TLS13_ONLY`), DB callbacks (`wrap_db_*`), hooks (`hsk_hook_cb`, `ticket_callback`, `post_client_hello_callback`).
- **Dependencies:** GnuTLS core APIs, `cert-common.h`, `utils.h`, `virt-time.h`, POSIX `socketpair/fork`.
- **Integration role:** Regression anchor for resumption semantics, extension behavior, ticket expiry, SNI binding, and FIPS-conditional skips.
- **Risks/study notes:** Large compile-time branching (`TLS13`, `USE_PSK/X509/ANON`) makes behavior profile-dependent; in-memory cache is intentionally simplistic and non-thread-safe.

### `sources/security/gnutls/tests/rfc2253-escape-test.sh`
- **Purpose:** Verifies `certtool --certificate-info` renders RFC2253 escaped DN components correctly.
- **Key symbols/config:** Inline PEM cert; grep target `Issuer: OU=Plus \\+ Comma \\,,O=...`.
- **Dependencies:** `certtool`, optional `VALGRIND`, shell pipeline.
- **Integration role:** CLI output/format regression for DN escaping.
- **Risks/study notes:** Brittle to output wording/order changes; focused on one escape pattern.

### `sources/security/gnutls/tests/rfc7633-missing.c`
- **Purpose:** Confirms missing OCSP stapling on a TLS-feature(5) cert is detected as validation failure.
- **Key symbols/config:** Fixed time `mytime`, handshake hook for `GNUTLS_HANDSHAKE_CERTIFICATE_STATUS`, checks `GNUTLS_CERT_MISSING_OCSP_STATUS`.
- **Dependencies:** GnuTLS TLS stack + cert verification APIs, forked client/server over `socketpair`.
- **Integration role:** Enforces RFC7633 negative path.
- **Risks/study notes:** Accepts `GNUTLS_E_UNSUPPORTED_SIGNATURE_ALGORITHM` shortcut; test cert/key are embedded static fixtures.

### `sources/security/gnutls/tests/rfc7633-ok.c`
- **Purpose:** Positive RFC7633 case: server staples OCSP status and client validation succeeds.
- **Key symbols/config:** `ocsp_resp[]`, `status_func`, `received` via certificate-status hook.
- **Dependencies:** GnuTLS OCSP status callback APIs, `cert-common.h` CA fixtures.
- **Integration role:** Complements `rfc7633-missing.c` by validating success path.
- **Risks/study notes:** TLS1.2-specific certificate-status expectation (TLS1.3 differs in flow).

### `sources/security/gnutls/tests/rng-fork.c`
- **Purpose:** Ensures RNG outputs diverge across parent/child after `fork()`.
- **Key symbols/config:** Loops `GNUTLS_RND_NONCE..GNUTLS_RND_KEY`; child writes `./rng-test`, parent compares.
- **Dependencies:** `gnutls_rnd`, POSIX process/file APIs.
- **Integration role:** Detects fork-safety/entropy-state cloning regressions.
- **Risks/study notes:** Uses filesystem scratch file and fixed path; not Windows.

### `sources/security/gnutls/tests/rng-no-onload.c`
- **Purpose:** Checks `gnutls_global_init()` does not call RNG (avoid early blocking on `getrandom`).
- **Key symbols/config:** Local interposed `gnutls_rnd()` sets `_rnd_called`.
- **Dependencies:** Linux+GCC symbol override behavior.
- **Integration role:** Startup-latency/initialization behavior guard.
- **Risks/study notes:** Platform/linker specific; skipped in FIPS mode.

### `sources/security/gnutls/tests/rng-op-key.c`
- **Purpose:** Runs common RNG stress tests for `GNUTLS_RND_KEY`.
- **Key symbols/config:** `try(GNUTLS_RND_KEY)` from included `rng-op.c`.
- **Dependencies:** `rng-op.c`, `gnutls_rnd`.
- **Integration role:** Thin entrypoint wrapper for per-level coverage.
- **Risks/study notes:** Logic fully delegated to shared helper.

### `sources/security/gnutls/tests/rng-op-nonce.c`
- **Purpose:** Runs common RNG stress tests for `GNUTLS_RND_NONCE`.
- **Key symbols/config:** `try(GNUTLS_RND_NONCE)`.
- **Dependencies:** `rng-op.c`.
- **Integration role:** Per-level test variant.
- **Risks/study notes:** Same caveats as shared helper.

### `sources/security/gnutls/tests/rng-op-random.c`
- **Purpose:** Runs common RNG stress tests for `GNUTLS_RND_RANDOM`.
- **Key symbols/config:** `try(GNUTLS_RND_RANDOM)`.
- **Dependencies:** `rng-op.c`.
- **Integration role:** Per-level test variant.
- **Risks/study notes:** Same caveats as shared helper.

### `sources/security/gnutls/tests/rng-op.c`
- **Purpose:** Shared RNG stress routine: many iterations and large-buffer generation.
- **Key symbols/config:** `try(int rnd)`, 65k+ loop counts, `TMP_SIZE` 65 KiB.
- **Dependencies:** `gnutls_rnd`, `global_init/deinit`.
- **Integration role:** Core stress logic reused by level-specific wrappers.
- **Risks/study notes:** Primarily liveness/error-path coverage, not statistical quality analysis.

### `sources/security/gnutls/tests/rng-pthread.c`
- **Purpose:** Verifies `gnutls_rnd` thread safety and per-thread uniqueness.
- **Key symbols/config:** `MAX_THREADS=48`, `do_thread_stuff`, pairwise `memcmp` uniqueness checks.
- **Dependencies:** pthreads, GnuTLS RNG.
- **Integration role:** Concurrency regression test for RNG backend.
- **Risks/study notes:** Equality check is probabilistic (very low collision chance, still theoretical).

### `sources/security/gnutls/tests/rng-sigint.c`
- **Purpose:** Ensures low-level entropy reads survive frequent signal interruption.
- **Key symbols/config:** Includes `sysrng-linux.c` with `RND_NO_INCLUDES`, `setitimer(SIGALRM)`, loop until `stop_loop`.
- **Dependencies:** Linux/getrandom or compatible path, internal RNG symbols.
- **Integration role:** EINTR robustness test for system entropy path.
- **Risks/study notes:** Tight coupling to internal file/API; platform-guarded heavily.

### `sources/security/gnutls/tests/rsa-encrypt-decrypt.c`
- **Purpose:** Validates RSA public encrypt/private decrypt via abstract key APIs.
- **Key symbols/config:** `hash_data`, `raw_data`, tests `gnutls_pubkey_encrypt_data`, `gnutls_privkey_decrypt_data` and `_data2`.
- **Dependencies:** X.509 import APIs + abstract pub/privkey APIs.
- **Integration role:** Functional correctness check of RSA encryption/decryption wrappers.
- **Risks/study notes:** Uses static test key material and legacy RSA operations.

### `sources/security/gnutls/tests/rsa-illegal-import.c`
- **Purpose:** Confirms malformed/illegal RSA private keys are rejected consistently.
- **Key symbols/config:** expects `GNUTLS_E_PK_INVALID_PRIVKEY` in three import paths.
- **Dependencies:** GnuTLS key import APIs, nettle version gating.
- **Integration role:** Negative validation of key parser strictness.
- **Risks/study notes:** Skipped in FIPS and older nettle; behavior intentionally version-sensitive.

### `sources/security/gnutls/tests/rsa-psk-cb.c`
- **Purpose:** Tests TLS1.2 RSA-PSK handshake using callback-based PSK credentials.
- **Key symbols/config:** `psk_cli_func`, `psk_server_func`, priority `+RSA-PSK`, echo exchange.
- **Dependencies:** GnuTLS PSK + certificate creds, fork/socketpair harness.
- **Integration role:** Callback credential API path regression.
- **Risks/study notes:** TLS1.2-specific; duplicates much structure with `rsa-psk.c`.

### `sources/security/gnutls/tests/rsa-psk.c`
- **Purpose:** Tests TLS1.2 RSA-PSK handshake using static PSK configuration.
- **Key symbols/config:** `gnutls_psk_set_client_credentials(...GNUTLS_PSK_KEY_HEX)`, server callback for key retrieval.
- **Dependencies:** Same forked echo harness as callback variant.
- **Integration role:** Baseline RSA-PSK interoperability path.
- **Risks/study notes:** Legacy ciphersuite coverage only; no TLS1.3 relevance.

### `sources/security/gnutls/tests/rsa-rsa-oaep.c`
- **Purpose:** Tests RSA-OAEP SPKI parameterization and FIPS operation-state behavior.
- **Key symbols/config:** `prepare_key` sets OAEP digest/label via `gnutls_x509_spki_set_rsa_oaep_params`; `encrypt_decrypt_data` checks approved/error states.
- **Dependencies:** Abstract key APIs, FIPS context APIs.
- **Integration role:** Coverage for OAEP constraints (SHA-2 approved, SHA-1 rejected).
- **Risks/study notes:** Also checks failure path doesn’t produce valid decrypted output.

### `sources/security/gnutls/tests/rsa-rsa-pss.c`
- **Purpose:** Verifies RSA-PSS key restrictions, RSA-vs-RSA-PSS behavior, and FIPS approval states.
- **Key symbols/config:** `prepare_keys`, `sign_verify_data`, invalid checks (`inv_sign_check`, `inv_encryption_check`), salt-length scenarios.
- **Dependencies:** SPKI APIs, sign/verify APIs, FIPS context.
- **Integration role:** Deep policy/constraint regression for RSA-PSS semantics.
- **Risks/study notes:** Complex expectations; failures can come from either constraint enforcement or FIPS state transitions.

### `sources/security/gnutls/tests/rsaes-pkcs1-v1_5.c`
- **Purpose:** Minimal end-to-end RSAES-PKCS1-v1_5 encrypt/decrypt sanity.
- **Key symbols/config:** imports PEM private key, derives pubkey, encrypts `"hello"`, decrypts and compares.
- **Dependencies:** `gnutls_pubkey_*`/`gnutls_privkey_*`.
- **Integration role:** Basic regression for legacy RSAES operation.
- **Risks/study notes:** Uses `main` directly (not `doit` harness style), small-scope success test only.

### `sources/security/gnutls/tests/sanity-cpp.cpp`
- **Purpose:** C++ API smoke test (`gnutlsxx`) for handshake and data transfer across TLS profiles.
- **Key symbols/config:** custom in-memory transport (`client_push/pull`, `server_push/pull`), `test_handshake`, cmocka test list.
- **Dependencies:** `gnutlsxx.h`, cmocka, C cert fixtures.
- **Integration role:** ABI/API integration check for C++ bindings.
- **Risks/study notes:** Manual EAGAIN loop logic is subtle; transport buffers are global and single-threaded.

### `sources/security/gnutls/tests/sanity-lib.sh`
- **Purpose:** Ensures `gnutls-cli-debug` does not link unwanted external crypto libs.
- **Key symbols/config:** `ldd` scan rejects `libcrypto|libssl|libgcrypt`.
- **Dependencies:** `ldd`, `libtool`, built `gnutls-cli-debug`.
- **Integration role:** Packaging/linkage hygiene gate.
- **Risks/study notes:** `ldd` output format/platform differences can affect grep robustness.

### `sources/security/gnutls/tests/sec-params.c`
- **Purpose:** Validates `gnutls_pk_bits_to_sec_param` mappings across EC/RSA/DH bit sizes.
- **Key symbols/config:** conditional expectation shifts under `ENABLE_FIPS140` for 1024-bit RSA/DH.
- **Dependencies:** core GnuTLS sec-param API.
- **Integration role:** Policy mapping regression for security level classification.
- **Risks/study notes:** Hardcoded expected mappings require updates if policy baseline changes.

### `sources/security/gnutls/tests/seccomp.c`
- **Purpose:** Defines syscall allowlist and loads seccomp filter for sandboxed test execution.
- **Key symbols/config:** `disable_system_calls`, `ADD_SYSCALL` macro, `SCMP_ACT_TRAP`.
- **Dependencies:** libseccomp (optional), Linux syscall names.
- **Integration role:** Shared helper for tests that verify behavior under strict syscall constraints.
- **Risks/study notes:** Syscall set is libc/kernel dependent; missing allow entries can cause hard-to-debug traps.

### `sources/security/gnutls/tests/send-client-cert.c`
- **Purpose:** Tests whether client cert is sent or suppressed based on server CA list and force flag.
- **Key symbols/config:** CA modes (`CORRECT_CA`, `INCORRECT_CA`, `INCORRECT_CA_FORCE`, `NO_CA`), `GNUTLS_FORCE_CLIENT_CERT`.
- **Dependencies:** in-memory EAGAIN harness, cert fixtures.
- **Integration role:** Client certificate selection policy regression.
- **Risks/study notes:** Subtle behavior depends on trust hints and protocol version mix.

### `sources/security/gnutls/tests/send-data-before-handshake.c`
- **Purpose:** Ensures app-data send during handshake is blocked.
- **Key symbols/config:** handshake hook tries `gnutls_record_send`; expects `GNUTLS_E_UNAVAILABLE_DURING_HANDSHAKE`.
- **Dependencies:** hook APIs, fork/socketpair harness.
- **Integration role:** Guards against plaintext leakage from premature send calls.
- **Risks/study notes:** Callback skips `FINISHED`; test checks API contract, not wire capture.

### `sources/security/gnutls/tests/serv-udp.sh`
- **Purpose:** CLI/server integration test for UDP (DTLS) handshake success and retry.
- **Key symbols/config:** launches `gnutls-serv --udp`, connects with `gnutls-cli --udp` twice.
- **Dependencies:** `scripts/common.sh` helpers (`GETPORT`, `launch_server`, `wait_udp_server`).
- **Integration role:** End-to-end DTLS service smoke test.
- **Risks/study notes:** Timing/port races possible in constrained CI.

### `sources/security/gnutls/tests/server-kx-neg-common.c`
- **Purpose:** Shared engine for server key-exchange negotiation matrix tests.
- **Key symbols/config:** `test_case_st` (credential presence, DH params, cert types, priorities, expected returns/version), `try(test_case_st*)`.
- **Dependencies:** many credential APIs (anon/psk/srp/cert), `cert-common.h`, in-memory transport macros.
- **Integration role:** Reusable harness to validate KX negotiation outcomes under many credential combinations.
- **Risks/study notes:** High combinatorial complexity; compile-time `ENABLE_SRP` and FIPS gates alter coverage.

### `sources/security/gnutls/tests/server-multi-keys.sh`
- **Purpose:** Verifies server key/cert selection among RSA, ECDSA, RSA-PSS identities.
- **Key symbols/config:** multiple `--x509keyfile/--x509certfile` pairs; client `--save-cert` and `cmp` checks expected certificate.
- **Dependencies:** CLI/serv binaries, common shell helpers, fixture certs.
- **Integration role:** End-to-end certificate selection correctness test.
- **Risks/study notes:** Depends on deterministic cert selection by priority/signature prefs.

### `sources/security/gnutls/tests/server-secrets.h`
- **Purpose:** Auto-generated expected TLS1.3 secret vectors for server-side secret callback tests.
- **Key symbols/config:** arrays like `server_normal_*`, `server_small_*`, etc., each with encryption level + read/write secrets.
- **Dependencies:** Consumed by another test (generated from `tls13-early-data.c` workflow).
- **Integration role:** Golden data for deterministic secret-export validation.
- **Risks/study notes:** Must stay in sync with generator and handshake transcript assumptions.

### `sources/security/gnutls/tests/server-sign-md5-rep.c`
- **Purpose:** Ensures server rejects ClientHello advertising MD5-only signatures.
- **Key symbols/config:** raw `tls1_hello[]` bytes, server priority excludes RSA, expects `GNUTLS_E_NO_CIPHER_SUITES` and alert reply.
- **Dependencies:** low-level socket send/recv + GnuTLS handshake.
- **Integration role:** Negative interop/security hardening test for weak signature negotiation.
- **Risks/study notes:** Raw packet fixture is brittle to parser/record-handling changes.

### `sources/security/gnutls/tests/server-weak-keys.sh`
- **Purpose:** Checks client rejects weak trusted server key (512-bit RSA).
- **Key symbols/config:** starts server with weak self-signed key; client expected to fail for TLS1.2 and default priorities.
- **Dependencies:** CLI/serv tools, shell helpers.
- **Integration role:** Enforces minimum key-strength policy despite trust anchor.
- **Risks/study notes:** Behavior tied to policy defaults and `--attime`.

### `sources/security/gnutls/tests/server_ecdsa_key.c`
- **Purpose:** Tests server ECDSA certificate behavior when client disables ECDSA signatures.
- **Key symbols/config:** two `test_cli_serv_expect` scenarios; expects no suite overlap in strict disable case.
- **Dependencies:** helper harness + cert fixtures.
- **Integration role:** Negotiation failure-path regression for signature algorithm filtering.
- **Risks/study notes:** Priority-string accuracy is critical; failures can reflect policy drift.

### `sources/security/gnutls/tests/session-export-funcs.c`
- **Purpose:** Validates session random export and (pre-TLS1.3) master secret export consistency.
- **Key symbols/config:** `gnutls_handshake_set_random`, `gnutls_session_get_random`, `gnutls_session_get_master_secret`.
- **Dependencies:** in-memory EAGAIN harness, cert fixtures.
- **Integration role:** API-level correctness test for session-export functions.
- **Risks/study notes:** TLS1.3 intentionally skips master-secret comparison.

### `sources/security/gnutls/tests/session-rdn-read.c`
- **Purpose:** Ensures client cert callback receives server CA RDN list accurately.
- **Key symbols/config:** `cert_callback(req_ca_rdn, nreqs, ...)`, `find_dn` via `gnutls_x509_crt_get_raw_dn`.
- **Dependencies:** certificate callback API, in-memory handshake helpers.
- **Integration role:** Validates certificate-request metadata plumbing.
- **Risks/study notes:** Assumes expected CA ordering from trust list insertion.

### `sources/security/gnutls/tests/session-tickets-missing.c`
- **Purpose:** Confirms no NewSessionTicket is sent when tickets are disabled/not enabled.
- **Key symbols/config:** hook on `GNUTLS_HANDSHAKE_NEW_SESSION_TICKET`, `sent` flag, `GNUTLS_NO_TICKETS` and PSK-mode mismatch case.
- **Dependencies:** fork/socketpair TLS harness.
- **Integration role:** Ticket suppression behavior regression for TLS1.2/TLS1.3 nuances.
- **Risks/study notes:** TLS1.3 semantics differ (post-handshake tickets); test handles this explicitly.

### `sources/security/gnutls/tests/session-tickets-ok.c`
- **Purpose:** Confirms NewSessionTicket is emitted when server enables ticket support.
- **Key symbols/config:** `gnutls_session_ticket_key_generate`, `gnutls_session_ticket_enable_server`, handshake hook sets `sent`.
- **Dependencies:** fork/socketpair TLS harness.
- **Integration role:** Positive counterpart to ticket-missing test.
- **Risks/study notes:** Uses global `sent`/`child` state; process control errors could mask protocol issues.

### `sources/security/gnutls/tests/set-default-prio.c`
- **Purpose:** Tests `gnutls_set_default_priority` and `_append` behavior, including parse errors and functional effects.
- **Key symbols/config:** overrides `_gnutls_default_priority_string`; `tests[]` includes typo/error-position and version/ETM expectations.
- **Dependencies:** in-memory handshake harness, cert verification APIs.
- **Integration role:** Priority parser/default policy regression coverage.
- **Risks/study notes:** Uses internal symbol `_gnutls_default_priority_string`; tightly coupled to library internals.

### `sources/security/gnutls/tests/set_key.c`
- **Purpose:** Exercises `gnutls_certificate_set_key` (API v2) with explicit names, mismatch failure, and auto-parsed names.
- **Key symbols/config:** `import_key`, `basic`, `failure_mode`, `auto_parse`; verifies stored certs via `gnutls_certificate_get_crt_raw`.
- **Dependencies:** `gnutls_pcert_list_import_x509_raw`, `gnutls_privkey_import_x509_raw`, helper client/server tests.
- **Integration role:** Core credential-store behavior for v2 API.
- **Risks/study notes:** Auto-name behavior can change with parser/IDNA handling.

### `sources/security/gnutls/tests/set_key_utf8.c`
- **Purpose:** Verifies UTF-8/IDNA SNI name handling when selecting certs inserted via `set_key`.
- **Key symbols/config:** tests Unicode hostname, IDNA punycode, and `raw:` disallowed-name failure.
- **Dependencies:** same API path as `set_key.c`; requires `libidn2`.
- **Integration role:** Internationalized name matching regression.
- **Risks/study notes:** Locale/IDNA library behavior impacts outcomes.

### `sources/security/gnutls/tests/set_known_dh_params_anon.c`
- **Purpose:** Tests `gnutls_anon_set_server_known_dh_params` across security levels.
- **Key symbols/config:** tries `LEGACY/NORMAL/HIGH/ULTRA` then `test_cli_serv_anon`.
- **Dependencies:** anon credential APIs, helper harness.
- **Integration role:** DH parameter provisioning coverage for ANON-DH.
- **Risks/study notes:** ANON ciphers are legacy; mainly compatibility regression.

### `sources/security/gnutls/tests/set_known_dh_params_psk.c`
- **Purpose:** Tests `gnutls_psk_set_server_known_dh_params` across security levels.
- **Key symbols/config:** PSK callback + client fixed key; DHE-PSK handshake checks.
- **Dependencies:** PSK APIs + helper harness.
- **Integration role:** DH parameter provisioning coverage for DHE-PSK.
- **Risks/study notes:** Legacy mode emphasis similar to anon variant.

### `sources/security/gnutls/tests/set_known_dh_params_x509.c`
- **Purpose:** Tests `gnutls_certificate_set_known_dh_params` for X.509 DHE-RSA.
- **Key symbols/config:** iterates sec params `LEGACY..ULTRA`, verifies successful `DHE-RSA` handshakes.
- **Dependencies:** cert creds + helper harness.
- **Integration role:** Server-side DH-size policy plumbing for certificate credentials.
- **Risks/study notes:** Only validates successful negotiation, not exact group size on wire.

### `sources/security/gnutls/tests/set_pkcs12_cred.c`
- **Purpose:** Verifies PKCS#12 import helper can load several bundle shapes/passwords.
- **Key symbols/config:** `files[]` list; uses `gnutls_certificate_set_x509_simple_pkcs12_file`.
- **Dependencies:** filesystem test blobs (`PKCS12PATH`), certificate credential APIs.
- **Integration role:** File-format parsing and credential-loading regression.
- **Risks/study notes:** Skipped in FIPS; external data path must be correctly provisioned.

### `sources/security/gnutls/tests/set_x509_key.c`
- **Purpose:** Exercises `gnutls_certificate_set_x509_key` with API v2 indexing and mismatch failure.
- **Key symbols/config:** `import_key`, `compare`, `basic`, `failure_mode`.
- **Dependencies:** x509 list import APIs, helper client/server tests.
- **Integration role:** Legacy x509-object API variant of key/cert insertion behavior.
- **Risks/study notes:** Comparison logic assumes PEM concatenation formatting for multi-cert chains.

### `sources/security/gnutls/tests/set_x509_key_file-late.c`
- **Purpose:** Verifies server can set certificate credentials late (during handshake, before ClientHello processed).
- **Key symbols/config:** hook `handshake_hook_func` on `CLIENT_HELLO PRE`, then `gnutls_credentials_set` dynamically.
- **Dependencies:** `gnutls_certificate_set_x509_key_file2`, temp-file helpers, in-memory transport macros.
- **Integration role:** Dynamic credential assignment timing regression.
- **Risks/study notes:** Relies on hook ordering semantics; race-free only in single-threaded test harness.

### `sources/security/gnutls/tests/set_x509_key_file.c`
- **Purpose:** Tests file-based key loading with `GNUTLS_CERTIFICATE_API_V2` enabled and index growth semantics.
- **Key symbols/config:** `set_cert`, `verify_written_cert`, repeated insertions expecting indices 0..N.
- **Dependencies:** temp-file helpers, certificate retrieval API, helper handshake.
- **Integration role:** Ensures append-style storage behavior in API v2.
- **Risks/study notes:** Temp-file concatenation format assumptions; index expectations are API-contract sensitive.

### `sources/security/gnutls/tests/set_x509_key_file_der.c`
- **Purpose:** Verifies DER file loading path for key+cert.
- **Key symbols/config:** converts PEM fixtures to DER (`write_der`), loads via `GNUTLS_X509_FMT_DER`, compares raw cert bytes.
- **Dependencies:** temp files, PEM decode API.
- **Integration role:** Non-PEM credential-loading regression.
- **Risks/study notes:** Manual file lifecycle; conversion helper must preserve exact DER bytes.

### `sources/security/gnutls/tests/set_x509_key_file_legacy.c`
- **Purpose:** Tests file-based key loading without API v2; expected overwrite behavior (`idx==0` repeatedly).
- **Key symbols/config:** similar to v2 test but no `GNUTLS_CERTIFICATE_API_V2` flag.
- **Dependencies:** same temp-file and helper APIs.
- **Integration role:** Confirms legacy single-slot semantics remain intact.
- **Risks/study notes:** Useful contrast with v2 append model; easy to break during refactors if semantics are unified inadvertently.

