## Chunk Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt` (partial)

### Purpose
This chunk is a large data-vector segment for EVP PKEY SLH-DSA signature verification tests. It defines known-good and known-bad verify cases for post-quantum SLH-DSA parameter sets.

### Important Symbols / Configuration
- `FIPSversion = >=3.5.0`: gates these cases to FIPS-capable builds/version range.
- `PublicKeyRaw = <id>:<alg>:<hex>`: binds a named raw public key to an algorithm.
- `Verify-Message-Public = <alg>:<key_id>`: declares verification operation type and key reference.
- `Input = <hex>`: message bytes.
- `Output = <hex>`: signature bytes.
- `Ctrl = hextest-entropy:<hex>`: deterministic entropy/control input for harness behavior.
- `Ctrl = message-encoding:1`: message handling mode (hex/binary interpretation control).
- `Ctrl = hexcontext-string:<hex or empty>`: optional context string for SLH-DSA variants that support context.
- `Result = VERIFY_ERROR`: expected failure marker for negative tests.

### Observed Case Patterns in This Chunk
- Negative case: modified message, expected `VERIFY_ERROR`.
- Negative case: invalid signature (“too small”), expected `VERIFY_ERROR`.
- Positive case: valid signature/message pair, expected successful verify (commented expectation, no `Result = VERIFY_ERROR`).

Algorithms visible here include:
- `SLH-DSA-SHA2-256f`
- `SLH-DSA-SHAKE-128f`

### Dependencies
- OpenSSL EVP test recipe runner (`30-test_evp_data`) and EVP test-file parser.
- SLH-DSA provider/EVP implementation in OpenSSL.
- FIPS/provider capability checks (due to `FIPSversion` gating).

### Integration Role
This chunk is part of OpenSSL’s data-driven crypto regression suite, specifically validating SLH-DSA verify behavior across:
- algorithm families (`SHA2`/`SHAKE`),
- valid vs invalid signatures,
- message/context handling controls,
- boundary/error handling paths.

### Risks / Maintenance Concerns
- Extremely large inline hex blobs are hard to review and easy to corrupt.
- Parser strictness means small formatting mistakes can silently invalidate intent.
- Case boundary readability is low in partial/mid-file chunks, increasing audit difficulty.
- Large vectors can increase test runtime and memory pressure.

### Study Notes
- Focus on grammar of the test format first (`PublicKeyRaw`, `Verify-Message-Public`, `Input`, `Output`, `Ctrl`, `Result`).
- Treat comments as expected semantics and confirm they match explicit `Result` lines.
- For this file, prioritize semantic checks (algorithm/key binding, expected pass/fail) over manual hex inspection.
