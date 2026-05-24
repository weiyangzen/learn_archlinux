# Research: sources/security/gnutls/tests/certs/id-on-xmppAddr.pem

Source group: `group-026718-f975732298a7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnutls/tests/certs/ca-cert-ecc.pem`
- **Purpose:** ECC CA certificate fixture for test chains.
- **Important symbols/config:** Self-issued CA subject (`GnuTLS certificate authority`), ECDSA signing (`id-ecPublicKey`/`ecdsa-with-SHA*` family), long validity window, CA-oriented X.509 extensions (basic constraints/key usage/subject key identifier present).
- **Dependencies:** Pairs with ECC CA private key material in [`ca-ecc.pem`] (same public point appears there).
- **Integration role:** Trust anchor for ECC leaf cert tests (`cert-ecc*.pem`, `cert-ed25519.pem`).
- **Risks / study notes:** Static test CA; not for production trust stores. Date/extension assumptions can break tests if verification policy changes.

### `sources/security/gnutls/tests/certs/ca-ecc.pem`
- **Purpose:** Human-readable ECC CA private key fixture.
- **Important symbols/config:** Curve `SECP256R1`; explicit private scalar + `x/y` public coordinates; `Public Key ID` shown; PEM `EC PRIVATE KEY`.
- **Dependencies:** Matches [`ca-cert-ecc.pem`] CA cert.
- **Integration role:** Used to generate/sign ECC-based test certs and chain-validation scenarios.
- **Risks / study notes:** Private key is intentionally committed for deterministic tests; never reuse outside fixtures.

### `sources/security/gnutls/tests/certs/cert-ecc.pem`
- **Purpose:** ECC leaf certificate fixture (older curve profile).
- **Important symbols/config:** Subject CN includes `localhost`; EC public key; signed by GnuTLS test CA; includes TLS Web Server EKU-style extension and SKI/AKI linkage.
- **Dependencies:** Public key matches [`ecc.pem`] private key; issuer is [`ca-cert-ecc.pem`].
- **Integration role:** Baseline ECC certificate path/usage tests.
- **Risks / study notes:** Appears time-bounded/legacy-era; useful for expiry/legacy behavior checks.

### `sources/security/gnutls/tests/certs/cert-ecc256.pem`
- **Purpose:** P-256 leaf certificate fixture.
- **Important symbols/config:** ECDSA cert with SAN entries (DNS + localhost + IP-style SAN), EKU for server auth, issuer AKI pointing to ECC CA.
- **Dependencies:** Matches [`ecc256.pem`] key; chains to [`ca-cert-ecc.pem`].
- **Integration role:** Modern ECC server-cert validation and SAN matching tests.
- **Risks / study notes:** Contains rich DN attributes to stress parser/normalization logic.

### `sources/security/gnutls/tests/certs/cert-ecc384.pem`
- **Purpose:** P-384 leaf certificate fixture.
- **Important symbols/config:** ECDSA/P-384 keying, same style SAN/EKU/extensions as `cert-ecc256.pem`.
- **Dependencies:** Matches [`ecc384.pem`] key; issuer is ECC CA cert.
- **Integration role:** Curve agility tests (P-256 vs P-384 behavior).
- **Risks / study notes:** Expired-style date ranges are likely intentional for deterministic validation branches.

### `sources/security/gnutls/tests/certs/cert-ecc521.pem`
- **Purpose:** P-521 leaf certificate fixture.
- **Important symbols/config:** ECDSA/P-521 public key, SAN/EKU/AKI-SKI chain metadata.
- **Dependencies:** Matches [`ecc521.pem`] key; chains to [`ca-cert-ecc.pem`].
- **Integration role:** High-bit ECC compatibility/interoperability coverage.
- **Risks / study notes:** Larger key/DER sizes can expose parser boundary bugs.

### `sources/security/gnutls/tests/certs/cert-ed25519.pem`
- **Purpose:** Ed25519 leaf certificate fixture.
- **Important symbols/config:** Subject `Ed25519 signer`; public key algorithm Ed25519 (`id-Ed25519` key type), CA linkage via AKI/SKI.
- **Dependencies:** Key material in [`ed25519.pem`]; issuer is ECC CA cert.
- **Integration role:** EdDSA certificate parsing and chain verification tests.
- **Risks / study notes:** Mixed algorithm chain (Ed25519 leaf, CA signed with ECDSA) is useful for algorithm-policy edge cases.

### `sources/security/gnutls/tests/certs/cert-rsa-2432.pem`
- **Purpose:** RSA leaf certificate fixture using uncommon modulus size.
- **Important symbols/config:** RSA cert with ~2432-bit key, CN `localhost`, server-auth style usage extensions.
- **Dependencies:** Matches private key in [`rsa-2432.pem`].
- **Integration role:** RSA path validation and nonstandard key-size policy handling.
- **Risks / study notes:** Atypical modulus length can trigger policy/interop differences across TLS stacks.

### `sources/security/gnutls/tests/certs/ecc.pem`
- **Purpose:** EC private key fixture for legacy ECC cert.
- **Important symbols/config:** Curve `SECP224R1` (security level “Normal”), private scalar + coordinates + key ID, PEM `EC PRIVATE KEY`.
- **Dependencies:** Corresponds to [`cert-ecc.pem`].
- **Integration role:** Key-side input for signing/handshake tests with P-224.
- **Risks / study notes:** P-224 may be disabled in stricter policy profiles; good negative/compat coverage.

### `sources/security/gnutls/tests/certs/ecc256.pem`
- **Purpose:** EC private key fixture for P-256 leaf cert.
- **Important symbols/config:** Curve `SECP256R1`; includes key ID and random-art fingerprint output.
- **Dependencies:** Matches [`cert-ecc256.pem`].
- **Integration role:** Positive-path ECC TLS auth tests at common curve size.
- **Risks / study notes:** Random-art is display-only; key ID/fingerprint is the stable matching signal.

### `sources/security/gnutls/tests/certs/ecc384.pem`
- **Purpose:** EC private key fixture for P-384 leaf cert.
- **Important symbols/config:** Curve `SECP384R1`; private scalar, public point, key ID, random-art.
- **Dependencies:** Matches [`cert-ecc384.pem`].
- **Integration role:** Mid/high-strength EC credential testing.
- **Risks / study notes:** Larger scalar/point lengths useful for serialization and buffer-size checks.

### `sources/security/gnutls/tests/certs/ecc521.pem`
- **Purpose:** EC private key fixture for P-521 leaf cert.
- **Important symbols/config:** Curve `SECP521R1` (reported “Ultra” security), long scalar/point, key ID.
- **Dependencies:** Matches [`cert-ecc521.pem`].
- **Integration role:** Max-size NIST curve tests for parsing and handshake behavior.
- **Risks / study notes:** P-521 often exposes implementation assumptions about byte alignment/lengths.

### `sources/security/gnutls/tests/certs/ed25519.pem`
- **Purpose:** Ed25519 private key fixture with fingerprint metadata.
- **Important symbols/config:** Algorithm `EdDSA (Ed25519)`, base64 `pin-sha256`, SHA-256/SHA-1 key IDs, PKCS#8 `PRIVATE KEY`.
- **Dependencies:** Matches [`cert-ed25519.pem`].
- **Integration role:** EdDSA key loading, fingerprint/pinning, and cert/key matching tests.
- **Risks / study notes:** Includes multiple identity forms (PIN, SHA-256, SHA-1) useful for API coverage.

### `sources/security/gnutls/tests/certs/id-on-xmppAddr.pem`
- **Purpose:** Certificate fixture for SAN `id-on-xmppAddr` / otherName handling.
- **Important symbols/config:** Very long ASCII username-like value in subject/SAN; self-issued-looking profile (same SKI/AKI); ECC signature.
- **Dependencies:** Primarily parser/verification logic for GeneralName `otherName` and ASN.1 length handling.
- **Integration role:** XMPP address identity matching and long-identifier encoding tests.
- **Risks / study notes:** High-value for boundary/length bugs in SAN parsing and name constraints.

### `sources/security/gnutls/tests/certs/rawpk_priv.pem`
- **Purpose:** RSA private key fixture for raw public key (RPK) tests.
- **Important symbols/config:** Large RSA private key in PKCS#1 format (`RSA PRIVATE KEY`), multi-prime components encoded.
- **Dependencies:** Public counterpart in [`rawpk_pub.pem`].
- **Integration role:** TLS Raw Public Key mode tests (non-X.509 credential path).
- **Risks / study notes:** Sensitive material by design; ensure tests never treat this as deployable credential.

### `sources/security/gnutls/tests/certs/rawpk_pub.pem`
- **Purpose:** Raw RSA public key fixture.
- **Important symbols/config:** SubjectPublicKeyInfo PEM (`PUBLIC KEY`) matching `rawpk_priv.pem`.
- **Dependencies:** Paired with [`rawpk_priv.pem`].
- **Integration role:** Client/server auth tests where only bare public keys are exchanged (no cert chain).
- **Risks / study notes:** No X.509 metadata (SAN/EKU/issuer), so identity checks must be explicit/pinning-based in tests.

### `sources/security/gnutls/tests/certs/rsa-2432.pem`
- **Purpose:** RSA private key fixture for the 2432-bit cert.
- **Important symbols/config:** PKCS#1 `RSA PRIVATE KEY`; uncommon modulus width aligned with `cert-rsa-2432.pem`.
- **Dependencies:** Matches [`cert-rsa-2432.pem`].
- **Integration role:** RSA signing/handshake fixtures for atypical key-size policy cases.
- **Risks / study notes:** Nonstandard bit length can surface assumptions in key-size validators.

### `sources/security/gnutls/tests/certs/rsa-512.pem`
- **Purpose:** Combined weak RSA key+cert fixture for low-security/legacy tests.
- **Important symbols/config:** Contains both `PRIVATE KEY` and `CERTIFICATE`; 512-bit RSA key; CN/SAN `localhost`.
- **Dependencies:** Self-contained single-file credential pair.
- **Integration role:** Negative tests for weak-key rejection, legacy compatibility toggles, and parser support for concatenated PEM objects.
- **Risks / study notes:** Cryptographically broken for real use; ideal only for policy enforcement tests.

