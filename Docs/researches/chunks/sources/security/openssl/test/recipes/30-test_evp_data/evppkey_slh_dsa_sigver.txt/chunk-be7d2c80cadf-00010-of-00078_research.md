### `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt` (chunk `00010/00078`)

**Purpose**
- This chunk is test-vector data for EVP_PKEY SLH-DSA signature verification (`SLH-DSA-SHA2-256f`), mixing negative and positive cases.

**Important symbols / configuration**
- `FIPSversion = >=3.5.0`: gates these cases to newer FIPS-capable builds.
- `Verify-Message-Public = SLH-DSA-SHA2-256f:<key-alias>`: verification operation and key alias binding.
- `PublicKeyRaw = <alias>:SLH-DSA-SHA2-256f:<hex>`: raw public key material fixtures.
- `Ctrl = message-encoding:1`: message/signature data is hex-encoded.
- `Ctrl = hexcontext-string:<hex>`: explicit context string for verification.
- `Ctrl = hextest-entropy:<hex>`: deterministic entropy/control input for the test harness.
- `Result = VERIFY_ERROR`: expected failure for tampered inputs.
- `Input` / `Output`: large hex payloads used as message/signature pair inputs.

**Observed cases in this chunk**
- `SLH_DSA_SHA2_256f_63`: marked “modified message”, expected `VERIFY_ERROR`.
- `SLH_DSA_SHA2_256f_64`: marked “modified signature - SIGFORS”, expected `VERIFY_ERROR`.
- `SLH_DSA_SHA2_256f_65`: marked as valid message/signature intended to verify successfully; entry appears to continue beyond this chunk.

**Dependencies**
- Consumed by OpenSSL’s EVP test recipe framework (`evp_test`-style parser).
- Depends on SLH-DSA algorithm/provider availability and FIPS version gating.

**Integration role**
- Provides regression coverage that verification rejects altered message/signature data and accepts valid vectors.
- Helps validate context-bound verification behavior and provider/FIPS-path correctness.

**Risks**
- Very large hex vectors are fragile: single-byte edit can silently invalidate intent.
- If `FIPSversion` gating skips execution, coverage may be absent on some CI lanes.
- Chunk ends mid-sequence, so full positive-case completion is not visible here.

**Study notes**
- Confirm in adjacent chunks how case `_65` encodes expected success (often implicit via no `Result` error).
- Cross-check parser semantics for `hextest-entropy` and context handling in SLH-DSA verify tests.
- Keep vector metadata comments (`modified message`, `modified signature`) aligned with actual mutation location.
