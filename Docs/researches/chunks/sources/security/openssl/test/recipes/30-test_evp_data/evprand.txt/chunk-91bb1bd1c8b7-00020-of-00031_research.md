## Chunk Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evprand.txt` (chunk-91bb1bd1c8b7-00020-of-00031)

### Purpose
This chunk is a large set of deterministic test vectors for `CTR-DRBG` in OpenSSL EVP_RAND tests. It encodes known-good outputs for many parameter combinations so the test harness can verify DRBG behavior exactly.

### Important Symbols / Configuration
- `RAND = CTR-DRBG`: selects the DRBG algorithm under test.
- `Cipher = AES-192-CTR` / `AES-256-CTR` / `AES-128-CTR`: backend block cipher and key size variant.
- `DerivationFunction = 1`: DF-enabled instantiation/reseed path (present in most blocks here).
- `PredictionResistance = 1`: PR mode; reseed entropy is supplied before each generate call.
- `GenerateBits = 512`: expected output size per case.
- Per-case fields (`.0`…`.14`):  
  - `Entropy`, `Nonce`, optional `PersonalisationString` for instantiation.
  - optional `AdditionalInputA` / `AdditionalInputB` for generate calls.
  - `EntropyPredictionResistanceA` / `EntropyPredictionResistanceB` for PR reseeds.
  - `Output` expected 512-bit generate result.

### Dependencies
- Parsed by OpenSSL EVP test recipe machinery for data-driven RAND tests.
- Semantically depends on EVP_RAND CTR-DRBG implementation, cipher provider behavior, and DRBG state/update/reseed logic.

### Integration Role
This file is an oracle dataset: the test runner feeds each vector into the RAND API and compares produced bytes to `Output.*`. It validates correctness across:
- cipher strengths (128/192/256),
- DF-enabled flow,
- PR reseed flow,
- with/without personalization and additional input.

### Risks / Fragility
- Extremely format-sensitive; small text errors can invalidate many cases.
- High maintenance burden due to volume of hex fixtures.
- Easy to introduce copy/paste/index mismatches across numbered cases.
- Chunk ends mid-record (`EntropyPredictionResistanceA.4 = ...cc3`), so boundary-safe parsing/inspection is important when reviewing by chunks.

### Study Notes
- Treat each `RAND = ...` header block as a scenario family and `.N` entries as independent test instances.
- Compare neighboring families to see which knobs are toggled (cipher size, presence of `PersonalisationString`, `AdditionalInput*`).
- For debugging failures, first map failing case index to its exact reseed/input sequence (`A` then `B`) before checking implementation code.
