# Research: sources/base-system/networkmanager/src/core/supplicant/tests/certs/test-ca-cert.pem

Source group: `group-003993-219ec848cb09`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: [sources/base-system/networkmanager/src/core/supplicant/tests/certs/test-ca-cert.pem](/home/sansha/Github/learn_archlinux/sources/base-system/networkmanager/src/core/supplicant/tests/certs/test-ca-cert.pem)

- **Purpose**
  - Test CA certificate fixture for supplicant EAP-TLS config-generation tests.
  - Acts as the `ca_cert` path expected in generated wpa_supplicant config logs/assertions.

- **Important symbols/configuration**
  - X.509 v3, self-signed CA (`subject == issuer`), `Basic Constraints: CA:TRUE`.
  - Subject/issuer: `C=US, ST=Berkshire, L=Newbury, O=My Company Ltd, OU=Testing, CN=test`.
  - RSA 2048 public key.
  - Signature algorithm: `sha1WithRSAEncryption`.
  - Validity: `2009-03-10` to `2019-03-08` (expired).
  - Serial: `EBE764FB79F72219`.

- **Dependencies**
  - Consumed by NetworkManager supplicant tests in [test-supplicant-config.c](/home/sansha/Github/learn_archlinux/sources/base-system/networkmanager/src/core/supplicant/tests/test-supplicant-config.c) via `nm_setting_802_1x_set_ca_cert(..., TEST_CERT_DIR "/test-ca-cert.pem", ...)`.

- **Integration role**
  - Referenced in multiple EAP/TLS test cases (`wifi-eap`, FILS variants, suite-b generation) where expected output includes `Config: added 'ca_cert' value '*/test-ca-cert.pem'`.

- **Risks**
  - Cryptographically weak/legacy by modern standards (SHA-1, expired cert), but acceptable for deterministic test fixtures.
  - If tests ever evolve from config-generation to strict certificate validation, expiry/legacy algs may cause failures.

- **Study notes**
  - Useful inspection command:
    - `openssl x509 -in test-ca-cert.pem -noout -subject -issuer -dates -serial -fingerprint -sha256`

---

## FILE: [sources/base-system/networkmanager/src/core/supplicant/tests/certs/test-cert.p12](/home/sansha/Github/learn_archlinux/sources/base-system/networkmanager/src/core/supplicant/tests/certs/test-cert.p12)

- **Purpose**
  - PKCS#12 client-credential fixture used as both `client_cert` and `private_key` input in EAP-TLS test connections.

- **Important symbols/configuration**
  - PKCS#12 container with MAC `sha1`, iteration `2048`.
  - Password verifies with `test`.
  - Contains: two certificate bags + one shrouded keybag.
  - Encryption/PBE: `pbeWithSHA1And40BitRC2-CBC` (cert bag), `pbeWithSHA1And3-KeyTripleDES-CBC` (keybag).
  - Client cert extracted from container:
    - Subject `CN=test-client, OU=test-client`, issuer `CN=test`.
    - RSA 2048, signature `md5WithRSAEncryption`, validity `2009-02-02` to `2019-01-31`, serial `01`.
  - Also includes a CA cert (`CN=test`) matching the test trust chain.

- **Dependencies**
  - Referenced by [test-supplicant-config.c](/home/sansha/Github/learn_archlinux/sources/base-system/networkmanager/src/core/supplicant/tests/test-supplicant-config.c) in:
    - `nm_setting_802_1x_set_client_cert(..., "/test-cert.p12", ...)`
    - `nm_setting_802_1x_set_private_key(..., "/test-cert.p12", ...)`
  - Modern OpenSSL often needs `-legacy` to decode due to RC2-40.

- **Integration role**
  - Drives generated supplicant config entries asserting `private_key='*/test-cert.p12'` across EAP-TLS-related test paths (including FILS and suite-b option generation flows).

- **Risks**
  - Legacy crypto (MD5/SHA1, RC2-40, 3DES) and expired cert dates; unsuitable outside fixture/testing.
  - Binary DER file is hard to diff/review in code review.
  - Tooling fragility on newer crypto policies unless legacy provider is enabled.

- **Study notes**
  - Useful inspection commands:
    - `openssl pkcs12 -in test-cert.p12 -info -noout -passin pass:test` (may fail without legacy provider)
    - `openssl pkcs12 -legacy -in test-cert.p12 -info -noout -passin pass:test`
    - `openssl pkcs12 -legacy -in test-cert.p12 -passin pass:test -nokeys -clcerts | openssl x509 -noout -subject -issuer -dates`

