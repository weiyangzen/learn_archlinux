# Research: sources/security/openssl/test/certs/x509-req-detect-invalid-version.pem

Source group: `group-027109-cb609793cfd4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/test/certs/serverkey.pem`
- **Purpose:** RSA private key fixture for server/leaf cert tests.
- **Important content:** Unencrypted PKCS#8 private key (`BEGIN PRIVATE KEY`), matches modulus used by timing/server cert fixtures.
- **Dependencies/integration:** Paired by tests that need a known key for signing/check-key/handshake-style validation.
- **Risks/study notes:** Test secret only; never reuse externally. Duplicate key material appears in other files (`timing-key.pem`), so fixture coupling is intentional.

### `sources/security/openssl/test/certs/setup.sh`
- **Purpose:** Main cert-fixture generator script for OpenSSL test PKI matrix.
- **Important symbols/config:** Heavy use of `mkcert.sh` subcommands (`genroot`, `genca`, `genee`, `genpc`, `geneealt`, etc.) and env overrides (`DAYS`, `OPENSSL_SIGALG`, `OPENSSL_KEYBITS`, `OPENSSL_KEYALG`, `NC`, `REQMASK`).
- **Dependencies/integration:** Depends on Bash features (process substitution), `openssl` CLI, and `mkcert.sh`; emits many trust/EKU/security-level variants consumed by verify/x509/purpose/name-constraints/proxy/alg tests.
- **Risks/study notes:** Regeneration is sensitive to OpenSSL defaults/version/provider availability; many fixtures encode negative cases (expired, weak, bad constraints) that must stay deterministic.

### `sources/security/openssl/test/certs/sm2-ca-cert.pem`
- **Purpose:** SM2 CA certificate fixture.
- **Important content:** Self-issued CA cert using SM2/SM3-era OIDs (`1.2.156.10197.1.501` signature family).
- **Dependencies/integration:** Trust anchor for SM2 cert-chain/signature tests.
- **Risks/study notes:** Region/algorithm-specific path; requires SM2-enabled build/provider.

### `sources/security/openssl/test/certs/sm2-csr.pem`
- **Purpose:** SM2 certificate signing request fixture.
- **Important content:** CSR with SM2 public key and SM2 signature; distinct subject fields from other SM2 certs.
- **Dependencies/integration:** Used by req/CSR parsing and verification tests.
- **Risks/study notes:** Not necessarily tied to `sm2.pem`; treat as standalone CSR test vector.

### `sources/security/openssl/test/certs/sm2-pub.key`
- **Purpose:** SM2 public key fixture.
- **Important content:** SPKI-form public key matching `sm2.key`.
- **Dependencies/integration:** Used by public-key import/compare/signature-verify paths.
- **Risks/study notes:** Useful for isolating pubkey handling from certificate parsing.

### `sources/security/openssl/test/certs/sm2-root.crt`
- **Purpose:** Alternate filename copy of SM2 root cert.
- **Important content:** Same certificate body as `sm2-ca-cert.pem`.
- **Dependencies/integration:** Exercises `.crt` path/loader behavior or legacy naming expectations.
- **Risks/study notes:** Duplication can hide drift if one file is regenerated and the other is not.

### `sources/security/openssl/test/certs/sm2-root.key`
- **Purpose:** SM2 root CA private key fixture.
- **Important content:** Unencrypted EC/SM2 private key.
- **Dependencies/integration:** Signs SM2 leaf/intermediate fixtures.
- **Risks/study notes:** Test secret; keep isolated from any production material.

### `sources/security/openssl/test/certs/sm2.key`
- **Purpose:** SM2 leaf/private key fixture.
- **Important content:** Private key matching `sm2-pub.key`; used for SM2 signing cases.
- **Dependencies/integration:** Paired with SM2 cert/CSR tests.
- **Risks/study notes:** Another committed test private key; expected but security scanners may flag it.

### `sources/security/openssl/test/certs/sm2.pem`
- **Purpose:** SM2 end-entity certificate fixture.
- **Important content:** Issued by SM2 CA; includes standard v3 extensions and SM2 signature algorithm.
- **Dependencies/integration:** Consumed by chain validation and algorithm-specific verify tests.
- **Risks/study notes:** Long validity and static serial/date values are test-oriented, not policy-oriented.

### `sources/security/openssl/test/certs/some-names1.pem`
- **Purpose:** Stress fixture with very large subject/SAN name sets.
- **Important content:** Hundreds of DNS/email-style identities plus large extension payload.
- **Dependencies/integration:** Exercises name parsing, memory bounds, and hostname/email matching loops.
- **Risks/study notes:** High-size ASN.1 object; useful for regression against O(n²)/overflow bugs.

### `sources/security/openssl/test/certs/some-names2.pem`
- **Purpose:** Larger SAN-focused stress cert variant.
- **Important content:** Minimal subject, extremely large SAN list (more entries than `some-names1`).
- **Dependencies/integration:** Targets SAN iteration/scaling behavior independently of huge DN.
- **Risks/study notes:** Good probe for parser limits and performance hotspots.

### `sources/security/openssl/test/certs/some-names3.pem`
- **Purpose:** Large subject-name stress cert (DN-heavy counterpart).
- **Important content:** Massive DN with many email RDN attributes; comparatively simpler extension profile.
- **Dependencies/integration:** Exercises subject DN canonicalization, compare, and rendering paths.
- **Risks/study notes:** Helps separate DN-path failures from SAN-path failures.

### `sources/security/openssl/test/certs/sroot+anyEKU.pem`
- **Purpose:** Trusted-root variant with positive `anyExtendedKeyUsage` trust attribute.
- **Important content:** `BEGIN TRUSTED CERTIFICATE` wrapper (OpenSSL-specific trusted object).
- **Dependencies/integration:** Used in trust-purpose resolution tests.
- **Risks/study notes:** OpenSSL-specific trust metadata; non-OpenSSL tools may ignore or mishandle it.

### `sources/security/openssl/test/certs/sroot+clientAuth.pem`
- **Purpose:** Trusted-root variant explicitly trusted for client auth.
- **Important content:** Same core cert as `sroot-*` family, different trust blob.
- **Dependencies/integration:** Purpose checking for clientAuth acceptance.
- **Risks/study notes:** Distinguish certificate EKU from external trust attributes in expected behavior.

### `sources/security/openssl/test/certs/sroot+serverAuth.pem`
- **Purpose:** Trusted-root variant explicitly trusted for server auth.
- **Important content:** OpenSSL trusted-certificate metadata appended to root cert.
- **Dependencies/integration:** TLS server-purpose trust-path tests.
- **Risks/study notes:** Trust metadata portability is limited across ecosystems.

### `sources/security/openssl/test/certs/sroot-anyEKU.pem`
- **Purpose:** Trusted-root variant with rejected `anyEKU` semantics (negative trust case).
- **Important content:** Same base root cert; reject-oriented trust settings.
- **Dependencies/integration:** Negative-purpose tests where broad EKU trust must be denied.
- **Risks/study notes:** Easy to confuse with `sroot+anyEKU`; filename sign is semantically significant.

### `sources/security/openssl/test/certs/sroot-cert.pem`
- **Purpose:** Plain root CA certificate fixture (non-trusted-wrapper form).
- **Important content:** Self-signed CA cert with serverAuth EKU extension present.
- **Dependencies/integration:** Baseline trust-anchor input for tests that do not use trusted PEM metadata.
- **Risks/study notes:** Date window differs from some trusted variants, so assertions must target the right fixture.

### `sources/security/openssl/test/certs/sroot-clientAuth.pem`
- **Purpose:** Alternate trusted-root clientAuth variant (without `+` in filename).
- **Important content:** Same cert core, OpenSSL trust metadata present.
- **Dependencies/integration:** Compatibility/legacy naming coverage in test harness.
- **Risks/study notes:** Near-duplicate with `sroot+clientAuth.pem`; naming ambiguity can cause wrong fixture selection.

### `sources/security/openssl/test/certs/sroot-serverAuth.pem`
- **Purpose:** Alternate trusted-root serverAuth variant (without `+` in filename).
- **Important content:** Trusted PEM with purpose-specific trust settings.
- **Dependencies/integration:** Purpose evaluation and fixture-lookup compatibility.
- **Risks/study notes:** Same duplication concern as other `sroot` naming variants.

### `sources/security/openssl/test/certs/subinterCA-ss.pem`
- **Purpose:** Self-signed subordinate-CA-style certificate fixture.
- **Important content:** Subject/issuer both `subinterCA`; CA extensions set.
- **Dependencies/integration:** Tests around self-signed-but-not-root chain handling.
- **Risks/study notes:** Important negative/control case: self-signed intermediates should not be auto-trusted.

### `sources/security/openssl/test/certs/subinterCA.key`
- **Purpose:** RSA private key corresponding to subinterCA certs.
- **Important content:** PKCS#1 RSA private key (`BEGIN RSA PRIVATE KEY`).
- **Dependencies/integration:** Pairs with `subinterCA.pem` / `subinterCA-ss.pem`.
- **Risks/study notes:** Static test key; scanners will flag by design.

### `sources/security/openssl/test/certs/subinterCA.pem`
- **Purpose:** Sub-intermediate CA cert issued by another intermediate (`interCA`).
- **Important content:** CA cert with issuer `interCA`, subject `subinterCA`.
- **Dependencies/integration:** Used with `untrusted.pem` chain-building fixtures.
- **Risks/study notes:** Chain correctness depends on providing proper untrusted intermediates in verify calls.

### `sources/security/openssl/test/certs/tab-in-dn.pem`
- **Purpose:** Certificate containing a tab character in DN.
- **Important content:** Subject/issuer CN includes `\t` (`Test<TAB>TAB`), ED25519 key/signature.
- **Dependencies/integration:** DN escaping/canonicalization/printing tests.
- **Risks/study notes:** String-normalization edge case; parser vs renderer behavior can diverge.

### `sources/security/openssl/test/certs/tab-in-dn.text`
- **Purpose:** Expected textual decode for `tab-in-dn.pem`.
- **Important content:** Shows escaped DN (`CN=Test\09TAB`) and full cert dump.
- **Dependencies/integration:** Golden output for x509 text rendering regression checks.
- **Risks/study notes:** Sensitive to formatting changes in `openssl x509 -text`; can fail across output-style updates.

### `sources/security/openssl/test/certs/timing-cert.pem`
- **Purpose:** Server leaf cert fixture used for timing/checkend-related verification tests.
- **Important content:** CN/SAN `server.example`; signed with RSA root chain; fixed validity window.
- **Dependencies/integration:** Pairs with `timing-key.pem` and likely root fixtures for date-boundary assertions.
- **Risks/study notes:** Time-sensitive tests must use controlled clock assumptions.

### `sources/security/openssl/test/certs/timing-key.pem`
- **Purpose:** Private key for `timing-cert.pem`.
- **Important content:** Same key material as `serverkey.pem`.
- **Dependencies/integration:** Lets timing tests operate without key regeneration.
- **Risks/study notes:** Intentional key reuse across fixtures; don’t treat as unique identity.

### `sources/security/openssl/test/certs/untrusted.pem`
- **Purpose:** Bundle of intermediate + leaf certs intended as untrusted chain input.
- **Important content:** Two concatenated certs (`subinterCA`, `leaf`), no trust-anchor cert.
- **Dependencies/integration:** Used with `openssl verify -untrusted` style tests to build paths to an external trusted root.
- **Risks/study notes:** File order and chain composition matter for deterministic path-building outcomes.

### `sources/security/openssl/test/certs/v3-certs-RC2.p12`
- **Purpose:** PKCS#12 fixture using legacy RC2-based protection.
- **Important content:** Binary DER `.p12` container; not PEM text.
- **Dependencies/integration:** PKCS#12 import/decrypt tests, especially legacy-cipher/provider behavior.
- **Risks/study notes:** RC2 may require legacy provider support; failures can be environment-dependent.

### `sources/security/openssl/test/certs/v3-certs-TDES.p12`
- **Purpose:** PKCS#12 fixture using 3DES-based protection.
- **Important content:** Binary DER `.p12` container similar to RC2 variant but different crypto profile.
- **Dependencies/integration:** Compares behavior across supported/legacy PKCS#12 encryption schemes.
- **Risks/study notes:** Useful baseline when RC2 is disabled; still legacy strength.

### `sources/security/openssl/test/certs/wrongcert.pem`
- **Purpose:** Certificate intentionally paired with `wrongkey.pem` in mismatch/error-path tests.
- **Important content:** Self-signed root-like RSA cert (`Wrong Root CA`).
- **Dependencies/integration:** Used by key/cert mismatch validation checks.
- **Risks/study notes:** Should trigger negative outcomes when compared against unrelated keys/certs.

### `sources/security/openssl/test/certs/wrongkey.pem`
- **Purpose:** Private key intended for mismatch scenarios.
- **Important content:** RSA private key corresponding to `wrongcert.pem` (not other fixtures).
- **Dependencies/integration:** Negative tests for `x509 -checkkey`, request signing mismatch, etc.
- **Risks/study notes:** Keep mismatch pairings explicit in tests to avoid false positives.

### `sources/security/openssl/test/certs/x509-check-key.pem`
- **Purpose:** Positive control private key for x509 check-key/request workflows.
- **Important content:** RSA PKCS#8 key matching `x509-check.csr`.
- **Dependencies/integration:** Used where key/CSR public key equality must pass.
- **Risks/study notes:** Pair this with wrong-key fixtures to validate both pass and fail paths.

### `sources/security/openssl/test/certs/x509-check.csr`
- **Purpose:** CSR fixture for `x509-check` tests.
- **Important content:** Subject `x509-check-test`; public key matches `x509-check-key.pem`.
- **Dependencies/integration:** Exercises CSR parse/signature/key-consistency logic.
- **Risks/study notes:** Good anchor for deterministic check-key assertions.

### `sources/security/openssl/test/certs/x509-req-detect-invalid-version.pem`
- **Purpose:** CSR crafted for invalid-version detection.
- **Important content:** Request is syntactically valid PEM/ASN.1 container but version field is nonstandard for CSR expectations.
- **Dependencies/integration:** Regression test for strict request-version validation in `req`/x509 request paths.
- **Risks/study notes:** Important parser hardening fixture: catches permissive decoders accepting malformed CSR metadata.

