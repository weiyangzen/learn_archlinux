## `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt` (chunk-be7d2c80cadf-00058-of-00078)

### Purpose
This chunk is part of OpenSSL EVP test-vector data for **SLH-DSA signature verification** (SHAKE parameter sets). It encodes both negative and positive verify cases to assert strict verifier behavior.

### Important symbols / configuration seen
- `FIPSversion = >=3.5.0`  
  Gates these vectors to FIPS-capable versions that include SLH-DSA support.
- `Verify-Message-Public = <alg>:<key-alias>`  
  Declares verify operation and links algorithm + named public key.
- `PublicKeyRaw = <alias>:<alg>:<hex>`  
  Defines raw public keys used by cases.
- `Input = <hex>` / `Output = <hex>`  
  Large hex payloads used by the operation (message/signature pair per EVP test grammar).
- `Ctrl = hextest-entropy:...`, `Ctrl = message-encoding:1`, `Ctrl = hexcontext-string:...`  
  Per-test controls (determinism/encoding/context binding).
- `Result = VERIFY_ERROR`  
  Explicit expected failure for negative cases.
- Inline case labels include:
  - `# invalid signature - too small`
  - `# invalid signature - too large`
  - `# modified signature - R`
  - `# modified signature - SIGFORS`
  - `# modified signature - SIGHT`
  - `# modified message`
  - `# valid signature and message - signature should verify successfully`

### Dependencies and integration role
- Consumed by OpenSSL’s EVP data-driven test harness (`evp_test` path under `test/recipes/30-test_evp_data`).
- Integrates into regression coverage for SLH-DSA verify semantics, including:
  - boundary-size rejection,
  - tamper detection across signature subcomponents,
  - message/context sensitivity,
  - expected successful verification paths.

### Risks in this chunk
- **High fragility of hex vectors**: tiny edits invalidate case intent.
- **Large single-line blobs**: easy to corrupt during manual edits/rebases.
- **Version gating risk**: if tests are skipped due to `FIPSversion`, coverage may appear green without executing these vectors.
- **Partial-chunk visibility**: this slice starts/ends mid-stream, so some case boundaries are not fully visible here.

### Study notes
- Confirm EVP grammar mapping for `Verify-Message-Public` (`Input` vs `Output` role) against harness docs/code.
- Correlate labels `R`, `SIGFORS`, `SIGHT` with SLH-DSA signature structure to understand mutation coverage depth.
- When reviewing failures, inspect adjacent chunks to reconstruct full case records at boundaries.
