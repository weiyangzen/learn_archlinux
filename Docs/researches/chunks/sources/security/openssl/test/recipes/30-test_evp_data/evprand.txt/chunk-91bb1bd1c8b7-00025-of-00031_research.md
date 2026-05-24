### `sources/security/openssl/test/recipes/30-test_evp_data/evprand.txt` (chunk `91bb1bd1c8b7-00025-of-00031`)

- **Purpose**
  - Data-driven KAT/known-answer vectors for OpenSSL EVP RAND testing, specifically HASH-DRBG generate flows under prediction resistance.
  - This chunk is a **partial slice**: it starts mid-record and ends mid-`Output.13`, so case boundaries are incomplete here.

- **Important symbols/configuration seen**
  - Global headers per block: `FIPSversion`, `RAND = HASH-DRBG`, `Digest` (`SHA-384` and mostly `SHA-512` in this slice), `PredictionResistance = 1`, `GenerateBits` (`1536` or `2048`).
  - Per-case fields (`.0` to `.14`): `Entropy.N`, `Nonce.N`, optional `PersonalisationString.N`, optional `AdditionalInputA/B.N`, `EntropyPredictionResistanceA/B.N`, `Output.N`.
  - `FIPSversion = <=3.1.0` appears on some sections, indicating version-scoped expectations.

- **Dependencies**
  - Relies on EVP RAND test harness parsing this text format.
  - Depends on HASH-DRBG implementations and digest backends (SHA-384/SHA-512) producing deterministic outputs for fixed seeds/inputs.
  - Likely aligned to NIST-style DRBG vector structure.

- **Integration role**
  - Acts as an oracle dataset for regression testing: ensures provider/EVP RAND behavior remains stable across algorithm options, personalization/additional-input modes, and prediction-resistance reseeding paths.

- **Risks / fragility**
  - Very large static vectors are error-prone (single hex typo can invalidate cases).
  - Strict parser sensitivity: malformed separators/indices or truncated lines break tests.
  - Version-gated expectations (`FIPSversion`) can become stale across provider/FIPS behavior changes.
  - This chunk itself is incomplete, so standalone interpretation/validation is unsafe.

- **Study notes**
  - Field pattern maps cleanly to DRBG lifecycle: instantiate (`Entropy`+`Nonce`+optional personalization), generate with PR reseed A/B entropy and optional additional inputs, compare `Output`.
  - `GenerateBits` implies expected output size (`1536` bits = 192 bytes, `2048` bits = 256 bytes), useful for quick sanity checks on hex length.
  - Repeated `.0`–`.14` suites suggest broad scenario coverage rather than one-off edge cases.
