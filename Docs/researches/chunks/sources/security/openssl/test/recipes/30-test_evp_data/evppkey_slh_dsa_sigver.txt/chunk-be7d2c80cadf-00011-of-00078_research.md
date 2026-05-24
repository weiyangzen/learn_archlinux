### CHUNK Notes — `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt` (chunk `be7d2c80cadf-00011-of-00078`)

**Purpose**
- This chunk is part of OpenSSL EVP data-driven tests for **SLH-DSA signature verification** (`sigver`).
- It contains very large hex test vectors plus negative-case scenarios to confirm verify-time rejection behavior.

**Important symbols / configuration seen**
- `PublicKeyRaw = <label>:SLH-DSA-SHA2-256f:<hex>`: registers raw public keys for reuse by label.
- `Verify-Message-Public = SLH-DSA-SHA2-256f:<label>`: selects message-verify operation with the referenced public key.
- `Input`, `Output`, `Result`: per-test payloads and expected outcome (this chunk explicitly shows `Result = VERIFY_ERROR` for a modified-signature case).
- `Ctrl = message-encoding:1`: explicit verify/sign parameterization for message encoding mode.
- `Ctrl = hexcontext-string:<hex>`: context string supplied to the SLH-DSA operation.
- `Ctrl = hextest-entropy:<hex>`: deterministic test entropy input used by the harness.
- `FIPSversion = >=3.5.0`: gates these vectors to newer FIPS-capable versions.

**Notable cases in this chunk**
- `# modified signature - SIGFORS`: tampered signature component should fail verification (`VERIFY_ERROR`).
- `# invalid signature - too large`: oversized signature negative test begins here (expected failure behavior is implied by comment; full assertion may be outside this chunk boundary).

**Dependencies / integration role**
- Depends on EVP test framework parsing in `30-test_evp_data` recipes and SLH-DSA provider support.
- Exercises algorithm-specific control parameters (`message-encoding`, context handling) in the verify path.
- Acts as regression coverage for malformed/tampered SLH-DSA signatures under FIPS-version constraints.

**Risks / maintenance concerns**
- Massive inline hex vectors are fragile (copy/paste/truncation mistakes are hard to detect by inspection).
- Chunk starts/ends mid-stream, so test-record boundaries can be easy to misread without full-file context.
- Version gating (`FIPSversion >=3.5.0`) can hide failures on older CI targets if not mirrored by separate coverage.

**Study notes**
- Parse by record markers (`PublicKeyRaw`, `Verify-Message-Public`, `Input`, `Output`, `Result`, `Ctrl`) rather than line length.
- Treat comments (`modified signature`, `too large`) as semantic intent for negative testing.
- For review/debug, validate that each negative case ends in explicit failure expectation and does not only rely on comment intent.
