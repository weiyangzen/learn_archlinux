### `sources/security/openssl/test/recipes/30-test_evp_data/evprand.txt` (chunk `91bb1bd1c8b7-00014`)
**Purpose**
- This chunk is a large deterministic test-vector corpus for EVP RAND/DRBG tests, specifically HASH-DRBG.
- It encodes fixed inputs (`Entropy`, `Nonce`, optional `PersonalisationString`, optional `AdditionalInputA/B`) and expected `Output` bytes for reproducible verification.

**Important symbols/configuration in this chunk**
- `FIPSversion = <=3.1.0` appears repeatedly, gating these vectors to legacy FIPS behavior.
- `RAND = HASH-DRBG` with:
  - `Digest = SHA-384`, `GenerateBits = 1536` (192-byte outputs),
  - then `Digest = SHA-512`, `GenerateBits = 2048` (256-byte outputs).
- `PredictionResistance = 0` across shown blocks.
- Case indexing pattern `.0` to `.14` per block (15 vectors each), with field names like `Entropy.N`, `Nonce.N`, etc.

**Dependencies and integration role**
- Depends on OpenSSL’s EVP test harness/parser for `evprand.txt` format in recipe `30-test_evp_data`.
- Integrates as oracle data: implementation output must exactly match each `Output.N` for the same input tuple.
- The repeated blocks likely cover permutations: with/without personalization and with/without additional input.

**Risks / fragility**
- High risk of silent breakage from formatting damage (hex truncation, index mismatch, wrong line labels).
- Version-gated vectors (`<=3.1.0`) can become stale or misleading when behavior changes in newer FIPS/provider code.
- File size and repetition make manual review difficult; accidental edits are hard to detect without strict validation.

**Study notes**
- In this chunk, there is a visible transition from SHA-384 vectors to SHA-512 vectors and from 1536-bit to 2048-bit generation lengths.
- The chunk starts/ends mid-stream relative to full file context, so sequence completeness must be checked in neighboring chunks before drawing coverage conclusions.
- For future analysis, map each block to test scenario type (instantiate/generate/reseed/additional-input use) and verify parser semantics for `FIPSversion` gating.
