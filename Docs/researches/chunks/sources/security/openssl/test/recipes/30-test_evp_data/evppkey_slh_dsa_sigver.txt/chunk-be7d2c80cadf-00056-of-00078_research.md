## Chunk Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt` (chunk `00056/00078`)

### Purpose
This chunk is part of OpenSSL’s data-driven EVP signature verification tests for `SLH-DSA-SHA2-256s`.  
It defines large known-answer vectors for message verification, including both expected-pass and expected-fail cases.

### Important Symbols / Configuration Seen
- `FIPSversion = >=3.5.0`  
  Gates these cases to FIPS-capable versions where this algorithm/path is supported.
- `Verify-Message-Public = SLH-DSA-SHA2-256s:<key-id>`  
  Selects verify-with-public-key operation for a named vector key.
- `PublicKeyRaw = <id>:SLH-DSA-SHA2-256s:<hex>`  
  Inline raw public key material for each case (`..._318` to `..._321` visible here).
- `Input = <hex>` and `Output = <hex>`  
  Hex payloads used by the verify-message test path (message/signature pair in this test format).
- `Ctrl = ...` controls:
  - `hextest-entropy:<hex>`
  - `message-encoding:1`
  - `hexcontext-string:<hex>`
- `Result = VERIFY_ERROR`  
  Explicitly marks negative tests (verification must fail).

### Case Patterns in This Chunk
- Negative-path vectors are labeled with comments like `# modified message` and include `Result = VERIFY_ERROR`.
- A positive-path vector is explicitly labeled `# valid signature and message - signature should verify successfully` and omits `VERIFY_ERROR` for that case.
- A later case is labeled `# modified signature - SIGHT` (likely intended “slight”), indicating signature tampering coverage.

### Dependencies / Integration Role
- Consumed by the EVP test harness under `test/recipes/30-test_evp_data`.
- Exercises provider-backed SLH-DSA verify-message APIs with parameter controls (`message-encoding`, context string, entropy injection).
- Acts as regression coverage for:
  - Correct rejection on modified message/signature.
  - Correct acceptance on valid vector.
  - FIPS-gated behavior for this algorithm family.

### Risks / Maintenance Concerns
- Extremely large inline hex vectors are brittle to manual edits; a single nibble change can silently alter expected behavior.
- Test readability is low; comment quality and exact labels matter for future debugging.
- Potential typo (`SIGHT`) may reduce clarity when diagnosing failures.
- Because vectors are huge, parser/performance/memory edge behavior is part of what this file implicitly stresses.

### Study Notes
- Follow one complete case template (`FIPSversion` → operation line → `Input`/`Output` → `Ctrl` → `Result`) and reuse it to parse others.
- For debugging failures, first verify control-line handling (`message-encoding`, context string) before inspecting full hex blobs.
- Key IDs (`SLH_DSA_SHA2_256s_318` etc.) are the anchor for mapping operation lines to raw key definitions.
