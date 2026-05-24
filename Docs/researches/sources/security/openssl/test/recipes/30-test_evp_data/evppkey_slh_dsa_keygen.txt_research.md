# Research: sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_keygen.txt

Source group: `group-027170-bc4f5220a908`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_rsa_common.txt`

- **Purpose:** Core RSA EVP_PKEY regression corpus for sign/verify/verify_recover/decrypt/derive error paths, padding modes (`pkcs1`, `none`, `oaep`, `pss`, `x931`), boundary ciphertext checks, and FIPS approval behavior.
- **Important symbols/config:**
  - Test grammar keys: `Sign`, `Verify`, `VerifyRecover`, `Decrypt`, `DigestSign`, `DigestVerify`, `KeyGen`, `Ctrl`, `CtrlInit`, `Result`, `Reason`, `Availablein`, `FIPSversion`, `Securitycheck`, `Unapproved`, `Security-Category`.
  - Embedded fixtures: multiple RSA keys (`RSA-512/1024/2048/2049/3072`, `RSA-PSS` variants) and explicit `PrivPubKeyPair` mappings.
  - Control knobs heavily exercised: `rsa_padding_mode`, `digest`, `rsa_pss_saltlen`, `rsa_mgf1_md`, `rsa_oaep_md`, `rsa_pkcs1_implicit_rejection`.
- **Dependencies:** OpenSSL EVP test data runner (`30-test_evp_data` harness), provider behavior differences (`default` vs `fips`), and stable deterministic vectors for zero-salt/no-padding cases.
- **Integration role:** Acts as the canonical RSA behavior contract for provider implementations, including legacy-compatibility allowances and FIPS 140-3 policy enforcement/indicator callback paths.
- **Risks:**
  - Very large static vectors make edits error-prone and hard to review.
  - Version-gated expectations (`FIPSversion`) can break when provider policy changes.
  - Security-sensitive edge tests (Bleichenbacher workaround, RSADP range checks) can regress silently if vectors drift from implementation.
- **Study notes:**
  - Read this with `evppkey_rsa_sigalg.txt` to separate raw RSA keyop behavior from sigalg-dispatch behavior.
  - Focus first on repeated negative-pattern blocks (`Result = ..._ERROR`) to understand policy boundaries.
  - The Bleichenbacher sections are especially important for side-channel-hardening semantics and synthetic-output expectations.

## `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_rsa_kem.txt`

- **Purpose:** Validates RSA KEM (`Kem = RSA`) encapsulate/decapsulate via `RSASVE`, including default-op behavior and FIPS short-key rejection.
- **Important symbols/config:**
  - `Kem`, `KeyName`, `Op`, `Input`, `Output`, `Result`.
  - Version gates: `FIPSversion >=3.5.0` for default KEM op checks; `>=3.4.0` for FIPS security checks.
  - Includes explicit `RSA-2048` and `RSA-512` private keys; public key only where needed.
- **Dependencies:** EVP KEM plumbing in OpenSSL providers, FIPS security checks, and deterministic known-answer vectors for decapsulation.
- **Integration role:** Narrow, focused conformance file for RSA-KEM path separate from the broader RSA sign/decrypt matrix in `evppkey_rsa_common.txt`.
- **Risks:**
  - Small corpus: easy to miss behavior changes outside listed scenarios.
  - KEM defaults are version-sensitive; backward compatibility expectations can be fragile.
- **Study notes:**
  - Use as a minimal reproducible map for RSA KEM API behavior.
  - Compare failing `RSA-512` FIPS cases with analogous small-key blocks in `evppkey_rsa_common.txt`.

## `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_rsa_sigalg.txt`

- **Purpose:** Tests RSA **signature-algorithm dispatch** (e.g., `RSA-SHA1`, `RSA-SHA512-224`) versus raw RSA keyops, including `Sign-Message`/`Verify-Message` APIs and digest-specific constraints.
- **Important symbols/config:**
  - Sigalg form `Alg:Key` (e.g., `Sign = RSA-SHA1:RSA-2048`).
  - APIs covered: `Sign`, `Verify`, `VerifyRecover`, plus message APIs `Sign-Message`.
  - `Availablein = default` and `FIPSversion` gates distinguish provider policy and approved digest sets.
- **Dependencies:** EVP signature algorithm fetch/dispatch layer, provider-specific digest approvals, and shared RSA key fixtures.
- **Integration role:** Complements `evppkey_rsa_common.txt` by validating sigalg naming/dispatch semantics and high-level message-sign entry points.
- **Risks:**
  - Behavior can shift with provider digest policy updates (especially FIPS-gated digests).
  - Copy-shared vectors with other files may hide accidental divergence if updated in only one place.
- **Study notes:**
  - Key distinction: this file validates “sigalg identity + API path”, not just mathematical RSA operation correctness.
  - Good place to trace compatibility between old-style RSA usage and explicit sigalg names.

## `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_keygen.txt`

- **Purpose:** ACVP-derived deterministic key-generation KATs for SLH-DSA parameter sets (`SHA2/SHAKE`, `128/192/256`, `s/f`) with expected public/private material checks.
- **Important symbols/config:**
  - `KeyGen = SLH-DSA-*`, `Ctrl = hexseed`, `CtrlOut = hexpub/hexpriv`.
  - Per-case identifiers via `KeyName = tcId*`.
  - FIPS gates (`>=3.5.0`) plus `Security-Category` checks (`>=3.6.0`) for category validation.
- **Dependencies:** SLH-DSA provider implementation, deterministic seed-expansion behavior, and EVP keygen control/ctrlout support.
- **Integration role:** Serves as large KAT matrix anchoring post-quantum signature keygen correctness and FIPS categorization in EVP data tests.
- **Risks:**
  - Massive vector volume increases maintenance burden and typo risk.
  - Any internal derivation change (intentional or accidental) invalidates many fixed outputs at once.
- **Study notes:**
  - Treat as ACVP projection replay: each `tcId` is an independent deterministic seed/output assertion.
  - Prioritize understanding naming taxonomy (`SHA2/SHAKE`, `s/f`, security categories) before debugging individual mismatches.

