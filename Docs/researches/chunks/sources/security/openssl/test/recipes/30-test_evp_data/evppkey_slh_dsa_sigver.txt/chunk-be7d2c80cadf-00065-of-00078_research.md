## Chunk `chunk-be7d2c80cadf-00065-of-00078`  
**Source:** `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt` (partial view)

### Purpose
This chunk is test-vector data for **SLH-DSA signature verification** in OpenSSL’s EVP test framework. It mixes positive and negative cases to confirm verifier correctness and strict rejection behavior.

### Important symbols and configuration
- `PublicKeyRaw = <id>:<alg>:<hex>` defines raw public keys and aliases (e.g., `SLH_DSA_SHA2_128s_427` … `_434`, then `SLH_DSA_SHA2_192s_435` …).
- `Verify-Message-Public = <alg>:<key-id>` selects verify operation using a named key.
- `Input = <hex>` is the message payload.
- `Output = <hex>` is the signature bytes being verified.
- `Result = VERIFY_ERROR` marks expected verification failure.
- `FIPSversion = >=3.5.0` gates these vectors to newer FIPS-capable builds.
- `Ctrl = hextest-entropy:...` and `Ctrl = message-encoding:0` set deterministic/control parameters for the test harness.
- Comment labels indicate intent:
  - `invalid signature - too small`
  - `invalid signature - too large`
  - `modified signature - R`
  - `modified signature - SIGHT`
  - `modified signature - SIGFORS`
  - `modified message`
  - `valid signature and message - signature should verify successfully`

### Dependencies
- OpenSSL EVP test parser/executor (`evp_test` style recipe processing).
- SLH-DSA implementation/provider paths (SHA2-128s and SHA2-192s parameter sets).
- FIPS provider/version logic due `FIPSversion` gating.

### Integration role
This file acts as a **data-driven regression suite** for SLH-DSA verify behavior:
- Confirms valid vectors pass.
- Confirms malformed/altered signatures and altered messages fail.
- Exercises multiple internal signature component corruptions (`R`, `SIGHT`, `SIGFORS`) plus size-boundary failures.

### Risks and maintenance concerns
- Extremely long hex blobs are fragile: truncation, copy errors, or line corruption can silently invalidate intent.
- Chunk begins/ends mid-stream; local context for some vectors may be incomplete in this excerpt.
- Reliance on implicit success semantics (no `Result` line on passing cases) can be misread during manual review.
- Version gating may hide regressions on non-FIPS or older-version runs.

### Study notes
- For this recipe format, verify expected-pass behavior around entries labeled “valid signature…” and expected-fail around each `VERIFY_ERROR`.
- Track coverage by mutation type (size, component tamper, message tamper) and by parameter set (`128s`, `192s`).
- If debugging failures, first validate key alias mapping and exact hex lengths before cryptographic root-cause analysis.
