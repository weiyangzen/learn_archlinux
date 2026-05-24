### `evppkey_slh_dsa_sigver.txt` (chunk `be7d2c80cadf-00069-of-00078`)

**Purpose**
- This chunk is test-vector data for EVP signature verification of `SLH-DSA-SHA2-256s`.
- It exercises both negative and positive verification outcomes: malformed/modified signatures must fail, valid signature/message must pass.

**Important symbols / configuration**
- `FIPSversion = >=3.5.0`: gates these vectors to builds where this algorithm/path is expected.
- `PublicKeyRaw = <alias>:SLH-DSA-SHA2-256s:<hex>`: defines named raw public keys (`..._454` to `..._457` in this slice).
- `Verify-Message-Public = SLH-DSA-SHA2-256s:<alias>`: binds verify operation to algorithm + key alias.
- `Input = <hex>` and `Output = <hex>`: message/signature payload fields used by the EVP test harness.
- `Ctrl = message-encoding:0`: explicit binary/hex message handling mode.
- `Ctrl = hextest-entropy:<hex>`: fixed entropy control for reproducible test behavior.
- `Result = VERIFY_ERROR`: expected failure marker for negative cases.
- Inline comments classify failure type (e.g., “too small”, “modified signature - SIGHT”, “modified signature - SIGFORS”).

**Dependencies**
- OpenSSL EVP test recipe parser/runner (`30-test_evp_data` flow).
- Provider implementation of `SLH-DSA-SHA2-256s` (including FIPS-enabled path where applicable).
- Strict parser compliance with this key/value vector format.

**Integration role**
- Acts as conformance/regression coverage for verification robustness:
  - reject truncated signatures,
  - reject bit-level tampering in specific signature substructures,
  - accept a valid signature/message pair.

**Risks / maintenance concerns**
- Extremely large hex blobs are fragile: whitespace, truncation, or copy errors can silently invalidate cases.
- Alias/value mismatches (`PublicKeyRaw` vs `Verify-Message-Public`) can cause misleading failures.
- Version gating may skip coverage on older branches/build configs.

**Study notes**
- This chunk is a mid-file window focused on `SLH_DSA_SHA2_256s_454..457`.
- For debugging, map each comment label to its expected `Result` and confirm harness emits the same classification path (error vs success).
