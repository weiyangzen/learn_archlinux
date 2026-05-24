### `evppkey_ml_dsa_sigver.txt` (chunk `00004/00006`) — research notes

- **Purpose in this chunk:** large ML-DSA verification vector set for EVP data-driven tests, mostly negative verification cases (`Result = VERIFY_ERROR`) plus periodic positive baseline cases marked by comments like `# valid signature and message - signature should verify successfully`.
- **Chunk state:** begins in the middle of an existing vector (starts with raw hex before an `Output = ...`), so first case is partial.

- **Key symbols/config fields observed:**
  - `FIPSversion = >=3.5.0`: gates these vectors to OpenSSL/FIPS builds with ML-DSA support.
  - `Verify-Message-Public = <alg>:<key-id>`: verification operation selector (examples: `ML-DSA-87`, `ML-DSA-65`, `ML-DSA-44`).
  - `PublicKeyRaw = <key-id>:<alg>:<hex>`: inline raw public key fixture definition.
  - `Input = <hex>` and `Output = <hex>`: message/signature payloads used by verify tests (hex-form).
  - `Ctrl = message-encoding:1`: input is hex-encoded message bytes.
  - `Ctrl = hexcontext-string:<hex>`: context-binding input for ML-DSA verification.
  - `Ctrl = mu:0|1`: toggles alternate verify mode/parameter path (both exercised here).
  - `Result = VERIFY_ERROR`: expected failure for tampered vectors.

- **Test intent patterns in this chunk:**
  - Explicit tampering categories: `modified signature - commitment`, `- hint`, `- z`, and `modified message`.
  - Multiple security levels are covered (`44`, `65`, `87`) with repeated malformed variants to ensure rejection behavior.

- **Dependencies/integration role:**
  - Consumed by OpenSSL EVP recipe harness (`test/recipes/30-test_evp_data`), exercising provider-level ML-DSA verify paths and control-parameter handling (`mu`, context string, encoding).
  - Acts as a conformance/regression layer for rejection semantics, not performance.

- **Risks/maintenance concerns:**
  - Extremely long hex vectors are copy/edit fragile; one-byte drift can invalidate many expectations.
  - Mid-record chunk boundaries make manual review error-prone.
  - Format sensitivity (`Ctrl` ordering, key-id references) can cause false negatives if edited inconsistently.

- **Study notes:**
  - Treat each block as a fixture transaction: key declaration + verify invocation + controls + expected result.
  - Positive cases appear to rely on implicit success (often no explicit `Result`) versus explicit `VERIFY_ERROR` for negatives.
