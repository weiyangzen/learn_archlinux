# Research: sources/security/gnutls/tests/testpkcs11-certs/server-tmpl

Source group: `group-026741-c749f4d257e7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnutls/tests/testpkcs11-certs/ca-tmpl`
- **Purpose:** `certtool` template for generating the test CA certificate used to sign server/client certs.
- **Important config/symbols:** `dn="cn=CA,C=CZ"`, `serial=1`, `expiration_days=2590`, `ca`, `signing_key`, `cert_signing_key`, `crl_signing_key`, `ocsp_signing_key`, `crl_dist_points`.
- **Dependencies:** GnuTLS `certtool` template grammar and X.509 extension handling.
- **Integration role:** Defines CA identity and key-usage constraints that downstream leaf certs chain to.
- **Risks:** Long-validity test defaults and permissive CA usages are fine for fixtures but unsafe for production profiles.
- **Study notes:** Good reference for how GnuTLS template flags map to CA basic constraints + key usage + EKU.

### `sources/security/gnutls/tests/testpkcs11-certs/ca.crt`
- **Purpose:** Concrete CA certificate fixture corresponding to `ca-tmpl`.
- **Important config/symbols:** Subject/issuer are both `CN=CA,C=CZ` (self-signed CA); includes CRL distribution point and extensions matching CA usage.
- **Dependencies:** Parsed/validated by GnuTLS X.509 stack in PKCS#11 tests.
- **Integration role:** Trust anchor for validating `server.crt` and `client.crt`.
- **Risks:** Cert validity appears to end on **2020-12-13** (expired as of 2026-05-24), so tests must disable/ignore time checks or use controlled verification settings.
- **Study notes:** Use this to inspect expected CA extensions in test assertions.

### `sources/security/gnutls/tests/testpkcs11-certs/ca.key`
- **Purpose:** RSA private key fixture for the CA.
- **Important config/symbols:** RSA 1024-bit key, full CRT parameters present, key ID `12:0E:DA:...:33:01`.
- **Dependencies:** Used by tooling/tests that need CA signing operations or PKCS#11 object import.
- **Integration role:** Signs leaf certificates and may be loaded into test token/key store.
- **Risks:** Private key is intentionally committed and weak (1024-bit); must remain test-only and never reused operationally.
- **Study notes:** Useful for matching SKI/AKI relationships across cert chain during debugging.

### `sources/security/gnutls/tests/testpkcs11-certs/client-tmpl`
- **Purpose:** `certtool` template for client-auth leaf certificate generation.
- **Important config/symbols:** `dn="cn=Client,C=CZ"`, `serial=3`, `tls_www_client`, `signing_key`; `ca` and server flags are disabled.
- **Dependencies:** GnuTLS `certtool` template parser and EKU/key-usage generation.
- **Integration role:** Encodes intended Extended Key Usage for TLS client authentication tests.
- **Risks:** `encryption_key` is off; acceptable depending on test cipher suites, but could fail legacy RSA key-encipherment expectations.
- **Study notes:** Clean example of minimal client certificate profile.

### `sources/security/gnutls/tests/testpkcs11-certs/client.crt`
- **Purpose:** Generated client certificate fixture signed by CA.
- **Important config/symbols:** Issuer `CN=CA,C=CZ`, subject `CN=Client,C=CZ`, client-auth EKU, non-CA leaf constraints.
- **Dependencies:** CA cert trust and GnuTLS certificate verification logic.
- **Integration role:** Used in mutual-TLS / client-certificate PKCS#11 test paths.
- **Risks:** Validity appears to end on **2020-12-13**; time-sensitive tests must account for expiration.
- **Study notes:** Compare against `client-tmpl` to understand template-to-extension mapping.

### `sources/security/gnutls/tests/testpkcs11-certs/client.key`
- **Purpose:** RSA private key fixture for the client cert.
- **Important config/symbols:** RSA 1024-bit, key ID `0D:B8:A7:...:88:6A`, full private + CRT params included.
- **Dependencies:** Loaded by tests requiring client-side signing/authentication.
- **Integration role:** Paired with `client.crt` in client-auth scenarios.
- **Risks:** Embedded private key + weak key length; strict separation from non-test environments is required.
- **Study notes:** Helpful for end-to-end cert/key pairing verification when PKCS#11 import fails.

### `sources/security/gnutls/tests/testpkcs11-certs/server-tmpl`
- **Purpose:** `certtool` template for server-auth leaf certificate generation.
- **Important config/symbols:** `dn="cn=Server,C=CZ"`, `serial=2`, SAN entries `dns_name="localhost"` and `ip_address="127.0.0.1"`, `tls_www_server`, `signing_key`, `encryption_key`.
- **Dependencies:** GnuTLS template parser and SAN/EKU/key-usage extension generation.
- **Integration role:** Defines hostname/IP-valid server cert profile for localhost test endpoints.
- **Risks:** Fixed SANs constrain tests to localhost/127.0.0.1 expectations.
- **Study notes:** Good reference for SAN encoding in GnuTLS test cert templates.

### `sources/security/gnutls/tests/testpkcs11-certs/server.crt`
- **Purpose:** Generated server certificate fixture signed by CA.
- **Important config/symbols:** Subject `CN=Server,C=CZ`, SAN includes `localhost` and `127.0.0.1`, server-auth EKU, non-CA leaf.
- **Dependencies:** CA trust chain, hostname/IP verification code paths.
- **Integration role:** Used by TLS server-side PKCS#11 tests and peer verification tests.
- **Risks:** Validity appears to end on **2020-12-13**; may break strict-time validation.
- **Study notes:** Useful for testing SAN-driven identity verification behavior.

### `sources/security/gnutls/tests/testpkcs11-certs/server.key`
- **Purpose:** RSA private key fixture paired with `server.crt`.
- **Important config/symbols:** RSA 1024-bit key, key ID `AC:1D:7A:...:43:7D`, CRT parameters included.
- **Dependencies:** TLS server handshake/signing operations in tests; potential PKCS#11 key object import.
- **Integration role:** Supplies server private key material for localhost certificate-based test handshakes.
- **Risks:** Committed weak private key; safe only as isolated fixture.
- **Study notes:** Pair with `server.crt` and template SANs when debugging server identity or key mismatch failures.

