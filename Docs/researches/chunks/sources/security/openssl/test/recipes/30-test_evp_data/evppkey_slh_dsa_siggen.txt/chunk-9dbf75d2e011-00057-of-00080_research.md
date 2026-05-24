## Chunk Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt` (bytes `14680064-14942208`)

### Purpose
This chunk is a **data-only EVP test vector segment** for OpenSSL’s SLH-DSA signature generation tests (`siggen`). It defines concrete signing cases that the EVP test harness must reproduce exactly.

### Important symbols/configuration in this chunk
The chunk contains consecutive cases for:
- `SLH_DSA_SHA2_256f_441`
- `SLH_DSA_SHA2_256f_442`
- `SLH_DSA_SHA2_256f_443`

Per case, key fields are:
- `PrivateKeyRaw = <case-id>:SLH-DSA-SHA2-256f:<hex>`
- `FIPSversion = >=3.5.0`  
  - Gates execution to FIPS/provider versions that support this path.
- `Sign-Message = SLH-DSA-SHA2-256f:<case-id>`
- `Input = <hex message>`
- `Output = <hex signature>`
- `Ctrl` directives:
  - `Ctrl = hextest-entropy:<hex>` (injects deterministic entropy source for test reproducibility)
  - `Ctrl = deterministic:0` (non-deterministic signing mode)
  - `Ctrl = message-encoding:0` (raw/hex message handling mode for harness)

Additional flag:
- `Extended-Test = 1` appears in `_442` and `_443` blocks, marking these as heavier/extended vectors.

### Dependencies
- Parsed by OpenSSL’s `evp_test` recipe runner (not executable by itself).
- Depends on SLH-DSA implementation availability in the active provider.
- Depends on control-channel support for `hextest-entropy`, deterministic mode selection, and message encoding.
- Depends on FIPS/version gating logic honoring `FIPSversion`.

### Integration role
- Serves as a regression/validation corpus for SLH-DSA SHA2-256f signing behavior.
- Confirms that:
  - provider key parsing from raw bytes works,
  - message-to-signature mapping is stable under injected entropy,
  - non-deterministic path with fixed entropy still matches known answers,
  - extended vectors remain compatible for longer-running coverage.

### Risks / fragility
- **Format sensitivity**: any typo in long hex fields (`Input`, `Output`, key material, entropy) causes hard mismatches.
- **Parser sensitivity**: reordering/missing `Ctrl` lines can change effective signing behavior.
- **Version gating drift**: if provider/FIPS behavior changes, vectors may silently skip or fail unexpectedly.
- **Large-vector maintenance cost**: huge blobs are difficult to review manually and easy to corrupt in edits.

### Study notes
- Treat each block as atomic; avoid partial edits.
- For debugging failures, first confirm:
  1. selected provider supports `SLH-DSA-SHA2-256f`,
  2. `deterministic` and entropy controls are being applied,
  3. `FIPSversion` gate did not skip/re-route execution.
- `Extended-Test = 1` cases are useful for deeper interoperability/performance-stability checks, not just smoke coverage.
