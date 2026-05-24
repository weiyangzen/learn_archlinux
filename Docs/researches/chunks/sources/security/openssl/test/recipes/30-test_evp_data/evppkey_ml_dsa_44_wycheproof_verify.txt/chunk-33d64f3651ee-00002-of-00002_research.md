### Chunk Notes: `evppkey_ml_dsa_44_wycheproof_verify.txt` (bytes 262144–437289)

**Purpose**
- This chunk is a late segment of ML-DSA-44 verify-vector coverage (cases `#52`–`#80`) for OpenSSL EVP data tests.
- It stress-tests boundary behavior, malformed key handling, and deterministic verification behavior with large fixed vectors.

**Important Symbols / Configuration**
- `FIPSversion = >=3.5.0`: all vectors here are gated to newer FIPS-capable builds.
- `Verify-Message-Public = ML-DSA-44:<key-id>`: main operation under test; key ids include `ML_DSA_44_1` and generated raw-key aliases (`_4`..`_15`).
- `Input` / `Output`: hex message and expected signature-like payload used by the test harness.
- `Ctrl = message-encoding:1` and `Ctrl = deterministic:1`: consistent encoding and deterministic mode for reproducible vectors.
- `KeyFromData` + `Ctrl = hexpub:...` + `Result = KEY_FROMDATA_ERROR`: explicit malformed public-key import tests (`#64`, `#65`).
- `PublicKeyRaw = ...`: injects crafted public keys for downstream verify tests.

**Dependencies**
- OpenSSL `test/recipes/30-test_evp_data` parser/executor format.
- ML-DSA EVP_PKEY implementation (algorithm-specific verify + key decode paths).
- SHAKE/XOF-driven internals (called out by comments like “requires N SHAKE blocks/bytes”).

**Integration Role**
- Provides regression/conformance vectors for ML-DSA-44 verify path under edge conditions.
- Exercises algorithm internals via scenario tags: `sample_in_ball`, `z_max`, `r0_max`, `h_ones`, `high_bits/low_bits` edge cases, `rej_ntt_poly`, `rej_bounded_poly`, `expand_a`, `expand_s`, `power_2_round`, `ct0_max`.
- Validates both acceptance boundaries and rejection/error behavior in key ingestion.

**Risks / Maintenance Concerns**
- Extremely large hex blobs are hard to review and easy to corrupt in edits.
- Test intent is mostly in comments; payloads are opaque, so drift is hard to detect semantically.
- Deterministic and encoding controls may be sensitive to provider/harness behavior changes.
- Chunk is partial; it depends on earlier key/material definitions from prior file regions.

**Study Notes**
- Negative key-import checks are clearly isolated (`#64` short key, `#65` long key).
- Several sequences build from crafted `PublicKeyRaw` entries (`#66+`) to test malformed/internal-boundary conditions.
- Boundary pair patterns are common (below/above limit), e.g. `z_max`, `r0_max`, `h_ones`, `ct0_max`, and `power_2_round` remainder edge values (`4096`, `-4095`).
