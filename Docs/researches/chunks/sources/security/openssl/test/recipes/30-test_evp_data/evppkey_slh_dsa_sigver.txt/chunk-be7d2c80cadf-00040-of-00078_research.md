## Chunk Notes: `evppkey_slh_dsa_sigver.txt` (chunk-be7d2c80cadf-00040-of-00078)

**Purpose**
- This chunk is test-vector data for OpenSSL `evp_test` signature verification of SLH-DSA (SPHINCS+-family) keys/signatures.
- It is focused on **negative verification cases** (`Result = VERIFY_ERROR`) plus at least one **positive case** (“valid signature and message - signature should verify successfully”).

**Important Symbols / Configuration**
- `Verify-Message-Public = <alg>:<key-id>` selects verify operation + key alias.
- `PublicKeyRaw = <key-id>:<alg>:<hex>` defines raw public keys used by later verify blocks.
- `Input = <hex>` is message input for verification.
- `Output = <hex>` is signature bytes presented for verification.
- `Result = VERIFY_ERROR` marks expected failure cases.
- `FIPSversion = >=3.5.0` gates these vectors to builds with required FIPS/provider support.
- `Ctrl = message-encoding:0` indicates raw/binary message encoding mode.
- `Ctrl = hextest-entropy:<hex>` appears repeatedly to force deterministic entropy state in the test harness.

**Observed Case Types in This Chunk**
- “modified signature - SIGHT”
- “modified signature - R”
- “invalid signature - too small”
- “valid signature and message - signature should verify successfully” (followed by further vectors)

**Dependencies**
- OpenSSL EVP test harness parser (`evp_test`) and the `30-test_evp_data` recipe runner.
- SLH-DSA implementations in loaded providers (default/FIPS, depending on build config).
- Version/FIPS feature gates for `SLH-DSA-SHAKE-128f` and `SLH-DSA-SHAKE-192f`.

**Integration Role**
- Acts as declarative regression coverage for signature verification behavior across SLH-DSA parameter sets.
- Ensures malformed/tampered signatures are rejected consistently, and known-good vectors verify.

**Risks / Fragility**
- Extremely large inline hex blobs are hard to review and easy to corrupt with small edits.
- Parser format is strict; small label/spacing mistakes can invalidate whole test blocks.
- Failure checks are coarse (`VERIFY_ERROR`), so specific error-path regressions may go unnoticed.
- This is a partial chunk; at least one test block appears cut by chunk boundary, so local interpretation can miss surrounding setup/teardown context.

**Study Notes**
- To trace execution, correlate this data format with `evp_test` field handlers (`PublicKeyRaw`, `Verify-Message-Public`, `Ctrl`, `Result`).
- Useful audit target: how `hextest-entropy` affects SLH-DSA verify paths (if at all) versus only harness determinism.
- For future maintenance, consider scripted vector generation/validation to reduce manual hex handling errors.
