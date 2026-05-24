## Chunk Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt` (partial)

### Purpose
This chunk is test-vector data for **SLH-DSA signature generation** in OpenSSL EVP data-driven tests, specifically for `SLH-DSA-SHAKE-192f`. It defines known key/message/control inputs and expected signature outputs for regression and conformance checking.

### Important symbols/configuration seen
- `PrivateKeyRaw = SLH_DSA_SHAKE_192f_<id>:SLH-DSA-SHAKE-192f:<hex>`
- `FIPSversion = >=3.5.0`
- `Sign-Message = SLH-DSA-SHAKE-192f:SLH_DSA_SHAKE_192f_<id>`
- `Input = <hex>`
- `Output = <hex>`
- `Ctrl = hextest-entropy:<hex>`
- `Ctrl = deterministic:0`
- `Ctrl = message-encoding:0`
- `Extended-Test = 1` appears on some vectors (`..._456`, `..._457`).

### Dependencies and assumptions
- Parsed by OpenSSL’s EVP test recipe framework (`evp_test`-style key/value vector files).
- Requires SLH-DSA algorithm support in the active provider(s).
- `FIPSversion >=3.5.0` gates these vectors to FIPS-capable builds/new enough versions.

### Integration role
- Feeds automated recipe tests under `30-test_evp_data`.
- Validates that signing with specific raw private keys and control settings yields exact expected signatures.
- Helps ensure provider behavior remains stable across changes in EVP/signature code paths.

### Risks and fragility
- Extremely large hex blobs are error-prone to edit manually.
- A single truncated/misaligned line can invalidate many downstream vectors.
- `deterministic:0` plus explicit entropy control implies reproducibility depends on correct entropy-hook behavior; parser/control regressions can cause hard-to-debug mismatches.
- Because this is a chunk view, record boundaries can be misread if preceding/following context is missing.

### Study notes
- This chunk includes the tail of one vector and full/near-full records for IDs `..._455`, `..._456`, and start of `..._457`.
- Record pattern is consistent: controls + key + version gate + operation + message + expected signature.
- `Extended-Test = 1` likely marks extra/slow/deeper coverage cases for the same algorithm family.
