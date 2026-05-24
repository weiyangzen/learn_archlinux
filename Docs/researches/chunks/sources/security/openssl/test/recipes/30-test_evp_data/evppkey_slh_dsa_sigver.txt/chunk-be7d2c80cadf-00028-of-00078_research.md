## Chunk Notes — `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt` (chunk-be7d2c80cadf-00028-of-00078)

### Purpose
This chunk is SLH-DSA signature-verification test vector data for OpenSSL EVP_PKEY tests, focused on `SLH-DSA-SHA2-192f` and mainly negative verification behavior plus one positive control.

### Important symbols/configuration
- `FIPSversion = >=3.5.0` gates each case to newer FIPS-capable builds.
- `PublicKeyRaw = <alias>:SLH-DSA-SHA2-192f:<hex>` defines reusable raw public keys.
- `Verify-Message-Public = SLH-DSA-SHA2-192f:<alias>` binds the verify operation to a named key.
- `Input` and `Output` are massive hex blobs used as message/signature operands for the verify test entry.
- `Ctrl = hextest-entropy:<hex>` injects deterministic entropy into the hextest/provider environment.
- `Ctrl = message-encoding:0` fixes message encoding mode.
- `Result = VERIFY_ERROR` marks expected failure cases.

### What this chunk specifically covers
- A `# modified signature - R` case expects `VERIFY_ERROR`.
- A `# invalid signature - too large` case expects `VERIFY_ERROR`.
- A `# valid signature and message` case appears as the success baseline (no failure marker shown in this slice).
- A `# modified message` case begins with new vectors; expected outcome is likely in the next chunk boundary.

### Dependencies and integration role
- Consumed by OpenSSL’s EVP data-driven test harness (`30-test_evp_data` recipe pipeline).
- Depends on provider support for `SLH-DSA-SHA2-192f` raw public key import and verify path.
- Acts as regression coverage for malformed signature handling, size checks, and message/signature mismatch detection in FIPS-gated builds.

### Risks / maintenance concerns
- Extremely long hex vectors are brittle: a single nibble/line-format error can invalidate intent.
- Chunk boundary cuts off at least one case outcome, so local interpretation can be incomplete without adjacent chunks.
- Repeated near-identical stanza structure increases copy/paste drift risk (wrong alias, wrong key, wrong expected result).

### Study notes
- This file uses “known-good + targeted mutation” testing style: baseline valid vector, then mutated signature/message variants expecting failure.
- `PublicKeyRaw` aliasing is central; follow alias-to-operation mapping carefully when debugging failures.
- For future analysis, pair this chunk with neighboring chunks to confirm completion of the `# modified message` test and any additional expected `Result` lines.
