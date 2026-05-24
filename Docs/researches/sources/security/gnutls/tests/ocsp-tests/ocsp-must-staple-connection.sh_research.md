# Research: sources/security/gnutls/tests/ocsp-tests/ocsp-must-staple-connection.sh

Source group: `group-026725-5bfcec2f8a55`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnutls/tests/ocsp-tests/ocsp-load-chain.sh`
- **Purpose:** Regression test for `ocsptool --load-chain` OCSP verification using real-world chains (Amazon, Akamai/ECDSA), including unsorted chain handling.
- **Important symbols/config:** `OCSPTOOL`, `srcdir`, fixed `--attime` dates, `--verify-allow-broken`, `--load-chain`, `--infile`.
- **Dependencies:** Built `ocsptool`, fixture cert/response files under `ocsp-tests/certs`, `scripts/common.sh`.
- **Integration role:** Fast CLI-level coverage for chain-based responder/signature validation logic without spinning up live TLS/OCSP servers.
- **Risks/study notes:** Date-pinned behavior can drift if tool semantics change; `--verify-allow-broken` reduces strictness, so this checks specific compatibility paths rather than strict PKI policy.

### `sources/security/gnutls/tests/ocsp-tests/ocsp-must-staple-connection.sh`
- **Purpose:** End-to-end OCSP stapling and TLS Feature (`must-staple`) behavior matrix across valid/invalid/missing/expired/unrelated/error OCSP responses, including CVE-2026-3832 regression coverage.
- **Important symbols/config:** `CERTTOOL`, `OCSPTOOL`, `SERV`, `CLI`, `OPENSSL`, `GETPORT`, `FAKETIME`, `CERTDATE/TESTDATE/EXP_OCSP_DATE`, `SERVER_START_TIMEOUT`, generated cert templates with `tls_feature = 5`.
- **Dependencies:** GnuTLS tools, OpenSSL OCSP responder, helper functions from `scripts/common.sh`, test cert/index fixtures, optional `timeout`, optional valgrind wrapping.
- **Integration role:** High-value interoperability/security scenario test between certificate issuance, stapled response generation, server-side staple loading rules, and client-side OCSP verification policy.
- **Risks/study notes:** Complex orchestration and timing make it flaky-prone (port reuse, startup races); assertions depend on exact CLI diagnostics (`grep` text matches); notable explicit security regression test: revoked leaf must be rejected even when multi-response staple contains an unrelated good status first.

### `sources/security/gnutls/tests/ocsp-tests/ocsp-signer-verify.sh`
- **Purpose:** Validates OCSP response signature trust rules for CA signer vs delegated OCSP signer vs non-delegated cert from same CA.
- **Important symbols/config:** `verify_response()` helper, `date="2021-07-14 00:00:00"`, `--verify-response`, `--load-trust`.
- **Dependencies:** `ocsptool`, sample corpus under `ocsp-tests/signer-verify`, `scripts/common.sh`.
- **Integration role:** Focused signer-authorization correctness test for OCSP response verification path.
- **Risks/study notes:** Single fixed trust bundle/date; if trust-chain semantics or EKU checks evolve, this is a key guardrail for delegated-signer policy regressions.

### `sources/security/gnutls/tests/ocsp-tests/ocsp-test.sh`
- **Purpose:** Basic OCSP verification smoke tests for responses signed directly by CA and by delegated responder.
- **Important symbols/config:** `--load-signer`, `--attime "2016-04-22"`, debug level `-d 4` in delegated case.
- **Dependencies:** `ocsptool`, response fixtures (`response1.der`, `response2.der`), signer cert fixtures, `scripts/common.sh`.
- **Integration role:** Lightweight foundational coverage for signature verification paths before broader connection tests.
- **Risks/study notes:** No negative cases here; mainly success-path regression checks.

### `sources/security/gnutls/tests/ocsp-tests/ocsp-tls-connection.sh`
- **Purpose:** End-to-end TLS connection tests with OCSP checking: valid cert should connect, revoked cert should fail.
- **Important symbols/config:** dynamic cert generation with OCSP URI, local OpenSSL OCSP responder, `--ocsp` client mode, `CERTDATE/TESTDATE`, `EPOCHTESTDATE`, cleanup trap.
- **Dependencies:** `certtool`, `ocsptool`, `gnutls-serv`, `gnutls-cli`, OpenSSL, `scripts/common.sh`.
- **Integration role:** Core integration test linking certificate issuance, OCSP responder querying, and runtime TLS client acceptance/rejection.
- **Risks/study notes:** Network/process timing sensitivity; relies on helper wait loops because OpenSSL OCSP can crash on naive port probing.

### `sources/security/gnutls/tests/ocsp-tests/ocsptool.sh`
- **Purpose:** Sanity test of `ocsptool` format handling (PEM/DER input-output conversion and transparent DER loading).
- **Important symbols/config:** `TMPFILE`, `CMP`, `DIFF`, `-j`, `--outpem`, `--inder`.
- **Dependencies:** `ocsptool`, `cmp`, `diff`, `response1.pem/der`.
- **Integration role:** Ensures CLI encoding/decoding behavior remains stable for downstream tests/tools that consume generated outputs.
- **Risks/study notes:** Strict byte/text comparisons can fail on formatting output changes even when semantics are unchanged.

### `sources/security/gnutls/tests/ocsp-tests/response1.der`
- **Purpose:** Binary OCSP response fixture used by multiple verification/format tests.
- **Important symbols/config:** Referenced in `ocsp-test.sh` and `ocsptool.sh`.
- **Dependencies:** Paired textual representation in `response1.pem` provides inspectable semantics.
- **Integration role:** Canonical CA-signed OCSP sample for regression checks.
- **Risks/study notes:** Binary blob is hard to diff/review directly; validation relies on tool behavior and PEM counterpart.

### `sources/security/gnutls/tests/ocsp-tests/response1.pem`
- **Purpose:** Human-readable OCSP fixture plus PEM-encoded response payload for round-trip and verification tests.
- **Important symbols/config:** Status `Successful`, responder `CN=Testing Authority`, signature `RSA-SHA256`, certificate status `unknown`, timestamped March 2016.
- **Dependencies:** Used by `ocsptool.sh` (conversion and diff checks), corresponds to `response1.der`.
- **Integration role:** Provides readable baseline for expected OCSP parsing/output.
- **Risks/study notes:** Embedded descriptive header text and payload both matter for exact diff tests.

### `sources/security/gnutls/tests/ocsp-tests/response2.der`
- **Purpose:** Binary OCSP response fixture representing delegated-responder signing case.
- **Important symbols/config:** Used by `ocsp-test.sh`; semantic details are visible in `response2.pem`.
- **Dependencies:** `ocsptool` verification against CA or delegated signer cert.
- **Integration role:** Regression anchor for delegated OCSP signer acceptance logic.
- **Risks/study notes:** Like other DER fixtures, opaque to direct review; tied to fixed historical cert material.

### `sources/security/gnutls/tests/ocsp-tests/response2.pem`
- **Purpose:** Readable/PEM form of delegated-signer OCSP response fixture.
- **Important symbols/config:** Status `Successful`, responder `CN=Testing Authority OCSP Responder`, `RSA-SHA256`, certificate status `unknown`.
- **Dependencies:** Logical pair of `response2.der`; consumed indirectly by tests validating delegated signer handling.
- **Integration role:** Documentation-grade representation of delegated responder sample.
- **Risks/study notes:** Useful for manual auditing of responder identity and chain attributes when delegated-signer tests fail.

### `sources/security/gnutls/tests/ocsp-tests/response3.der`
- **Purpose:** Minimal OCSP error-response fixture used in “OCSP response error” stapling scenarios.
- **Important symbols/config:** Tiny ASN.1 blob; consumed as stapled response in tests 7/8/9 of `ocsp-must-staple-connection.sh`.
- **Dependencies:** `gnutls-serv` staple loading plus `gnutls-cli --ocsp` behavior under differing TLS feature/extension conditions.
- **Integration role:** Negative-path trigger to ensure policy differs between must-staple and non-must-staple certs.
- **Risks/study notes:** Extremely compact fixture gives little self-description; meaning is inferred from test expectations.

### `sources/security/gnutls/tests/ocsp-tests/suppressions.valgrind`
- **Purpose:** Valgrind suppression file snippet to ignore known non-critical memcheck patterns (example: loader/rpath-related conditional jump).
- **Important symbols/config:** Suppression block `ld-uncond-jump` with stack frames like `index`, `expand_dynamic_string_token`, `fillin_rpath`.
- **Dependencies:** Used only when tests are run under valgrind-enabled environments.
- **Integration role:** Reduces noise in dynamic analysis so OCSP test failures reflect functional regressions rather than known toolchain artifacts.
- **Risks/study notes:** Overbroad suppressions can hide real issues if patterns become too generic; should be periodically revalidated against current toolchains.

