## CHUNK `evppkey_slh_dsa_sigver.txt` (bytes 3,407,872–3,670,016)

### Purpose
This chunk is a **negative-test vector block** for SLH-DSA signature verification (`SLH-DSA-SHAKE-128f`) in OpenSSL EVP data tests.  
It defines cases where verification must fail (`Result = VERIFY_ERROR`) after message/signature tampering or invalid signature sizing.

### Important symbols / configuration
- `FIPSversion = >=3.5.0`  
  - Gates these vectors to builds/version contexts where this algorithm path is expected.
- `Verify-Message-Public = SLH-DSA-SHAKE-128f:<key-id>`  
  - Selects verify operation and named raw public key.
- `PublicKeyRaw = <id>:SLH-DSA-SHAKE-128f:<hex>`  
  - Declares test public keys (`..._88` through `..._94` visible here).
- `Input = <hex>` / `Output = <hex>`  
  - Message/signature material (per EVP test format convention for verify-message tests).
- `Ctrl = hextest-entropy:...`, `Ctrl = hexcontext-string:...`, `Ctrl = message-encoding:1`  
  - Test controls for deterministic parsing/encoding/context handling.
- Comments label mutation class:
  - `# modified signature - SIGFORS`
  - `# modified message`
  - `# invalid signature - too large`
  - `# invalid signature - too small`
  - `# modified signature - SIGHT`

### Dependencies
- Parsed by OpenSSL’s EVP test harness used by `test/recipes/30-test_evp_data`.
- Depends on provider-side SLH-DSA verify implementation and EVP test directive parser behavior.

### Integration role
- Acts as regression coverage for **rejection paths**:
  - altered signature internals,
  - altered message,
  - boundary-length signature errors.
- Ensures verification does not accidentally accept malformed/tampered inputs for SHAKE-128f parameterization.

### Risks / maintenance concerns
- Extremely large hex payloads are fragile: single-byte edits can silently change case semantics.
- Readability is low; review/debugging failures is expensive.
- Version gating (`>=3.5.0`) can hide issues in other build/test matrices.
- This chunk starts/ends mid-file; first large hex block appears to continue prior data, so local interpretation can be incomplete without neighboring chunks.

### Study notes
- Visible sequence is mostly a repeated template: define key, annotate mutation type, set controls, expect `VERIFY_ERROR`.
- Key IDs increment (`88`→`94`), suggesting broad corpus coverage rather than single-edge-case focus.
- Useful as canonical examples for how OpenSSL encodes post-quantum verify negative vectors in EVP data format.
