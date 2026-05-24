## `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_dsa_65_wycheproof_sign.txt` (CHUNK 1/2)

### Purpose
- EVP data-driven test vectors for **ML-DSA-65 signing** in OpenSSL.
- Validates behavior against Wycheproof-derived vectors (header references C2SP/Wycheproof source and version 1).
- Focuses on deterministic signing outputs and context-handling edge cases.

### Important symbols/configuration
- `PrivateKeyRaw = ML_DSA_65_1:ML-DSA-65:<hex...>`
  - Defines a reusable raw private key fixture (`ML_DSA_65_1`) for all tests in this chunk.
- `FIPSversion = >=3.5.0`
  - Gates these tests to FIPS versions that support this algorithm/behavior.
- `Sign-Message = ML-DSA-65:ML_DSA_65_1`
  - Test operation: sign with ML-DSA-65 using the named key.
- `Input = <hex...>` / `Output = <hex...>`
  - Known-answer vectors for deterministic signatures.
- `Ctrl = message-encoding:1`
- `Ctrl = deterministic:1`
  - Enforces deterministic mode and a specific message-encoding mode.
- `Ctrl = hexcontext-string:<hex...>`
  - Supplies signing context for context-aware test cases.
- `Result = PKEY_CTRL_ERROR`
  - Explicit negative test expectation for oversized/invalid context control.

### Dependencies
- OpenSSL EVP test harness/parser for `evp_data` recipe files.
- ML-DSA implementation and provider wiring (including FIPS-provider behavior).
- Control-channel support for `hexcontext-string`, deterministic mode, and message-encoding mode.

### Integration role
- Sits in OpenSSL’s `30-test_evp_data` suite as conformance/regression coverage for post-quantum signing.
- Verifies:
  - baseline sign output,
  - empty/non-empty/long context behavior,
  - explicit failure on too-long context,
  - signatures requiring different internal iteration counts (labels like “takes N iteration(s)” from 1 up through at least 33 in this chunk).

### Risks / fragility
- Very large static vectors: easy to corrupt during merges/edits; hard to review manually.
- Deterministic-output tests are tightly coupled to implementation details; any encoding/control semantics drift will fail many vectors.
- FIPS gating may hide failures in non-matching environments if test matrix is incomplete.
- Chunk is partial (`00001-of-00002`), so full scenario coverage and file terminus are not visible here.

### Study notes
- File uses section headers (`# <id> <description>`) plus command/value pairs consumed by EVP test framework.
- Key semantic checkpoints in this chunk:
  - context handling (`empty`, `non-empty`, `longest`, `too long`),
  - negative control-path assertion (`PKEY_CTRL_ERROR`),
  - rejection/iteration-behavior probing via crafted `Input` values.
- For follow-up, inspect chunk 2 to confirm remaining cases and final completeness.
