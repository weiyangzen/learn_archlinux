## `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt` (chunk `00080/00080`)

### Purpose
This chunk is the tail of a large EVP data-driven signature-generation test vector file for SLH-DSA (`SLH-DSA-SHAKE-256s`). It encodes known-answer style sign tests with fixed inputs/outputs for OpenSSL’s EVP test harness.

### Important symbols/configuration in this chunk
- `PrivateKeyRaw = SLH_DSA_SHAKE_256s_623...` and `_624...`
  - Raw private key fixtures for two test cases.
- `Sign-Message = SLH-DSA-SHAKE-256s:<case-id>`
  - Declares a signature generation operation for the named key fixture.
- `Input = <very large hex>`
  - Message bytes to sign.
- `Output = <very large hex>`
  - Expected signature bytes.
- `Ctrl = hextest-entropy:<hex>`
  - Injected entropy for test reproducibility.
- `Ctrl = deterministic:0`
  - Non-deterministic signing mode is requested; reproducibility is achieved via injected entropy.
- `Ctrl = message-encoding:0`
  - Message encoding mode control (parser/provider-specific meaning in EVP tests).
- `FIPSversion = >=3.5.0`
  - Gates these vectors to FIPS provider versions at or above 3.5.0.
- `Extended-Test = 1`
  - Marks this as extended/heavier coverage.

### Dependencies and integration role
- Consumed by OpenSSL EVP test infrastructure (recipe parser + `evp_test` execution path).
- Depends on SLH-DSA algorithm/provider support (`SLH-DSA-SHAKE-256s`) and control-command handling.
- Integrated into regression coverage for post-quantum signature generation behavior, especially provider/FIPS-path correctness.

### Risks
- Extremely large hex blobs are brittle: truncation, copy/paste damage, or line-format corruption can silently invalidate cases.
- Entropy-control semantics are easy to misread; changing provider RNG/control handling can break expected signatures.
- `FIPSversion` gating can hide regressions on environments below the threshold (tests skipped rather than failed).
- Large extended vectors increase test runtime and maintenance cost.

### Study notes
- This is only the final chunk; full-file structure and case indexing should be validated against earlier chunks before editing.
- If failures appear, first verify:
  1. Control parsing (`hextest-entropy`, `deterministic`, `message-encoding`).
  2. Provider selection/FIPS-version path.
  3. Exact hex length/integrity of `Input` and `Output` fields.
