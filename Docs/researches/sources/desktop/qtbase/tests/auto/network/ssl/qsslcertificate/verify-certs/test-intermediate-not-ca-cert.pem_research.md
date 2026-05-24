# Research: sources/desktop/qtbase/tests/auto/network/ssl/qsslcertificate/verify-certs/test-intermediate-not-ca-cert.pem

Source group: `group-016397-9dc3a4ba2989`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/network/ssl/qsslcertificate/verify-certs/README`
- **Purpose:** Documents two OpenSSL verification scenarios used by Qt SSL certificate tests: one valid-ish chain build and one intentional invalid-CA chain.
- **Important config/symbols:**  
  - `openssl verify -CAfile cacert.pem -untrusted test-intermediate-ca-cert.pem test-intermediate-is-ca-cert.pem`  
  - `openssl verify -CAfile cacert.pem -untrusted test-ocsp-good-cert.pem test-intermediate-not-ca-cert.pem`
- **Dependencies:** OpenSSL path validation behavior and error classification (`invalid CA certificate` vs `unable to get issuer`).
- **Integration role:** Defines expected semantics for fixtures consumed by `qsslcertificate` verify tests.
- **Risks:** Comments describe intent; actual cert extensions must remain aligned or tests can silently change meaning.
- **Study notes:** Treat this README as ground truth for why `test-ocsp-good-cert.pem` has `CA:FALSE` but `Certificate Sign` key usage.

### FILE: `sources/desktop/qtbase/tests/auto/network/ssl/qsslcertificate/verify-certs/cacert.pem`
- **Purpose:** Test root CA trust anchor.
- **Important symbols/configuration:** Self-signed; `BasicConstraints: critical, CA:TRUE`; `KeyUsage: critical, Digital Signature, Certificate Sign, CRL Sign`; validity `2021-07-29` to `2031-07-27`.
- **Dependencies:** Referenced as `-CAfile` in README commands.
- **Integration role:** Anchor for chain-building in both positive and negative test paths.
- **Risks:** Long-lived but finite validity; if date handling in tests changes, expiry edge cases may appear later.
- **Study notes:** SKI and AKI match (self-signed), confirming root behavior.

### FILE: `sources/desktop/qtbase/tests/auto/network/ssl/qsslcertificate/verify-certs/test-addons-mozilla-org-cert.pem`
- **Purpose:** Historical real-world leaf certificate fixture (`addons.mozilla.org` / `www.addons.mozilla.org`).
- **Important symbols/configuration:** `CA:FALSE`; KU `Digital Signature, Key Encipherment`; EKU server/client auth; SAN contains both hostnames; validity `2011-03-15` to `2014-03-14` (expired).
- **Dependencies:** Depends on legacy public issuer chain (not included here).
- **Integration role:** Likely parsing/metadata/hostname fixture rather than active trust-validation fixture (expired, external issuer).
- **Risks:** Expired and anchored to historical PKI; unsuitable for “currently valid chain” expectations.
- **Study notes:** Useful for SAN/EKU parsing regressions with non-Qt-generated cert content.

### FILE: `sources/desktop/qtbase/tests/auto/network/ssl/qsslcertificate/verify-certs/test-intermediate-ca-cert.pem`
- **Purpose:** Intermediate CA signed by `cacert.pem`.
- **Important symbols/configuration:** `BasicConstraints: critical, CA:TRUE, pathlen:0`; KU includes `Certificate Sign`; AKI points to root; validity `2021-07-29` to `2031-06-07`.
- **Dependencies:** Used as `-untrusted` intermediate in first README verify command.
- **Integration role:** Enables valid chain from root to end-entity test cert.
- **Risks:** `pathlen:0` forbids subordinate CAs below this intermediate; adding extra CA layers would intentionally fail.
- **Study notes:** Presence of OCSP AIA (`ocsp.example.com:8888`) is informational in offline verification.

### FILE: `sources/desktop/qtbase/tests/auto/network/ssl/qsslcertificate/verify-certs/test-intermediate-is-ca-cert.pem`
- **Purpose:** Leaf certificate signed by `test-intermediate-ca-cert.pem` for positive chain-building.
- **Important symbols/configuration:** No CA capability shown; KU `Digital Signature, Non Repudiation, Key Encipherment`; EKU client auth + email protection; validity `2021-07-29` to `2031-06-07`.
- **Dependencies:** Depends on `test-intermediate-ca-cert.pem` and root `cacert.pem`.
- **Integration role:** Target cert in first verify command.
- **Risks:** Filename suggests “is-ca”, but extensions indicate end-entity semantics; this naming can confuse maintenance.
- **Study notes:** Verify behavior should come from issuer chain CA status, not from filename assumptions.

### FILE: `sources/desktop/qtbase/tests/auto/network/ssl/qsslcertificate/verify-certs/test-intermediate-not-ca-cert.pem`
- **Purpose:** Leaf cert intentionally signed by a non-CA issuer to trigger invalid chain semantics.
- **Important symbols/configuration:** `CA:FALSE`; KU lacks cert-sign; issuer DN matches `test-ocsp-good-cert.pem` subject; validity `2021-08-06` to `2031-06-15`.
- **Dependencies:** Paired with `test-ocsp-good-cert.pem` as `-untrusted`.
- **Integration role:** Target cert in second verify command (negative test).
- **Risks:** If issuer extensions are altered, OpenSSL may return a different error class, breaking assertion intent.
- **Study notes:** This fixture’s value is primarily in *who signed it* (a non-CA), not its own leaf fields.

### FILE: `sources/desktop/qtbase/tests/auto/network/ssl/qsslcertificate/verify-certs/test-ocsp-good-cert.pem`
- **Purpose:** Intentionally malformed issuer candidate: signed by root, marked non-CA but with cert-sign key usage.
- **Important symbols/configuration:** `BasicConstraints: CA:FALSE`; KU includes `Certificate Sign`; validity `2021-08-06` to `2031-06-15`.
- **Dependencies:** Root-signed by `cacert.pem`; used as untrusted issuer for `test-intermediate-not-ca-cert.pem`.
- **Integration role:** Drives OpenSSL toward `invalid CA certificate` classification rather than “issuer not found,” as README explains.
- **Risks:** Subtle extension mix is deliberate; “cleanup” refactors could remove the exact error-path trigger.
- **Study notes:** Critical fixture for testing CA qualification logic (BasicConstraints vs KeyUsage interplay).

