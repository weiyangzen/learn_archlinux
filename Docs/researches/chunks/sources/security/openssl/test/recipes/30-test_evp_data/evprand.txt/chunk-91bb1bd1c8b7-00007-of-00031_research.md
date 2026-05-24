## CHUNK Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evprand.txt` (partial)

**Purpose**
- This chunk is a large set of deterministic KAT-style vectors for `EVP_RAND` DRBG testing, specifically `HMAC-DRBG`.
- It encodes fixed inputs (`Entropy`, `Nonce`, optional `PersonalisationString`, optional `AdditionalInputA/B`) and expected `Output` for reproducibility checks.

**Important Symbols / Configuration**
- Repeated block headers:
  - `FIPSversion = <=3.1.0` (version-gated expectations)
  - `RAND = HMAC-DRBG`
  - `Digest = SHA-224` / `SHA-256` / `SHA-384`
  - `PredictionResistance = 0`
  - `GenerateBits = 896` / `1024` / `1536`
- Case indexing (`.0` … `.14`) groups per block; each index is one independent test vector.
- Pattern variants in this chunk:
  - entropy+nonce only
  - entropy+nonce+personalization
  - entropy+nonce+additional inputs
  - entropy+nonce+personalization+additional inputs

**Dependencies**
- Depends on OpenSSL `EVP_RAND` HMAC-DRBG implementation behavior.
- Depends on digest implementations (`SHA-224/256/384`) and provider/FIPS compatibility handling.
- Depends on test harness/parser support for indexed key-value vector files.

**Integration Role**
- Feeds recipe `30-test_evp_data` with known outputs to catch regressions in DRBG instantiate/generate flow across digest variants and optional inputs.
- `FIPSversion` gating suggests compatibility baselines for older FIPS/provider behavior.

**Risks / Maintenance Concerns**
- High brittleness: any intentional DRBG behavior/provider change can break many vectors.
- File is very large and repetitive; easy to introduce copy/index corruption.
- Version gate (`<=3.1.0`) may become stale as behavior diverges in newer releases.
- Chunk ends mid-record (`Output.3 = 0350b4be4eb...`), so this partial view cannot be fully validated standalone.

**Study Notes**
- Data layout is highly regular; best read as block matrix: `{header config} × {indexed vectors}`.
- `GenerateBits` maps directly to expected output length and is useful for quick sanity checks.
- If debugging failures, first compare by block header (digest/bit-length/options), then by index to isolate a single vector path.
