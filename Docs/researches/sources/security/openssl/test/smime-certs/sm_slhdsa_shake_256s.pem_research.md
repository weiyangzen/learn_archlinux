# Research: sources/security/openssl/test/smime-certs/sm_slhdsa_shake_256s.pem

Source group: `group-027219-109ba765adf6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/test/smime-certs/badrsa.pem`
- **Purpose:** Negative test vector: standalone X.509 cert intended to represent a problematic/“bad” RSA S/MIME cert.
- **Important symbols/config:** Certificate only (no private key); subject/email appears S/MIME-oriented (`alice@smime.example` visible in encoded payload).
- **Dependencies/integration:** Consumed by S/MIME/X.509 verification tests that exercise rejection/error paths.
- **Risks:** Easy to accidentally treat as normal fixture; semantics of “bad” are implicit in filename, not documented in-file.
- **Study notes:** Run `openssl x509 -in badrsa.pem -text -noout` to pin exactly which constraints/fields make it “bad”.

### `sources/security/openssl/test/smime-certs/ca.cnf`
- **Purpose:** OpenSSL config driving deterministic test CA/EE certificate generation.
- **Important symbols/config:** `[req]`, `[req_distinguished_name]`, and extension profiles (`usr_rsa_cert`, `signer_cert`, `dh_cert`, `kem_cert`, `codesign_cert`, `v3_ca`); `commonName = $ENV::CN`; `prompt = no`.
- **Dependencies/integration:** Used by `mksmime-certs.sh` via `OPENSSL_CONF`; extension sections map directly to generated cert families.
- **Risks:** Extension mismatch can silently break test intent (e.g., wrong `keyUsage`/`extendedKeyUsage`).
- **Study notes:** Treat this as the policy source of truth for cert capabilities in this fixture set.

### `sources/security/openssl/test/smime-certs/csrsa1.pem`
- **Purpose:** Combined RSA private key + code-signing EE certificate fixture.
- **Important symbols/config:** Dual PEM blocks (`PRIVATE KEY` then `CERTIFICATE`); generated with `codesign_cert` profile (includes code-signing EKU by config).
- **Dependencies/integration:** Signed by `smroot.pem`; created by `mksmime-certs.sh`; used where RSA code-signing identity is needed.
- **Risks:** Private key committed in repo (acceptable for tests only).
- **Study notes:** Compare with `smrsa*.pem` to see EKU-driven behavior differences.

### `sources/security/openssl/test/smime-certs/mksmime-certs.sh`
- **Purpose:** Rebuild script for the S/MIME cert corpus in this directory.
- **Important symbols/config:** `gen()` wrapper using `openssl x509 -new -force_pubkey`; `OPENSSL_CONF=./ca.cnf`; generates RSA/DSA/EC/DH and PQ (ML-DSA, SLH-DSA, ML-KEM) artifacts.
- **Dependencies/integration:** Depends on `../../apps/openssl`, `ca.cnf`, and seed keys from `../certs/*`; outputs all `sm*.pem` fixtures.
- **Risks:** Non-hermetic relative paths; algorithm availability/provider differences can break PQ generation; commented legacy `smec3` path is intentionally frozen.
- **Study notes:** This file explains provenance and intended profile for nearly every PEM in this group.

### `sources/security/openssl/test/smime-certs/sm_mldsa44.pem`
- **Purpose:** PQ signature fixture (ML-DSA-44) with private key + certificate.
- **Important symbols/config:** Created via `genpkey -algorithm ML-DSA-44` and signed using `signer_cert`.
- **Dependencies/integration:** Requires OpenSSL build/provider with ML-DSA support; chained to `smroot.pem`.
- **Risks:** Provider/algorithm availability is environment-sensitive.
- **Study notes:** Use as baseline for post-quantum signer path tests.

### `sources/security/openssl/test/smime-certs/sm_mlkem512.pem`
- **Purpose:** PQ KEM fixture (ML-KEM-512) with key + cert.
- **Important symbols/config:** Generated with `ML-KEM-512`; cert profile is `kem_cert` (key encipherment-oriented).
- **Dependencies/integration:** Requires PQ KEM support in active providers.
- **Risks:** Failure modes differ from signature certs; easy to misuse in signing tests.
- **Study notes:** Pair with `sm_mlkem768.pem` to compare security level variants.

### `sources/security/openssl/test/smime-certs/sm_mlkem768.pem`
- **Purpose:** Higher-tier PQ KEM fixture (ML-KEM-768).
- **Important symbols/config:** Same generation model as 512 variant, different algorithm/security level.
- **Dependencies/integration:** Same KEM/profile chain (`kem_cert`, `smroot.pem`).
- **Risks:** Test portability depends on PQ algorithm enablement.
- **Study notes:** Useful for coverage of algorithm-specific OIDs/size handling.

### `sources/security/openssl/test/smime-certs/sm_slhdsa_sha2_128s.pem`
- **Purpose:** PQ signature fixture for SLH-DSA-SHA2-128s.
- **Important symbols/config:** Small key/cert artifact, generated with `signer_cert`.
- **Dependencies/integration:** Needs SLH-DSA implementation present in provider stack.
- **Risks:** Minimal in-file metadata; behavior inferred from naming/script.
- **Study notes:** Validate with `openssl pkey -text` and `x509 -text` when debugging algorithm dispatch.

### `sources/security/openssl/test/smime-certs/sm_slhdsa_shake_128s.pem`
- **Purpose:** PQ signature fixture for SLH-DSA-SHAKE-128s.
- **Important symbols/config:** Key + cert pair; SHAKE variant of SLH-DSA.
- **Dependencies/integration:** Provider support for this exact variant is required.
- **Risks:** Variant confusion (SHA2 vs SHAKE) can cause false test assumptions.
- **Study notes:** Compare against `sm_slhdsa_sha2_128s.pem` and `_shake_256s.pem`.

### `sources/security/openssl/test/smime-certs/sm_slhdsa_shake_256s.pem`
- **Purpose:** PQ signature fixture for SLH-DSA-SHAKE-256s.
- **Important symbols/config:** Key + cert with stronger variant naming.
- **Dependencies/integration:** Same root chain and signer profile model.
- **Risks:** Algorithm support matrix differs by build/runtime provider config.
- **Study notes:** Good for ensuring OID/parameter parsing across SLH-DSA variants.

### `sources/security/openssl/test/smime-certs/smdh.pem`
- **Purpose:** X9.42 DH end-entity fixture for key-agreement-focused S/MIME tests.
- **Important symbols/config:** DH private key + cert; generated from DHX params and `dh_cert` extension.
- **Dependencies/integration:** Produced by script via transient `dhp.pem`; signed by `smroot.pem`.
- **Risks:** DH-specific usage constraints differ from signing certs; misuse can hide policy errors.
- **Study notes:** Inspect `keyUsage` to confirm keyAgreement-only expectations.

### `sources/security/openssl/test/smime-certs/smdsa1.pem`
- **Purpose:** DSA signer fixture #1 (key + cert).
- **Important symbols/config:** DSA private key and cert chain to `smroot.pem`; signer profile intended.
- **Dependencies/integration:** Generated from shared DSA key source in `../certs`.
- **Risks:** Multiple DSA fixtures may be near-duplicates, reducing test diversity.
- **Study notes:** Compare pubkeys across `smdsa1/2/3` to confirm uniqueness or intentional reuse.

### `sources/security/openssl/test/smime-certs/smdsa2.pem`
- **Purpose:** DSA signer fixture #2.
- **Important symbols/config:** Same structural format as `smdsa1.pem`.
- **Dependencies/integration:** Same CA and generation flow.
- **Risks:** Potential drift between script subject strings and checked-in cert subjects over time.
- **Study notes:** Verify CN/serial differences if tests depend on identity distinctions.

### `sources/security/openssl/test/smime-certs/smdsa3.pem`
- **Purpose:** DSA signer fixture #3.
- **Important symbols/config:** DSA key + cert, similar profile as other DSA fixtures.
- **Dependencies/integration:** Rooted at `smroot.pem`.
- **Risks:** High similarity can mask copy/paste mistakes in tests.
- **Study notes:** Keep this as third DSA identity input for chain/selection edge cases.

### `sources/security/openssl/test/smime-certs/smdsap.pem`
- **Purpose:** Standalone DSA parameter set fixture.
- **Important symbols/config:** `BEGIN DSA PARAMETERS` block only (no key/cert).
- **Dependencies/integration:** Used where explicit domain parameters are needed for DSA key operations.
- **Risks:** Legacy format; some modern paths may ignore/forbid explicit parameter use.
- **Study notes:** Useful to test parameter parsing independently from certificate handling.

### `sources/security/openssl/test/smime-certs/smec1.pem`
- **Purpose:** EC signer fixture #1.
- **Important symbols/config:** EC private key + cert; signer-compatible usage profile.
- **Dependencies/integration:** Signed by `smroot.pem`; generated by script with `signer_cert`.
- **Risks:** Curve details are implicit unless decoded.
- **Study notes:** Decode with `openssl pkey -text` to confirm curve and point format assumptions.

### `sources/security/openssl/test/smime-certs/smec2.pem`
- **Purpose:** EC signer fixture #2.
- **Important symbols/config:** Same composite format as `smec1.pem`, different key material.
- **Dependencies/integration:** Same CA/profile path.
- **Risks:** Similar fixtures may lead to redundant tests unless identity/serial differences are asserted.
- **Study notes:** Compare cert subjects/serials to ensure expected multi-recipient behavior.

### `sources/security/openssl/test/smime-certs/smec3.pem`
- **Purpose:** Legacy EC fixture preserved for decrypt-compatibility tests.
- **Important symbols/config:** Key + cert with older issuance period; not regenerated by current script path.
- **Dependencies/integration:** Explicitly referenced by script comments as intentionally non-renewed.
- **Risks:** Expiration/legacy attributes are intentional but can confuse new maintainers.
- **Study notes:** Treat as frozen compatibility artifact, not as current policy exemplar.

### `sources/security/openssl/test/smime-certs/smroot.pem`
- **Purpose:** Local S/MIME RSA root CA (private key + self-signed cert) for this fixture ecosystem.
- **Important symbols/config:** `v3_ca`-style CA capabilities; anchor used to sign most EE certs.
- **Dependencies/integration:** Central trust anchor for `sm*` certificates and chain verification tests.
- **Risks:** Embedded CA private key is test-only; accidental external reuse would be unsafe.
- **Study notes:** First file to inspect when chain validation fails across this directory.

### `sources/security/openssl/test/smime-certs/smrsa1.pem`
- **Purpose:** RSA S/MIME EE signer/encryption fixture #1.
- **Important symbols/config:** Combined RSA key + cert; issued by `smroot.pem` with `usr_rsa_cert` profile.
- **Dependencies/integration:** Core baseline RSA fixture for S/MIME tests.
- **Risks:** `usr_rsa_cert` includes multi-usage flags; tests should assert intended usage explicitly.
- **Study notes:** Use as canonical RSA EE example in this set.

### `sources/security/openssl/test/smime-certs/smrsa1024.pem`
- **Purpose:** RSA-1024 legacy-strength fixture for boundary/compatibility testing.
- **Important symbols/config:** Smaller RSA key/cert than `smrsa1/2/3`.
- **Dependencies/integration:** Same root chain model.
- **Risks:** Weak key size by modern policy; tests must ensure this remains non-production-only.
- **Study notes:** Useful for policy enforcement paths (accept/reject based on minimum key size).

### `sources/security/openssl/test/smime-certs/smrsa2.pem`
- **Purpose:** RSA EE fixture #2 (different key size/material from #1).
- **Important symbols/config:** Combined key+cert; generated under `usr_rsa_cert`.
- **Dependencies/integration:** Same signing root and extension policy as other RSA EE files.
- **Risks:** Similar naming can lead to wrong fixture selection in tests.
- **Study notes:** Keep alongside #1/#3 for multi-key RSA coverage.

### `sources/security/openssl/test/smime-certs/smrsa3-cert.pem`
- **Purpose:** Certificate-only extraction of RSA EE #3.
- **Important symbols/config:** Contains only `CERTIFICATE` block (no key).
- **Dependencies/integration:** Derived from `smrsa3.pem` by script (`openssl x509 -in smrsa3.pem > smrsa3-cert.pem`).
- **Risks:** Can be mistaken for full signer identity if paired key is not supplied.
- **Study notes:** Useful for APIs that take cert and key in separate files.

### `sources/security/openssl/test/smime-certs/smrsa3-key.pem`
- **Purpose:** Private-key-only extraction of RSA EE #3.
- **Important symbols/config:** Contains only `PRIVATE KEY` block.
- **Dependencies/integration:** Derived from `smrsa3.pem` (`openssl pkey -in smrsa3.pem > smrsa3-key.pem`).
- **Risks:** Key-only artifact requires explicit cert pairing; easy source of test wiring mistakes.
- **Study notes:** Pair with `smrsa3-cert.pem` to validate split-input code paths.

### `sources/security/openssl/test/smime-certs/smrsa3.pem`
- **Purpose:** RSA EE fixture #3 in combined key+cert form.
- **Important symbols/config:** Full identity bundle; source for split `smrsa3-{cert,key}.pem`.
- **Dependencies/integration:** Generated and signed via same RSA EE flow as `smrsa1/2`.
- **Risks:** Duplicate representation (combined + split files) can diverge if regenerated partially.
- **Study notes:** Regeneration should rebuild all three (`smrsa3.pem`, `smrsa3-cert.pem`, `smrsa3-key.pem`) together.

