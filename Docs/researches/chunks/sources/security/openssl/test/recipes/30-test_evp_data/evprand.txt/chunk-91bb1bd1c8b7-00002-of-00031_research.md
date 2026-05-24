### CHUNK Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evprand.txt` (bytes `262144-524288`)

**Purpose**
- This chunk is a large set of deterministic test vectors for `CTR-DRBG` under OpenSSL EVP RAND tests.
- It encodes known-answer outputs to validate DRBG behavior for specific seeded inputs.

**Important symbols/configuration observed**
- Repeated block headers:
  - `RAND = CTR-DRBG`
  - `Cipher = AES-128-CTR`, later `AES-192-CTR`, then `AES-256-CTR`
  - `PredictionResistance = 0`
  - `GenerateBits = 512`
- Per-case indexed fields (`.0` … `.14`):
  - `Entropy.N` (always present)
  - Optional `PersonalisationString.N`
  - Optional `AdditionalInputA.N` and `AdditionalInputB.N`
  - `Output.N` (expected 512-bit generation result)

**Patterns in this chunk**
- Multiple scenario families are present for each cipher strength:
  - Entropy only
  - Entropy + additional inputs
  - Entropy + personalization string
  - Entropy + personalization + additional inputs
- The same structural schema is reused across AES-128/192/256 sections.

**Dependencies / integration role**
- File path and format indicate this is consumed by OpenSSL’s EVP RAND data-driven test harness (`30-test_evp_data` recipe).
- Integration role is regression coverage: detect any DRBG implementation/provider change that alters expected deterministic outputs.

**Risks / maintenance concerns**
- Extremely edit-sensitive: one hex typo invalidates a vector and can fail test suites.
- High parser fragility risk if formatting/index continuity is broken.
- Chunk is partial and ends mid-entry (`Entropy.13 = 72`), so stanza completeness cannot be validated from this slice alone.
- Vector updates must stay aligned with algorithm/provider behavior; otherwise false regressions can be introduced.

**Study notes**
- Treat this as golden KAT data, not executable logic.
- When reviewing/fixing failures, first match failing case by tuple:
  - cipher + `PredictionResistance` + `GenerateBits` + index + input combination.
- For automation/parsing, assume optional fields vary by scenario; do not assume all stanzas include personalization or additional input fields.
