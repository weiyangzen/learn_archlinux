# Research: sources/security/gnutls/tests/x509-dn-decode-compat.c

Source group: `group-026708-f30131dcf0c6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnutls/tests/x509-dn-decode-compat.c`
- **Purpose:** Regression test for legacy low-level DN decode APIs, especially old compatibility output formatting.
- **Important symbols/config:** `decode()`, `gnutls_x509_rdn_get2(..., flags)`, `gnutls_x509_rdn_get()`, `GNUTLS_X509_DN_FLAG_COMPAT`, static `buf[32*1024]`, `tests[]` with simple/UTF-8/escaped/very-long DN cases.
- **Dependencies:** `gnutls/gnutls.h`, test harness in `utils.h` (`global_init`, `test_fail`).
- **Integration role:** Guards backward-compatible DN string ordering/escaping and parity between old and newer low-level decode entry points.
- **Risks:** Very large embedded DER/string fixtures are brittle; fixed-size buffer for compat path could become tight if fixtures grow; `can_encode` exists in struct but is unused in this file.
- **Study notes:** Output is validated for exact bytes, length, and null-termination, so this test intentionally freezes representation details.

### `sources/security/gnutls/tests/x509-dn-decode.c`
- **Purpose:** Tests modern DN object API for both decode and encode behavior, including strict parser error paths.
- **Important symbols/config:** `decode()`, `encode()`, `gnutls_x509_dn_*` API family, `tests[]` and `encode_tests[]`, expected errors like `GNUTLS_E_PARSING_ERROR`.
- **Dependencies:** `gnutls/gnutls.h`, `utils.h`.
- **Integration role:** Verifies round-trip stability and parser rules (escaping, raw hex values, invalid AVA syntax) across common and pathological DN inputs.
- **Risks:** Byte-for-byte DER equality makes the test strict against benign encoding changes; giant fixtures are hard to maintain; heavy reliance on exact string canonicalization/ordering.
- **Study notes:** This is the stronger DN contract test compared to `x509-dn-decode-compat.c` because it covers both parsing and emission paths.

### `sources/security/gnutls/tests/x509-dn.c`
- **Purpose:** Basic subject DN export/import/export sanity check using an embedded PEM certificate.
- **Important symbols/config:** `cert_pem`, `gnutls_x509_crt_get_subject`, `gnutls_x509_dn_export/import`.
- **Dependencies:** `gnutls/gnutls.h`, `gnutls/x509.h`, `utils.h`.
- **Integration role:** Legacy smoke test that DN objects extracted from certs can be re-imported and re-exported.
- **Risks:** Comparison check only fails on content mismatch when lengths are equal; length mismatch is not explicitly failed (`if (buflen == buf2len && memcmp... )`), which weakens the assertion.
- **Study notes:** Older test style; good candidate for tightening invariant checks.

### `sources/security/gnutls/tests/x509-extensions.c`
- **Purpose:** End-to-end parsing validation for multiple X.509 v3 extensions plus rejection of an invalid v1 certificate carrying extensions.
- **Important symbols/config:** Extension handlers (`handlers[]`) keyed by OID and expected criticality; parser functions for SAN, KU, EKU, policies, SKID, CRL DP, Name Constraints, AIA, Basic Constraints.
- **Dependencies:** `gnutls/x509.h`, `gnutls/x509-ext.h`, `utils.h`.
- **Integration role:** Acts as a conformance/regression matrix for extension decode APIs and cert import correctness rules.
- **Risks:** Strict expected extension count (`i == 9`) and exact field values can break on fixture/template changes; some early-return error paths skip local deinit (acceptable for test process lifetime, but noisy for leak tooling).
- **Study notes:** The commented certtool template at bottom documents how the fixture certificate was constructed, useful for regenerating or extending tests.

### `sources/security/gnutls/tests/x509-server-verify.c`
- **Purpose:** Verifies server-side peer-certificate verification flow (`gnutls_certificate_verify_peers2`) in a simulated client/server handshake.
- **Important symbols/config:** `start(prio)`, in-memory transport hooks (`client_pull/push`, `server_pull/push`), `GNUTLS_CERT_REQUEST`, OCSP stapling setup for both sides, version matrix (`TLS1.3`, `1.2`, `1.1`, default).
- **Dependencies:** `eagain-common.h`, `cert-common.h`, `ocsp-common.h`, `utils.h`, GnuTLS core/X.509/abstract APIs.
- **Integration role:** Confirms expected failure without server trust anchors, success after trust injection, and protocol-dependent OCSP checked-status semantics.
- **Risks:** Uses many `assert()` calls (abort-oriented failures, less diagnostic detail); TLS1.1 priority profile may fail in hardened builds where legacy versions are disabled.
- **Study notes:** This is a behavioral integration test (handshake + verify + OCSP state), not just a parser unit test.

### `sources/security/gnutls/tests/x509-upnconstraint.c`
- **Purpose:** Regression test for UPN (`OTHERNAME` MS user principal) name-constraint parsing and enforcement behavior (Issue 1132).
- **Important symbols/config:** `verify_upn_constraints()`, `verify_non_upn_leaf()`, `gnutls_x509_crt_get_name_constraints`, `gnutls_x509_name_constraints_check_crt`, SAN type `GNUTLS_SAN_OTHERNAME_MSUSERPRINCIPAL`.
- **Dependencies:** `gnutls/x509.h`, `gnutls/x509-ext.h`, `utils.h`.
- **Integration role:** Ensures CA constraints containing UPN forms are parsed and that non-UPN leaf DNS validation still succeeds.
- **Risks:** Index-based checks (permitted indices 3/4, excluded 2/3) are brittle if internal ordering changes while semantics remain valid; helper functions call `exit(1)` directly, reducing cleanup consistency.
- **Study notes:** Embedded intermediate/leaf cert pair models Active Directory-style PKI constraints; root CA is kept as commented reference for future chain-based tests.

