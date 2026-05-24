# Research: sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_dsa_44_wycheproof_verify.txt

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_dsa_44_wycheproof_verify.txt`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_dsa_44_wycheproof_verify.txt/chunk-33d64f3651ee-00001-of-00002_research.md` |
| 2 | 262144-437289 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_dsa_44_wycheproof_verify.txt/chunk-33d64f3651ee-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-33d64f3651ee-00001-of-00002`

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

### Chunk 2: `chunk-33d64f3651ee-00002-of-00002`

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
