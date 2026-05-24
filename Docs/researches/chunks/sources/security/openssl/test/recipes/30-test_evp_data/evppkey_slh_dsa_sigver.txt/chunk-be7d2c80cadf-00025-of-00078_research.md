## CHUNK Notes — `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt` (`chunk-be7d2c80cadf-00025-of-00078`)

### Purpose
- This chunk is a data-driven EVP test-vector segment for **SLH-DSA signature verification**.
- It mixes negative and positive verify cases, using very large hex vectors, to validate parser behavior and cryptographic verify outcomes.

### Important Symbols / Configuration Seen
- `PublicKeyRaw = <label>:<algorithm>:<hex>` defines reusable public keys.
- `Verify-Message-Public = <algorithm>:<key_label>` binds a verify operation to a specific key.
- `FIPSversion = >=3.5.0` gates cases to newer/FIPS-capable builds.
- `Input = ...` and `Output = ...` carry large test blobs (message/signature pairing in this EVP recipe format).
- `Result = VERIFY_ERROR` explicitly marks expected verify failure.
- `Ctrl = hextest-entropy:...` provides deterministic test entropy control data.
- `Ctrl = message-encoding:{0|1}` toggles message encoding mode for the test harness.
- `Ctrl = hexcontext-string:...` supplies context-string bytes for context-bound SLH-DSA cases.
- Inline comments identify intent, e.g. `# modified signature - R`, `# valid signature and message`, `# invalid signature - too large`.

### Dependencies and Integration Role
- Depends on OpenSSL EVP test infrastructure that parses recipe stanzas and dispatches `Verify-Message-Public`.
- Depends on SLH-DSA algorithm/provider support (including SHAKE-256f and SHA2-128f parameter sets visible here).
- Serves as regression coverage for both cryptographic correctness and edge-case input handling in `30-test_evp_data`.

### Behavior Coverage in This Chunk
- Negative verify cases with altered signature material expecting `VERIFY_ERROR`.
- A valid signature/message case intended to verify successfully.
- Start of an oversize-signature negative case (`Input = 93`, huge `Output`), indicating boundary/length validation coverage.
- Chunk begins/ends mid-stream, so some stanza context and trailing expected-result lines are outside this excerpt.

### Risks / Fragility
- Extremely large hex literals are brittle to accidental truncation, whitespace edits, or copy errors.
- Mid-file partial visibility makes Input/Output role assumptions easy to misread without full stanza boundaries.
- Version gating (`FIPSversion`) can hide regressions on older build matrices.
- Encoding/context controls are subtle; parser/control-name changes can silently invalidate vectors.

### Study Notes
- Treat this file as a structured mini-language, not plain data blobs.
- Verify each stanza as a unit: key declaration, operation line, controls, payloads, expected result.
- For future debugging, first isolate failures by case type: modified-signature failures vs. valid-path success vs. oversize-input rejection.
