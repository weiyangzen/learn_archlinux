## `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_1024_decap.txt` (chunk `11/11`)

### Purpose
This chunk is the tail of an EVP data-driven decapsulation test vector file for `ML-KEM-1024`. It provides many negative/edge-case KAT-style records to verify decapsulation behavior in FIPS-gated builds.

### Important symbols / configuration
- `FIPSversion = >=3.5.0`: gates these vectors to newer FIPS-capable behavior.
- `Kem = ML-KEM-1024`: selects algorithm under test.
- `EncodedPrivateKey = <hex>`: serialized private key input for decapsulation.
- `Input = <hex>`: decapsulation input (ciphertext-like blob).
- `Output = <hex>`: expected shared secret (32-byte value, 64 hex chars).
- Inline comments classify edge classes, especially:
  - `Rho leads to matrix containing zeroes`
  - `Rho leads to non invertable matrix`
  - `Rho leads to a matrix with unusually large entries`

### Dependencies
- Parsed by OpenSSL EVP test infrastructure (the EVP data recipe runner/parser).
- Depends on ML-KEM-1024 decapsulation implementation and its FIPS/provider path.
- Depends on strict parser formatting (`Key = Value`, hex continuity, record boundaries).

### Integration role
This file is part of regression/security validation for PQC KEM decapsulation. The vectors stress pathological internal polynomial/matrix-generation conditions (`rho`-driven) and assert deterministic expected outputs, helping catch correctness and provider-regression bugs.

### Risks / maintenance concerns
- Very large opaque hex blobs are easy to corrupt with minor edits.
- Chunk starts/ends mid-stream in places, so record-boundary mistakes are hard to spot in review.
- If parser rules or ML-KEM encoding formats change, failures may be noisy and difficult to triage.
- Duplicate-looking key blocks with different `Input`/`Output` pairs can hide accidental copy/paste errors.

### Study notes
- This final chunk is heavily edge-case focused rather than “happy path”.
- Output size consistency (64 hex chars) is a useful quick integrity check.
- Comments suggest this set validates robustness under mathematically degenerate/near-degenerate matrix states, not just standard decapsulation flow.
