## CHUNK Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt` (chunk-be7d2c80cadf-00061-of-00078)

### Purpose
This chunk is a dense set of **EVP test vectors** for `SLH-DSA-SHAKE-256s` signature verification in OpenSSL’s `evp_test` framework.  
It mixes **negative verification cases** (`Result = VERIFY_ERROR`) and a **positive case** (commented as valid signature/message).

### Important symbols / configuration seen here
- `PublicKeyRaw = <label>:SLH-DSA-SHAKE-256s:<hex>`  
  Defines raw public keys for named test instances (`..._394`, `..._395`, `..._396`, `..._397`).
- `Verify-Message-Public = SLH-DSA-SHAKE-256s:<label>`  
  Selects verify operation and binds it to one of the above keys.
- `Input = <hex>` and `Output = <hex>`  
  Large message/signature blobs used for verify tests.
- `FIPSversion = >=3.5.0`  
  Gates these vectors to newer FIPS-capable builds.
- `Ctrl = hextest-entropy:<hex>`, `Ctrl = message-encoding:1`, `Ctrl = hexcontext-string:<hex>`  
  Extra per-test controls for deterministic/encoded test handling in the EVP test harness.
- Comments label intent:
  - `# modified signature - SIGHT`
  - `# modified message`
  - `# valid signature and message - signature should verify successfully`
  - `# modified signature - R`
- `Result = VERIFY_ERROR` explicitly marks expected failure in negative cases.

### Dependencies and integration role
- Consumed by OpenSSL’s EVP test runner (`test/evp_test` via recipe `30-test_evp_data`).
- Depends on provider support for `SLH-DSA-SHAKE-256s` and FIPS policy checks.
- Acts as **regression coverage** for SLH-DSA verification behavior: rejecting tampered inputs and accepting valid vectors.

### Risks / fragility
- Extremely large hex payloads are copy/paste-sensitive; a single nibble error can invalidate intent.
- Partial chunk starts/ends mid-stream, so one case boundary may be outside visible context.
- Version gate (`>=3.5.0`) can hide failures on older branches or misconfigured CI matrices.
- Semantic meaning of tags like `SIGHT`/`R` is not self-documenting here; maintainability relies on external spec/test knowledge.

### Study notes
- Treat this file as **data-driven security regression input**, not algorithm code.
- For deeper analysis, cross-read:
  - EVP test parser handling of `Verify-Message-Public`, `Input`, `Output`, and `Ctrl`.
  - SLH-DSA provider verify implementation and FIPS enablement paths.
- Useful review strategy: map each named key block (`_394`…`_397`) to expected pass/fail and mutation type (signature field vs message).
