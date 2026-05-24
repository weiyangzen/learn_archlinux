## CHUNK Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_512_decap.txt` (bytes 0–262144, partial)

### Purpose
This chunk is a **Known-Answer Test (KAT) dataset** for **ML-KEM-512 decapsulation** used by OpenSSL EVP test recipes.  
It validates that decapsulation returns exact expected shared secrets for official vectors.

### Important symbols / configuration
- `Title = ML-KEM-512 Decapsulation KATs`
- Repeated per-test fields:
  - `FIPSversion = >=3.5.0` (version gate)
  - `Kem = ML-KEM-512`
  - `EncodedPrivateKey = <hex>`
  - `Input = <hex>` (decapsulation input, ciphertext)
  - `Output = <hex>` (expected shared secret)
- Comments include vector index and seed, e.g. `# Official test vector N, seed: "..."`
  - Seed appears informational in comments, not as a parsed key/value field.

### Dependencies
- OpenSSL EVP test harness that parses `evp_data` recipe files.
- ML-KEM implementation/provider path (including FIPS-capable path for gated vectors).
- Hex parsing and deterministic compare logic in test framework.

### Integration role
- Feeds the `30-test_evp_data` suite with canonical ML-KEM-512 decapsulation vectors.
- Acts as regression and conformance coverage for PQC KEM behavior in EVP/FIPS contexts.
- Helps detect behavior drift in key decoding, ciphertext handling, or shared-secret derivation.

### Risks / maintenance concerns
- Very large static hex blobs are error-prone to edit/review manually.
- Single-character corruption would silently invalidate a vector until runtime.
- Version gating (`>=3.5.0`) can hide failures in environments below threshold.
- Partial-file review risk: this chunk likely does not include all vectors or file trailer/continuation.

### Study notes
- Treat this as **data-only test spec**, not algorithm logic.
- For understanding execution flow, pair with:
  - EVP recipe parser and test runner for `30-test_evp_data`
  - ML-KEM EVP_PKEY decapsulation implementation
  - FIPS gating logic in the EVP test framework
- Quick structural check heuristic: each vector block should have the same 5 key/value fields (`FIPSversion`, `Kem`, `EncodedPrivateKey`, `Input`, `Output`) plus optional comments.
