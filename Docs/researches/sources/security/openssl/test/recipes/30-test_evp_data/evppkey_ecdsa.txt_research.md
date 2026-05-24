# Research: sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ecdsa.txt

Source group: `group-027167-8477a4c83bd8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ecc.txt`

- **Purpose**
  - Large EVP test-vector suite for EC key agreement and EC keygen behavior across many named curves (NIST, SECG, ANSI X9.62 binary curves, WTLS curves).
  - Validates both normal ECDH and cofactor ECDH (`ecdh_cofactor_mode`) plus error-path handling.

- **Important symbols/configuration**
  - Core directives: `PrivateKey`, `PublicKey`, `PrivPubKeyPair`, `Derive`, `PeerKey`, `SharedSecret`.
  - Policy/version gates: `Availablein = default|fips`, `FIPSversion = >=...`, `Securitycheck = 1`, `Unapproved = 1`, `Security-Category = 0`.
  - Control hooks: `Ctrl=ecdh_cofactor_mode:1`, `Ctrl=group:P-256`, `Ctrl=key-check:0`, `CtrlInit=key-check:0`.
  - Negative expectations: `Result=DERIVE_ERROR|KEYOP_INIT_ERROR|KEYGEN_GENERATE_ERROR`, `Reason=point at infinity`.
  - Dedicated regression block: **“zero x-coord regression tests”** and final **EC keygen** checks.

- **Dependencies / integration role**
  - Consumed by OpenSSL EVP data-driven recipe framework (`30-test_evp_data`), exercising provider-backed EC operations.
  - Bridges default and FIPS provider behavior in one file, including indicator-callback paths.

- **Risks**
  - Very high maintenance surface (many long embedded key/signature vectors).
  - Subtle policy drift risk across FIPS versions (`>=3.4.0`, `>=3.6.0`) can silently invalidate expected outcomes.
  - Point-at-infinity/malicious peer vectors are security-critical; accidental edits would reduce negative-test coverage.

- **Study notes**
  - This file is best read as three test classes:  
    1) broad ECDH/cofactor correctness,  
    2) malformed/hostile peer handling,  
    3) FIPS security-policy/keygen enforcement.
  - Useful anchor terms for code tracing: `ecdh_cofactor_mode`, `key-check`, `Securitycheck`, `Unapproved`.

---

## FILE: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ecdh.txt`

- **Purpose**
  - ECDH-focused vector suite with many curve-specific random-key pairs plus known-answer tests from RFC sources.
  - Confirms bilateral derivation symmetry (Alice/Bob compute identical `SharedSecret`) and basic negative cases.

- **Important symbols/configuration**
  - Repeated pattern: `PrivPubKeyPair` + two-way `Derive` checks.
  - Compatibility gates: mostly `Availablein = default`; selective `FIPSversion` and `Security-Category` annotations.
  - Standards KAT section: **“ECDH KATs (from RFC 5114, 5903, 7027)”** with fixed secrets.
  - Negative check: mismatched curves via `PeerKeyValidate=...` with `Result = DERIVE_SET_PEER_ERROR`.

- **Dependencies / integration role**
  - Uses same EVP test harness grammar as other `30-test_evp_data` files.
  - Provides cross-curve and standards-interoperability confidence for `EVP_PKEY_derive` workflows.

- **Risks**
  - File length and repeated blocks (some duplicate derive cases appear intentionally) increase review difficulty.
  - Any change in parsing/validation strictness could alter expected failures in mismatch tests.
  - Weak-curve/FIPS behavior coupling can regress if policy checks move between init/derive stages.

- **Study notes**
  - Split mentally into: random-key curve sweep, RFC KATs, and one negative mismatch test.
  - Good artifact for comparing provider behavior on legacy curves (WTLS/X9.62 binary) vs NIST prime curves.

---

## FILE: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ecdsa.txt`

- **Purpose**
  - ECDSA verify/sign test corpus: normal verification, malformed signatures/inputs, digest API paths, and FIPS policy enforcement.
  - Includes both deterministic expected signatures (verify paths) and mismatch-expected signing paths.

- **Important symbols/configuration**
  - Verify path: `Verify`, `Ctrl = digest:...`, `Input`, `Output`, `Result = VERIFY_ERROR`.
  - Digest API path: `DigestVerify`, `DigestSign`, plus `OneShotDigestVerify`.
  - FIPS policy controls: `Availablein = fips`, `Securitycheck = 1`, `Unapproved = 1`, `CtrlInit = key-check:0|digest-check:0`, `FIPSversion`.
  - Curve/policy fixtures: named P-256 key, explicit-parameter EC key (`EC_EXPLICIT`), low-strength NIST key (`B-163`), non-NIST curve (`secp256k1`).
  - Extra compliance checks: BER-vs-DER signature rejection, disallowed XOF (`SHAKE256`), disallowed digest (`MD5`) in FIPS context.

- **Dependencies / integration role**
  - Exercises EVP signature stack (`Sign`/`Verify` and digest-sign wrappers) under default and FIPS providers.
  - Validates not just crypto correctness but provider policy decisions and indicator callback behavior.

- **Risks**
  - Signature encoding strictness tests are brittle if decoder permissiveness changes.
  - FIPS expected-error sites (`...INIT_ERROR`, `PKEY_CTRL_ERROR`, `KEYOP_ERROR`) depend on exact failure stage.
  - Explicit-vs-named curve policy tests are compliance-sensitive and easy to unintentionally weaken.

- **Study notes**
  - Read in layers:  
    1) core ECDSA verification sanity,  
    2) malformed/signature-format negatives,  
    3) FIPS allow/deny matrix + indicator-callback behavior.
  - Useful for auditing where policy is enforced: init-time vs operation-time vs ctrl-time.

