### Chunk Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evprand.txt` (partial)

- **Purpose**
  - This chunk is test-vector data for OpenSSL EVP RAND/DRBG validation.
  - It encodes deterministic expected outputs for multiple DRBG configurations, largely matching NIST-style vector formats.

- **Important symbols/configuration observed**
  - Block-level selectors:
    - `RAND = CTR-DRBG` or `RAND = HASH-DRBG`
    - `Cipher = AES-192-CTR` / `AES-256-CTR` (for CTR-DRBG)
    - `Digest = SHA-1` (for HASH-DRBG)
    - `PredictionResistance = 0`
    - `GenerateBits = 512` (CTR sections) and `GenerateBits = 640` (HASH sections)
  - Per-case inputs/outputs (`.0`..`.14`):
    - `Entropy`, `Nonce`, `PersonalisationString`
    - `ReseedEntropy`, optional `ReseedAdditionalInput`
    - `AdditionalInputA`, `AdditionalInputB`
    - `Output`
  - Section marker:
    - `Title = Hash DRBG No Reseed Tests (from NIST test vectors)`

- **Dependencies / integration role**
  - This file is consumed by the `30-test_evp_data` recipe’s vector parser/harness.
  - Integration role is to assert that EVP RAND implementations produce exact expected bytes for fixed inputs across:
    - CTR-DRBG reseed and additional-input paths
    - Hash-DRBG no-reseed and additional-input permutations
    - Different cipher/digest backends

- **Risks / maintenance hazards**
  - Format is highly strict (`Key.index = hex`), so minor spacing/index/order mistakes can break tests.
  - Very large static vector sets are copy/paste-error-prone and hard to review manually.
  - SHA-1 here is for conformance testing; avoid misreading it as modern security guidance.
  - This chunk ends mid-record (`Output.10 = ...` truncated), so local interpretation must account for chunk boundary, not file corruption.

- **Study notes**
  - Treat each `RAND` block as a scenario matrix: algorithm + parameters + 15 numbered cases.
  - Compare how presence/absence of `PersonalisationString` and `AdditionalInput*` changes expected outputs.
  - Useful for tracing DRBG state transitions: instantiate → optional reseed/update → generate → verify fixed output.
