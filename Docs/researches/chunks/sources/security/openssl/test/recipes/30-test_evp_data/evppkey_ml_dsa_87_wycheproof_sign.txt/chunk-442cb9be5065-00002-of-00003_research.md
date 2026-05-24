## Chunk `evppkey_ml_dsa_87_wycheproof_sign.txt` (bytes 262144–524288)

### Purpose
This chunk is a **data-driven OpenSSL EVP test vector segment** for **ML-DSA-87 signing** (FIPS-gated).  
It validates:
- deterministic signing against fixed known outputs,
- edge/internal-path behavior (sampling/rejection and rounding boundaries),
- malformed private-key import failures.

### Important symbols / configuration seen
- `FIPSversion = >=3.5.0`  
  - Entire block is gated to OpenSSL/FIPS versions with ML-DSA support.
- `Ctrl = message-encoding:1` and `Ctrl = deterministic:1`  
  - Enforces deterministic signature generation and specific message encoding mode.
- `Sign-Message = ML-DSA-87:<key-id>`  
  - Uses named keys like `ML_DSA_87_1`, `ML_DSA_87_6`, `ML_DSA_87_7`.
- `Input = ...` / `Output = ...`  
  - Fixed test vectors; output signatures are expected byte-for-byte.
- `KeyFromData = ML-DSA-87` + `Ctrl = hexpriv:...` + `Result = KEY_FROMDATA_ERROR`  
  - Negative tests for invalid secret key encodings (short/long/range violations).
- `PrivateKeyRaw = ...`  
  - Raw key material labels used by later `Sign-Message` cases.
- Case comments indicate targeted internals, e.g.:
  - `sample_in_ball requires ... SHAKE blocks`
  - `z_max below/above the limit`
  - `r0_max below/above the limit`
  - `h_ones below/above the limit`
  - `high_bits/low_bits called on the edge case`
  - `power_2_round returns a remainder of 4096`

### Dependencies
- OpenSSL `evp_test` recipe parser (test-file DSL).
- ML-DSA implementation in OpenSSL providers (likely FIPS/provider path).
- Key aliases defined earlier/later in this same file are required for referenced IDs.
- SHAKE-based internals are implicitly depended on by these vectors (comments map to internals).

### Integration role
- This chunk is part of `test/recipes/30-test_evp_data`, so it feeds regression/known-answer coverage for post-quantum signature codepaths.
- It complements basic sign/verify by asserting:
  - deterministic reproducibility,
  - boundary handling in rejection-sampling/bit decomposition paths,
  - robust parser/key-decoding rejection (`KEY_FROMDATA_ERROR`).

### Risks / fragility
- Extremely large hex payloads are typo-prone; one-byte drift causes opaque failures.
- Tight coupling to deterministic/internal behavior can break on implementation refactors even if externally valid.
- FIPS-version gating can silently skip coverage on older builds.
- Repetitive long vectors increase copy/paste risk across adjacent cases.

### Study notes
- Test-case numbering in comments (`#29`, `#30`, …) provides a map to specific edge scenarios.
- Many inputs are short structured 32-byte values acting as deterministic triggers for targeted internal branches.
- Negative key-import tests here are especially important: they validate boundary/range checks, not just signature correctness.
