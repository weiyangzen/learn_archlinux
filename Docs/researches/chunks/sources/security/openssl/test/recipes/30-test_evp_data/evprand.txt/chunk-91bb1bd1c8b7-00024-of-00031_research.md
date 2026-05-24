## `sources/security/openssl/test/recipes/30-test_evp_data/evprand.txt` (chunk view)

### Purpose
This chunk is part of OpenSSL’s data-driven RNG KAT vectors for `EVP_RAND` DRBG testing.  
It encodes expected outputs for `HASH-DRBG` under fixed inputs, mainly to validate deterministic behavior and prediction-resistance paths.

### Important symbols/configuration in this chunk
- `RAND = HASH-DRBG`
- `Digest = SHA-256` and `Digest = SHA-384`
- `PredictionResistance = 1`
- `GenerateBits = 1024` (SHA-256 blocks) and `1536` (SHA-384 blocks)
- Optional compatibility gate: `FIPSversion = <=3.1.0`
- Per-case inputs/outputs:
  - `Entropy.N`, `Nonce.N`
  - `PersonalisationString.N` (present in some blocks)
  - `AdditionalInputA.N`, `AdditionalInputB.N` (present in some blocks)
  - `EntropyPredictionResistanceA.N`, `EntropyPredictionResistanceB.N`
  - `Output.N` (expected generated bits)

### Dependencies
- Depends on OpenSSL’s EVP test-vector parser/runner for `evprand.txt` recipe files.
- Hex formatting/field naming are strict; parser correctness is required.

### Integration role
- Feeds regression tests for DRBG behavior across input permutations:
  - with/without personalization
  - with/without additional input
  - prediction-resistance reseed inputs
  - SHA-256 vs SHA-384
- `FIPSversion` tags indicate version-specific expected behavior for legacy FIPS/provider paths.

### Risks / maintenance concerns
- Very brittle to formatting errors (misnumbered indices, truncated hex, missing fields).
- Large static vectors are hard to review manually.
- Algorithm/provider behavior changes can cause widespread test churn.
- Chunk boundaries here are mid-record (starts/ends inside cases), so partial inspection can mislead.

### Study notes
- Cases are indexed (`.0`..`.14`) repeatedly per scenario block.
- Output lengths match `GenerateBits` expectations (1024-bit and 1536-bit vectors).
- This chunk begins and ends mid-stream, so full-case validation requires adjacent chunks/file context.
