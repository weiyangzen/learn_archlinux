## Chunk Notes — `sources/security/openssl/test/recipes/30-test_evp_data/evprand.txt` (bytes `3670016-3932160`)

### Purpose
This chunk is a large set of deterministic **EVP_RAND HASH-DRBG test vectors**. It encodes known-answer cases (inputs + expected output) for multiple digest variants and input modes.

### Important Symbols / Configuration Seen
- `RAND = HASH-DRBG`
- `Digest = SHA-512`, `SHA-512/224`, `SHA-512/256`
- `PredictionResistance = 0` (all visible cases)
- `GenerateBits = 2048` (SHA-512), `896` (SHA-512/224), `1024` (SHA-512/256)
- Per-case fields:  
  `Entropy.N`, `Nonce.N`, optional `PersonalisationString.N`, optional `AdditionalInputA.N`, `AdditionalInputB.N`, and `Output.N`
- Version gating appears repeatedly:  
  `FIPSversion = <=3.1.0` (digest-specific expected outputs tied to older FIPS/provider behavior)

### Dependencies / Integration Role
- Depends on the EVP test parser’s stanza format (`key = value` records with indexed cases).
- Feeds OpenSSL’s EVP RAND regression tests for provider DRBG behavior, especially HASH-DRBG digest-specific outputs.
- `FIPSversion` tags indicate integration with version-conditional test execution paths.

### Risks / Maintenance Concerns
- Extremely large literal hex data is fragile: any whitespace, truncation, or label typo can silently break parsing or expected outputs.
- This chunk begins mid-stream (starts with unlabeled hex), so local inspection can be misleading without neighboring bytes.
- Heavy reliance on `FIPSversion <=3.1.0` vectors can become stale as provider/FIPS behavior evolves.
- Coverage in this chunk is focused on `PredictionResistance = 0`; PR-enabled paths are not visible here.

### Study Notes
- Practical schema pattern:
  1. Set global DRBG config (`RAND`, `Digest`, `PredictionResistance`, `GenerateBits`)
  2. Provide ~15 indexed cases (`.0`–`.14`)
  3. Compare generated output to `Output.N`
- This region contains multiple families:
  - SHA-512 vectors with and without additional input/personalization
  - SHA-512/224 vectors (often FIPS-version-gated), with/without personalization and additional inputs
  - SHA-512/256 vectors (also FIPS-version-gated), with/without personalization and additional inputs
- Useful for tracing provider regressions: if failures cluster by one digest family, this file’s section boundaries make triage straightforward.
