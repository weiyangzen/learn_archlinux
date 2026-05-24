# Research: sources/security/gnutls/tests/mini-session-verify-function.c

Source group: `group-026700-cc20523ead6f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnutls/tests/mini-session-verify-function.c`
- **Purpose:** Verifies `gnutls_session_set_verify_function()` callbacks run on both client/server, and that callback return codes can abort handshake as expected.
- **Key symbols/config:** `client_callback`, `server_callback`, `client_ret_val`, `server_ret_val`; `HANDSHAKE`/`HANDSHAKE_EXPECT`; priority variants for TLS1.2/TLS1.3/default.
- **Dependencies:** `utils.h`, `eagain-common.h` (in-memory transport + handshake macros), embedded PEM cert/key.
- **Integration role:** Regression test for per-session verify callback behavior and handshake-state introspection (`gnutls_handshake_get_last_in/out`).
- **Risks/study notes:** TLS1.2-specific message-order checks can be brittle if handshake internals change; callback side effects rely on globals.

### `sources/security/gnutls/tests/mini-termination.c`
- **Purpose:** Ensures client treats abrupt transport close as `GNUTLS_E_PREMATURE_TERMINATION`.
- **Key symbols/config:** Parent/child via `fork()`, `socketpair`; server closes FD after handshake without proper TLS close-notify.
- **Dependencies:** POSIX sockets/process APIs, GnuTLS anon + cert credentials, `utils.h`.
- **Integration role:** Robustness test for termination semantics across TLS1.2/TLS1.3/default.
- **Risks/study notes:** Unix-only (`_WIN32` skip); timing/process handling sensitive to platform behavior.

### `sources/security/gnutls/tests/mini-tls-nonblock.c`
- **Purpose:** Validates nonblocking handshake behavior and pull-timeout callback usage, especially with `GNUTLS_NONBLOCK`.
- **Key symbols/config:** `my_pull_timeout` fails if called with nonzero timeout; explicit/non-explicit `GNUTLS_NONBLOCK`; TLS and DTLS runs.
- **Dependencies:** `fcntl(O_NONBLOCK)`, POSIX process/socket, GnuTLS transport override callbacks.
- **Integration role:** Guards handshake I/O scheduling semantics in nonblocking mode.
- **Risks/study notes:** Assumes specific timeout-callback contract (`ms==0` only here); datagram vs stream paths both exercised.

### `sources/security/gnutls/tests/mini-x509-2.c`
- **Purpose:** Tests `gnutls_certificate_set_x509_key()` path with imported cert chain/private key objects, plus peer verification APIs.
- **Key symbols/config:** `gnutls_x509_crt_list_import2`, `gnutls_x509_privkey_import`, `gnutls_certificate_get_ours`, `gnutls_certificate_verify_peers`.
- **Dependencies:** `gnutls/x509.h`, eagain transport harness, embedded CA/server/client cert material.
- **Integration role:** Covers object-based credential loading and certificate/purpose/hostname validation outcomes.
- **Risks/study notes:** Heavy use of static test cert fixtures; checks assume chain length `>=2`.

### `sources/security/gnutls/tests/mini-x509-callbacks-intr.c`
- **Purpose:** Verifies X.509 verify callbacks and post-client-hello callback behavior when callback returns `GNUTLS_E_AGAIN`.
- **Key symbols/config:** `gnutls_certificate_set_verify_function`, `gnutls_handshake_set_post_client_hello_function`.
- **Dependencies:** eagain mini-handshake harness; embedded cert/key; `utils.h`.
- **Integration role:** Regression coverage for interruptible callback handling during handshake.
- **Risks/study notes:** Uses global flags for pass/fail; TLS1.2 message-position assertions only.

### `sources/security/gnutls/tests/mini-x509-callbacks.c`
- **Purpose:** Broader callback test: verify callbacks, post-client-hello access to ALPN, and TLS1.2 handshake message ordering.
- **Key symbols/config:** `append_alpn`, `verify_alpn`, `gnutls_handshake_set_hook_function`, `msg_order[]`.
- **Dependencies:** eagain harness, GnuTLS ALPN + hook APIs.
- **Integration role:** Validates callback visibility into negotiated ALPN and handshake bookkeeping.
- **Risks/study notes:** `handshake_callback` uses static index; ordering checks intentionally skipped for TLS1.3.

### `sources/security/gnutls/tests/mini-x509-cas.c`
- **Purpose:** Ensures very large CA name lists (potentially spanning records) are tolerated in client-auth request flow.
- **Key symbols/config:** Server loads trust store via `gnutls_certificate_set_x509_trust_file`; optional `CAFILE` env override.
- **Dependencies:** `cert-common.h`, `eagain-common.h`, filesystem CA bundle.
- **Integration role:** Stress/regression test for certificate-request CA list handling in handshake parsing.
- **Risks/study notes:** External file dependency (`certs/ca-certs.pem`) can make failures environment-sensitive.

### `sources/security/gnutls/tests/mini-x509-ipaddr.c`
- **Purpose:** Tests IP-address-based certificate verification (`GNUTLS_DT_IP_ADDRESS`) and compatibility API behavior.
- **Key symbols/config:** `gnutls_certificate_verify_peers`, `gnutls_certificate_verify_peers3`, `GNUTLS_VERIFY_DO_NOT_ALLOW_IP_MATCHES`.
- **Dependencies:** `cert-common.h` fixtures with IP SAN, frozen time via `gnutls_global_set_time_function`.
- **Integration role:** Confirms correct SAN IP matching and flag-controlled legacy behavior.
- **Risks/study notes:** Raw binary IP datum usage (`\x7f\x00\x00\x01`) is easy to misuse in future edits.

### `sources/security/gnutls/tests/mini-x509.c`
- **Purpose:** Core mini X.509 handshake/verification regression test across protocol versions.
- **Key symbols/config:** checks for OCSP request flags (`GNUTLS_SFLAGS_CLI_REQUESTED_OCSP`), peer verify APIs (`*_peers`, `*_peers2`, `*_peers3`), EMS negotiation in TLS1.2.
- **Dependencies:** `cert-common.h`, eagain harness, deterministic time function.
- **Integration role:** Baseline confidence test for cert chain validation, hostname checks, and negotiated security properties.
- **Risks/study notes:** Hardcoded activation/expiration timestamps tie test to fixture certs.

### `sources/security/gnutls/tests/missingissuer.c`
- **Purpose:** Tests trust-list verification when missing issuers are supplied dynamically via custom callback.
- **Key symbols/config:** `gnutls_x509_trust_list_set_getissuer_function`, `getissuer_callback`, chain table from `test-chains-issuer.h`.
- **Dependencies:** `gnutls/x509.h`, trust-list API, deterministic time.
- **Integration role:** Exercises alternate issuer discovery path during path building.
- **Risks/study notes:** Callback invocation count/order assumed by fixture `insert[]`; debug-heavy diagnostics aid triage.

### `sources/security/gnutls/tests/missingissuer_aia.c`
- **Purpose:** Similar to `missingissuer.c`, but models AIA-based issuer retrieval flow.
- **Key symbols/config:** `gnutls_x509_crt_get_authority_info_access(...GNUTLS_IA_CAISSUERS_URI...)`, callback appends fetched issuer fixture.
- **Dependencies:** `test-chains-issuer-aia.h`, trust-list APIs.
- **Integration role:** Regression coverage for AIA-driven missing-issuer supplementation.
- **Risks/study notes:** “Download” is mocked by static PEM insert; still validates AIA URI extraction + callback contract.

### `sources/security/gnutls/tests/mpi.c`
- **Purpose:** Unit test for internal MPI helpers (`_gnutls_mpi_*`) used by cryptographic internals.
- **Key symbols/config:** `_gnutls_mpi_init_multi`, `_gnutls_mpi_addm`, `_gnutls_mpi_cmp_ui`.
- **Dependencies:** Internal headers (`../lib/gnutls_int.h`, `mpi.h`), not public API.
- **Integration role:** Low-level arithmetic sanity check to catch backend/math regressions.
- **Risks/study notes:** Internal API coupling; behavior may vary with backend implementation details.

### `sources/security/gnutls/tests/multi-alerts.c`
- **Purpose:** Confirms server aborts handshake under many warning alerts (DoS-resilience behavior).
- **Key symbols/config:** Raw crafted `tls_hello` + repeated `tls_alert`; loop guard `loops > 64`.
- **Dependencies:** POSIX socketpair/fork, `cert-common.h`.
- **Integration role:** Negative/fuzz-style robustness test for alert-handling asymmetry.
- **Risks/study notes:** FIPS mode skipped due to fixture/extension mismatch; wire bytes are brittle by design.

### `sources/security/gnutls/tests/naked-alerts.c`
- **Purpose:** Verifies warning alerts without any ClientHello fail with expected error (`GNUTLS_E_UNEXPECTED_PACKET`).
- **Key symbols/config:** Repeated raw alert injection, handshake loop with warning-alert tolerance.
- **Dependencies:** POSIX socketpair/fork, certificate setup.
- **Integration role:** Input-validation hardening test at handshake start.
- **Risks/study notes:** Exact error code expectation may need updates if parser policy changes.

### `sources/security/gnutls/tests/name-constraints-ip.c`
- **Purpose:** cmocka suite for IP name-constraints generation, parsing, checking, and merge semantics (IPv4/IPv6).
- **Key symbols/config:** `gnutls_x509_cidr_to_rfc5280`, `gnutls_x509_name_constraints_add_*`, `_gnutls_x509_name_constraints_merge` (private symbol), many intersection scenarios.
- **Dependencies:** `cmocka`, private header `../lib/x509/ip.h`, GnuTLS name-constraints APIs.
- **Integration role:** Deep semantic coverage of RFC5280-style IP constraints logic.
- **Risks/study notes:** Uses private internals and many edge-case expectations; valuable for regression localization.

### `sources/security/gnutls/tests/name-constraints-merge.c`
- **Purpose:** Focused test matrix for merging permitted/excluded name constraints across DNS/email types.
- **Key symbols/config:** `_gnutls_x509_name_constraints_merge`, multiple suites (including regression for issue-like case `#1814` comments).
- **Dependencies:** private x509 internals (`x509_int.h`), public constraints-check API.
- **Integration role:** Validates merge algebra and post-merge matching behavior.
- **Risks/study notes:** Internal function dependency; suite numbers document expected semantics compactly.

### `sources/security/gnutls/tests/name-constraints.c`
- **Purpose:** End-to-end tests for reading existing NC extension, constructing new constraints, and matching rules/corner cases.
- **Key symbols/config:** `gnutls_x509_crt_get_name_constraints`, `*_add_permitted/excluded`, `gnutls_x509_name_constraints_check`.
- **Dependencies:** embedded cert containing NC extension; public x509 APIs.
- **Integration role:** Baseline correctness suite for NC parsing and enforcement behavior (DNS, URI, RFC822, case behavior).
- **Risks/study notes:** Includes nuanced case-sensitivity expectations (DNS vs local-part behavior in email-style tests).

### `sources/security/gnutls/tests/no-extensions.c`
- **Purpose:** Tests `%NO_EXTENSIONS` priority behavior by asserting ClientHello/ServerHello contain no extension bytes.
- **Key symbols/config:** handshake hooks parse raw hello payload positions (`HANDSHAKE_SESSION_ID_POS`, `SKIP*` macros).
- **Dependencies:** `tls13/ext-parse.h`, eagain harness, cert fixtures.
- **Integration role:** Wire-level regression test for extension suppression and version fallback behavior.
- **Risks/study notes:** Byte-offset parsing is fragile; FIPS mode skipped because EMS/extension requirements conflict.

### `sources/security/gnutls/tests/no-signal.c`
- **Purpose:** Ensures `GNUTLS_NO_SIGNAL` suppresses SIGPIPE-related failures during send on closed peer.
- **Key symbols/config:** server session initialized with `GNUTLS_SERVER | GNUTLS_NO_SIGNAL`; client closes early; parent has SIGPIPE handler.
- **Dependencies:** POSIX signal/process/socket APIs, requires `MSG_NOSIGNAL`.
- **Integration role:** Platform-behavior safety test for signal-robust transport writes.
- **Risks/study notes:** Linux/Unix feature-dependent; timing (`sleep`) used to provoke write-after-close paths.

### `sources/security/gnutls/tests/no-status-request.c`
- **Purpose:** Verifies client does not request OCSP status when disabled via session flag or `%NO_STATUS_REQUEST`.
- **Key symbols/config:** `GNUTLS_NO_STATUS_REQUEST`, `%NO_STATUS_REQUEST`, handshake hook on `GNUTLS_HANDSHAKE_CERTIFICATE_STATUS` to fail if seen.
- **Dependencies:** POSIX fork/socketpair, OCSP responder callback fixture (`status_func`), cert-common.
- **Integration role:** Confirms extension suppression and session flags (`GNUTLS_SFLAGS_CLI_REQUESTED_OCSP`) behavior.
- **Risks/study notes:** Handles handshake variance (`GNUTLS_E_UNSUPPORTED_SIGNATURE_ALGORITHM`) in some environments.

### `sources/security/gnutls/tests/nul-in-x509-names.c`
- **Purpose:** Security regression test against embedded-NUL hostname confusion in CN/SAN parsing.
- **Key symbols/config:** malicious PEM fixtures with NUL in CN/SAN; `gnutls_x509_crt_check_hostname("www.bank.com")` must reject.
- **Dependencies:** X.509 import and hostname checker.
- **Integration role:** Protects against classic certificate name truncation attacks.
- **Risks/study notes:** Test logic expects return `0` (no match) as success; comments clarify intent.

### `sources/security/gnutls/tests/null_retrieve_function.c`
- **Purpose:** Validates setting certificate retrieve callback to `NULL` safely reverts behavior across retrieve API v1/v2/v3.
- **Key symbols/config:** `gnutls_certificate_set_retrieve_function*` then set `NULL`; `_test_cli_serv(... GNUTLS_E_CERTIFICATE_REQUIRED ...)`.
- **Dependencies:** `cert-common.h`, test harness helper `_test_cli_serv`.
- **Integration role:** API robustness/regression for callback lifecycle handling.
- **Risks/study notes:** Depends on harness semantics for expected handshake failure code.

### `sources/security/gnutls/tests/ocsp-common.h`
- **Purpose:** Shared OCSP fixture header containing static DER/PEM OCSP responses and common constants.
- **Key symbols/config:** `OCSP_RESP_DATE`, multiple `gnutls_datum_t` blobs (good/unknown/bad, different signatures/subjects).
- **Dependencies:** Included by OCSP-related tests; no runtime logic besides data definitions.
- **Integration role:** Centralized deterministic OCSP test vectors to keep protocol tests reproducible.
- **Risks/study notes:** Large embedded blobs are hard to audit manually; changes should be generated/validated carefully.

### `sources/security/gnutls/tests/ocsp-filename-memleak.c`
- **Purpose:** Leak regression: repeated `gnutls_certificate_set_ocsp_status_request_file()` on same credentials must not leak.
- **Key symbols/config:** Calls setter twice with same filename; frees credentials.
- **Dependencies:** OCSP build flag (`ENABLE_OCSP`), credential API.
- **Integration role:** Memory-management regression sentinel for OCSP file-loading path.
- **Risks/study notes:** Functional no-op (file need not exist); primarily useful under valgrind/ASan leak detection.

