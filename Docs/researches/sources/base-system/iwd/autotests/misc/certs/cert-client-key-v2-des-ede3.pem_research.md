# Research: sources/base-system/iwd/autotests/misc/certs/cert-client-key-v2-des-ede3.pem

Source group: `group-003377-d8e826f470d1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/iwd/autotests/misc/certs/cert-ca.pem`
- **Purpose:** PEM-encoded CA certificate fixture for test trust chains.
- **Important symbols/configuration:** Self-signed CA (`Subject == Issuer`), subject fields include `O=International Union of Example Organizations`, `CN=Certificate issuer guy`, `email=ca@mail.example`; long validity window (`2016-05-17` to `2043-10-03`); CA-related X.509 extensions are present.
- **Dependencies:** X.509 parser/validator in TLS stack used by tests.
- **Integration role:** Trust anchor for `cert-client*.pem/.crt/.p12` and `cert-server.pem` verification flows.
- **Risks:** Test-only identity values and very long validity can hide real-world expiry/PKI edge cases.
- **Study notes:** Use this as the root when mapping client/server cert chains.

### `sources/base-system/iwd/autotests/misc/certs/cert-client-key-md5-des.pem`
- **Purpose:** Encrypted client private key fixture (PKCS#8 container).
- **Important symbols/configuration:** PEM block is `ENCRYPTED PRIVATE KEY`; filename indicates legacy PBE style (`md5-des`).
- **Dependencies:** PKCS#8 decryption support and legacy cipher/KDF compatibility in crypto backend.
- **Integration role:** Negative/compatibility testing for importing encrypted client keys.
- **Risks:** Legacy encryption is weak by modern standards; acceptable for fixtures but should not leak into production examples.
- **Study notes:** Pair with `cert-client.pem`/`.crt` to test key-cert matching after decryption.

### `sources/base-system/iwd/autotests/misc/certs/cert-client-key-pkcs8.pem`
- **Purpose:** Unencrypted PKCS#8 client private key fixture.
- **Important symbols/configuration:** `BEGIN PRIVATE KEY` (PKCS#8); RSA key material in cleartext.
- **Dependencies:** PKCS#8 key loader and RSA handling in TLS/EAP path.
- **Integration role:** Baseline client key for tests that should not require passphrase prompts/decryption.
- **Risks:** Plain private key in repo is safe only because it is synthetic test data.
- **Study notes:** Best control sample when debugging failures involving encrypted key variants.

### `sources/base-system/iwd/autotests/misc/certs/cert-client-key-v2-des-ede3.pem`
- **Purpose:** Encrypted client key fixture using another PKCS#8 encryption profile.
- **Important symbols/configuration:** `ENCRYPTED PRIVATE KEY`; filename suggests PBES2/PBKDF + `des-ede3` style coverage.
- **Dependencies:** Alternate encrypted-PKCS#8 decode path and 3DES support.
- **Integration role:** Broadens interoperability tests across encrypted key formats.
- **Risks:** 3DES is deprecated/slow; may fail on hardened builds that disable legacy algorithms.
- **Study notes:** Useful for distinguishing “format unsupported” vs “wrong passphrase” behaviors.

### `sources/base-system/iwd/autotests/misc/certs/cert-client.crt`
- **Purpose:** Client certificate fixture in non-PEM form (binary/DER content rendered as text bytes here).
- **Important symbols/configuration:** Represents the same logical identity as `cert-client.pem` (subject indicates “Bar Example Organization”).
- **Dependencies:** DER certificate parsing path.
- **Integration role:** Ensures loaders accept certificate encodings beyond PEM.
- **Risks:** If tooling assumes UTF-8/text, this binary asset can be mishandled in scripts or diffs.
- **Study notes:** Compare behavior against `cert-client.pem` to isolate encoding-only issues.

### `sources/base-system/iwd/autotests/misc/certs/cert-client.p12`
- **Purpose:** PKCS#12 bundle fixture (binary container).
- **Important symbols/configuration:** `.p12` typically carries cert + private key (+ optional CA chain) under password-based protection.
- **Dependencies:** PKCS#12 import/decode support, password handling, MAC verification.
- **Integration role:** End-to-end client credential import path coverage using a single bundle artifact.
- **Risks:** Password assumptions are external to this file; brittle tests if secrets are hardcoded elsewhere and undocumented.
- **Study notes:** Trace test harness for accompanying password/source of truth.

### `sources/base-system/iwd/autotests/misc/certs/cert-client.pem`
- **Purpose:** PEM-encoded client certificate fixture.
- **Important symbols/configuration:** Subject is `Bar Example Organization` (`bar@mail.example`); issuer matches `cert-ca.pem`; validity aligns with long test window.
- **Dependencies:** PEM/X.509 parsing and chain validation.
- **Integration role:** Primary client cert used with client private-key fixtures in certificate-auth tests.
- **Risks:** Long-lived cert reduces coverage of renewal/expiry behaviors.
- **Study notes:** Confirm modulus/public key alignment with `cert-client-key-pkcs8.pem` when debugging auth failures.

### `sources/base-system/iwd/autotests/misc/certs/cert-server-key.pem`
- **Purpose:** Server RSA private key fixture in PKCS#1 PEM form.
- **Important symbols/configuration:** `BEGIN RSA PRIVATE KEY`; unencrypted key material.
- **Dependencies:** RSA private-key loader, server-side TLS credential setup.
- **Integration role:** Paired with `cert-server.pem` for server endpoint emulation in tests.
- **Risks:** Plain key is intentional for fixtures but unsuitable as production pattern.
- **Study notes:** Different container type from client PKCS#8 key helps test parser breadth.

### `sources/base-system/iwd/autotests/misc/certs/cert-server.pem`
- **Purpose:** PEM-encoded server certificate fixture.
- **Important symbols/configuration:** Subject is `Foo Example Organization` (`foo@mail.example`); issuer is the test CA from `cert-ca.pem`.
- **Dependencies:** Server cert loading and client-side trust validation.
- **Integration role:** Counterpart to client cert for mutual-auth or server-auth test scenarios.
- **Risks:** Static test identities do not exercise hostname/SAN diversity unless tests override checks.
- **Study notes:** Verify key pair consistency with `cert-server-key.pem` during handshake troubleshooting.

### `sources/base-system/iwd/autotests/misc/certs/radius-clients.text`
- **Purpose:** RADIUS client definition fixture.
- **Important symbols/configuration:** Single entry `0.0.0.0/0	secret` allows any source subnet with shared secret `secret`.
- **Dependencies:** RADIUS server/client test components that read this flat config format.
- **Integration role:** Simplifies test setup by avoiding per-client IP provisioning.
- **Risks:** Extremely permissive ACL and trivial secret are test-only; dangerous if reused outside isolated environments.
- **Study notes:** Good for smoke tests; add stricter variants if testing authorization boundaries.

