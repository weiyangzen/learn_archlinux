## `evppkey_ml_dsa_87_wycheproof_verify.txt` (chunk `00001/00003`)

### Purpose
Wycheproof-derived verification vectors for **ML-DSA-87** in OpenSSL EVP tests.  
This chunk focuses on `Verify-Message-Public` behavior under valid, malformed, and boundary-condition signatures/context values.

### Important symbols / configuration
- `PublicKeyRaw = ML_DSA_87_1:ML-DSA-87:<hex...>`  
  Defines a reusable public key fixture.
- `FIPSversion = >=3.5.0`  
  Gates these tests to FIPS-capable builds/new-enough provider behavior.
- `Verify-Message-Public = ML-DSA-87:ML_DSA_87_1`  
  Operation under test: verify message signature with named algorithm + key alias.
- `Input = <hex>`  
  Message bytes (often `"Hello world"` or crafted values).
- `Output = <hex>`  
  Signature bytes (valid or intentionally corrupted).
- `Ctrl = message-encoding:1`, `Ctrl = deterministic:1`  
  Verifier control params expected by EVP test harness.
- `Ctrl = hexcontext-string:<hex>`  
  Context string tests (empty, normal, max-ish, too long).
- `Result = VERIFY_ERROR` / `Result = PKEY_CTRL_ERROR`  
  Explicit expected failures; absence of `Result` indicates expected success.

### What this chunk covers
- Baseline valid signature.
- Context handling:
  - Empty context and non-empty context.
  - Longest accepted context.
  - Too-long context expected `PKEY_CTRL_ERROR`.
- Signature structure robustness:
  - Truncated/extended signature length failures.
  - Bit flips in `c_tilde`, `z[i]`, hints, and final byte -> `VERIFY_ERROR`.
- Hint encoding/pathology tests:
  - Reordered hints, repeated hints, too many hints, non-zero padding.
  - Cases framed as overflow-adjacent malformed inputs should fail safely.
- Iteration-behavior vectors:
  - “signature that takes N iteration(s)” (N=1..5 in this chunk) appear to be valid acceptance cases.

### Dependencies and integration role
- Depends on OpenSSL EVP test parser/runner semantics for `Ctrl`, `Result`, and hex fixtures.
- Depends on ML-DSA-87 implementation/provider and FIPS policy gating.
- Integrated into `test/recipes/30-test_evp_data` to enforce:
  - Correct accept/reject decisions for ML-DSA verify.
  - Defensive handling of malformed signatures and boundary inputs.
  - Regression protection against parser/verifier memory-safety issues.

### Risks / review points
- Very large inline hex blobs are hard to audit manually; accidental copy/edit errors are easy.
- Expected error class (`VERIFY_ERROR` vs `PKEY_CTRL_ERROR`) is part of contract; changes can break test intent.
- Overflow-themed cases are security-sensitive; ensure failures remain non-crashing and deterministic.
- This is only chunk 1/3; full coverage conclusions require remaining chunks.

### Study notes
- The file uses declarative, case-by-case EVP test DSL rather than executable code.
- To analyze quickly, treat each numbered block as: preconditions (`FIPSversion`), operation, inputs, controls, expected result.
- Use this file as a map of ML-DSA verify edge cases (especially context and hint encoding rules).
