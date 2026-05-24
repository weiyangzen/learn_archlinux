## `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt` (chunk `be7d2c80cadf-00017`, bytes `4194304-4456448`)

### Purpose
This chunk is a large block of SLH-DSA (`SLH-DSA-SHAKE-192f`) signature-verification test vectors for OpenSSL’s EVP data-driven test framework. It mixes positive and negative verification scenarios, mainly around tampered signatures/messages and malformed signature lengths.

### Important symbols / configuration seen
- `PublicKeyRaw = <alias>:SLH-DSA-SHAKE-192f:<hex>`: defines raw public key fixtures.
- `Verify-Message-Public = SLH-DSA-SHAKE-192f:<alias>`: runs verify operation using a named public key.
- `Input = <hex>`, `Output = <hex>`: message/signature pair inputs for verify tests (field semantics are harness-defined; this file follows that contract).
- `Result = VERIFY_ERROR`: expected failure for negative vectors.
- `FIPSversion = >=3.5.0`: gates these cases to OpenSSL FIPS version range.
- `Ctrl = hextest-entropy:<hex>`, `Ctrl = message-encoding:1`, `Ctrl = hexcontext-string:<hex>`: per-case controls for deterministic test behavior, binary/hex handling, and context-string input.

### Observed test intent in this chunk
- `# modified signature - R` → expected verification failure (`VERIFY_ERROR`).
- `# valid signature and message - signature should verify successfully` → success path (no error result line shown).
- `# modified message` → expected `VERIFY_ERROR`.
- `# invalid signature - too small` → malformed-length rejection case (tail of case continues beyond this chunk boundary).

### Dependencies / integration role
- Consumed by OpenSSL EVP recipe infrastructure (`30-test_evp_data`) and parsed by the generic EVP test harness.
- Depends on provider-side SLH-DSA verify implementation and FIPS-capable execution path.
- Serves as regression coverage for strict verification behavior, not just happy-path correctness.

### Risks / maintenance concerns
- Extremely long hex payloads are brittle: easy to corrupt via whitespace/line-wrap edits.
- Chunk starts/ends mid-stream; case boundaries can be hard to validate manually.
- Version gating (`>=3.5.0`) can hide failures on older branches/build matrices.
- Negative-test correctness relies on exact parser semantics for `Input`/`Output` fields.

### Study notes
- Cross-check full-file boundaries around this chunk to ensure each case has complete directive sets (`PublicKeyRaw`, `Verify-Message-Public`, `Input`, `Output`, optional `Result`).
- Verify the final “too small signature” case has explicit failure expectation in the next chunk.
- If extending vectors, keep tamper type isolated per case (message vs signature vs size) to preserve diagnostic value.
