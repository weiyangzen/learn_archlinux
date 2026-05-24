## File: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_1024_decap.txt` (chunk `524288-786432`)

### Purpose
This chunk is a **data-driven KAT block** for ML-KEM-1024 decapsulation in OpenSSL EVP tests.  
It provides many “official test vector” cases (visible here: vectors ~54–80), each mapping:
- private key material
- decapsulation input (ciphertext)
- expected decapsulation output (shared secret)

### Important symbols/configuration
- `# Official test vector N, seed: "..."`  
  Per-case identifier and deterministic seed reference.
- `FIPSversion = >=3.5.0`  
  Gating condition: vectors are intended for FIPS-capable versions at/after 3.5.0.
- `Kem = ML-KEM-1024`  
  Algorithm/parameter set under test.
- `EncodedPrivateKey = ...`  
  Long serialized private key blob used by the test harness.
- `Input = ...`  
  Decapsulation input (ciphertext bytes, hex).
- `Output = ...`  
  Expected shared secret (32-byte hex output).
- The leading unlabeled hex + `Output = ...` at chunk start appears to be a continuation from a prior vector due to chunk boundary.

### Dependencies
- OpenSSL EVP test parser/runner for recipe `30-test_evp_data`.
- EVP_PKEY ML-KEM implementation (specifically decapsulation path for ML-KEM-1024).
- FIPS/version gating logic in the test framework.

### Integration role
This file is a **ground-truth corpus** used by OpenSSL’s regression/validation flow.  
During test execution, each stanza is parsed and fed into EVP decapsulation; the produced secret must match `Output`.

### Risks / maintenance concerns
- Very large hex payloads are fragile: a single character change silently invalidates a vector.
- Chunk boundary makes stanza continuity easy to break when editing.
- Line-wrap/whitespace/tooling normalization can corrupt values.
- Version gate drift (`FIPSversion`) can cause unexpected skips/failures if framework semantics change.

### Study notes
- Structure strongly indicates NIST-style KAT usage for post-quantum KEM decapsulation.
- `Output` length is consistently 32 bytes (hex length 64), matching shared-secret expectations.
- Seeds are comments only in this format; the executable test values are the provided hex blobs.
