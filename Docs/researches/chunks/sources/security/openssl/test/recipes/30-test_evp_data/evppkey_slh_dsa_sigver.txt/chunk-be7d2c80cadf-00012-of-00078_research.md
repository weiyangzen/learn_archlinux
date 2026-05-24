## Chunk Notes: `chunk-be7d2c80cadf-00012-of-00078`
Source: [evppkey_slh_dsa_sigver.txt](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt)

### Purpose
This chunk is part of OpenSSL EVP data-driven signature-verification tests for SLH-DSA (`SLH-DSA-SHA2-256f`), focused on expected verification failures.

### Important Symbols / Configuration Seen
- `FIPSversion = >=3.5.0`: gates these vectors to newer FIPS-capable behavior.
- `Verify-Message-Public = SLH-DSA-SHA2-256f:<key-id>`: verification operation under test.
- `PublicKeyRaw = <id>:SLH-DSA-SHA2-256f:<hex>`: raw public key fixtures (`..._68`, `..._69` in this chunk).
- `Input = <hex>`: message bytes.
- `Output = <hex>`: signature bytes supplied to verifier.
- `Ctrl = hextest-entropy:<hex>`: deterministic test entropy control.
- `Ctrl = message-encoding:1`: message encoding mode flag (test-harness control).
- `Ctrl = hexcontext-string:<hex>`: explicit context-string input.
- `Result = VERIFY_ERROR`: expected negative outcome.

### What This Chunk Specifically Tests
- `# invalid signature - too small`: signature length/format rejection path.
- `# modified signature - R`: tampered signature component rejection path.
- Large leading hex blob appears to be continuation of a prior test vector payload from earlier chunk boundaries.

### Dependencies / Integration Role
- Depends on OpenSSL EVP test recipe parser and SLH-DSA implementation.
- Integrated into the `30-test_evp_data` recipe suite as regression vectors ensuring verifier rejects malformed/tampered signatures.
- Uses deterministic controls (`hextest-entropy`, context string) so failures are reproducible across runs/platforms.

### Risks / Fragility
- Very long single-line hex fields are easy to corrupt with minor edits.
- Control fields are stateful in data-driven harnesses; missing/reset lines outside this chunk could alter behavior.
- `VERIFY_ERROR` only asserts failure class, not necessarily precise internal reason code.
- FIPS version gating may mask behavior differences on older/non-FIPS configs.

### Study Notes
- Treat this file as machine-validated vector data, not hand-edit-friendly prose.
- For full understanding, cross-check adjacent chunks for matching positive cases (`VERIFY_SUCCESS`) and parser state transitions.
- Validate that each comment label (“too small”, “modified R”) maps to exactly one deliberate mutation in the corresponding `Output` signature bytes.
