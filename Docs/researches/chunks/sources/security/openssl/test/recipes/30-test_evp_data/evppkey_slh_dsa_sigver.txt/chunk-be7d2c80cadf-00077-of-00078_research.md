### Source Chunk Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt` (chunk 77/78)

**Purpose**
- This chunk is part of OpenSSL EVP test vectors for **SLH-DSA signature verification**.
- The visible cases are mostly **negative tests** expecting `Result = VERIFY_ERROR` when message/signature/public-key conditions are invalid or tampered.

**Key Symbols / Config Fields**
- `FIPSversion = >=3.5.0`: gates execution to FIPS-capable builds that include SLH-DSA support.
- `Verify-Message-Public = <alg>:<key-id>`: selects verify operation and referenced key alias.
- `PublicKeyRaw = <alias>:SLH-DSA-SHAKE-256s:<hex>`: defines raw public key material for that alias.
- `Input = <hex>`: appears to hold signature bytes for verify tests in this recipe format.
- `Output = <hex>`: message bytes used for verification input.
- `Ctrl = hextest-entropy:<hex>`: deterministic entropy injection for reproducibility in EVP test harness.
- `Ctrl = message-encoding:0`: raw/binary message mode.
- `Result = VERIFY_ERROR`: expected failure outcome.

**What This Specific Chunk Adds**
- Multiple `SLH-DSA-SHAKE-256s` cases with aliases like `_499`, `_500`, `_501`, `_502`.
- Explicitly labeled tamper scenarios:
  - `# modified message`
  - `# modified signature - SIGFORS`
  - `# modified signature - R`
  - `# invalid signature - too large`
- All visible scenarios assert verification failure, validating rejection paths.

**Dependencies**
- OpenSSL EVP test framework parser (`evp_test`-style key/value recipe files).
- Provider implementation of `SLH-DSA-SHAKE-256s` (default/FIPS depending on build).
- Test recipe driver under `test/recipes/30-test_evp_data*` that consumes this file.

**Integration Role**
- Acts as conformance/regression coverage for SLH-DSA verify error handling.
- Ensures altered components and malformed size conditions are rejected consistently.
- Supports FIPS validation behavior checks via version gating.

**Risks / Maintenance Concerns**
- Very large hex payloads are brittle and hard to review manually.
- `VERIFY_ERROR` checks final status only; they do not assert precise internal failure reason.
- Alias numbering and vector ordering are easy to desynchronize when editing.
- Partial chunk boundary means at least one case starts/ends outside this excerpt.

**Study Notes**
- When debugging failures, trace by alias (`SLH_DSA_SHAKE_256s_499+`) and comment labels first.
- Confirm parser semantics for `Input`/`Output` in this recipe before modifying vectors.
- Keep deterministic controls (`hextest-entropy`, `message-encoding`) intact to avoid flaky behavior.
