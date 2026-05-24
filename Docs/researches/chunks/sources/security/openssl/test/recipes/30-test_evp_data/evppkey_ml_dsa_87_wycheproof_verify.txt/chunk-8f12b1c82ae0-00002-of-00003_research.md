### CHUNK Notes — `evppkey_ml_dsa_87_wycheproof_verify.txt` (chunk-8f12b1c82ae0-00002-of-00003)

**Purpose**
- This chunk is a large middle section of ML-DSA-87 EVP test vectors for OpenSSL’s data-driven EVP test harness.
- It encodes message/signature verification cases, especially stressing rejection-sampling and boundary behaviors in deterministic ML-DSA signing/verification flows.

**Important symbols/configuration seen**
- `FIPSversion = >=3.5.0`: gates vectors to FIPS-capable builds/new enough provider behavior.
- `Verify-Message-Public = ML-DSA-87:ML_DSA_87_1`: verifies signatures against a named public key alias (`ML_DSA_87_1`).
- `Input = ...`: message bytes (hex).
- `Output = ...`: signature bytes (hex) expected to verify.
- `Ctrl = message-encoding:1`: explicit message encoding mode for parser/operation setup.
- `Ctrl = deterministic:1`: deterministic mode flag; comments indicate deterministic internal paths are being exercised.
- Commented case labels like:
  - `# <n> signature that takes <k> iteration(s)` (k grows from ~6 up through ~31 in this chunk).
  - `sample_in_ball requires <m> SHAKE blocks`.
  - `z_max below the limit` / `z_max above the limit`.

**Dependencies**
- OpenSSL EVP test parser/runner (`evp_test` recipe machinery) must understand `Verify-Message-Public`, `Ctrl`, and hex payload fields.
- ML-DSA implementation/provider path (including FIPS provider behavior for version threshold).
- External key/material definitions for alias `ML_DSA_87_1` (defined elsewhere in the same test corpus).

**Integration role**
- This chunk provides deep coverage of “hard-to-hit” deterministic paths (many rejection iterations, SHAKE byte/block usage, boundary values).
- It complements normal success/failure vectors by targeting algorithmic corner behavior that is easy to regress in optimized/refactored implementations.

**Risks / fragility**
- Very large hex payloads are parser-fragile (line-wrap/copy/edit corruption risk).
- Chunk begins/ends mid-stream relative to the full file, so standalone interpretation is partial.
- Version gate (`>=3.5.0`) can hide failures on older environments if not noticed.
- Deterministic/rejection-path vectors are highly sensitive to implementation details; subtle provider changes can break expected outputs.

**Study notes**
- Track progression of `iteration(s)` comments; they signal intentionally increasing rejection-sampling difficulty.
- Treat `sample_in_ball` and `z_max` entries as boundary-condition anchors when debugging ML-DSA verification mismatches.
- When triaging failures, first confirm the exact key alias resolution, control flags, and provider/FIPS version gating before blaming core math.
