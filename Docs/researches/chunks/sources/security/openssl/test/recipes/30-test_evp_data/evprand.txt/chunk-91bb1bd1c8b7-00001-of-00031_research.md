### `sources/security/openssl/test/recipes/30-test_evp_data/evprand.txt` (chunk 1/31)

- **Purpose**
  - Data-driven test vectors for OpenSSL EVP RAND, focused on **CTR-DRBG** conformance/regression using NIST CAVP material.
  - Validates deterministic outputs from fixed entropy/nonce/input combinations.

- **Key symbols / config fields**
  - `RAND = CTR-DRBG`
  - `Cipher = AES-128-CTR | AES-192-CTR | AES-256-CTR`
  - `DerivationFunction = 1`
  - `PredictionResistance = 0 | 1`
  - `GenerateBits = 256 | 512`
  - Per-case inputs: `Entropy.N`, `Nonce.N`, optional `PersonalisationString.N`, `AdditionalInputA.N`, `AdditionalInputB.N`, PR-specific `EntropyPredictionResistanceA/B.N`
  - Expected result: `Output.N`
  - Section boundaries are blank lines; comments indicate parser rules and supported test keywords.

- **Dependencies**
  - Consumed by OpenSSL’s EVP test harness for recipe files in `30-test_evp_data`.
  - Depends on provider availability of CTR-DRBG and AES-CTR cipher primitives.
  - Uses external NIST CAVP vector definitions (not generated in-file).

- **Integration role**
  - Acts as a compliance anchor for DRBG behavior across instantiate/generate flows, including:
    - baseline generation,
    - personalization handling,
    - additional input mixing,
    - prediction-resistance reseed behavior.

- **Risks / fragility**
  - Very high sensitivity to formatting and hex integrity; minor edits can invalidate many vectors.
  - Hard to review manually due to volume/repetition.
  - This chunk ends mid-record (`Nonce.14 = ...`), so the final case here is incomplete **in this partial view** (likely chunk boundary, not necessarily file corruption).

- **Study notes**
  - Vector families are grouped by scenario (no additional input, with additional input, with personalization, combinations, PR on/off) and by AES key size.
  - Useful approach: diff failures by family first, then by input type (`AdditionalInput*`, `PersonalisationString`, PR entropy) to isolate state-transition bugs in DRBG implementation.
