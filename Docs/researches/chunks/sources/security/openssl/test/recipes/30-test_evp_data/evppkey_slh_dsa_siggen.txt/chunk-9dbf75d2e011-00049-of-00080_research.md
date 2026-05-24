## CHUNK: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt`

### Purpose
This chunk is test-vector data for OpenSSL EVP signature-generation tests, specifically **SLH-DSA SHAKE-192f** cases. It defines reproducible sign operations and expected signatures for the `evp_test`-style recipe runner.

### Important symbols / configuration seen
- `Ctrl = hextest-entropy:<hex>`: injects fixed entropy for test reproducibility.
- `Ctrl = deterministic:0`: marks randomized signing mode (not deterministic signing).
- `Ctrl = message-encoding:1`: enables a specific message-encoding mode for these vectors.
- `Ctrl = hexcontext-string:<hex or empty>`: optional context string input.
- `PrivateKeyRaw = <case-id>:SLH-DSA-SHAKE-192f:<hex>`: raw private key material and alias.
- `FIPSversion = >=3.5.0`: gates these vectors to newer FIPS-capable builds.
- `Sign-Message = SLH-DSA-SHAKE-192f:<key-alias>`: operation under test.
- `Extended-Test = 1`: marks as extended/large vector coverage.
- `Input = <hex>` and `Output = <hex>`: message and expected signature.

### Dependencies
- OpenSSL EVP test parser/runner (`30-test_evp_data` recipe flow).
- SLH-DSA implementation/provider support (post-quantum signature path).
- FIPS provider/version behavior due to explicit `FIPSversion` guards.

### Integration role
This file feeds the regression suite with known-answer tests for SLH-DSA signing. It validates that EVP signing output matches expected vectors under controlled entropy and context settings, and that provider/FIPS gating behaves correctly.

### Risks / gotchas
- Chunk starts/ends mid-record (initial raw hex line), so local interpretation can miss boundaries.
- Very large hex payloads are fragile to copy/edit mistakes.
- `deterministic:0` + injected entropy is easy to misread; failures may look nondeterministic if entropy handling regresses.
- Version gating (`>=3.5.0`) can silently skip coverage on older environments.

### Study notes
- Treat each vector block as a structured record keyed by `Ctrl`, `PrivateKeyRaw`, `Sign-Message`, `Input`, `Output`.
- For debugging, verify alias linkage (`Sign-Message` key name matches `PrivateKeyRaw` label).
- If a test fails, first check entropy/context controls before suspecting core SLH-DSA math.
