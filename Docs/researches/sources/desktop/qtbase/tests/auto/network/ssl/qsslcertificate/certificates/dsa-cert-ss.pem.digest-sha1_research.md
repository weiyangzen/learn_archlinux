# Research: sources/desktop/qtbase/tests/auto/network/ssl/qsslcertificate/certificates/dsa-cert-ss.pem.digest-sha1

Source group: `group-016394-f0086e6fd074`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/network/ssl/qsslcertificate/certificates/ca-cert.pem`
- **Purpose:** Test CA fixture (PEM certificate) plus matching RSA private key in one file.
- **Important symbols/config:** Subject contains `C=AU, ST=Queensland, O=CryptSoft Pty Ltd`; CN indicates test CA; 1024-bit RSA-era material.
- **Dependencies:** Used by OpenSSL tooling/tests that load CA certs; pairs with digest files.
- **Integration role:** Signs `cert.pem`/`cert.der` in fixture set.
- **Risks/study notes:** Contains private key inline (insecure in production, acceptable for test fixtures only).

### FILE: `sources/desktop/qtbase/tests/auto/network/ssl/qsslcertificate/certificates/ca-cert.pem.digest-md5`
- **Purpose:** Expected MD5 fingerprint fixture for `ca-cert.pem`.
- **Important symbols/config:** `EF:02:83:EA:AC:AF:6A:D0:8D:4F:56:A8:2B:A1:C5:D3`.
- **Dependencies:** Generated via `openssl x509 -fingerprint -md5`.
- **Integration role:** Certificate fingerprint parsing/comparison tests.
- **Risks/study notes:** MD5 is legacy/weak; kept for compatibility testing.

### FILE: `sources/desktop/qtbase/tests/auto/network/ssl/qsslcertificate/certificates/ca-cert.pem.digest-sha1`
- **Purpose:** Expected SHA1 fingerprint fixture for `ca-cert.pem`.
- **Important symbols/config:** `A6:CC:2A:D7:E3:8F:49:E7:8B:4F:76:E8:E0:FA:37:5E:62:2F:66:23`.
- **Dependencies:** OpenSSL fingerprint output.
- **Integration role:** SHA1 fingerprint validation tests.
- **Risks/study notes:** SHA1 is legacy; still useful for backward-compat tests.

### FILE: `sources/desktop/qtbase/tests/auto/network/ssl/qsslcertificate/certificates/cert-ss-san-utf8.pem`
- **Purpose:** Self-signed cert with UTF-8 subject fields plus SAN extension.
- **Important symbols/config:** Non-ASCII `O`/`OU`; CN `Johnny Guitar`; SAN entries include two emails + one DNS.
- **Dependencies:** Generated with OpenSSL `-utf8` and SAN config.
- **Integration role:** Tests Unicode subject decoding and SAN extraction.
- **Risks/study notes:** Short-lived historic cert dates; intentionally test-only cryptography profile.

### FILE: `sources/desktop/qtbase/tests/auto/network/ssl/qsslcertificate/certificates/cert-ss-san-utf8.pem.san`
- **Purpose:** Sidecar SAN config used to generate UTF-8 SAN cert.
- **Important symbols/config:** `[subj_alt_name]` with `email:arne@foobar.org`, `DNS:www.foobar.org`, `email:bjarne@foobar.org`.
- **Dependencies:** OpenSSL config parser.
- **Integration role:** Ground truth for SAN extension expectations.
- **Risks/study notes:** Duplicates `san.cnf`; drift risk if edited independently.

### FILE: `sources/desktop/qtbase/tests/auto/network/ssl/qsslcertificate/certificates/cert-ss-san.pem`
- **Purpose:** Self-signed RSA cert with SAN extension (non-UTF8 variant).
- **Important symbols/config:** Subject CN appears as `Johnny GuitarC=NO` (from malformed `-subj` string in generator); SAN same as `.san` file.
- **Dependencies:** OpenSSL CSR + self-sign flow.
- **Integration role:** Tests SAN parsing and odd subject handling.
- **Risks/study notes:** Subject formatting anomaly is likely intentional for parser edge cases.

### FILE: `sources/desktop/qtbase/tests/auto/network/ssl/qsslcertificate/certificates/cert-ss-san.pem.san`
- **Purpose:** SAN config captured alongside `cert-ss-san.pem`.
- **Important symbols/config:** Same three SAN entries (2 email, 1 DNS).
- **Dependencies:** OpenSSL extension config.
- **Integration role:** SAN expectation fixture.
- **Risks/study notes:** Duplicate of `san.cnf`.

### FILE: `sources/desktop/qtbase/tests/auto/network/ssl/qsslcertificate/certificates/cert-ss.der`
- **Purpose:** DER-encoded self-signed RSA certificate fixture.
- **Important symbols/config:** Binary ASN.1; corresponds to `cert-ss.pem`.
- **Dependencies:** OpenSSL DER output path.
- **Integration role:** Tests DER import/parsing versus PEM.
- **Risks/study notes:** Not human-readable without decoder; use paired PEM for manual inspection.

### FILE: `sources/desktop/qtbase/tests/auto/network/ssl/qsslcertificate/certificates/cert-ss.der.pubkey`
- **Purpose:** DER-encoded public key expected from `cert-ss.der`.
- **Important symbols/config:** ASN.1 SubjectPublicKeyInfo blob.
- **Dependencies:** OpenSSL `-pubout -outform der`.
- **Integration role:** Tests public-key extraction/matching from DER cert.
- **Risks/study notes:** Binary fixture integrity is critical; accidental text edits corrupt it.

### FILE: `sources/desktop/qtbase/tests/auto/network/ssl/qsslcertificate/certificates/cert-ss.pem`
- **Purpose:** PEM self-signed RSA certificate.
- **Important symbols/config:** Subject CN `name/with/slashes`, `C=NO`; 1024-bit RSA-era key.
- **Dependencies:** Generated from CSR + same RSA key.
- **Integration role:** Baseline self-signed certificate fixture.
- **Risks/study notes:** Weak key size/algorithms by modern standards, but appropriate for deterministic tests.

### FILE: `sources/desktop/qtbase/tests/auto/network/ssl/qsslcertificate/certificates/cert-ss.pem.digest-md5`
- **Purpose:** MD5 fingerprint fixture for `cert-ss.pem`.
- **Important symbols/config:** `F4:2B:9D:73:2B:C8:26:56:60:9C:7F:58:66:07:4A:46`.
- **Dependencies:** OpenSSL fingerprint generation.
- **Integration role:** Fingerprint formatting/comparison tests.
- **Risks/study notes:** Legacy hash only for compatibility tests.

### FILE: `sources/desktop/qtbase/tests/auto/network/ssl/qsslcertificate/certificates/cert-ss.pem.digest-sha1`
- **Purpose:** SHA1 fingerprint fixture for `cert-ss.pem`.
- **Important symbols/config:** `B5:CF:31:AE:89:FB:BA:20:31:89:BA:71:06:7C:D7:84:9D:39:9E:46`.
- **Dependencies:** OpenSSL SHA1 fingerprint.
- **Integration role:** SHA1 digest parsing tests.
- **Risks/study notes:** SHA1 retained for legacy behavior checks.

### FILE: `sources/desktop/qtbase/tests/auto/network/ssl/qsslcertificate/certificates/cert-ss.pem.pubkey`
- **Purpose:** PEM public key matching `cert-ss.pem`.
- **Important symbols/config:** RSA SubjectPublicKeyInfo block.
- **Dependencies:** OpenSSL public key export.
- **Integration role:** Test expected output for public-key extraction.
- **Risks/study notes:** Must stay synchronized with certificate/key regeneration.

### FILE: `sources/desktop/qtbase/tests/auto/network/ssl/qsslcertificate/certificates/cert.der`
- **Purpose:** DER certificate signed by test CA.
- **Important symbols/config:** Binary form of CA-signed cert; serial expected from script (`17`).
- **Dependencies:** `ca-cert.pem` signer and OpenSSL DER encoding.
- **Integration role:** CA-chain and DER parsing tests.
- **Risks/study notes:** Binary-only inspection is limited without ASN.1 tooling.

### FILE: `sources/desktop/qtbase/tests/auto/network/ssl/qsslcertificate/certificates/cert.der.pubkey`
- **Purpose:** DER public key corresponding to `cert.der` (same RSA key material as self-signed cert fixtures).
- **Important symbols/config:** Binary SPKI.
- **Dependencies:** RSA pubkey export.
- **Integration role:** Validates extracted pubkey equality across cert variants.
- **Risks/study notes:** Duplicate key material across fixtures is intentional but should be understood in tests.

### FILE: `sources/desktop/qtbase/tests/auto/network/ssl/qsslcertificate/certificates/cert.pem`
- **Purpose:** PEM CA-signed RSA certificate fixture.
- **Important symbols/config:** Issuer is test CA (`CryptSoft Pty Ltd` chain); subject `name/with/slashes`, `C=NO`.
- **Dependencies:** Signed using `ca-cert.pem` in generator script.
- **Integration role:** Tests issuer/subject parsing and non-self-signed certificate behavior.
- **Risks/study notes:** Short validity and 1024-bit key are test-era artifacts.

### FILE: `sources/desktop/qtbase/tests/auto/network/ssl/qsslcertificate/certificates/cert.pem.digest-md5`
- **Purpose:** MD5 fingerprint fixture for `cert.pem`.
- **Important symbols/config:** `B6:CF:57:34:DA:A9:73:21:82:F7:CF:4D:3D:85:31:88`.
- **Dependencies:** OpenSSL md5 fingerprint command.
- **Integration role:** Digest verification tests.
- **Risks/study notes:** MD5 for legacy compatibility only.

### FILE: `sources/desktop/qtbase/tests/auto/network/ssl/qsslcertificate/certificates/cert.pem.digest-sha1`
- **Purpose:** SHA1 fingerprint fixture for `cert.pem`.
- **Important symbols/config:** `B6:D1:51:82:E0:29:CA:59:96:38:BD:B6:F9:40:05:91:6D:49:09:60`.
- **Dependencies:** OpenSSL sha1 fingerprint command.
- **Integration role:** SHA1 comparison tests.
- **Risks/study notes:** SHA1 is obsolete for security, still useful in parser tests.

### FILE: `sources/desktop/qtbase/tests/auto/network/ssl/qsslcertificate/certificates/cert.pem.pubkey`
- **Purpose:** PEM public key for `cert.pem` (same RSA keypair as related cert fixtures).
- **Important symbols/config:** RSA SPKI block.
- **Dependencies:** OpenSSL `rsa -pubout`.
- **Integration role:** Reference key for extraction/assertion tests.
- **Risks/study notes:** Shared key across files reduces entropy but improves determinism.

### FILE: `sources/desktop/qtbase/tests/auto/network/ssl/qsslcertificate/certificates/dsa-cert-ss.der.pubkey`
- **Purpose:** DER DSA public key fixture corresponding to DSA self-signed cert.
- **Important symbols/config:** Binary DSA parameters + key.
- **Dependencies:** OpenSSL DSA pubkey DER export.
- **Integration role:** Algorithm-coverage test for non-RSA public key handling.
- **Risks/study notes:** DSA is deprecated in modern TLS ecosystems; retained for legacy parser coverage.

### FILE: `sources/desktop/qtbase/tests/auto/network/ssl/qsslcertificate/certificates/dsa-cert-ss.pem`
- **Purpose:** PEM self-signed DSA certificate fixture.
- **Important symbols/config:** Subject `name/with/slashes`, `C=NO`; DSA key material.
- **Dependencies:** OpenSSL DSA param/key generation + self-sign.
- **Integration role:** Ensures `QSslCertificate` handles DSA certificates.
- **Risks/study notes:** Legacy algorithm; may fail in stricter crypto backends if policy blocks DSA.

### FILE: `sources/desktop/qtbase/tests/auto/network/ssl/qsslcertificate/certificates/dsa-cert-ss.pem.digest-md5`
- **Purpose:** MD5 fingerprint fixture for DSA cert.
- **Important symbols/config:** `35:B0:60:B2:37:14:43:31:01:71:C0:D9:CE:AF:20:CB`.
- **Dependencies:** OpenSSL fingerprinting.
- **Integration role:** Digest tests across algorithm types.
- **Risks/study notes:** Legacy hash.

### FILE: `sources/desktop/qtbase/tests/auto/network/ssl/qsslcertificate/certificates/dsa-cert-ss.pem.digest-sha1`
- **Purpose:** SHA1 fingerprint fixture for DSA cert.
- **Important symbols/config:** `BD:46:36:00:D7:31:3F:95:46:55:62:1A:FB:CA:36:A3:3D:27:15:92`.
- **Dependencies:** OpenSSL SHA1 fingerprint.
- **Integration role:** SHA1 digest parsing for DSA cert path.
- **Risks/study notes:** Legacy hash retained for compatibility tests.

### FILE: `sources/desktop/qtbase/tests/auto/network/ssl/qsslcertificate/certificates/dsa-cert-ss.pem.pubkey`
- **Purpose:** PEM DSA public key corresponding to DSA cert.
- **Important symbols/config:** Includes DSA parameters and public component.
- **Dependencies:** OpenSSL DSA pubkey export.
- **Integration role:** Expected public key extraction artifact for DSA.
- **Risks/study notes:** Sensitive to backend support for older DSA parameter handling.

### FILE: `sources/desktop/qtbase/tests/auto/network/ssl/qsslcertificate/certificates/ec-cert-ss.der.pubkey`
- **Purpose:** DER EC public key fixture for EC self-signed cert.
- **Important symbols/config:** Binary SPKI for EC key (script indicates curve `secp384r1`).
- **Dependencies:** OpenSSL EC pubkey DER export.
- **Integration role:** EC algorithm coverage for DER public key parsing.
- **Risks/study notes:** Binary-only readability; rely on PEM counterpart for manual checks.

### FILE: `sources/desktop/qtbase/tests/auto/network/ssl/qsslcertificate/certificates/ec-cert-ss.pem`
- **Purpose:** PEM self-signed EC certificate fixture.
- **Important symbols/config:** Subject `name/with/slashes`, `C=NO`; generated from secp384r1 EC key.
- **Dependencies:** OpenSSL `ecparam`, `ec`, `x509`.
- **Integration role:** Verifies EC certificate parsing and metadata extraction.
- **Risks/study notes:** Old cert dates; cryptographically stronger than 1024-bit RSA/DSA but still test-only.

### FILE: `sources/desktop/qtbase/tests/auto/network/ssl/qsslcertificate/certificates/ec-cert-ss.pem.digest-md5`
- **Purpose:** MD5 fingerprint fixture for EC cert.
- **Important symbols/config:** `83:EF:5F:FF:C1:DB:E0:AC:4A:FA:E1:1C:9F:07:9B:1E`.
- **Dependencies:** OpenSSL md5 fingerprinting.
- **Integration role:** Cross-algorithm digest output checks.
- **Risks/study notes:** MD5 is deprecated.

### FILE: `sources/desktop/qtbase/tests/auto/network/ssl/qsslcertificate/certificates/ec-cert-ss.pem.digest-sha1`
- **Purpose:** SHA1 fingerprint fixture for EC cert.
- **Important symbols/config:** `06:07:56:98:99:A1:45:D7:94:14:5A:B9:92:97:35:35:C8:EA:7C:3E`.
- **Dependencies:** OpenSSL SHA1 fingerprinting.
- **Integration role:** SHA1 parser/formatter coverage for EC certs.
- **Risks/study notes:** SHA1 legacy behavior only.

### FILE: `sources/desktop/qtbase/tests/auto/network/ssl/qsslcertificate/certificates/ec-cert-ss.pem.pubkey`
- **Purpose:** PEM EC public key matching `ec-cert-ss.pem`.
- **Important symbols/config:** EC SPKI (`secp384r1` per generator).
- **Dependencies:** OpenSSL EC public export.
- **Integration role:** Expected output for EC public-key extraction tests.
- **Risks/study notes:** Keep synchronized with regenerated cert/key set.

### FILE: `sources/desktop/qtbase/tests/auto/network/ssl/qsslcertificate/certificates/gencertificates.sh`
- **Purpose:** Canonical fixture-generation script for all certificate/key/digest artifacts in this directory.
- **Important symbols/config:**
  - Generates RSA (self-signed + CA-signed, PEM/DER), DSA self-signed, EC self-signed.
  - Exports `.pubkey` files and fingerprint files (`md5`, `sha1`).
  - Generates SAN certs and UTF-8 subject cert using `san.cnf`.
  - Uses fixed subjects like `CN=name/with/slashes`.
- **Dependencies:** `/bin/sh`, `openssl`, `/bin/cp`, `/bin/rm`, local `san.cnf`, existing `ca-cert.pem`.
- **Integration role:** Reproducibility baseline for test fixtures used by `qsslcertificate` tests.
- **Risks/study notes:**
  - Non-deterministic keys unless fixed seed/input; regenerated outputs may differ.
  - Contains typo/oddity: `-subj "/CN=Johnny GuitarC=NO"` (missing separator), producing unusual subject.
  - Uses legacy algorithms/hashes by design for compatibility coverage.

### FILE: `sources/desktop/qtbase/tests/auto/network/ssl/qsslcertificate/certificates/san.cnf`
- **Purpose:** OpenSSL extension config for Subject Alternative Name.
- **Important symbols/config:** `[subj_alt_name]` section with two emails and one DNS SAN.
- **Dependencies:** Consumed by `openssl req -x509 ... -extensions subj_alt_name`.
- **Integration role:** Source template copied to `*.san` sidecars and embedded in SAN cert fixtures.
- **Risks/study notes:** Must remain consistent with SAN expectations in related tests and sidecar files.

