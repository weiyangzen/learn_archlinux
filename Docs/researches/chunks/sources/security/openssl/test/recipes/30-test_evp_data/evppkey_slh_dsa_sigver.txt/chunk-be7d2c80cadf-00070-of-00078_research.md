## `evppkey_slh_dsa_sigver.txt` (chunk-be7d2c80cadf-00070-of-00078)

**Purpose**
- This chunk is a vector-heavy `EVP` test-data segment for **SLH-DSA signature verification** (`SLH-DSA-SHA2-256s`).
- It exercises negative and positive verify paths using fixed hex inputs/signatures/public keys.

**Key symbols / fields seen**
- `PublicKeyRaw = <id>:SLH-DSA-SHA2-256s:<hex>` defines raw public keys reused by later verify cases.
- `Verify-Message-Public = SLH-DSA-SHA2-256s:<key-id>` selects algorithm + key for verify operation.
- `Input = <hex>` and `Output = <hex>` provide message/signature material for each case.
- `Ctrl = hextest-entropy:<hex>` and `Ctrl = message-encoding:0` configure deterministic test behavior/encoding mode for parser/harness.
- `FIPSversion = >=3.5.0` gates these cases to newer FIPS-capable builds.
- `Result = VERIFY_ERROR` marks expected failure cases.

**Cases visible in this chunk**
- `# modified signature - R` → expected `VERIFY_ERROR` (tampered signature component).
- `# invalid signature - too large` → expected `VERIFY_ERROR` (length/bounds rejection).
- `# invalid signature - too small` → expected `VERIFY_ERROR` (length/bounds rejection).
- `# valid signature and message - signature should verify successfully` → expected success path (positive control).

**Dependencies / integration role**
- Depends on OpenSSL’s `evp_test` recipe parser and the provider-side `EVP_PKEY` SLH-DSA verify implementation.
- Integrated into the `30-test_evp_data` recipe suite as conformance/regression coverage for post-quantum signature verification semantics.
- FIPS gating suggests these vectors also validate behavior in FIPS-approved/provider-constrained runs.

**Risks / maintenance concerns**
- Extremely large inline hex blobs are hard to audit and easy to corrupt during edits.
- Partial corruption (single nibble/byte) can create opaque failures.
- Big vectors increase test I/O/runtime and can mask intent without nearby metadata.

**Study notes**
- Treat this file as declarative test vectors, not algorithm logic.
- For debugging, focus on per-case headers/comments + `Result` first, then key/message/signature mapping.
- Verify failures here are expected for malformed/tampered/signature-size boundary inputs; they are security-relevant regression checks.
