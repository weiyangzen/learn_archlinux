### `sources/security/openssl/test/recipes/30-test_evp_data/evprand.txt` (chunk `91bb1bd1c8b7-00030-of-00031`)

**Purpose**
- This chunk is a large set of deterministic test vectors for `EVP_RAND` DRBG testing, specifically `HMAC-DRBG`.
- It encodes known-answer cases: fixed entropy/nonce/additional-input/personalization inputs with expected `Output.N`.

**Key symbols/configuration in this chunk**
- Block-level config keys:
  - `RAND = HMAC-DRBG`
  - `Digest = SHA-512` and later `Digest = SHA-512/224`
  - `PredictionResistance = 1`
  - `GenerateBits = 2048` (SHA-512 blocks) and `GenerateBits = 896` (SHA-512/224 blocks)
  - `FIPSversion = <=3.1.0` appears before SHA-512/224 sections.
- Per-test-case indexed fields (`.0` … `.14`):
  - `Entropy.N`, `Nonce.N`
  - Optional `PersonalisationString.N`
  - Optional `AdditionalInputA.N` / `AdditionalInputB.N`
  - `EntropyPredictionResistanceA.N` / `EntropyPredictionResistanceB.N`
  - `Output.N`

**Dependencies and integration role**
- Depends on OpenSSL test harness logic that parses this key/value format (recipe `30-test_evp_data` flow).
- Validates `HMAC-DRBG` behavior under EVP RAND with:
  - prediction resistance reseeding paths,
  - multiple digest backends,
  - optional personalization/additional-input permutations,
  - FIPS-version-scoped expected outputs.
- This file is data-only, but tightly coupled to DRBG implementation semantics and parser expectations.

**Risks / maintenance concerns**
- Very high brittleness: single-character drift in vectors or keys can break many KATs.
- Version-gated vectors (`FIPSversion <=3.1.0`) risk stale expectations if behavior changes across FIPS/provider versions.
- Large repetitive structure increases copy/paste and indexing mismatch risk (`.N` fields must align).
- Chunk is partial (starts/ends mid-stream), so local continuity/integrity cannot be verified from this slice alone.

**Study notes**
- Treat each `RAND=...` header as a new vector block with shared config.
- Validate output size sanity against `GenerateBits` when auditing.
- Track optional fields carefully: some blocks include personalization/additional input, some omit them.
- For debugging failures, compare failing case index `N` across all inputs (`Entropy`, `Nonce`, PR entropy, optional additional inputs) before comparing output bytes.
