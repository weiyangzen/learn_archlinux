### Chunk Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt` (chunk-9dbf75d2e011-00045-of-00080)

**Purpose**
- This chunk is test-vector data for SLH-DSA signature generation in OpenSSL’s EVP data-driven test suite.
- It defines known inputs, key material, and expected signatures for `SLH-DSA-SHA2-256f` cases.

**What appears in this chunk**
- Very large hex blobs (likely signature/output payloads and/or continuation of prior records).
- Per-test controls such as:
  - `Ctrl = hextest-entropy:...`
  - `Ctrl = deterministic:0`
  - `Ctrl = message-encoding:1`
  - `Ctrl = hexcontext-string:...`
- Raw key entries:
  - `PrivateKeyRaw = SLH_DSA_SHA2_256f_352:SLH-DSA-SHA2-256f:...`
  - `PrivateKeyRaw = SLH_DSA_SHA2_256f_353:SLH-DSA-SHA2-256f:...`
- Version gating and execution directives:
  - `FIPSversion = >=3.5.0`
  - `Sign-Message = SLH-DSA-SHA2-256f:...`
  - `Extended-Test = 1`
  - `Input = ...`
  - `Output = ...`

**Important symbols/configuration**
- `FIPSversion >=3.5.0` gates these vectors to newer FIPS-capable builds.
- `Extended-Test = 1` marks these as heavier/extended coverage vectors.
- `deterministic:0` indicates non-deterministic signing mode, while explicit `hextest-entropy` and `hexcontext-string` make test outputs reproducible in harness context.
- `message-encoding:1` toggles a specific message encoding mode expected by the test parser/engine.

**Dependencies**
- OpenSSL EVP test recipe parser (`test/recipes/30-test_evp_data` machinery).
- SLH-DSA implementation/provider support (`SLH-DSA-SHA2-256f`).
- FIPS/provider version behavior due to explicit `FIPSversion` condition.

**Integration role**
- This data is consumed by the EVP signature-generation regression tests to verify exact signature bytes under controlled entropy/context inputs.
- It contributes algorithm-specific coverage for post-quantum SLH-DSA in OpenSSL’s automated test pipeline.

**Risks / fragility**
- Extremely long hex lines are easy to corrupt with accidental edits, wrapping, truncation, or whitespace changes.
- Any parser-format deviation (`key = value`, delimiter placement, label naming) can break test ingestion.
- Version-gated vectors may silently skip on older environments, reducing apparent coverage.

**Study notes**
- The chunk starts mid-stream in a large hex blob, so some surrounding test-case boundaries are outside this view.
- For deeper understanding, compare with adjacent chunks to map full case boundaries and confirm how each `Ctrl` block maps to each `Sign-Message` record.
