### CHUNK Notes: `evppkey_ml_dsa_44_wycheproof_verify.txt` (partial)

**File:** [sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_dsa_44_wycheproof_verify.txt](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_dsa_44_wycheproof_verify.txt)

- **Purpose**
  - EVP test-vector data for ML-DSA-44 signature verification, derived from Wycheproof (`mldsa_*_standard_*_test.json`, version 1).
  - Exercises both valid verification paths and many malformed/edge-case signatures/contexts.

- **Important symbols / configuration**
  - `PublicKeyRaw = ML_DSA_44_1:ML-DSA-44:<hex>` defines a reusable public key fixture.
  - `Verify-Message-Public = ML-DSA-44:ML_DSA_44_1` selects verify operation with that key.
  - `FIPSversion = >=3.5.0` gates tests to FIPS/provider versions that support this behavior.
  - Common controls:
    - `Ctrl = message-encoding:1`
    - `Ctrl = deterministic:1`
    - `Ctrl = hexcontext-string:<hex>` in context-bound tests.
  - Expected outcomes:
    - implicit success when `Result` is absent,
    - `Result = VERIFY_ERROR` for invalid signatures,
    - `Result = PKEY_CTRL_ERROR` for invalid control input (e.g., too-long context).

- **Dependencies**
  - OpenSSL `evp_test` recipe parser/executor.
  - ML-DSA-44 implementation/provider availability.
  - FIPS-version-aware test execution logic.
  - Wycheproof-derived vector integrity (large hex payloads must remain exact).

- **Integration role**
  - Data file consumed by OpenSSL test recipe flow (`30-test_evp_data` family).
  - Validates verifier robustness against:
    - signature length faults (short/long),
    - bit flips in structured signature fields (`c_tilde`, `z[i]`, hints, last byte),
    - hint encoding/pathology cases (reordered, repeated, too many, non-zero padding),
    - context handling boundaries (empty, normal, max-like, too long),
    - high-iteration vector families (`takes N iteration(s)`).

- **Risks / fragility**
  - Extremely long hex blobs are error-prone during edits/rebases; single-byte drift changes semantics.
  - Distinguishing `VERIFY_ERROR` vs `PKEY_CTRL_ERROR` is semantically important.
  - This is `chunk 1/2`; tail is truncated mid-stream (case 51 not complete in this chunk), so conclusions are partial.

- **Study notes**
  - Baseline message `48656c6c6f20776f726c64` decodes to `"Hello world"`.
  - Context tests explicitly cover empty context, non-empty context (`"Context"`), and oversized context rejection.
  - Iteration-labeled vectors appear intended to stress verification over signatures produced with varying signer rejection-sampling effort; many are expected-pass vectors (no `Result` line).
