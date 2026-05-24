## `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_512_keygen.txt` (chunk 1/2)

**Purpose**
- EVP test data file for deterministic **ML-KEM-512 key-generation KATs** (Known Answer Tests).
- Validates that given seed input produces exact public/private key bytes.

**Important symbols / configuration**
- `Title = ML-KEM-512 Key Generation KATs`
- Per-case fields:
  - `FIPSversion = >=3.5.0` (gate: run only for OpenSSL/FIPS versions at or above 3.5.0)
  - `KeyGen = ML-KEM-512`
  - `Ctrl = hexseed:<...>` (deterministic seed/control input)
  - `CtrlOut = hexpub:<...>` and `CtrlOut = hexpriv:<...>` (expected outputs)
- Comment lines like `# Official test vector N, seed: "..."` provide provenance metadata.

**Dependencies**
- OpenSSL EVP test harness/parser for `evp_test` data files.
- ML-KEM implementation/provider support enabled in the build.
- FIPS/provider version behavior consistent with `>=3.5.0` gating.

**Integration role**
- Feeds recipe-driven regression tests under `test/recipes/30-test_evp_data`.
- Acts as a byte-for-byte conformance check for ML-KEM-512 keygen determinism and encoding.

**Risks / maintenance concerns**
- Very large hex blobs are fragile: single-character corruption causes failures.
- Parser is format-sensitive (key/value syntax, no accidental whitespace/wrap damage).
- Version-gated tests may silently skip on older environments, hiding regressions.
- Vectors can become stale if serialization or algorithm handling changes.

**Study notes**
- This chunk covers vectors `0..50` and is clearly partial (file continues; vector 50 is truncated in this chunk).
- `hexpriv` entries appear to include substantial structured data (often including public material), so failures may indicate encoding/packing mismatches, not only math errors.
- Inference: the commented `"seed"` and `Ctrl = hexseed` values are not identical textually, implying the comment is source provenance while `hexseed` is the harness-ready deterministic input.
