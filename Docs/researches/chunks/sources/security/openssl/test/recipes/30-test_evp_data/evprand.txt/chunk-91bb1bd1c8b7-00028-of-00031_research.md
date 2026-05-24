## CHUNK Notes — `sources/security/openssl/test/recipes/30-test_evp_data/evprand.txt` (chunk-91bb1bd1c8b7-00028-of-00031)

### Purpose
This chunk is a large block of **KAT-style test vectors** for `EVP_RAND` DRBG testing, specifically **`HMAC-DRBG`** with `PredictionResistance = 1`.  
It encodes deterministic inputs/outputs for regression and FIPS-compat validation in OpenSSL test recipes.

### Important symbols / configuration in this chunk
- Section-level keys:
  - `FIPSversion = <=3.1.0` (present in many groups)
  - `RAND = HMAC-DRBG`
  - `Digest = SHA-224` / `SHA-256` / `SHA-384`
  - `PredictionResistance = 1`
  - `GenerateBits = 896` / `1024` / `1536`
- Per-case indexed fields (`.0` … `.14`):
  - `Entropy.N`, `Nonce.N`
  - Optional `PersonalisationString.N`
  - Optional `AdditionalInputA.N`, `AdditionalInputB.N`
  - `EntropyPredictionResistanceA.N`, `EntropyPredictionResistanceB.N`
  - `Output.N`

### Dependencies
- Depends on OpenSSL’s EVP test-data parser format (`key = value`, indexed case naming).
- Consumed by test harness in `test/recipes/30-test_evp_data` (via EVP/RAND data-driven tests).
- Semantically tied to DRBG implementation behavior and FIPS/provider policy gates.

### Integration role
- Acts as a **golden output source** for DRBG behavior under fixed entropy/additional-input/personalization combinations.
- Covers multiple digest variants and input-shape permutations, ensuring the RAND provider path remains stable across compatible versions.

### Risks / maintenance concerns
- Very brittle: any cryptographic behavior change (provider, digest handling, reseed semantics, FIPS changes) can invalidate many vectors.
- High accidental-edit risk due to size and repetitive hex fields.
- Version gating (`<=3.1.0`) suggests expected-output divergence across releases; mis-scoping can cause false failures.
- Chunk ends mid-stream (partial file view), so case completeness must be checked in full file.

### Study notes
- Parse by section headers (`RAND`, `Digest`, `GenerateBits`) and case indices resetting to `.0`.
- Output size matches `GenerateBits` (e.g., 896/1024/1536-bit outputs).
- This chunk primarily exercises **prediction-resistance reseed paths** with and without personalization/additional input across SHA-224/256/384.
