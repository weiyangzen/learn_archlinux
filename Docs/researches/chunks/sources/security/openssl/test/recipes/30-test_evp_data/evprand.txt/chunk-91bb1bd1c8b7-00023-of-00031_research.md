### `sources/security/openssl/test/recipes/30-test_evp_data/evprand.txt` (chunk `91bb1bd1c8b7-00023-of-00031`)

**Purpose**
- This chunk is a large set of deterministic KAT-style test vectors for `EVP_RAND` `HASH-DRBG` generation paths.
- It exercises prediction-resistance flows (`PredictionResistance = 1`) across multiple digests and input combinations.

**Important symbols / configuration seen**
- Core scenario selectors:
  - `RAND = HASH-DRBG`
  - `Digest = SHA-1`, `SHA-224`, `SHA-256`
  - `GenerateBits = 640`, `896`, `1024`
- Per-case indexed inputs (`.0` … `.14`):
  - `Entropy.N`, `Nonce.N`
  - Optional `PersonalisationString.N`
  - Optional `AdditionalInputA.N` / `AdditionalInputB.N`
  - `EntropyPredictionResistanceA.N` / `EntropyPredictionResistanceB.N`
  - Expected `Output.N`
- Compatibility guard:
  - `FIPSversion = <=3.1.0` appears before some blocks, indicating version-scoped expectations.

**Dependencies and integration role**
- Depends on OpenSSL test harness parsing this key-value vector format in `30-test_evp_data` recipes.
- Integrates as golden-output data for DRBG behavior regression checks (provider/FIPS behavior and reseed paths), not executable logic itself.

**Risks / fragility**
- Format-sensitive: tiny formatting/indexing mistakes can invalidate many cases.
- Version drift risk: `FIPSversion` guards can become stale as FIPS/provider behavior changes.
- Algorithm-policy risk: SHA-1/SHA-224/SHA-256 blocks may fail/skip differently under stricter provider settings.
- This chunk is partial (starts/ends mid-stream), so individual record completeness cannot be assumed from this slice alone.

**Study notes**
- The chunk repeatedly covers four scenario families per digest:
  - Base PR reseed-only,
  - PR + additional input,
  - PR + personalization,
  - PR + personalization + additional input.
- Case indexing is consistent (`0..14`), useful for tracing a failing vector back to one scenario/seed path quickly.
