### Chunk Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evprand.txt` (partial)

**Purpose**
- This chunk is deterministic test-vector data for EVP RAND DRBG validation, specifically `HMAC-DRBG` scenarios.
- It encodes known-answer tests (KATs): fixed entropy/nonce/input values mapped to expected `Output`.

**Important symbols / configuration seen**
- Repeated block headers:
  - `RAND = HMAC-DRBG`
  - `Digest = SHA-512` (with `GenerateBits = 2048`)
  - later `Digest = SHA-512/224` (with `GenerateBits = 896`)
  - `PredictionResistance = 0`
- Per-case indexed fields (`.0` to `.14` in each block):
  - required-like: `Entropy.N`, `Nonce.N`, `Output.N`
  - optional by scenario: `PersonalisationString.N`, `AdditionalInputA.N`, `AdditionalInputB.N`
- Version-gated subsets appear:
  - `FIPSversion = <=3.1.0`

**Dependencies / integration role**
- Data-only fixture; consumed by OpenSSL’s EVP RAND test pipeline for recipe `30-test_evp_data`.
- Depends on strict parser expectations for key names, ordering, and hex encoding.
- Provides regression coverage across digest variants and input-shape variants (with/without personalization and additional input).

**Risks / fragility**
- Highly format-sensitive: small text edits, missing indices, or malformed hex can break test parsing or expected outputs.
- Chunk begins/ends mid-stream, so it is not independently valid context for full-file semantic checks.
- `FIPSversion` guards introduce behavior differences across OpenSSL/FIPS versions; changing vectors without matching guard logic can cause cross-version failures.

**Study notes**
- Treat this as canonical fixture data, not generated-at-runtime logic.
- When reviewing/fixing failures, check:
  1. correct block header (`RAND`, `Digest`, `GenerateBits`, `PredictionResistance`)
  2. per-index field completeness for that scenario
  3. exact byte-length consistency between digest mode and output size
  4. `FIPSversion` condition applicability.
