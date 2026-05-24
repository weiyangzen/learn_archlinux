# Research: sources/base-system/networkmanager/src/libnm-core-impl/tests/certs/test-ec-key-only-decrypted.pem

Source group: `group-004030-09041c6c7546`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `ca-no-ending-newline.pem`
- **Purpose:** PEM CA certificate fixture intentionally missing trailing newline to test parser robustness at EOF.
- **Important symbols/config:** Standard `-----BEGIN/END CERTIFICATE-----` block; no extra line terminator after footer.
- **Dependencies:** X.509/PEM parsing path in libnm-core-impl tests.
- **Integration role:** Validates that certificate loading does not require POSIX-style ending newline.
- **Risks / study notes:** Easy regression point if loaders use strict line-based reads.

### `pkcs8-decrypted.der`
- **Purpose:** Binary DER fixture of an unencrypted PKCS#8 private key.
- **Important symbols/config:** ASN.1 DER blob (shown as mojibake in text dump), likely RSA key based on paired fixtures.
- **Dependencies:** DER decoder + PKCS#8 key import logic.
- **Integration role:** Baseline for “already decrypted” key parsing without PEM armor.
- **Risks / study notes:** Binary fixture integrity is brittle; any accidental text conversion corrupts it.

### `pkcs8-enc-key.pem`
- **Purpose:** Encrypted PKCS#8 private key fixture.
- **Important symbols/config:** `BEGIN ENCRYPTED PRIVATE KEY`; PBES2-like envelope (OpenSSL-compatible encrypted PKCS#8).
- **Dependencies:** Password-based decryption path + PKCS#8 parser.
- **Integration role:** Exercises encrypted key handling separate from legacy `RSA PRIVATE KEY` PEM encryption.
- **Risks / study notes:** Password/cipher expectations must match test harness; failures can look like generic parse errors.

### `pkcs8-noenc-key.pem`
- **Purpose:** Unencrypted PKCS#8 private key fixture.
- **Important symbols/config:** `BEGIN PRIVATE KEY` with base64 payload.
- **Dependencies:** PKCS#8 PEM parser.
- **Integration role:** Control case alongside encrypted PKCS#8 and DER variants.
- **Risks / study notes:** Useful to isolate decryption failures vs structural parsing failures.

### `test-aes-128-ec-key.pem`
- **Purpose:** Legacy encrypted EC private key fixture.
- **Important symbols/config:** `BEGIN EC PRIVATE KEY`, `Proc-Type: 4,ENCRYPTED`, `DEK-Info: AES-128-CBC,...`.
- **Dependencies:** OpenSSL legacy PEM decryption (Proc-Type/DEK-Info path), EC key parser.
- **Integration role:** Confirms EC key support for legacy AES-128 PEM encryption headers.
- **Risks / study notes:** Legacy PEM encryption format is different from PKCS#8 encrypted key handling.

### `test-aes-128-key.pem`
- **Purpose:** Legacy encrypted RSA private key fixture (AES-128-CBC).
- **Important symbols/config:** `BEGIN RSA PRIVATE KEY`, `Proc-Type`, `DEK-Info: AES-128-CBC,...`.
- **Dependencies:** Legacy PEM decryption + RSA key parse.
- **Integration role:** Coverage for RSA + AES-128 legacy encryption combination.
- **Risks / study notes:** Large fixture; line-wrapping changes or CRLF conversion can break decoding.

### `test-aes-256-ec-key.pem`
- **Purpose:** Legacy encrypted EC private key fixture using AES-256.
- **Important symbols/config:** `DEK-Info: AES-256-CBC,...`.
- **Dependencies:** Same path as AES-128 EC, but different cipher suite.
- **Integration role:** Ensures cipher-selection logic handles AES-256 for EC PEM keys.
- **Risks / study notes:** Important for catching cipher whitelist/regression changes.

### `test-aes-256-key.pem`
- **Purpose:** Legacy encrypted RSA private key fixture using AES-256.
- **Important symbols/config:** `BEGIN RSA PRIVATE KEY`, `DEK-Info: AES-256-CBC,...`.
- **Dependencies:** Legacy PEM decryptor + RSA parser.
- **Integration role:** High-coverage stress fixture for RSA + AES-256 legacy PEM path.
- **Risks / study notes:** Very large test asset; accidental truncation likely silent until runtime parse.

### `test-ca-cert.pem`
- **Purpose:** Test CA certificate used to validate certificate-chain behavior.
- **Important symbols/config:** Self-issued test CA metadata (`CN=test`, `O=My Company Ltd`, Berkshire/Newbury fields), CA basic constraints in cert.
- **Dependencies:** X.509 certificate loader/validator in test stack.
- **Integration role:** Trust anchor for paired client/server cert fixtures.
- **Risks / study notes:** Expired dates and weak signature (`md5WithRSAEncryption`) are intentional legacy-test traits.

### `test-cert.p12`
- **Purpose:** PKCS#12 bundle fixture (binary) for combined key+cert import paths.
- **Important symbols/config:** ASN.1 PFX blob; dump includes human-readable tail with label `test-pkcs12`.
- **Dependencies:** PKCS#12 parser + password handling + cert/key extraction.
- **Integration role:** Exercises import from `.p12` containers versus separate PEM files.
- **Risks / study notes:** Binary blob not human-editable; requires exact password/config in tests.

### `test-ec-key-only-decrypted.der`
- **Purpose:** DER-encoded decrypted EC private key fixture.
- **Important symbols/config:** ASN.1 sequence containing EC private key fields and public key point.
- **Dependencies:** DER + EC key decoding.
- **Integration role:** Raw binary equivalent of PEM EC key fixture for format-cross tests.
- **Risks / study notes:** Useful for verifying parser parity between DER and PEM.

### `test-ec-key-only-decrypted.pem`
- **Purpose:** Unencrypted EC private key in PEM format.
- **Important symbols/config:** `BEGIN EC PRIVATE KEY` base64 content.
- **Dependencies:** PEM EC parser.
- **Integration role:** Canonical readable EC key fixture; likely paired with DER sibling.
- **Risks / study notes:** Good reference fixture when debugging EC import failures.

### `test-key-and-cert.pem`
- **Purpose:** Combined fixture containing encrypted RSA private key plus certificate text and PEM cert block.
- **Important symbols/config:** Legacy encrypted key (`DES-EDE3-CBC`), followed by OpenSSL certificate textual dump and `BEGIN CERTIFICATE`.
- **Dependencies:** Parser logic that can skip/handle mixed content in one file.
- **Integration role:** Tests “combined file” workflows where key and cert are colocated.
- **Risks / study notes:** Mixed human-readable cert dump can break naive parsers expecting only PEM blocks.

### `test-key-only-decrypted.der`
- **Purpose:** DER-encoded decrypted RSA private key fixture.
- **Important symbols/config:** Binary ASN.1 RSA private key structure.
- **Dependencies:** DER decoder + RSA key parser.
- **Integration role:** Non-PEM path coverage for RSA key loading.
- **Risks / study notes:** Acts as baseline against encrypted/PEM variants when isolating failures.

### `test-key-only-decrypted.pem`
- **Purpose:** Unencrypted RSA private key in PEM format.
- **Important symbols/config:** `BEGIN RSA PRIVATE KEY`; key modulus/exponent implied.
- **Dependencies:** PEM RSA parser.
- **Integration role:** Plain key-only control for tests that should not involve decryption.
- **Risks / study notes:** Compare against encrypted `test-key-only.pem` to separate decrypt vs parse issues.

### `test-key-only.pem`
- **Purpose:** Encrypted RSA key plus inline certificate metadata fixture.
- **Important symbols/config:** `DES-EDE3-CBC` encrypted key block; appended textual certificate dump for `test-client`.
- **Dependencies:** Legacy PEM decryption and mixed-content file scanning.
- **Integration role:** Likely used in tests that read cert+key material from a single source.
- **Risks / study notes:** Uses deprecated crypto/signature traits intentionally; not production-secure.

### `test-tpm2wrapped-key.pem`
- **Purpose:** TPM2-wrapped private key fixture.
- **Important symbols/config:** `BEGIN TSS2 PRIVATE KEY` block (TSS2 key format).
- **Dependencies:** TPM2/TSS-aware key loading path (if enabled) in NM crypto stack.
- **Integration role:** Ensures non-classic PEM key type handling and TPM integration plumbing.
- **Risks / study notes:** Environment-dependent behavior possible if TPM/TSS support is optional.

### `test2-cert.p12`
- **Purpose:** Second PKCS#12 bundle fixture for alternate identity/CA set.
- **Important symbols/config:** Binary PFX blob; tail includes label `test2-pkcs12`.
- **Dependencies:** PKCS#12 import/decrypt logic.
- **Integration role:** Provides parallel scenario to `test-cert.p12` to validate multi-fixture behavior.
- **Risks / study notes:** Distinct credentials/chain expected; wrong password aliasing can cause false negatives.

### `test2_ca_cert.pem`
- **Purpose:** Alternate CA certificate fixture (Red Hat/Westford identity fields).
- **Important symbols/config:** CA-like cert metadata (`CN=eaptest`, `OU=Engineering`), long-expired validity, md5WithRSA signature.
- **Dependencies:** X.509 trust/chain tests.
- **Integration role:** Trust anchor for `test2_*` client materials.
- **Risks / study notes:** Legacy signing/hash choices are for compatibility tests, not security validation.

### `test2_key_and_cert.pem`
- **Purpose:** Combined encrypted RSA key + certificate fixture for the `test2` chain.
- **Important symbols/config:** `DES-EDE3-CBC` key; appended OpenSSL cert text and PEM cert (`Subject CN=client`, issuer `eaptest`).
- **Dependencies:** Legacy PEM decryptor + combined-file parser + cert chain logic.
- **Integration role:** End-to-end combined identity material for second test profile.
- **Risks / study notes:** Same mixed-content parsing risk as other `*_key_and_cert.pem` fixtures.

### `test_ca_cert.der`
- **Purpose:** DER version of test CA certificate (`test_ca_cert.pem` counterpart).
- **Important symbols/config:** Binary X.509 cert with same subject/issuer family as `test_ca_cert.pem`.
- **Dependencies:** DER cert decoder.
- **Integration role:** Format-compatibility coverage (PEM vs DER certificate loading).
- **Risks / study notes:** Binary transport/editing safety is critical; any byte change invalidates cert.

### `test_ca_cert.pem`
- **Purpose:** Primary PEM CA certificate fixture for “test” namespace.
- **Important symbols/config:** `CN=test`, `OU=test`, CA extensions, historical validity window.
- **Dependencies:** PEM X.509 loading and trust-store test utilities.
- **Integration role:** Root CA for several `test_*` client/server cert fixtures.
- **Risks / study notes:** Cert is expired and weakly signed by modern standards; expected in regression tests.

### `test_key_and_cert.pem`
- **Purpose:** Combined encrypted RSA key + cert fixture (underscore naming variant of hyphenated family).
- **Important symbols/config:** `DES-EDE3-CBC` encrypted RSA key, plus certificate text and PEM cert for `test-client`.
- **Dependencies:** Combined PEM reader and legacy decryptor.
- **Integration role:** Filename-variant compatibility and historical fixture continuity in tests.
- **Risks / study notes:** Appears materially similar to `test-key-only.pem`/`test-key-and-cert.pem`; duplication can confuse fixture selection unless tests explicitly target names.

