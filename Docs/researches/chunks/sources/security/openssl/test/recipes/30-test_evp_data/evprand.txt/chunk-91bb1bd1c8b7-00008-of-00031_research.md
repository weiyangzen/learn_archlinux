### Chunk `chunk-91bb1bd1c8b7-00008-of-00031` (`sources/security/openssl/test/recipes/30-test_evp_data/evprand.txt`)

**Purpose**
- This chunk is deterministic test-vector data for OpenSSL EVP RAND (DRBG) tests, specifically HMAC-DRBG expected outputs.
- It supplies known-answer vectors so the test harness can verify exact byte-for-byte generator behavior.

**Important symbols / configuration seen**
- Repeating block headers:
  - `FIPSversion = <=3.1.0`
  - `RAND = HMAC-DRBG`
  - `Digest = SHA-384` and later `Digest = SHA-512`
  - `PredictionResistance = 0`
  - `GenerateBits = 1536` (SHA-384 sections) and `GenerateBits = 2048` (SHA-512 sections)
- Per-case indexed fields (`.0` … `.14`):
  - Required inputs: `Entropy.N`, `Nonce.N`
  - Optional scenario inputs: `PersonalisationString.N`, `AdditionalInputA.N`, `AdditionalInputB.N`
  - Expected output: `Output.N`
- The chunk begins mid-stream (starts with raw hex before `Entropy.4`) and ends mid-token (`Addit...`), confirming this is a partial view.

**Dependencies**
- Depends on EVP RAND/DRBG test parser conventions in OpenSSL recipe tests (key-value format + indexed case groups).
- Cryptographic behavior under test depends on HMAC-DRBG implementation and digest selection (SHA-384/SHA-512).

**Integration role**
- Acts as fixture data for recipe `30-test_evp_data`, enabling regression checks across provider/FIPS-relevant behavior.
- Multiple input-mode permutations are covered: base entropy/nonce only, +personalization, +additional input, and combinations.

**Risks / maintenance concerns**
- Extremely large, repetitive hex data is error-prone for manual edits.
- Any parser formatting mismatch (indexing, missing fields, truncation) can cause hard-to-diagnose failures.
- `FIPSversion <=3.1.0` gating can become stale as FIPS/provider behavior evolves.
- Chunk truncation context means single-case integrity cannot be fully validated from this slice alone.

**Study notes**
- Treat each header block as a test scenario family; each family appears to include 15 cases.
- Compare SHA-384 (1536-bit output) vs SHA-512 (2048-bit output) families to understand coverage expansion.
- When auditing failures, first map failing case index to its exact family header (`Digest`, `GenerateBits`, presence of Personalisation/AdditionalInput).
