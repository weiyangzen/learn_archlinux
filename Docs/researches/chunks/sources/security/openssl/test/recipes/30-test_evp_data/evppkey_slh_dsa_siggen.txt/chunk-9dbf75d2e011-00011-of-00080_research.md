## `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt` (chunk `00011/00080`)

### Purpose
This chunk is test-vector data for **EVP SLH-DSA signature generation** (SHAKE-256f parameter set), likely consumed by OpenSSL’s `evp_test` framework in recipe `30-test_evp_data`.

### Important symbols/config seen in this chunk
- `Sign-Message = SLH-DSA-SHAKE-256f:SLH_DSA_SHAKE_256f_96` and `_97`
- `Input = ...` / `Output = ...` very large hex vectors (message and expected signature output)
- `Ctrl = deterministic:1` (forces reproducible signing output)
- `Ctrl = message-encoding:1`
- `Ctrl = hexcontext-string:<hex...>` (explicit context binding for signature domain separation)
- `FIPSversion = >=3.6.0` (for `_96`) and `>=3.5.0` (for `_97`)
- `Security-Category = 5`
- `PrivateKeyRaw = ...` (raw key material for `_97`)
- `Extended-Test = 1` (marks long/heavy vector path)

### Dependencies and integration role
- Depends on EVP/provider support for:
  - `SLH-DSA-SHAKE-256f` key/sign operations
  - control commands above (`deterministic`, context/message-encoding controls)
- Version gates show compatibility differences across FIPS/provider versions.
- Integrates as conformance/regression coverage for deterministic siggen behavior and context-handling correctness.

### Risks / maintenance concerns
- Extremely large inline hex blobs are brittle (hard to review, easy to corrupt by whitespace/newline edits).
- Deterministic outputs can change if algorithm/provider internals or control semantics shift, causing noisy regressions.
- Multiple FIPS gates in one file increase matrix complexity and can hide silent coverage gaps if version predicates are wrong.

### Study notes
- This chunk is mostly payload, not logic; the key value is in the **control metadata** and **version gating** around vectors.
- The `_96` and `_97` cases appear to target slightly different capability/version paths (`>=3.6.0` vs `>=3.5.0`, plus `Extended-Test` and explicit raw key usage).
