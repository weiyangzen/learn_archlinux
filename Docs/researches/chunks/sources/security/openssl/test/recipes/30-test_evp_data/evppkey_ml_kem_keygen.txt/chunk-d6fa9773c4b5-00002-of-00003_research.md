## Chunk Notes: `evppkey_ml_kem_keygen.txt` (chunk-d6fa9773c4b5-00002-of-00003)

### Purpose
This chunk is a deterministic KAT block for ML-KEM key generation in OpenSSL EVP tests.  
It enumerates many test cases (`tcId43` through at least `tcId70` in this chunk) with fixed seeds and expected public/private key outputs.

### Important Symbols / Configuration
- `FIPSversion = >=3.5.0` (most cases): gates execution by FIPS/provider version.
- `FIPSversion = >=3.6.0` (one special case): used for the `Security-Category` control test.
- `KeyGen = ML-KEM-768` then later `KeyGen = ML-KEM-1024`: this chunk spans both parameter sets.
- `KeyName = tcIdNN`: stable per-case identifier.
- `Ctrl = hexseed:<...>`: deterministic seed input for keygen.
- `CtrlOut = hexpub:<...>` and `CtrlOut = hexpriv:<...>`: expected serialized key outputs.
- `Security-Category = 5` appears in `tcId51-security-category` (same seed as `tcId51`) to verify category-control behavior.

### Dependencies
- OpenSSL EVP test parser/runner (data-driven `recipes/30-test_evp_data` format).
- ML-KEM keygen implementation in the relevant provider (default/FIPS).
- Version-gating logic honoring `FIPSversion` fields.
- Serialization format stability for ML-KEM public/private keys.

### Integration Role
- Acts as a regression and conformance oracle for ML-KEM keygen behavior.
- Validates deterministic mapping: `hexseed -> (hexpub, hexpriv)` for multiple parameter sets.
- Checks control-plane behavior (`Security-Category`) in addition to raw key generation.

### Risks / Fragility
- Very large hex payloads are hard to review and easy to corrupt by accidental edits/wrapping.
- Output-coupled tests are brittle to intentional encoding/layout changes in key serialization.
- Cross-version/provider differences can silently skip or fail cases if `FIPSversion` gates are mismatched.
- This chunk is partial; the last case shown (`tcId70`) appears cut off mid-record due to chunk boundary, so full interpretation requires adjacent chunks.

### Study Notes
- Test pattern is uniform and highly scriptable (`KeyName`, `seed`, `pub`, `priv` triplets).
- Notable transition point: ML-KEM-768 vectors end and ML-KEM-1024 vectors begin around `tcId51`.
- `tcId51` + `tcId51-security-category` is a targeted pair useful for understanding control-field semantics separate from core KAT data.
- Practical reading strategy: parse into structured records first (instead of manual line inspection), then diff by `KeyName` and `KeyGen`.
