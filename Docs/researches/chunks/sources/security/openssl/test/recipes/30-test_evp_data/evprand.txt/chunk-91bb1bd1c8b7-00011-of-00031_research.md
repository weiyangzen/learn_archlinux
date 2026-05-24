### Chunk `chunk-91bb1bd1c8b7-00011-of-00031` — `evprand.txt` (partial)

**Purpose**
- This chunk is a large set of deterministic known-answer vectors for `CTR-DRBG` in OpenSSL EVP RAND tests.
- It exercises instantiate/reseed/generate flows with fixed inputs and expected `Output.N` values.

**Important symbols / configuration**
- Group-level keys: `RAND`, `Cipher`, `DerivationFunction` (present in AES-256 blocks), `PredictionResistance`, `GenerateBits`.
- Per-case keys (indexed `.0`…`.14`): `Entropy`, `Nonce` (in some groups), `PersonalisationString` (in some groups), `ReseedEntropy`, `ReseedAdditionalInput` (in some groups), `AdditionalInputA`, `AdditionalInputB`, `Output`.
- Observed cipher coverage in this chunk: `AES-256-CTR`, `AES-128-CTR`, `AES-192-CTR`.
- `PredictionResistance` is consistently `0`; `GenerateBits` is consistently `512`.

**Dependencies**
- Depends on OpenSSL test recipe parsing (`key = hex` format with indexed cases).
- Depends on EVP RAND CTR-DRBG behavior and AES cipher backend consistency.
- Depends on strict hex-length and field-presence expectations per test scenario.

**Integration role**
- Serves as authoritative test data for `sources/security/openssl/test/recipes/30-test_evp_data`.
- Validates cross-provider/regression stability: same seed material must yield exact output bytes.
- Covers multiple input-shape permutations (with/without personalization and additional reseed/generate inputs).

**Risks / quality concerns**
- This is a chunked partial view: it begins and ends mid-stream, so local truncation is expected.
- Final visible line (`Output.9 = 88cc645b038009f`) is incomplete in this chunk and not independently usable.
- High copy/paste density makes silent corruption (one hex nibble off) a realistic maintenance risk.
- Parser brittleness risk: missing/misordered fields or wrong casing/spacing can invalidate a vector set.

**Study notes**
- Treat each `RAND = CTR-DRBG` block as a scenario matrix over 15 indexed cases.
- For debugging, diff failing case by index and field (`Entropy.N`, `ReseedEntropy.N`, `AdditionalInput*.N`) rather than scanning whole blocks.
- Verify continuity with adjacent chunks before concluding any vector is malformed.
