## Chunk Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt` (partial)

### Purpose
This chunk is a large set of **SLH-DSA signature verification test vectors** (specifically `SLH-DSA-SHAKE-256f`) for OpenSSL’s EVP data-driven test suite.  
It mixes **negative** (`Result = VERIFY_ERROR`) and **positive** (“valid signature and message”) verification cases.

### Important symbols / configuration in this chunk
- `FIPSversion = >=3.5.0`: gates these vectors to FIPS-capable builds/version range.
- `Verify-Message-Public = SLH-DSA-SHAKE-256f:<key-id>`: selects verify operation + key alias.
- `PublicKeyRaw = <alias>:SLH-DSA-SHAKE-256f:<hex>`: defines raw public keys.
- `Input = <hex>`: message bytes.
- `Output = <hex>`: signature bytes supplied for verification.
- `Result = VERIFY_ERROR`: expected failure for malformed/modified vectors.
- `Ctrl = hextest-entropy:<hex>`, `Ctrl = message-encoding:1`, `Ctrl = hexcontext-string:<hex-or-empty>`: per-test controls affecting deterministic test context/encoding.
- Comment markers indicate intent, e.g.:
  - `# valid signature and message - signature should verify successfully`
  - `# modified signature - SIGFORS` (explicit corruption case).

### Dependencies
- Depends on OpenSSL’s EVP test-vector parser/executor for recipe `30-test_evp_data`.
- Depends on SLH-DSA SHAKE-256f algorithm support being present (and FIPS gating allowing execution).

### Integration role
This data file contributes regression coverage for:
- correct verify acceptance of valid signature/message pairs,
- rejection of tampered signatures (e.g., SIGFORS-modified),
- handling of context-string and encoding controls in the verify path.

### Risks / fragility
- Very large hex blobs are error-prone to edit/review; single-byte mistakes can invalidate intent.
- Chunk begins/ends mid-stream, so some record boundaries are not fully visible here.
- Empty vs non-empty `hexcontext-string` cases can be subtle and easy to misinterpret.
- FIPS version gating can hide tests in some CI configurations, reducing effective coverage.

### Study notes
- Treat this file as a declarative mini-language: comments + `key=value` records.
- For debugging failures, first map `{PublicKeyRaw alias, Input, Output, Ctrl, expected Result}` as one unit.
- Negative cases here are as important as positive ones; they validate strict rejection behavior, not just happy-path verification.
