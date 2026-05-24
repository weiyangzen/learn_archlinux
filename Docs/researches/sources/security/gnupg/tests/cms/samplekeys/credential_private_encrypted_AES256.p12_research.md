# Research: sources/security/gnupg/tests/cms/samplekeys/credential_private_encrypted_AES256.p12

Source group: `group-026489-d472b09f9b23`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `32100C27173EF6E9C4E9A25D3D69F86D37A4F939.key`
- **Purpose:** S-expression encoded RSA private key test vector for CMS/S/MIME key handling.
- **Important symbols/config:** `n,e,d,p,q,u` plus RSA OID `1.2.840.113549.1.1.1`; complete CRT components are present.
- **Dependencies/integration:** Consumed by GnuPG/libgcrypt S-expression + MPI loaders in CMS regression tests.
- **Risks/study notes:** Real private material is embedded (test-only); keep isolated from production artifacts.

## `68A638998DFABAC510EA645CE34F9686B2EDF7EA.key`
- **Purpose:** Private key for the STEED “Self-Signing Nonthority” fixture.
- **Important symbols/config:** RSA tuple with unusual `p`/`q` byte-string formatting (`"BBBB..."` pattern), likely crafted for parser edge behavior.
- **Dependencies/integration:** Links to `steed-self-signing-nonthority.pem` via keygrip/subject key id.
- **Risks/study notes:** Non-canonical key field encoding can expose parser assumptions and bigint decoding bugs.

## `8D6D17B4B94BBE8304926C016D2C5C7805EB6705.key`
- **Purpose:** Standard RSA private key sample for test cert/key pairing.
- **Important symbols/config:** Clean RSA CRT fields (`n,e,d,p,q,u`) in S-expression form.
- **Dependencies/integration:** Likely counterpart to `cert_g10code_enconly_1.pem` modulus; used in key import/decryption tests.
- **Risks/study notes:** Legacy 1024-bit size reflects historical fixtures, not modern security baseline.

## `Description-p12`
- **Purpose:** Machine-readable manifest of PKCS#12 test vectors.
- **Important symbols/config:** `Name`, `Pass`, expected certificate SHA-1 fingerprints (`Cert`) and key-parameter hash (`Key` from `minip12.c`).
- **Dependencies/integration:** Drives deterministic assertions for P12/PFX import tests.
- **Risks/study notes:** Contains plaintext passwords; hash algorithm is SHA-1 for fixture identity, not security.

## `README`
- **Purpose:** Human index of sample key/certificate fixtures in this directory.
- **Important symbols/config:** Calls out special fixtures (e.g., 117 SAN cert, STEED cert/key, WEB.DE roots).
- **Dependencies/integration:** Orientation doc for maintainers/test authors.
- **Risks/study notes:** Descriptions can drift from actual files; verify with automated checks when updating fixtures.

## `cert-with-117-akas.pem`
- **Purpose:** Stress-test certificate with very large SAN list (117 DNS names).
- **Important symbols/config:** Verbose preamble plus PEM cert; SAN extension size/iteration is the key property.
- **Dependencies/integration:** Exercises X.509 SAN parsing, memory handling, and display logic.
- **Risks/study notes:** Good candidate for boundary/performance regressions in name parsing/output formatting.

## `cert_g10code_enconly_1.pem`
- **Purpose:** G10 test certificate labeled “Encrypt Only Key 1”.
- **Important symbols/config:** RSA cert under `Root-Test-CA`, includes issuer/subject metadata and PEM payload.
- **Dependencies/integration:** Used for CMS encryption-path tests and cert-chain handling in legacy fixtures.
- **Risks/study notes:** Old validity period and 1024-bit RSA reflect archival test data.

## `cert_g10code_pete1.pem`
- **Purpose:** Personal/self-issued style G10 test certificate (“Peter Panther”).
- **Important symbols/config:** Subject/issuer symmetry and classic RSA/legacy signature algorithms.
- **Dependencies/integration:** Used for identity, self-signing, and certificate parsing regressions.
- **Risks/study notes:** Historic encoding (including locale-specific DN bytes) is useful for backward-compat tests.

## `cert_g10code_test1.pem`
- **Purpose:** Core G10 test certificate (`test cert 1`) for CMS/X.509 paths.
- **Important symbols/config:** RSA public key matches one sample private key fixture set.
- **Dependencies/integration:** Common baseline cert for sign/verify/import scenarios.
- **Risks/study notes:** Legacy crypto profile; maintain as compatibility fixture, not policy reference.

## `cert_g10code_test_ca.pem`
- **Purpose:** Root Test CA cert for the G10 local test PKI.
- **Important symbols/config:** Self-issued CA attributes (`basicConstraints`, CA usage), serial `00`.
- **Dependencies/integration:** Trust anchor for other `cert_g10code_*` certs.
- **Risks/study notes:** Expired historical dates are intentional; tests should not assume current trust validity.

## `cert_g10code_theo1.pem`
- **Purpose:** Theo/Theobald Tiger test certificate with embedded GnuPG keyblock metadata.
- **Important symbols/config:** XML-like `<GnupgKeyblock>` preface plus PEM certificate.
- **Dependencies/integration:** Exercises parsers that must tolerate/ignore non-PEM preface text.
- **Risks/study notes:** Mixed-format file can break strict loaders; useful for robustness checks.

## `credential_private_encrypted_3DES.p12`
- **Purpose:** Encrypted PKCS#12 sample using 3DES (per `Description-p12`, T6940 case).
- **Important symbols/config:** Binary ASN.1 dump; includes bag attributes and encrypted key/cert blobs.
- **Dependencies/integration:** Tests legacy PBE/cipher support in P12 import path.
- **Risks/study notes:** Non-text binary content is fragile in text tooling; verify via binary-safe readers.

## `credential_private_encrypted_AES256.p12`
- **Purpose:** Encrypted PKCS#12 sample using AES-256 (T6940 pair to 3DES file).
- **Important symbols/config:** Binary PKCS#12 with modern cipher parameters.
- **Dependencies/integration:** Confirms AES-based PKCS#12 decryption and interoperability with same cert/key identity.
- **Risks/study notes:** Useful for algorithm-negotiation regressions between legacy and modern PBE handling.

## `cryptlib-key.p12`
- **Purpose:** PKCS#12 fixture generated by cryptlib/Microsoft provider tooling.
- **Important symbols/config:** Binary blob contains provider metadata strings and bag attributes.
- **Dependencies/integration:** Interop test for non-OpenSSL producer quirks.
- **Risks/study notes:** Provider-specific metadata can reveal parser assumptions about attribute formats.

## `edward.tester@demo.gnupg.com.p12`
- **Purpose:** GnuPG-exported PKCS#12 (Brainpool cert per manifest).
- **Important symbols/config:** Binary P12 with friendlyName/localKeyId-like metadata.
- **Dependencies/integration:** Validates round-trip export/import compatibility for GnuPG-produced P12.
- **Risks/study notes:** Password includes comma in manifest (`abc,123456`), useful for passphrase handling edge cases.

## `gte.pem`
- **Purpose:** Trusted public root certificate fixture (GTE CyberTrust Global Root).
- **Important symbols/config:** Self-signed root CA metadata in PEM.
- **Dependencies/integration:** Used as external real-world anchor for chain/trust parsing tests.
- **Risks/study notes:** Historical root (long validity window) helps test legacy trust store behavior.

## `nistp256-openssl-self-signed.p12`
- **Purpose:** OpenSSL-generated self-signed NIST P-256 PKCS#12 sample.
- **Important symbols/config:** Binary P12; ECC-centric fixture (per filename/manifest).
- **Dependencies/integration:** Ensures EC key/cert PKCS#12 import works, not just RSA.
- **Risks/study notes:** Important algorithm-diversity vector; confirm EC curve OIDs parse correctly in tests.

## `opensc-test.p12`
- **Purpose:** OpenSC-derived PKCS#12 with RC2+3DES and PKCS#8 structure.
- **Important symbols/config:** Binary blob with legacy encryption scheme mix.
- **Dependencies/integration:** Interop coverage for smartcard ecosystem outputs and older PBE profiles.
- **Risks/study notes:** High-value regression fixture for legacy algorithm support/removal decisions.

## `ossl-rentec-user.pem`
- **Purpose:** OpenSSL-generated end-entity cert with many extensions/attributes.
- **Important symbols/config:** Rich extension set (policy, AIA/CRL-like URLs, EKU/SAN/email), verbose DN fields.
- **Dependencies/integration:** Exercises extension parsing/printing breadth in CMS/X.509 tooling.
- **Risks/study notes:** Large extension surface can expose OID handling and string encoding bugs.

## `ov-server.p12`
- **Purpose:** OpenValidation server private key/cert PKCS#12 sample.
- **Important symbols/config:** Binary P12; password and expected hashes defined in `Description-p12`.
- **Dependencies/integration:** Baseline interoperability fixture for common OpenSSL-style P12.
- **Risks/study notes:** Pair with manifest assertions to detect subtle decode regressions.

## `ov-user.p12`
- **Purpose:** OpenValidation user private key/cert PKCS#12 sample.
- **Important symbols/config:** Binary P12 with known passphrase and expected cert/key digests.
- **Dependencies/integration:** Complements `ov-server.p12` for user/server variation testing.
- **Risks/study notes:** Used as reference for additional derived vectors (e.g., Firefox surplus wrapper case).

## `steed-self-signing-nonthority.pem`
- **Purpose:** Self-signed intentionally quirky CA-like cert fixture (“Nonthority”).
- **Important symbols/config:** Rich textual metadata (fingerprints, keygrip, extension `1.3.6.1.4.1.11591.2.2.2`) plus PEM cert and generation recipe.
- **Dependencies/integration:** Tied to `68A638...key`; used to test nonstandard/private extension handling.
- **Risks/study notes:** Long validity (to 2106) and custom extension make it ideal for edge-case policy/parser tests.

## `t5793-openssl.pfx`
- **Purpose:** OpenSSL-generated PFX fixture for test case T5793.
- **Important symbols/config:** Binary PKCS#12/PFX structure with cert+key.
- **Dependencies/integration:** Compared against `t5793-test.pfx` (same cert/key, different producer format per manifest).
- **Risks/study notes:** Critical for format-variant interoperability and deterministic key/cert extraction.

## `t5793-test.pfx`
- **Purpose:** QuaVadis-formatted variant of T5793 fixture.
- **Important symbols/config:** Binary PFX; includes friendly name text (`test-cert`) in attributes.
- **Dependencies/integration:** Cross-check against `t5793-openssl.pfx` expected to yield same cert/key fingerprints.
- **Risks/study notes:** Good for parser tolerance to producer-specific bag/attribute ordering.

## `t6752-ov-user-ff.p12`
- **Purpose:** Mozilla-generated PKCS#12 with surplus OCTET STRING container (T6752).
- **Important symbols/config:** Binary P12 intentionally wrapped differently than canonical OpenSSL output.
- **Dependencies/integration:** Regression for bug T6752; should map to same identity as `ov-user.p12`.
- **Risks/study notes:** High-value negative/compat fixture for ASN.1 container unwrapping logic.

## `webdeca.der`
- **Purpose:** WEB.DE intermediate CA certificate in DER form.
- **Important symbols/config:** Binary DER with policy text/URLs and CA constraints.
- **Dependencies/integration:** Works with `webderoot.der` for real-world chain validation tests.
- **Risks/study notes:** DER (not PEM) ensures binary cert ingestion paths are tested.

## `webderoot.der`
- **Purpose:** WEB.DE root CA certificate in DER form.
- **Important symbols/config:** Self-signed root, extensive policy/URL extensions.
- **Dependencies/integration:** Trust anchor counterpart for `webdeca.der` chain tests.
- **Risks/study notes:** Historical, policy-heavy root useful for extension decoding and chain-building behavior.

