## CHUNK Notes — `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt` (partial)

### Purpose
This chunk is test-vector data for EVP public-key **signature verification** of `SLH-DSA-SHA2-256f` in OpenSSL’s `evp_test` framework.  
It focuses on negative-path checks (expected verify failure) and at least one positive-path verify case.

### Important symbols / configuration seen
- `PublicKeyRaw = <alias>:SLH-DSA-SHA2-256f:<hex>`  
  Defines raw public keys and named aliases like `SLH_DSA_SHA2_256f_199/200/201`.
- `Verify-Message-Public = SLH-DSA-SHA2-256f:<alias>`  
  Selects algorithm + key alias for verify operation.
- `Input = <hex>`  
  Message bytes to verify.
- `Output = <hex>`  
  Signature bytes.
- `Ctrl = hextest-entropy:<hex>`  
  Deterministic entropy control for test harness behavior.
- `Ctrl = message-encoding:0`  
  Explicit message encoding mode (raw/defined mode in harness).
- `FIPSversion = >=3.5.0`  
  Gates these vectors to FIPS-capable versions at/after 3.5.0.
- `Result = VERIFY_ERROR`  
  Explicit expected failure for invalid vectors.
- Inline comments mark intent:
  - `# invalid signature - too small`
  - `# valid signature and message - signature should verify successfully`
  - `# modified signature - SIGFORS`

### Dependencies
- OpenSSL EVP test parser/runner (`evp_test`) and the recipe invoking it.
- Provider-side SLH-DSA implementation (`SLH-DSA-SHA2-256f`) available under tested build/FIPS conditions.
- Correct parser handling of very large hex payloads.

### Integration role
This data chunk feeds regression/validation coverage for SLH-DSA verify behavior in the recipe suite:
- Reject malformed/truncated signatures.
- Reject tampered signatures (e.g., “SIGFORS” modification).
- Accept valid `(message, signature, public key)` pairs (positive case block present).

### Risks / maintenance concerns
- Extremely large contiguous hex blobs are fragile: one-character edits can silently invalidate vectors.
- Chunk boundaries can cut through vectors (as seen here), making manual review/error triage harder.
- Version gating (`FIPSversion >=3.5.0`) can mask coverage on older CI targets.
- Alias/key mismatch or copy/paste errors are easy in repetitive blocks.

### Study notes
- The file appears structured as repeated vector blocks with optional `Result` for negative cases.
- The same algorithm is exercised across multiple key aliases to vary fixtures while keeping operation type fixed.
- This chunk is a good reference for expected `evp_test` syntax for post-quantum signature verify vectors in OpenSSL.
