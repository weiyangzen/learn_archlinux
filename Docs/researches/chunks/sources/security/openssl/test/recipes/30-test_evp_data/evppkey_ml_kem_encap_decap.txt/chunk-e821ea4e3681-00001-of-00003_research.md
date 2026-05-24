## Chunk Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_encap_decap.txt` (bytes 0–262144)

### Purpose
- Data file of ACVP-derived known-answer tests for ML-KEM EVP encapsulation/decapsulation.
- Validates deterministic outputs (`Ciphertext`, shared secret `Output`) from fixed `Entropy` + `EncodedPublicKey` inputs.

### Important Symbols / Configuration
- `Title = ML-KEM encapDecap ACVP Tests`
- Per-test fields seen in this chunk:
  - `FIPSversion` (e.g., `>=3.5.0`, `>=3.6.0`)
  - `Kem` (`ML-KEM-512`, `ML-KEM-768`, later `ML-KEM-1024`)
  - `Entropy`
  - `EncodedPublicKey`
  - `Ciphertext`
  - `Output`
  - `Security-Category` (present on some `>=3.6.0` entries)
- `# tcId = N` comments identify vector IDs.
- Header states vectors were generated from NIST ACVP server projection (`internalProjection.json`, version 42).

### Dependencies
- Depends on OpenSSL’s EVP KEM test-data parser for `30-test_evp_data` recipe files.
- Depends on ML-KEM algorithm implementations in the loaded provider(s), including FIPS-version-aware behavior.
- Data is hex-encoded; parser must correctly decode long uppercase hex strings without delimiters.

### Integration Role
- Acts as conformance/regression input for OpenSSL test recipes under `test/recipes`.
- `FIPSversion` gates allow one file to carry behavior/metadata differences across OpenSSL/FIPS eras (notably `>=3.6.0` entries adding `Security-Category`).
- Duplicate `tcId` values across different `FIPSversion` blocks indicate version-conditional expectations, not necessarily duplicate tests.

### Risks / Fragility
- Very large static vectors: high risk of silent copy/truncation mistakes.
- Version-gated duplicates can be misread if test selection logic is wrong or ordering assumptions change.
- Mixed presence of `Security-Category` may break strict parsers if field handling is not optional/per-version.
- Because this is chunk 1/3, full file-level consistency (final coverage/counts/trailing vectors) is not yet verifiable.

### Study Notes
- Useful to verify expected parameter-size relationships by KEM variant (`512/768/1024`) against observed key/ciphertext lengths.
- Check how recipe harness treats `tcId` collisions across `FIPSversion` gates.
- Confirm whether `Security-Category` is enforced only for newer gated vectors or ignored for older ones.
