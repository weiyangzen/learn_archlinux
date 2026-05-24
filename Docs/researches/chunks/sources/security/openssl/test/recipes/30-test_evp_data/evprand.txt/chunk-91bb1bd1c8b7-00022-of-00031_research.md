## `sources/security/openssl/test/recipes/30-test_evp_data/evprand.txt` (chunk `91bb1bd1c8b7-00022-of-00031`)

**Purpose**
- This chunk is a large set of deterministic EVP_RAND test vectors, mainly for **prediction-resistance DRBG** behavior.
- It encodes expected outputs for fixed inputs, so test code can verify exact DRBG state transitions and generate results.

**Important symbols / configuration in this chunk**
- Repeating section headers:
  - `RAND = CTR-DRBG`
  - `Cipher = AES-256-CTR`
  - `PredictionResistance = 1`
  - `GenerateBits = 512`
- Later section switches to:
  - `Title = Hash DRBG Prediction Resistance Tests (from NIST test vectors)`
  - `RAND = HASH-DRBG`
  - `Digest = SHA-1`
  - `GenerateBits = 640`
- Per-case fields include:
  - `Entropy.N`, `Nonce.N`, `PersonalisationString.N`
  - `AdditionalInputA.N`, `AdditionalInputB.N`
  - `EntropyPredictionResistanceA.N`, `EntropyPredictionResistanceB.N`
  - `Output.N`
- Case indices (`.0` … `.14`) indicate multiple independent vector instances per configuration block.

**Dependencies / consumers**
- Data format is intended for the EVP_RAND recipe parser in OpenSSL test infrastructure (`30-test_evp_data` flow).
- Depends on strict hex parsing and exact field-name matching; consumer must map section-level params plus indexed per-case values.

**Integration role**
- Acts as conformance/regression fixture for DRBG implementations (CTR-DRBG and Hash-DRBG).
- Validates prediction-resistance paths (extra entropy on generate/reseed points), plus handling of optional personalization and additional input.

**Risks / fragility**
- Extremely format-sensitive: small key-name, index, or hex-length mistakes will silently mis-test or fail parse.
- Large manual vector blocks are high-maintenance and typo-prone.
- Includes SHA-1-based Hash-DRBG vectors (legacy algorithm coverage), which can be misread as modern recommendation if context is ignored.
- Chunk ends mid-configuration (`Digest = SHA`), confirming partial view; interpretation must not assume final section completeness.

**Study notes**
- In this chunk, CTR-DRBG vectors appear in several variants: with/without personalization and with/without additional input.
- Prediction-resistance vectors consistently use paired entropy injections (`...A` and `...B`) before expected `Output.N`.
- Good follow-up is to inspect parser logic for how it binds section headers + indexed fields and enforces expected bit/byte lengths.
