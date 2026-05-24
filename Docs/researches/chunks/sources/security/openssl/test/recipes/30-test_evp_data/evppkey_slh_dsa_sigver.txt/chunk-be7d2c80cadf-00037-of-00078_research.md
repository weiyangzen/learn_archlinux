### Chunk Notes — `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt` (chunk-be7d2c80cadf-00037-of-00078)

**Purpose**
- This chunk is part of OpenSSL’s data-driven `evp_test` vectors for SLH-DSA signature verification (`Verify-Message-Public`).
- It mixes negative and positive verification cases for `SLH-DSA-SHA2-256f`, including explicit malformed-signature checks.

**Important symbols / configuration in this chunk**
- `FIPSversion = >=3.5.0`: gates these tests to FIPS-capable versions/configs.
- `PublicKeyRaw = <name>:<alg>:<hex>`: defines public keys used by later verify operations.
- `Verify-Message-Public = <alg>:<keyname>`: selects verify op + key alias.
- `Input = <hex>` and `Output = <hex>`: message/signature payloads (very large in this area).
- `Ctrl = hextest-entropy:<hex>`: per-test control input for deterministic harness behavior.
- `Ctrl = message-encoding:0`: verify control for message interpretation mode.
- `Result = VERIFY_ERROR`: expected failure marker for negative vectors.

**What this specific chunk shows**
- Tail of a prior verify block ending in `Result = VERIFY_ERROR`.
- Case around `SLH_DSA_SHA2_256f_209` labeled **“invalid signature - too large”**, expecting `VERIFY_ERROR`.
- Next case `SLH_DSA_SHA2_256f_210` labeled **“valid signature and message - signature should verify successfully”** (positive path begins here).

**Dependencies**
- Parsed and executed by OpenSSL `evp_test` framework (`test/evp_test.c`).
- Uses SLH-DSA provider implementation (algorithm string `SLH-DSA-SHA2-256f`).
- Field style matches generator scripts used for PQ signature datasets (`test/slhdsa_parse.py` family).

**Integration role**
- Regression coverage for SLH-DSA verify behavior under FIPS gating.
- Validates both strict rejection rules (oversized signature) and normal acceptance for same parameter set family.

**Risks / maintenance concerns**
- Extremely large hex blobs are brittle: easy to corrupt by truncation/whitespace edits.
- Partial chunks can hide expected-success terminators; context must be checked before editing.
- Conditional `FIPSversion` means failures may be environment/config dependent, not purely algorithmic.

**Study notes**
- Compare `_209` (negative) vs `_210` (positive) to understand boundary conditions.
- If debugging failures, inspect `Verify-Message-Public` handling and `Ctrl` parsing in `evp_test.c`.
- Treat this file as generated-like test data: prefer scripted regeneration over manual byte edits.
