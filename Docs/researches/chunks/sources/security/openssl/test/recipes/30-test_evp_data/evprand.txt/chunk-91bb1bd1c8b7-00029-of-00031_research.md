## Chunk Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evprand.txt` (chunk-91bb1bd1c8b7-00029-of-00031)

### Purpose
This chunk is test-vector data for OpenSSL EVP RAND tests, specifically deterministic expected outputs for `HMAC-DRBG` under prediction-resistance mode.  
It is data-only (no executable logic), used to verify RNG behavior matches known-answer vectors.

### Important symbols / configuration seen
- Repeated section headers:
  - `FIPSversion = <=3.1.0`
  - `RAND = HMAC-DRBG`
  - `Digest = SHA-384` and later `Digest = SHA-512`
  - `PredictionResistance = 1`
  - `GenerateBits = 1536` (SHA-384 blocks) and `GenerateBits = 2048` (SHA-512 blocks)
- Per-case indexed fields (`.0` … `.14`):
  - `Entropy.N`
  - `Nonce.N`
  - Optional `PersonalisationString.N`
  - Optional `AdditionalInputA.N` / `AdditionalInputB.N`
  - `EntropyPredictionResistanceA.N` / `EntropyPredictionResistanceB.N`
  - `Output.N`

### Dependencies
- Parsed by OpenSSL test harness for EVP RAND recipe data files.
- Semantically depends on:
  - EVP RAND HMAC-DRBG implementation
  - Digest backend behavior for SHA-384/SHA-512
  - FIPS-version-conditional test selection (`<=3.1.0`)

### Integration role
- Acts as regression/compatibility fixture for DRBG known-answer tests.
- Confirms exact output stability for specific seeds/nonces/personalization/additional-input permutations, especially with prediction-resistance reseeding paths.

### Risks
- High brittleness: any byte/hex typo breaks deterministic KAT comparisons.
- Formatting sensitivity: index mismatches, missing fields, or accidental wraps corrupt case parsing.
- Chunk boundaries here are mid-stream (starts/ends inside records), so edits without full-file context are risky.
- Version guard (`FIPSversion <=3.1.0`) can become stale or ambiguous if harness semantics evolve.

### Study notes
- Treat this as canonical fixture data, not “refactorable” text.
- Verify case completeness by index grouping before/after edits.
- When auditing failures, first map by `(Digest, GenerateBits, case index)` and check presence/absence of `PersonalisationString` and `AdditionalInput*` fields, since scenarios are intentionally mixed.
