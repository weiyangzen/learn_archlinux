## CHUNK Notes — `sources/security/openssl/test/recipes/30-test_evp_data/evprand.txt` (chunk-91bb1bd1c8b7-00021-of-00031)

**Purpose**
- This chunk is a large block of **deterministic test vectors** for EVP RAND CTR-DRBG behavior under `PredictionResistance = 1`.
- It validates exact output bytes (`Output.N`) for fixed entropy/additional-input sequences.

**Important symbols/configuration in this chunk**
- Section headers repeatedly set:
  - `RAND = CTR-DRBG`
  - `Cipher = AES-128-CTR` and later `Cipher = AES-192-CTR`
  - `PredictionResistance = 1`
  - `GenerateBits = 512` (so outputs are 64 bytes / 128 hex chars)
- Per-case indexed fields (`.0` … `.14`) include combinations of:
  - `Entropy.N`
  - optional `PersonalisationString.N`
  - optional `AdditionalInputA.N` / `AdditionalInputB.N`
  - `EntropyPredictionResistanceA.N`
  - `EntropyPredictionResistanceB.N`
  - `Output.N`

**Dependencies**
- Depends on the EVP RAND test-data parser format used by OpenSSL test recipes.
- Exercises CTR-DRBG implementations backed by AES-CTR for 128-bit and 192-bit key sizes.

**Integration role**
- Provides golden vectors for regression testing RNG correctness in the `30-test_evp_data` suite.
- This specific chunk covers many PR-enabled flows with varying presence/absence of personalization and additional input, broadening coverage of DRBG state transitions.

**Risks / quality concerns**
- Extremely high-volume hex data is typo-prone; a single nibble error can cause false regressions.
- Chunk starts/ends mid-stream (leading fragment `fc0c9`, trailing truncated entropy line), so this partial view alone cannot validate record completeness.
- Duplicate-like repetitive structure can hide copy/paste mistakes across indexed cases.

**Study notes**
- Treat each numbered group as one test case under a shared section header.
- Distinguish scenarios by optional fields:
  - with/without `PersonalisationString`
  - with/without `AdditionalInputA/B`
- `EntropyPredictionResistanceA/B` indicate reseed entropy inputs for PR generate calls; expected outputs confirm deterministic conformance for those reseed paths.
