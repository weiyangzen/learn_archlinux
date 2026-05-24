## `evppkey_ml_kem_1024_decap.txt` (chunk `00005/00011`) — research notes

### Purpose
This chunk is a **negative-test vector region** for ML‑KEM‑1024 private-key handling in OpenSSL EVP data tests.  
Nearly every visible case is marked `# Private key not reduced` and expects:

- `Result = TEST_PARSE_PRIVATE_KEY_ERROR`
- `Output =` (empty)

So this part is validating that malformed/non-canonical private keys are rejected at parse/import time.

### Important symbols / configuration in chunk
- `FIPSversion = >=3.5.0`
- `Kem = ML-KEM-1024`
- `EncodedPrivateKey = <very large hex blob>`
- `Input = <very large hex blob>`
- `Result = TEST_PARSE_PRIVATE_KEY_ERROR`
- `Output =`

Observed pattern: repeated test blocks with different `EncodedPrivateKey`/`Input` pairs but same expected failure outcome.

### Dependencies
- OpenSSL EVP test-data parser/runner (the recipe framework under `test/recipes/30-test_evp_data`).
- ML‑KEM‑1024 KEM implementation and key decoder/import logic.
- FIPS-provider/version gating (`>=3.5.0`) to decide whether these vectors execute.

### Integration role
This chunk feeds the `30-test_evp_data` recipe as a compliance/safety guardrail:  
it ensures decapsulation/key loading paths do **not** accept non-reduced private key encodings for ML‑KEM‑1024, especially in FIPS-qualified paths.

### Risks / review flags
- This chunk is data-heavy and repetitive; manual review is error-prone.
- Since expected result is a generic parse error, tests may miss finer-grained failure-mode regressions (wrong reject reason but still rejected).
- Strict formatting is critical (`key = value`, blank `Output`); parser fragility could cause false failures.
- Because this is a mid-file chunk, first/last records may be cut; continuity should be checked in full file.

### Study notes
- Treat this as a **schema-driven test corpus** rather than algorithm code.
- To understand semantics, inspect the EVP test harness handling of `TEST_PARSE_PRIVATE_KEY_ERROR`.
- Cross-check other chunks/files for corresponding **positive** ML‑KEM‑1024 parse/decap cases to verify coverage balance (accept valid, reject invalid).
