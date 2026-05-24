# Research: sources/desktop/qtbase/tests/auto/network/ssl/qsslcertificate/pkcs12/leaf-nokey.p12

Source group: `group-016396-501361cb28dc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/network/ssl/qsslcertificate/pkcs12/README`
- **Purpose**: Documents how the PKCS#12 test fixtures were generated from existing cert/key material in `../../qsslsocket/certs/`.
- **Important configuration**:
  - `openssl pkcs12 -export ... -out leaf.p12 -certfile inter.crt -CAfile ca.crt`
  - Empty export password (entered twice).
  - Negative fixture: `-nokeys -out leaf-nokey.p12` (valid PKCS#12 without private key).
- **Dependencies**: OpenSSL CLI; input files `leaf.crt`, `leaf.key`, `inter.crt`, `ca.crt`.
- **Integration role**: Establishes reproducible provenance for PKCS#12 bundles used by Qt SSL certificate tests.
- **Risks**:
  - Empty-password PKCS#12 may behave differently across OpenSSL/backend versions.
  - README line mentioning `pkcs.crt`/`pkcs.key` appears inconsistent with actual fixture names (likely stale wording).
- **Study notes**: Treat this as fixture-generation contract for refreshing/rebuilding test assets.

### FILE: `sources/desktop/qtbase/tests/auto/network/ssl/qsslcertificate/pkcs12/inter.crt`
- **Purpose**: PEM-encoded intermediate CA certificate included in chain-related PKCS#12 test data.
- **Important symbols/configuration**:
  - `BEGIN CERTIFICATE` PEM block.
  - Subject indicates intermediate key (`Westpoint Intermediate Key`); issuer is upstream CA (`Westpoint CA Key`).
  - Validity window visible in cert body (2013-02-16 to 2023-02-16).
- **Dependencies**: Consumed with `leaf.crt` inside PKCS#12 bundles.
- **Integration role**: Tests chain parsing/import behavior, not just leaf-only certificate handling.
- **Risks**:
  - Expired validity can break tests if backend logic starts enforcing current-time validity during import workflows.
- **Study notes**: Verify test intent (parse/import vs trust/validation) when diagnosing date-related failures.

### FILE: `sources/desktop/qtbase/tests/auto/network/ssl/qsslcertificate/pkcs12/leaf-nokey.p12`
- **Purpose**: Binary PKCS#12 fixture intentionally missing private key.
- **Important symbols/configuration**:
  - Generated with `openssl pkcs12 -export -nokeys`.
  - Non-PEM binary payload (displayed as mojibake in text view).
- **Dependencies**: Depends on `leaf.crt` (+ chain material) at generation time; consumed by PKCS#12 import tests.
- **Integration role**: Negative/edge-case coverage for “certificate bundle present, key absent”.
- **Risks**:
  - Binary diffs are opaque; accidental corruption is hard to review visually.
  - Backend-specific parsing differences may affect expected failure/success modes.
- **Study notes**:
  - Inspect with: `openssl pkcs12 -info -in leaf-nokey.p12 -passin pass:`
  - Confirm tests assert absence of key explicitly, not generic parse failure.

### FILE: `sources/desktop/qtbase/tests/auto/network/ssl/qsslcertificate/pkcs12/leaf.crt`
- **Purpose**: PEM-encoded leaf/server certificate used in PKCS#12 fixture.
- **Important symbols/configuration**:
  - Subject CN includes `127.0.0.1`; SAN extension also includes `127.0.0.1`.
  - Issuer matches `inter.crt` subject (forms chain).
  - Validity window appears 2013-02-16 to 2023-02-16.
- **Dependencies**: Paired with `leaf.key`; bundled with `inter.crt` (and CA file during generation).
- **Integration role**: Primary cert under test for PKCS#12 import and extraction logic.
- **Risks**:
  - Expired cert can cause failures if tests/backends conflate import with validation policy.
- **Study notes**: Compare modulus/public key with `leaf.key` to confirm keypair integrity when debugging.

### FILE: `sources/desktop/qtbase/tests/auto/network/ssl/qsslcertificate/pkcs12/leaf.key`
- **Purpose**: PEM-encoded RSA private key corresponding to `leaf.crt`.
- **Important symbols/configuration**:
  - `BEGIN RSA PRIVATE KEY` (PKCS#1 format, unencrypted in repo).
- **Dependencies**: Used to create `leaf.p12`; should match `leaf.crt` public key.
- **Integration role**: Enables positive-path PKCS#12 tests requiring certificate + private key extraction.
- **Risks**:
  - Unencrypted private key in source tree is acceptable for test fixtures but must never be reused outside test scope.
  - Format/backend compatibility issues can appear if code assumes PKCS#8 instead of PKCS#1.
- **Study notes**: Use `openssl rsa -in leaf.key -check -noout` and modulus comparison during fixture integrity checks.

### FILE: `sources/desktop/qtbase/tests/auto/network/ssl/qsslcertificate/pkcs12/leaf.p12`
- **Purpose**: Binary PKCS#12 bundle containing leaf cert, private key, and chain material.
- **Important symbols/configuration**:
  - Generated with OpenSSL `-export` using empty password.
  - Includes extra cert material via `-certfile inter.crt` and `-CAfile ca.crt` (per README).
- **Dependencies**: Built from `leaf.crt`, `leaf.key`, `inter.crt`, `ca.crt`; consumed by Qt SSL PKCS#12 tests.
- **Integration role**: Positive-path fixture for import/decode/extraction behavior.
- **Risks**:
  - Empty-password PFX handling may vary by crypto backend/version.
  - Binary fixture is hard to audit manually; corruption can be subtle.
- **Study notes**:
  - Inspect contents with `openssl pkcs12 -info -in leaf.p12 -passin pass:`
  - If tests fail across platforms, compare backend-specific PKCS#12 parsing expectations first.

