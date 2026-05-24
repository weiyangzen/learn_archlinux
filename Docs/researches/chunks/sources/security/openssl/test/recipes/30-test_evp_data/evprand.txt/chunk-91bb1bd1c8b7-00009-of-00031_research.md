## `sources/security/openssl/test/recipes/30-test_evp_data/evprand.txt` (chunk `chunk-91bb1bd1c8b7-00009-of-00031`)

### Purpose
This chunk is a large **known-answer test vector** segment for OpenSSL EVP RAND/DRBG testing. It encodes deterministic inputs/expected outputs so the test runner can verify exact DRBG behavior.

### Important symbols / configuration seen
- Repeated block-style key/value format:
  - `FIPSversion = <=3.1.0`
  - `RAND = HMAC-DRBG` or `RAND = CTR-DRBG`
  - `Digest = SHA-512/224` and later `Digest = SHA-512/256`
  - `Cipher = AES-128-CTR` (for CTR-DRBG blocks)
  - `DerivationFunction = 1`
  - `PredictionResistance = 0`
  - `GenerateBits = 896`, `512`, or `1024`
- Per-test indexed fields:
  - `Entropy.N`, `Nonce.N`, optional `PersonalisationString.N`
  - optional `AdditionalInputA.N` / `AdditionalInputB.N`
  - optional `ReseedEntropy.N`, `ReseedAdditionalInput.N`
  - `Output.N` expected bytes
- Section label appears for CTR vectors:
  - `Title = CTR DRBG No Reseed Tests (from NIST test vectors)`

### Dependencies
- Depends on EVP RAND DRBG implementations (HMAC-DRBG and CTR-DRBG paths).
- Depends on the test recipe/parser that interprets these key/value vector blocks in `evprand.txt`.
- Indirectly tied to FIPS-conditional behavior via `FIPSversion` tags.

### Integration role
- Serves as deterministic reference data used by OpenSSL’s `30-test_evp_data` recipe.
- Helps catch regressions in instantiate/reseed/generate flow and parameter handling (personalization/additional input/reseed combinations).
- Validates exact byte output compatibility against NIST-style vectors.

### Risks / maintenance concerns
- Very high brittleness: any parser formatting issue (missing key, wrong index, whitespace damage) can invalidate large swaths of tests.
- Large static vector corpus is hard to review manually; accidental copy/truncation errors are plausible.
- `FIPSversion = <=3.1.0` gating may become stale as behavior/policy changes across versions.
- Static KATs verify reproducibility, but not full runtime entropy quality/security properties.

### Study notes
- Vector blocks are grouped by algorithm/config, then indexed cases (`.0` … `.14`).
- Presence/absence of `PersonalisationString`, `AdditionalInput*`, and reseed fields is intentional and tests branch coverage.
- Expected output lengths align with `GenerateBits` (e.g., 1024-bit outputs shown as long hex strings).
