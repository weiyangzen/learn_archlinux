## `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_encap_decap.txt` (chunk `...00003-of-00003`)

### Purpose
This chunk is part of OpenSSL EVP KEM known-answer test data for ML-KEM decapsulation. It defines multiple test cases (`tcId = 99` through `105`) with fixed inputs and expected outputs.

### Important symbols / configuration seen in chunk
- `tcId`: per-vector identifier.
- `FIPSversion = >=3.5.0`: version gate for running these vectors.
- `Kem = ML-KEM-1024`: algorithm/parameter set under test.
- `EncodedPrivateKey`: very large hex-encoded private key blob (reused across many shown cases).
- `Input`: ciphertext hex for decapsulation.
- `Output`: expected 32-byte shared secret hex.
- Comments:
  - `# valid decapsulation`
  - `# modified ciphertext`

Notable pattern: both valid and tampered ciphertext cases are included, each with deterministic expected outputs.

### Dependencies
- Consumed by OpenSSL’s EVP data-driven test harness for `30-test_evp_data`.
- Depends on ML-KEM-1024 decapsulation support in the relevant provider path and FIPS gating logic.
- Depends on parser correctness for this text format (`key = value`, comments, large multiline records).

### Integration role
This file acts as a regression/KAT corpus for KEM decapsulation behavior, especially:
- Correct secret recovery for valid ciphertext.
- Stable expected behavior for altered ciphertext (important for robustness and compliance behavior checks).

### Risks / maintenance concerns
- Very large hex payloads are fragile to manual edits (single-byte corruption is hard to detect by inspection).
- Chunk starts mid-hex record, showing how easy it is to lose structural context in split views.
- Reuse of one `EncodedPrivateKey` across many vectors may limit key-diversity coverage.
- “Modified ciphertext” expected outputs lock in specific decapsulation-failure handling behavior; implementation changes can cause broad test churn.

### Study notes
- This appears to be the tail section of a much larger vector file.
- The `Output` values are fixed-length (64 hex chars), consistent with 32-byte ML-KEM shared secrets.
- For deeper analysis, cross-check parser/runner code that maps this file into EVP test operations and verifies gating on `FIPSversion`.
