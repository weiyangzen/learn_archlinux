### `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt` (chunk `...00064-of-00078`)

**Purpose**
- This chunk is a large set of **negative SLH-DSA signature verification vectors** for OpenSSL EVP data-driven tests.
- All shown cases expect `Result = VERIFY_ERROR`, so it is focused on rejection behavior (malformed/modified inputs).

**Important symbols / configuration observed**
- `FIPSversion = >=3.5.0` gates these vectors to newer FIPS-capable builds.
- `Verify-Message-Public = <SLH-DSA variant>:<key-id>` binds each case to algorithm + key label.
- `PublicKeyRaw = <key-id>:<algorithm>:<hex>` defines per-case public keys.
- `Input = ...` and `Output = ...` are long hex payloads used by the EVP test harness.
- `Ctrl = hextest-entropy:<hex>` appears repeatedly (test control input).
- `Ctrl = message-encoding:0|1` toggles message handling path.
- `Ctrl = hexcontext-string:<hex>` is present in some cases.
- Mutation labels in comments include:
  - `# modified signature - SIGFORS`
  - `# modified signature - R`
  - `# modified signature - SIGHT`
  - `# modified message`
  - `# invalid signature - too large`
- Algorithm families visible: `SLH-DSA-SHAKE-256s`, `SLH-DSA-SHA2-128s`.

**Dependencies**
- OpenSSL EVP test framework/parser for `30-test_evp_data`.
- Provider-side SLH-DSA verify implementation (including FIPS provider behavior).
- Test controls (`Ctrl = ...`) interpreted by EVP test machinery.

**Integration role**
- Acts as regression/conformance data for `sigver` recipe execution.
- Ensures verifier rejects altered signatures/messages and boundary-invalid signatures (e.g., oversized signature) across SLH-DSA parameter sets.

**Risks / fragility**
- Extremely long hex blobs are error-prone to maintain (silent truncation/copy corruption risk).
- Version gating (`>=3.5.0`) can hide failures if environment/version detection is wrong.
- Dense negative vectors are hard to review manually; accidental malformed test syntax could invalidate intent.

**Study notes**
- This chunk is dominated by reject-path coverage, not acceptance-path examples.
- Useful follow-up is to correlate mutation labels (`SIGFORS`, `R`, `too large`, message changes) with SLH-DSA component-level validation checks in verifier code.
- Also useful: check companion chunks/files for positive `Result = VERIFY_PASS` vectors to confirm balanced coverage.
