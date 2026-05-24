### CHUNK: `evppkey_slh_dsa_sigver.txt` (partial view)

**Purpose**
- This chunk is part of OpenSSL EVP data-driven tests for **SLH-DSA signature verification** (`SLH-DSA-SHAKE-128f`).
- It encodes long-form positive and negative verify vectors: valid signatures that must pass, and malformed/tampered signatures that must fail.

**Important symbols / configuration**
- `PublicKeyRaw = <alias>:SLH-DSA-SHAKE-128f:<hex>`  
  Defines raw public keys with local aliases (`..._211`, `..._212`, etc.).
- `Verify-Message-Public = SLH-DSA-SHAKE-128f:<alias>`  
  Binds a verify test to algorithm + previously defined public key.
- `Input = <hex>`  
  Message bytes (hex-encoded).
- `Output = <hex>`  
  Signature bytes supplied to verification.
- `Result = VERIFY_ERROR`  
  Explicit expected failure for negative cases.
- `FIPSversion = >=3.5.0`  
  Gating: these tests run only when FIPS provider/version supports this algorithm.
- `Ctrl = hextest-entropy:<hex>` and `Ctrl = message-encoding:0`  
  Per-test control directives; `message-encoding` is explicitly fixed to raw/hex mode.

**What this chunk specifically covers**
- Multiple sequential verify cases for `SLH-DSA-SHAKE-128f`.
- At least one success case (no `Result` failure marker).
- Several failure classes:
  - `# invalid signature - too small`
  - `# invalid signature - too large`
  - `# modified signature - ...` (tamper test)
- Very large vector payloads (messages/signatures/public keys) stressing parser and implementation limits.

**Dependencies and integration role**
- Consumed by OpenSSL EVP test harness (recipe-driven `evp_test` path under `test/recipes/30-test_evp_data`).
- Exercises provider-backed signature verify implementation (default/FIPS paths) through generic EVP APIs, not low-level algorithm-specific test code.
- Acts as regression and conformance coverage for PQ signature verification behavior and error handling.

**Risks / maintenance concerns**
- Extremely large hex blobs are hard to review and easy to corrupt during edits.
- Field semantics (`Input` vs `Output`) are easy to misread without EVP test format context.
- Version-gated behavior (`FIPSversion`) can hide failures in non-matching environments.
- Chunk-only view limits confidence about surrounding setup/teardown assumptions.

**Study notes**
- Treat this as a **table-driven verify corpus**: key alias setup followed by many verify scenarios.
- Negative tests validate boundary checks and signature integrity checks, not just “wrong key/message.”
- The dataset is valuable for PQC robustness testing because it mixes nominal vectors with structural failures under the same algorithm profile.
