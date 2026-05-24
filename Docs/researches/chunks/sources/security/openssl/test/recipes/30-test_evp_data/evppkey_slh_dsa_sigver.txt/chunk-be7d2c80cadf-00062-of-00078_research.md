### CHUNK Notes — `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt` (partial)

- **Purpose:** Negative verification vectors for `SLH-DSA-SHAKE-256s` in EVP data-driven tests. This chunk is focused on expected-fail signature verification (`Result = VERIFY_ERROR`) cases.
- **Chunk scope caveat:** The chunk starts mid-record (large hex blob before first control fields), so only part of the surrounding test case is visible.

- **Important symbols/configuration seen:**
  - `PublicKeyRaw = SLH_DSA_SHAKE_256s_<id>:SLH-DSA-SHAKE-256s:<hex>` defines named raw public keys.
  - `Verify-Message-Public = SLH-DSA-SHAKE-256s:SLH_DSA_SHAKE_256s_<id>` binds verifier algorithm + key alias.
  - `FIPSversion = >=3.5.0` gates these vectors to newer FIPS-capable builds.
  - `Input = <hex>` and `Output = <hex>` carry message/signature payloads (very large, fixed vectors).
  - `Ctrl = hextest-entropy:<hex>`, `Ctrl = message-encoding:1`, `Ctrl = hexcontext-string:<hex|empty>` provide per-case EVP control params.
  - Case labels indicate mutation class: `# invalid signature - too small`, `# modified signature - R`, `# modified signature - SIGHT`.

- **Observed case intent in this slice:**
  - `SLH_DSA_SHAKE_256s_398`: “invalid signature - too small” → expected verify failure.
  - `SLH_DSA_SHAKE_256s_399`: “modified signature - R” → expected verify failure.
  - `SLH_DSA_SHAKE_256s_400`: “modified signature - SIGHT” → expected verify failure.
  - All shown cases end with `Result = VERIFY_ERROR`.

- **Dependencies/integration role:**
  - Consumed by OpenSSL EVP recipe runner (`30-test_evp_data`) as declarative test input.
  - Exercises SLH-DSA verification path in provider-backed EVP signature implementation, including FIPS-gated behavior and control-parameter plumbing.
  - Integrates with alias-based key lookup (`PublicKeyRaw` name reuse across records).

- **Risks and maintenance concerns:**
  - Extremely long hex fields are fragile; single-character corruption can silently alter test meaning.
  - Repetitive blocks increase copy/paste risk (wrong key alias, wrong mutation label, mismatched control fields).
  - Version gating (`>=3.5.0`) can hide regressions on older CI matrices.
  - Empty vs non-empty `hexcontext-string` values likely matter for coverage; accidental normalization could reduce path diversity.

- **Study notes:**
  - Treat each record as: metadata/comments → key alias → verify directive → payloads/controls → expected result.
  - Mutation taxonomy (`too small`, `R`, `SIGHT`) is central to understanding what verifier property is being tested.
  - For deeper audit, parse records structurally (rather than manual hex inspection) and validate field consistency across adjacent IDs.
