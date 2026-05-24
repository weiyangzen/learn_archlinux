## CHUNK Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt` (chunk-be7d2c80cadf-00074-of-00078)

**Purpose**
- This chunk is a data-driven EVP signature-verification test corpus for SLH-DSA (post-quantum) using SHAKE parameter sets.
- It focuses on `sigver` behavior for both valid and intentionally malformed signatures.

**Important symbols / configuration**
- `FIPSversion = >=3.5.0`: gates these vectors to FIPS-capable builds/version range.
- `PublicKeyRaw = <label>:<alg>:<hex>`: defines named raw public keys for reuse in later cases.
- `Verify-Message-Public = <alg>:<key_label>`: selects verify operation and key.
- `Input = <hex>` and `Output = <hex>`: message/signature payloads used by the EVP test harness.
- `Ctrl = hextest-entropy:<hex>` and `Ctrl = message-encoding:0`: per-case controls affecting deterministic test behavior and message encoding mode.
- `Result = VERIFY_ERROR`: explicit expected failure for negative tests.
- Comments identify mutation class, e.g. `# modified signature - R`, `# modified signature - SIGHT`, `# invalid signature - too large`, and valid-path comments.

**What this chunk covers**
- SLH-DSA-SHAKE-192s cases with key IDs around `485`–`490`.
- Transition into SLH-DSA-SHAKE-256s (`..._491`) with modified-signature negative tests.
- Mix of failing vectors (`VERIFY_ERROR`) and success-intended vectors (not always accompanied by explicit `Result`, implying default success expectation in this format).

**Dependencies / integration role**
- Intended for OpenSSL’s EVP data-test framework (`test/recipes/30-test_evp_data`).
- Depends on SLH-DSA algorithm/provider availability and FIPS-gated execution.
- Integrates as regression coverage for parser + verify path correctness (accept valid, reject malformed).

**Risks / maintenance concerns**
- Extremely large hex blobs are fragile to copy/edit corruption and hard to review manually.
- Inconsistent explicitness of expected success (`Result` absent in some valid cases) can be misread by new maintainers.
- Mutation labels (`R`, `SIGHT`, “too large”) require knowing SLH-DSA signature structure to interpret precisely.

**Study notes**
- Treat each stanza as an independent vector: key declaration, operation directive, payloads, controls, expected result.
- Negative-test pattern is clear: malformed signature + `Result = VERIFY_ERROR`.
- This chunk begins/ends mid-file, so full case boundaries and any global defaults should be confirmed against adjacent chunks.
