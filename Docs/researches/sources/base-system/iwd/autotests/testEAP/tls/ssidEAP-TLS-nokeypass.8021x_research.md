# Research: sources/base-system/iwd/autotests/testEAP/tls/ssidEAP-TLS-nokeypass.8021x

Source group: `group-003409-2f56cb7c4e77`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/iwd/autotests/testEAP/tls/ssidEAP-TLS-des-ede3.8021x`
- **Purpose**: EAP-TLS test profile using separate CA cert, client cert, and a client key file encrypted with a DES-EDE3 variant.
- **Important symbols/config**: `EAP-Method=TLS`, `EAP-TLS-CACert`, `EAP-TLS-ClientCert`, `EAP-TLS-ClientKey=/tmp/certs/cert-client-key-v2-des-ede3.pem`, `EAP-Identity=tls@example.com`, `AutoConnect=False`.
- **Dependencies**: iwd 802.1X parser + TLS stack; external test artifacts under `/tmp/certs`.
- **Integration role**: Validates iwd can load/decrypt this specific legacy key-encryption format in client-auth TLS setup.
- **Risks**: Legacy cipher/key-protection path may be brittle across crypto backend changes; absolute `/tmp` paths assume test harness provisioning.
- **Study notes**: Compare behavior against `keypass`/`nokeypass` profiles to isolate key-format handling vs passphrase handling.

### `sources/base-system/iwd/autotests/testEAP/tls/ssidEAP-TLS-embedded.8021x`
- **Purpose**: EAP-TLS profile with fully embedded PEM assets (CA cert, client cert, private key) instead of filesystem paths.
- **Important symbols/config**: `EAP-TLS-CACert=embed:cert_ca`, `EAP-TLS-ClientCert=embed:cert_client`, `EAP-TLS-ClientKey=embed:cert_client_key`, corresponding `[@pem@...]` blocks, `AutoConnect=False`.
- **Dependencies**: iwd support for `embed:` indirection and inline PEM block parsing.
- **Integration role**: Tests self-contained credential ingestion path, useful when no external cert files are available.
- **Risks**: Contains plaintext private key material in fixture; safe for tests but high-risk pattern if reused outside controlled repo/tests.
- **Study notes**: Good reference for required block naming convention (`embed:name` ↔ `[@pem@name]`) and parser expectations.

### `sources/base-system/iwd/autotests/testEAP/tls/ssidEAP-TLS-keybundle.8021x`
- **Purpose**: EAP-TLS profile using a PKCS#12 bundle instead of separate cert/key files.
- **Important symbols/config**: `EAP-TLS-ClientKeyBundle=/tmp/certs/cert-client.p12`, `EAP-TLS-ClientKeyPassphrase=abc`, CA cert path, identity, `AutoConnect=False`.
- **Dependencies**: PKCS#12 decoding support in crypto backend; test bundle availability at `/tmp/certs`.
- **Integration role**: Verifies bundled-key import path and passphrase unlock for `.p12` credentials.
- **Risks**: Hardcoded test passphrase; failures may come from bundle parsing rather than TLS auth logic, so diagnostics should separate those.
- **Study notes**: Useful counterpart to split-file profiles for coverage of enterprise deployment style where creds ship as one bundle.

### `sources/base-system/iwd/autotests/testEAP/tls/ssidEAP-TLS-keypass.8021x`
- **Purpose**: EAP-TLS profile with separate cert/key where key file requires passphrase.
- **Important symbols/config**: `EAP-TLS-ClientCert=/tmp/certs/cert-client.pem`, `EAP-TLS-ClientKey=/tmp/certs/cert-client-key-md5-des.pem`, `EAP-TLS-ClientKeyPassphrase=abc`, `EAP-Method=TLS`, `AutoConnect=False`.
- **Dependencies**: Encrypted private-key decoding (here MD5+DES-protected key format), external cert files.
- **Integration role**: Tests passphrase-protected key handling in split cert/key workflow.
- **Risks**: Legacy key encryption algorithms can be deprecated by libraries, causing environment-sensitive test breakage.
- **Study notes**: Pair with `nokeypass` to verify passphrase requirement enforcement and error messages.

### `sources/base-system/iwd/autotests/testEAP/tls/ssidEAP-TLS-nokeypass.8021x`
- **Purpose**: Baseline EAP-TLS profile with unencrypted/private key that does not require passphrase.
- **Important symbols/config**: `EAP-TLS-ClientCert=/tmp/certs/cert-client.pem`, `EAP-TLS-ClientKey=/tmp/certs/cert-client-key-pkcs8.pem`, no `EAP-TLS-ClientKeyPassphrase`, `AutoConnect=False`.
- **Dependencies**: PKCS#8 private-key loading path, CA/client files in `/tmp/certs`.
- **Integration role**: Control case for successful TLS client-auth without passphrase prompts/decryption branches.
- **Risks**: If reused outside tests, unencrypted key storage is unsafe; in tests it is expected for simplicity.
- **Study notes**: Serves as reference profile for minimal EAP-TLS config before adding encryption/bundle/embedded complexity.

