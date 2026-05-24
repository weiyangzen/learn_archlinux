## Chunk Analysis: `evppkey_slh_dsa_sigver.txt` (chunk-be7d2c80cadf-00072-of-00078)

### Purpose
This chunk is part of OpenSSL EVP test-vector data for **SLH-DSA signature verification**. It stresses verifier behavior for both rejection and acceptance paths, especially malformed signatures and boundary-size failures.

### Important symbols/configuration in this chunk
- `FIPSversion = >=3.5.0` gates these vectors to FIPS-capable builds/version range.
- `PublicKeyRaw = <id>:<alg>:<hex>` defines named public keys for later reuse.
- `Verify-Message-Public = <alg>:<key-id>` selects algorithm/key for each verify test.
- `Input = <hex>` and `Output = <hex>` carry message/signature payloads (EVP test recipe format).
- `Ctrl = hextest-entropy:<hex>` and `Ctrl = message-encoding:0` configure deterministic test controls and raw message encoding mode.
- `Result = VERIFY_ERROR` marks negative tests expected to fail verification.

### What this chunk is covering
- Multiple `SLH-DSA-SHAKE-128s` cases (`_470`…`_476`) and transition into `SLH-DSA-SHAKE-192s` (`_477`, `_478`).
- Explicit negative classes:
  - “invalid signature - too small”
  - “invalid signature - too large”
  - “modified signature - SIGFORS”
  - “modified signature - SIGHT”
- At least one positive control appears: “valid signature and message - signature should verify successfully” (`_475`), used to ensure verifier isn’t over-rejecting.

### Dependencies and integration role
- Depends on OpenSSL’s EVP test harness parser for recipe directives and expected results.
- Exercises provider-backed SLH-DSA verify paths under EVP_PKEY/EVP_SIGNATURE APIs.
- Acts as regression/KAT-like coverage for parsing, structural checks, and cryptographic reject/accept behavior in the PQC signature implementation.

### Risks / maintenance concerns
- Extremely large inline hex blobs are fragile to manual edits and hard to diff-review.
- Chunk starts/ends mid-stream, so case boundaries must be handled carefully when auditing.
- Mislabeling `Input`/`Output` semantics or key IDs would silently invalidate intent of vectors.
- Version gating (`>=3.5.0`) can hide failures in non-matching CI environments.

### Study notes
- The test design pattern is clear: pair a nearby valid baseline with narrowly mutated signatures to validate specific rejection logic.
- Useful focal points when studying implementation: signature length checks, SIGFORS/SIGHT component validation, and algorithm-parameter binding (`128s` vs `192s`).
