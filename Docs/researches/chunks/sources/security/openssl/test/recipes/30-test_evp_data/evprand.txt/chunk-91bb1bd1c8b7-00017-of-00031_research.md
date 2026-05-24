### `sources/security/openssl/test/recipes/30-test_evp_data/evprand.txt` (chunk `...00017-of-00031`)

**Purpose**
- This chunk is a large corpus of deterministic test vectors for `EVP_RAND` HMAC-DRBG.
- It validates that given fixed inputs (entropy/nonce/personalization/additional input), generation output matches exact expected bytes.

**Important symbols / configuration observed**
- Core stanza keys:
  - `RAND = HMAC-DRBG`
  - `Digest = SHA-256` / `SHA-384` / `SHA-512`
  - `PredictionResistance = 0`
  - `GenerateBits = 1024` / `1536` / `2048`
- Per-case indexed fields:
  - `Entropy.N`, `Nonce.N`
  - optional `PersonalisationString.N`
  - optional `AdditionalInputA.N`, `AdditionalInputB.N`
  - `Output.N` (expected generated bitstream)
- Compatibility gating appears:
  - `FIPSversion = <=3.1.0` before some SHA-384 groups (version-conditional expected behavior).

**Dependencies**
- Depends on OpenSSL’s EVP_RAND/HMAC-DRBG implementation and digest implementations.
- Depends on the EVP test-data parser semantics (key names, indexing, hex encoding, block boundaries).

**Integration role**
- Feeds recipe-based regression tests under `30-test_evp_data`.
- Serves as a golden-output contract across provider modes and version-specific paths (notably FIPS-gated cases).

**Risks**
- Extremely brittle to formatting or hex corruption; a single byte/spacing issue can invalidate a case.
- Version-gated vectors (`FIPSversion`) can become stale when behavior or policy changes across FIPS/provider revisions.
- High maintenance cost due to volume and repetitive manual data.

**Study notes**
- Each `Entropy.N ... Output.N` tuple is one deterministic test case.
- Presence/absence of `PersonalisationString` and `AdditionalInputA/B` indicates different DRBG instantiate/generate paths.
- Digest changes (256/384/512) and `GenerateBits` size shifts provide coverage breadth across algorithm parameters.
