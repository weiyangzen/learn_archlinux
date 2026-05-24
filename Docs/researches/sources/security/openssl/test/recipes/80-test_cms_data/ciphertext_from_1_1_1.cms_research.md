# Research: sources/security/openssl/test/recipes/80-test_cms_data/ciphertext_from_1_1_1.cms

Source group: `group-027190-3634bdf7104b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `bad_signtime_attr.cms`
- **Purpose:** CMS `SignedData` negative fixture targeting invalid `signingTime` (`1.2.840.113549.1.9.5`) handling.
- **Important symbols/config:** Visible CMS/X.509 OIDs, embedded “Test S/MIME RSA Root / EE RSA #1” chain, payload text blob, and a `signingTime`-looking UTCTime field near the end.
- **Dependencies:** OpenSSL ASN.1/CMS parser, signed-attribute validation, RSA signature verification path.
- **Integration role:** Used by `80-test_cms` recipe to ensure bad/ill-formed signed attributes are rejected (or handled without unsafe behavior).
- **Risks:** Binary fixture is opaque in source view; fragile against parser behavior changes and strict DER normalization.
- **Study notes:** Decode with `openssl cms -cmsout -print -inform DER` and inspect signer attrs specifically.

### `ciphertext_from_1_1_1.cms`
- **Purpose:** MIME-wrapped CMS `enveloped-data` interoperability fixture produced by OpenSSL 1.1.1.
- **Important symbols/config:** S/MIME headers (`application/pkcs7-mime`, `smime-type=enveloped-data`), base64 CMS body, ECDH-looking recipient material (`id-ecPublicKey` OIDs visible in base64 decode context).
- **Dependencies:** S/MIME MIME parser + CMS decrypt path.
- **Integration role:** Regression/interoperability coverage across OpenSSL versions for decrypt/parse compatibility.
- **Risks:** Header parsing edge cases (line endings, transfer-encoding) can cause false negatives.
- **Study notes:** Validate both MIME layer and decoded CMS object independently.

### `ct_multiple_attr.cms`
- **Purpose:** Negative fixture for duplicated `contentType` signed attribute (`1.2.840.113549.1.9.3`).
- **Important symbols/config:** Repeated contentType attribute blocks are visible; signedData structure parallels other S/MIME RSA fixtures.
- **Dependencies:** CMS signed-attribute cardinality checks, signature verification.
- **Integration role:** Ensures duplicate mandatory attrs are detected/rejected.
- **Risks:** If parser silently accepts first/last duplicate, semantic bypass risk.
- **Study notes:** Compare behavior with strict RFC5652 expectations for signed attributes.

### `dh-cert.pem`
- **Purpose:** DH certificate fixture for CMS key agreement tests.
- **Important symbols/config:** Subject `CN=poc`; issuer `rootCA`; classic finite-field DH params embedded in SPKI.
- **Dependencies:** X.509 loader, DH key agreement support in CMS recipient handling.
- **Integration role:** Paired with `dh-key.pem` and malformed DH CMS fixture to exercise FF-DH paths.
- **Risks:** Cert validity window (`2026-03-31` to `2026-04-01`) is already expired as of `2026-05-24`; tests relying on current-time validation may fail.
- **Study notes:** Confirm whether tests disable/override time validation.

### `dh-key.pem`
- **Purpose:** Private key matching `dh-cert.pem`.
- **Important symbols/config:** PKCS#8 private key with DH domain parameters aligned to cert.
- **Dependencies:** EVP_PKEY DH import and CMS decrypt/key agreement code.
- **Integration role:** Enables decryption/recipient-side operations in DH CMS tests.
- **Risks:** Legacy DH parameter handling differences across providers/FIPS modes.
- **Study notes:** Verify provider compatibility (`default` vs restricted/FIPS contexts).

### `dh-malformed.der`
- **Purpose:** Malformed CMS DER fixture targeting DH-related enveloped-data parsing/decrypt robustness.
- **Important symbols/config:** CMS `enveloped-data` shell with corrupted/irregular internal structures.
- **Dependencies:** ASN.1 DER decoder, CMS RecipientInfo parsing, error-path safety.
- **Integration role:** Negative test to prevent crashes/acceptance of malformed DH CMS.
- **Risks:** Hard to audit by eye; parser changes can alter exact error codes.
- **Study notes:** Capture expected error stack in tests, not only success/fail boolean.

### `ecdh-cert.pem`
- **Purpose:** ECDH certificate fixture for elliptic-curve key agreement CMS tests.
- **Important symbols/config:** EC public key (`prime256v1`-style structure), `CN=poc`.
- **Dependencies:** X.509 EC key parsing, CMS ECDH recipient logic.
- **Integration role:** Paired with `ecdh-key.pem` and malformed ECDH fixture.
- **Risks:** Also short-lived (`2026-03-31` to `2026-04-01`), so strict time checks are brittle now.
- **Study notes:** Check if tests assert algorithm behavior independent of cert validity time.

### `ecdh-key.pem`
- **Purpose:** EC private key matching `ecdh-cert.pem`.
- **Important symbols/config:** PKCS#8 EC key; key material aligns with cert public key.
- **Dependencies:** EVP_PKEY EC import; CMS ECDH key agreement/decrypt code.
- **Integration role:** Recipient-side key for valid ECDH CMS test vectors.
- **Risks:** Provider/policy constraints may block EC operations in some builds.
- **Study notes:** Confirm curve/provider availability during test setup.

### `ecdh-malformed.der`
- **Purpose:** Malformed ECDH CMS fixture for parser hardening tests.
- **Important symbols/config:** DER-encoded CMS envelope with intentionally invalid internals.
- **Dependencies:** ASN.1/CMS decode and RecipientInfo validation.
- **Integration role:** Negative-path coverage for EC key agreement recipient parsing.
- **Risks:** Opaque blob; silent parser leniency would weaken test intent.
- **Study notes:** Decode as far as possible to document exact corruption point.

### `no_ct_attr.cms`
- **Purpose:** Negative `SignedData` fixture missing mandatory `contentType` signed attribute.
- **Important symbols/config:** Includes `messageDigest` and `signingTime`-like attrs, but omits `contentType` attr block.
- **Dependencies:** CMS signer-info attribute validation logic.
- **Integration role:** Ensures required signed attrs are enforced.
- **Risks:** Different compatibility modes may treat missing attrs differently.
- **Study notes:** Cross-check behavior between verify strictness flags (if any) in test harness.

### `no_md_attr.cms`
- **Purpose:** Negative `SignedData` fixture missing mandatory `messageDigest` signed attribute (`1.2.840.113549.1.9.4`).
- **Important symbols/config:** Appears to retain `contentType` and `signingTime`, but no messageDigest attr.
- **Dependencies:** Signed-attribute completeness checks and signature verification path.
- **Integration role:** Regression guard for mandatory attr enforcement.
- **Risks:** If implementation recomputes digest without attr requirement, invalid message acceptance risk.
- **Study notes:** Verify expected failure reason is “missing attribute”, not generic signature error.

### `pkcs7-md4-encrypted.pem`
- **Purpose:** PKCS#7 fixture using legacy MD4 in a signed/encrypted composition.
- **Important symbols/config:** PEM `BEGIN PKCS7`; OID for MD4 digest (`1.2.840.113549.2.4`) appears in structure; includes cert chain-like content and encrypted data.
- **Dependencies:** PKCS7 parser, legacy digest availability, RSA crypto paths.
- **Integration role:** Compatibility/legacy regression coverage for MD4-bearing PKCS7 objects.
- **Risks:** MD4 may be disabled by policy/provider; tests can fail in hardened builds.
- **Study notes:** Document expected behavior when legacy provider is absent vs enabled.

### `pkcs7-md4.pem`
- **Purpose:** PKCS#7 signed-data fixture with MD4 digest usage (non-encrypted payload variant).
- **Important symbols/config:** PEM PKCS7 object, embedded cert, MD4 algorithm identifier in signer info.
- **Dependencies:** PKCS7 signed-data verify path and legacy digest support.
- **Integration role:** Companion to encrypted MD4 vector for broader legacy algorithm coverage.
- **Risks:** Same MD4 policy risk; verification may be intentionally blocked in strict/FIPS contexts.
- **Study notes:** Distinguish parse-success from verify-success expectations in tests.

### `rsa-malformed.der`
- **Purpose:** Malformed RSA-related CMS DER fixture for robustness testing.
- **Important symbols/config:** CMS envelope with RSA-oriented algorithm OIDs and malformed/corrupted components.
- **Dependencies:** ASN.1 DER parser, RSA recipient/decrypt parsing paths.
- **Integration role:** Negative test to catch crashes, over-acceptance, or unsafe error handling in RSA CMS input.
- **Risks:** Binary corruption specifics are non-obvious; expected error codes may shift with parser refactors.
- **Study notes:** Useful to decode with `asn1parse` plus CMS print to map where structural break begins.

