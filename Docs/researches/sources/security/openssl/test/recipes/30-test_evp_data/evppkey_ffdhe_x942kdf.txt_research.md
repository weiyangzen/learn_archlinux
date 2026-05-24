# Research: sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ffdhe_x942kdf.txt

Source group: `group-027169-ebb94dbcfc7b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ffdhe.txt`
- **Purpose:** EVP_PKEY DH/FFDHE regression vectors for RFC7919 groups (`ffdhe2048/3072/4096/6144/8192`), covering keypair consistency and deterministic shared-secret derivation.
- **Important symbols/config:** `KeyGen=dhKeyAgreement` with `Ctrl=group:ffdhe2048`; named `PrivateKey`/`PublicKey`; `PrivPubKeyPair` checks; `Derive` + `PeerKey`; optional `Ctrl=dh_pad:1` to force fixed-length padded output.
- **Dependencies:** OpenSSL EVP_PKEY derive path, DH parameter/group handling, PEM/DER key parser, test recipe parser keywords.
- **Integration role:** Baseline known-answer vectors validating FFDHE interoperability and behavior across multiple key sizes, including leading-zero/padding edge cases.
- **Risks:** Fragile to parser/control-name changes; padding behavior differences across providers could break expected `SharedSecret`; very large vectors increase maintenance and review cost.
- **Study notes:** Compare first 2048-bit padded vs unpadded derive outputs to understand `dh_pad`; verify symmetric derivation (`A->B == B->A`) for each group as the core invariant.

### `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ffdhe_x942kdf.txt`
- **Purpose:** Tests DH derive combined with X9.42 ASN.1 KDF (`X942KDF-ASN1`) on FFDHE keys, specifically padding interaction.
- **Important symbols/config:** `Ctrl=kdf-type:X942KDF-ASN1`, `kdf-outlen:32`, `kdf-digest:SHA-256`, `cekalg:AES-128-WRAP`; explicit `dh_pad` toggles; `FIPSversion >3.0.0` gate for behavior change.
- **Dependencies:** EVP_PKEY DH derive + KDF controls, FIPS provider/version gating, ASN.1 KDF parameter handling.
- **Integration role:** Guards provider semantics where X9.42 KDF implies/depends on padded shared secret representation.
- **Risks:** Version-gated expectations can drift if FIPS policy or provider checks change; control compatibility differences between legacy/default/fips providers.
- **Study notes:** Main assertion is same final 32-byte KDF output despite padding control permutations in allowed versions.

### `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_kdf_hkdf.txt`
- **Purpose:** HKDF known-answer and negative tests (RFC5869 vectors plus policy tests) via EVP_PKEY KDF interface.
- **Important symbols/config:** `PKEYKDF=HKDF`; `Ctrl.mode` (`EXTRACT_ONLY`, `EXPAND_ONLY`, `EXTRACT_AND_EXPAND`); `Ctrl.md`/`Ctrl.digest`; `IKM`/`salt`/`info`; expected errors (`KDF_DERIVE_ERROR`, `PKEY_CTRL_ERROR`) and `Reason`.
- **Dependencies:** HKDF implementation, digest implementations (SHA1/SHA256), provider availability (`Availablein`), FIPS policy checks (`key-check`, XOF rejection).
- **Integration role:** Confirms both correctness and policy enforcement paths (approved/unapproved operation signaling).
- **Risks:** Easy to misread mode semantics and input field names; FIPS behavior gated by `FIPSversion >=3.4.0` can produce environment-specific failures.
- **Study notes:** Useful map of mandatory vs optional controls: missing digest or IKM should fail, missing salt/info can still derive with defaults.

### `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_kdf_scrypt.txt`
- **Purpose:** Scrypt KDF known-answer vectors plus resource-failure case.
- **Important symbols/config:** `PKEYKDF=scrypt`; controls `pass`/`hexpass`, `salt`/`hexsalt`, cost params `N`, `r`, `p`; one test expects `KDF_DERIVE_ERROR` for very large `N`.
- **Dependencies:** EVP_PKEY scrypt KDF, memory allocator/resource limits, test parser handling numeric controls.
- **Integration role:** Verifies deterministic output across equivalent pass/salt encodings and checks graceful failure under high memory demand.
- **Risks:** OOM-related test can be platform-sensitive if limits differ; typo/case differences in controls (`N` vs `n`) are parser-sensitive.
- **Study notes:** Good reference for equivalent textual vs hex encodings yielding identical derived keys.

### `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_kdf_tls1_prf.txt`
- **Purpose:** TLS1-PRF KDF vectors (legacy `MD5-SHA1` and SHA256 variants), error paths, XOF rejection, and FIPS indicator tests.
- **Important symbols/config:** `PKEYKDF=TLS1-PRF` and lowercase alias `tls1-prf`; controls for `Secret`, `label`, `client_random`, `server_random`; expected `KDF_DERIVE_ERROR`/`KDF_CTRL_ERROR`; FIPS flags `digest-check`, `key-check`, `Unapproved`.
- **Dependencies:** TLS1-PRF KDF implementation, digest registry, provider policy checks, availability gates.
- **Integration role:** Covers both compatibility behavior for TLS key schedule derivation and regulatory-policy reporting in FIPS mode.
- **Risks:** Subtle distinction between control-time and derive-time failures; provider differences can affect reason strings and approval signaling.
- **Study notes:** The file demonstrates both strict rejection and “allow but mark unapproved” policy paths.

### `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_mismatch.txt`
- **Purpose:** Type-mismatch keypair validation tests (RSA private key paired with EC public keys).
- **Important symbols/config:** `PrivPubKeyPair` entries expecting `Result=KEYPAIR_TYPE_MISMATCH`; uses imported-style keys reused from other recipe datasets.
- **Dependencies:** EVP key type checking during keypair association; parser handling of mixed key material.
- **Integration role:** Ensures OpenSSL rejects structurally valid but algorithm-incompatible private/public key combinations.
- **Risks:** If key-type coercion logic changes, this can mask dangerous acceptance regressions.
- **Study notes:** Minimal but high-value guardrail test; focuses purely on type safety, not crypto correctness.

### `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_mismatch_ecx.txt`
- **Purpose:** Expanded mismatch matrix including ECX keys (`X25519`, `X448`) against classic EC and RSA combinations.
- **Important symbols/config:** `PrivateKey=Alice-25519/Alice-448/RSA-2048`; EC public keys; multiple `PrivPubKeyPair` all expecting `KEYPAIR_TYPE_MISMATCH`.
- **Dependencies:** EVP_PKEY keymgmt/type system across ECX, EC, and RSA domains.
- **Integration role:** Validates cross-family key-type isolation, especially between modern ECX key types and traditional EC.
- **Risks:** Provider/keymgmt refactors could accidentally permit mismatched pair checks if dispatch/type metadata is wrong.
- **Study notes:** Complements `evppkey_mismatch.txt` by covering newer key families and broader mismatch permutations.

### `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_rsa.txt`
- **Purpose:** Large RSA EVP_PKEY conformance suite: sign/verify/verifyrecover, digest edge cases, RSA-PSS, legacy MDC2 behavior, keygen bounds, and FIPS/XOF policy checks.
- **Important symbols/config:** `Sign/Verify/VerifyRecover`, `DigestSign/OneShotDigestSign`, `KeyGen=rsaEncryption`; controls like `digest:*`, `rsa_padding_mode:pss/x931`, `rsa_mgf1_md`, `rsa_pss_saltlen`; availability gates (`default`, `legacy`, `fips`) and version constraints.
- **Dependencies:** RSA keymgmt + signature implementations (PKCS#1 v1.5, PSS, legacy MDC2), digest implementations, provider policy engine, keygen parameter validation.
- **Integration role:** Core regression bed for RSA behavior across modern and legacy paths, including expected failures and policy enforcement.
- **Risks:** Extremely broad scope makes failures harder to localize; legacy-provider-only cases can be brittle in reduced builds; duplicated/near-duplicated negative tests may hide copy/paste mistakes.
- **Study notes:** Split mentally into sub-suites: basic RSA, MD5-SHA1 compatibility, MDC2 legacy semantics, RSA-PSS vectors, digest-sign API, keygen limits, FIPS restrictions.

