## Chunk Notes — `sources/security/openssl/test/recipes/30-test_evp_data/evprand.txt` (chunk-91bb1bd1c8b7-00026-of-00031)

### Purpose
This chunk is test-vector data for EVP RAND DRBG validation, focused on `HASH-DRBG` under FIPS-gated expectations (`FIPSversion = <=3.1.0`). It defines deterministic known-answer cases for prediction-resistance behavior.

### Important fields / configuration
- `RAND = HASH-DRBG`
- `Digest` variants in this chunk:
  - `SHA-512/224` with `GenerateBits = 896`
  - later `SHA-512/256` with `GenerateBits = 1024`
- `PredictionResistance = 1` throughout (PR enabled).
- Per-case indexed inputs/outputs (`.0` … `.14`), including:
  - `Entropy`, `Nonce`
  - optional `PersonalisationString`
  - optional `AdditionalInputA` / `AdditionalInputB`
  - `EntropyPredictionResistanceA` / `EntropyPredictionResistanceB`
  - expected `Output`

### Dependencies and integration role
- Data-format dependency: EVP test parser for RAND vectors (key-value block format with indexed fields).
- Crypto dependency: OpenSSL HASH-DRBG implementation and digest backends for SHA-512 truncated variants.
- Integration role: feeds the `30-test_evp_data` RAND recipe as static oracle data; test code compares produced bytes with `Output.*`.

### Risks / maintenance concerns
- High fragility: single hex typo breaks deterministic assertions.
- Format coupling: parser expects exact key names/indexing; schema drift causes silent coverage loss or parse failures.
- Version gating (`<=3.1.0`) can hide vectors from newer FIPS behavior, potentially reducing forward coverage if not mirrored elsewhere.
- Large repetitive blocks are hard to review manually; accidental duplication or truncation is easy.
- This chunk is partial (starts/ends mid-stream), so local consistency cannot be fully validated without neighboring chunks.

### Study notes
- Treat each numbered case as a full DRBG scenario with controlled entropy/nonce and expected generate output.
- Compare blocks with/without `PersonalisationString` and `AdditionalInput*` to understand which code paths are exercised.
- The digest/bit-length switch (`SHA-512/224`→`SHA-512/256`, `896`→`1024`) indicates matrix-style coverage across hash variants and output sizes.
