## File: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt` (chunk `be7d2c80cadf-00051-of-00078`)

### Purpose
This chunk is a large set of SLH-DSA verify test vectors for OpenSSL EVP tests, focused on negative verification behavior plus at least one explicit positive case.

### Important symbols / configuration seen
- `PublicKeyRaw = <id>:<alg>:<hex>` defines raw public keys (e.g., `SLH_DSA_SHA2_128s_*`, `SLH_DSA_SHA2_192s_*`).
- `Verify-Message-Public = <alg>:<key-id>` binds a test case to algorithm/key.
- `FIPSversion = >=3.5.0` gates these cases to FIPS-capable builds/version range.
- `Input = <hex>` and `Output = <hex>` carry message/signature material for verify operations.
- `Result = VERIFY_ERROR` marks expected verify failure for mutated/invalid cases.
- `Ctrl = ...` includes:
  - `message-encoding:1`
  - `hexcontext-string:<hex>`
  - `hextest-entropy:<hex>`

### What this chunk covers
- Mutation classes explicitly labeled in comments:
  - `# modified message`
  - `# modified signature - R`
  - `# modified signature - SIGHT`
  - `# invalid signature - too small`
- At least one `# valid signature and message - signature should verify successfully` case (no `VERIFY_ERROR` line immediately following it in the shown region).

### Dependencies / integration role
- Consumed by OpenSSL’s EVP data-driven test harness (the `evp_test` recipe path indicates parser-driven execution).
- Depends on SLH-DSA implementations for SHA2 parameter sets (`128s`, `192s`) and FIPS-provider availability.
- Acts as regression coverage for strict signature verification failure modes and context-bound verification handling.

### Risks / maintenance concerns
- Extremely large hex blobs make manual edits error-prone; small truncation/whitespace changes can silently invalidate vectors.
- Because cases are version-gated (`>=3.5.0`), failures can be skipped on older environments, reducing effective coverage.
- This chunk starts/ends mid-stream, so case boundaries can be hard to audit without adjacent chunks.
- The meaning/order of `Input` vs `Output` must remain consistent with EVP test parser expectations; accidental inversion would produce misleading failures.

### Study notes
- Cross-check parser semantics for `Verify-Message-Public`, `Input`, `Output`, and `Ctrl` handling in the EVP test framework.
- Verify each labeled mutation type maps to the expected `VERIFY_ERROR` outcome.
- Confirm uniqueness and reuse patterns of `PublicKeyRaw` IDs across full file.
- Review neighboring chunks for full case delimiters and any header-level defaults not visible here.
