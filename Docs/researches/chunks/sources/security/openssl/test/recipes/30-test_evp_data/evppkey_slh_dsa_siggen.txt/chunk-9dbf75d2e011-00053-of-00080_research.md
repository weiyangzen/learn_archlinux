### `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt` (chunk `9dbf75d2e011-00053-of-00080`)

**Purpose**
- This chunk is a large EVP test-vector block for **SLH-DSA signature generation** (post-quantum signatures), including very long message/signature cases.
- It appears to contain multiple case records (e.g., `SLH_DSA_SHAKE_256f_413`, `..._414`, `SLH_DSA_SHA2_128f_427`).

**Important symbols / config**
- `Ctrl = hextest-entropy:<hex>`: injects deterministic entropy into test RNG path.
- `Ctrl = deterministic:0`: explicitly tests randomized signing mode.
- `Ctrl = message-encoding:1`: enables SLH-DSA message encoding option.
- `Ctrl = hexcontext-string:<hex>`: sets context string used during signing.
- `PrivateKeyRaw = <id>:<alg>:<hex>`: raw private-key material for case-local key setup.
- `FIPSversion = >=3.5.0`: gates execution to FIPS-capable versions.
- `Sign-Message = <alg>:<id>`: performs sign operation for the named key/case.
- `Extended-Test = 1` (present in some records): marks heavy/long-vector coverage.
- `Input` / `Output`: message bytes and expected signature bytes (hex).

**Dependencies**
- OpenSSL EVP test harness/parser for recipe data files (`Ctrl`, `PrivateKeyRaw`, `Sign-Message` directives).
- SLH-DSA algorithm support in provider layer (default/FIPS provider paths).
- FIPS-capable build/runtime meeting `>=3.5.0`.

**Integration role**
- Acts as regression/KAT-style coverage for SLH-DSA sign behavior with explicit control parameters.
- Validates that provider option plumbing (`deterministic`, `message-encoding`, context string) and raw-key handling work correctly in EVP tests.
- Provides long-input stress coverage for signature generation.

**Risks / maintenance concerns**
- Extremely large hex blobs are fragile; a 1-byte edit breaks tests and is hard to review.
- Version gating can cause silent skip patterns in older environments.
- Failures may come from provider/FIPS configuration mismatches, not core algorithm defects.
- Large vectors increase test runtime and parsing overhead.

**Study notes**
- Record boundaries are best tracked by `PrivateKeyRaw` + `Sign-Message` pairs.
- This chunk starts/ends mid-stream relative to the full file, so treat it as partial context.
- For debugging, first verify control fields (`deterministic`, entropy, context) before checking algorithm internals.
