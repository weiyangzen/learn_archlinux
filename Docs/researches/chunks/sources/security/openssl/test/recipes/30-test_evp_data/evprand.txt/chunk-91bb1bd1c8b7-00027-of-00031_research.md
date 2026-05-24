## CHUNK: `sources/security/openssl/test/recipes/30-test_evp_data/evprand.txt` (partial)

- **Purpose:** Data-driven known-answer vectors for OpenSSL EVP RAND DRBG tests, focused here on **prediction-resistance** behavior (reseed-on-generate paths) for `HASH-DRBG` and `HMAC-DRBG`.
- **What this chunk covers:** Large blocks of indexed test cases (`.0`–`.14`) with fixed hex inputs/outputs for:
  - `RAND = HASH-DRBG`, `Digest = SHA-512/256`, `GenerateBits = 1024`
  - `RAND = HMAC-DRBG`, `Digest = SHA-1`, `GenerateBits = 640`
  - `RAND = HMAC-DRBG`, `Digest = SHA-224`, `GenerateBits = 896`
  - Several blocks are gated by `FIPSversion = <=3.1.0`.
- **Important symbols/configuration:**
  - Scenario headers: `FIPSversion`, `RAND`, `Digest`, `PredictionResistance`, `GenerateBits`, optional `Title`.
  - Per-case inputs: `Entropy.N`, `Nonce.N`, optional `PersonalisationString.N`, optional `AdditionalInputA/B.N`, `EntropyPredictionResistanceA/B.N`.
  - Expected result: `Output.N` (length matches `GenerateBits`).
- **Dependencies & integration role:** Consumed by OpenSSL’s EVP test recipe/parser (`evp_test`-style data files). This file is effectively a compliance/regression corpus ensuring deterministic DRBG outputs for specific provider/version behavior.
- **Risks / maintenance concerns:**
  - Extremely brittle format: one malformed hex string or index misalignment breaks tests.
  - `FIPSversion <=3.1.0` gates can become stale as provider behavior evolves.
  - High copy/paste density increases silent human-error risk.
  - Chunk ends mid-entry (`Entropy.13 ... E`), so this view is incomplete and should not be used alone to validate that block.
- **Study notes:** Treat each header block as a separate test context, then each `.N` entry as an independent vector. `A/B` fields model two PR-enabled generate phases (with fresh entropy each time), and optional `PersonalisationString`/`AdditionalInput` variants broaden coverage of DRBG state-update paths.
