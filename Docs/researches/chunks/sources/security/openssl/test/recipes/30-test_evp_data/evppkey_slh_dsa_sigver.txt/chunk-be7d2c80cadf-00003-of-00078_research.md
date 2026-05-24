## Chunk Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt` (bytes 524288–786432)

### Purpose
This chunk is data-driven test material for EVP public-key signature verification of **SLH-DSA SHA2 variants** (`128f`, `192f`) in OpenSSL. It mixes positive and negative verification vectors.

### Important symbols / configuration seen
- `Verify-Message-Public = <alg>:<key-id>`: invokes verify using a named public key.
- `PublicKeyRaw = <key-id>:<alg>:<hex>`: defines raw public keys inline.
- `Input = ...`: message bytes (hex).
- `Output = ...`: signature bytes (hex) used for verification.
- `Result = VERIFY_ERROR`: expected failure for negative cases.
- `FIPSversion = >=3.5.0`: gate test execution to FIPS provider version.
- `Ctrl = ...` controls present:
  - `hextest-entropy:<hex>`
  - `message-encoding:1`
  - `hexcontext-string:<hex or empty>`

### Dependencies
- OpenSSL EVP test parser/harness (the `.txt` recipe format).
- SLH-DSA implementation exposed through EVP/provider path.
- FIPS provider behavior/version gating (`>=3.5.0`).

### Integration role
This file acts as a regression/KAT-style vector source for recipe-based EVP tests. It validates that:
- valid message+signature+key pairs verify,
- altered message/signature cases fail with `VERIFY_ERROR`,
- controls/context handling remain stable across provider/FIPS builds.

### Risks / fragility
- Extremely large hex payloads are easy to corrupt with tiny edits.
- Semantics of `Input` vs `Output` are non-obvious without harness context.
- `FIPSversion` gating can silently skip coverage on older setups.
- Chunk starts/ends mid-stream, so stanza boundaries may depend on surrounding data.
- Comment `# modified signature - SIGHT` looks anomalous/typo-like and is worth checking upstream context.

### Study notes
- Naming pattern like `SLH_DSA_SHA2_128f_14` / `...192f_31` suggests ordered vector sets.
- Many vectors explicitly test “modified message” and “modified signature” failure behavior.
- `hexcontext-string` and `message-encoding` are likely important for domain separation/encoding-path correctness in SLH-DSA verification.
