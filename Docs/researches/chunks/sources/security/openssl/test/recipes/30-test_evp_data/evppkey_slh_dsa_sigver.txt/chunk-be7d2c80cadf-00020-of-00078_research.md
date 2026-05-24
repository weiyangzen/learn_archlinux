## Chunk Notes — `evppkey_slh_dsa_sigver.txt` (partial view)

### Purpose
This chunk is part of OpenSSL EVP-PKEY data-driven tests for **SLH-DSA SHAKE-256f signature verification**.  
It is focused on **negative verification cases** (expected failure), evidenced by repeated `Result = VERIFY_ERROR`.

### Important symbols / configuration seen
- `FIPSversion = >=3.5.0`  
  - Gates these vectors to FIPS-capable builds/version range.
- `Verify-Message-Public = SLH-DSA-SHAKE-256f:<key-id>`  
  - Operation under test: verify signature with a named public key.
- `PublicKeyRaw = <id>:SLH-DSA-SHAKE-256f:<hex>`  
  - Inline raw public keys bound to local IDs (`..._141`, `_142`, `_143`).
- `Input = <hex>` and `Output = <hex>`  
  - Large hex payloads used as message/signature inputs for verify test records.
- `Ctrl = message-encoding:1`  
  - Indicates hex/binary-style encoding handling in the test harness.
- `Ctrl = hexcontext-string:<hex>`  
  - Supplies explicit context string bytes for signature API parameters.
- `Ctrl = hextest-entropy:<hex>`  
  - Deterministic entropy control for reproducibility.
- Inline case labels:
  - `# invalid signature - too small`
  - `# modified message`
  - `# invalid signature - too large`

### Dependencies
- Parsed by OpenSSL’s EVP test-data framework used by recipe `30-test_evp_data`.
- Relies on SLH-DSA provider/EVP implementation supporting:
  - `SLH-DSA-SHAKE-256f`
  - context-string controls
  - deterministic test entropy controls
  - verify error reporting semantics (`VERIFY_ERROR`).

### Integration role
- Acts as regression coverage for signature-verification rejection logic:
  - malformed signature length bounds
  - message tampering mismatch
  - context-aware verification failure paths.
- Helps confirm FIPS-scoped behavior from version `3.5.0` onward.

### Risks / maintenance concerns
- Extremely long hex blobs are fragile (copy/paste, truncation, invisible corruption).
- Small formatting mistakes can silently invalidate intent or cause parse failures.
- Version gating can hide failures on older branches (test appears “skipped” rather than failing).
- Negative tests depend on exact parser and error-class behavior; implementation changes may require coordinated vector updates.

### Study notes
- This chunk is a **partial file view**; it shows a concentrated region of failing-vector records around key IDs `141–143`.
- To reason about full semantics, review the surrounding file grammar and corresponding EVP test parser behavior for `Verify-Message-Public` records and `Ctrl` directives.
