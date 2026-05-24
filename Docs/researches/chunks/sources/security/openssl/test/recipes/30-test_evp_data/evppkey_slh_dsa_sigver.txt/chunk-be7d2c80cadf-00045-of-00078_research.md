## File: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt` (chunk `be7d2c80cadf-00045-of-00078`)

### Purpose
This chunk is part of OpenSSL EVP test-vector data for **SLH-DSA SHAKE-256f** signature verification.  
It focuses on **negative verification cases** (`Result = VERIFY_ERROR`) using intentionally modified inputs (message/signature corruption).

### Important symbols and configuration
- `FIPSversion = >=3.5.0`
  - Gates these cases to FIPS-capable builds/version paths.
- `Verify-Message-Public = SLH-DSA-SHAKE-256f:<key-id>`
  - Declares verify operation with a named public key reference.
- `PublicKeyRaw = <key-id>:SLH-DSA-SHAKE-256f:<hex>`
  - Defines raw public keys (`..._240`, `..._241`, `..._242` in this chunk).
- `Input = <hex>`
  - Message bytes (very large payloads).
- `Output = <hex>`
  - Signature bytes.
- `Result = VERIFY_ERROR`
  - Expected failure outcome for tampered cases.
- `Ctrl = hextest-entropy:<hex>`, `Ctrl = message-encoding:0`
  - Test-harness controls for deterministic parsing/encoding behavior.
- Inline comments mark intent:
  - `# modified message`
  - `# modified signature - SIGFORS`

### Dependencies
- OpenSSL EVP test framework/parser (the `evp_test`-style recipe loader).
- Provider support for `SLH-DSA-SHAKE-256f` verify.
- FIPS/provider version gating logic honoring `FIPSversion >=3.5.0`.

### Integration role
- Serves as regression/robustness coverage in `30-test_evp_data` for PQ signature verify paths.
- Ensures verifier rejects:
  - altered message with otherwise paired key/signature context;
  - altered signature components (notably SIGFORS-related tampering).
- Helps catch permissive-acceptance bugs in SLH-DSA verify implementation.

### Risks / maintenance concerns
- Extremely large hex blobs make review and diff auditing difficult.
- Chunk begins/ends mid-stream, so record-boundary mistakes are easy during edits.
- Mis-parsing of `Input`/`Output` semantics or encoding controls could silently invalidate test intent.
- FIPS version gates can drift from actual provider behavior over releases.

### Study notes
- Treat this as a **data-driven conformance block**, not algorithm logic.
- For deeper validation, map each failing case to a specific corruption type and verify only expected failures trigger.
- Confirm parser expectations for `Verify-Message-Public` ordering and field meaning before modifying vectors.
