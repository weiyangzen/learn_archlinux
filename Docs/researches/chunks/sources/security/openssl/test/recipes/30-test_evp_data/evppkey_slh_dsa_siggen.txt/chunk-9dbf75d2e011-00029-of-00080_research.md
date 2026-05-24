### CHUNK Notes — `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt` (`chunk-9dbf75d2e011-00029-of-00080`)

**Purpose**
- This chunk is a dense block of **SLH-DSA signature-generation KAT-style vectors** for OpenSSL EVP data-driven tests.
- It verifies that signing outputs match fixed expected signatures for specific keys, messages, and controls.

**Important symbols/configuration seen**
- `PrivateKeyRaw = SLH_DSA_SHA2_256s_196/197/198:SLH-DSA-SHA2-256s:<hex>`
- `Sign-Message = SLH-DSA-SHA2-256s:<case-id>`
- `Input = <hex message>`
- `Output = <hex signature>`
- `Ctrl = deterministic:1`
- `Ctrl = message-encoding:1`
- `Ctrl = hexcontext-string:<hex>`
- `Security-Category = 5` (present in this chunk)
- `Extended-Test = 1`
- `FIPSversion = >=3.5.0`

**Dependencies / execution context**
- Depends on OpenSSL’s EVP test recipe framework (`30-test_evp_data`) and the EVP test parser handling these field names.
- Depends on SLH-DSA implementation support and parameter-set registration for `SLH-DSA-SHA2-256s`.
- FIPS gating indicates tests are version-conditional and may be skipped on older FIPS configurations.

**Integration role**
- Acts as test data, not executable logic.
- Integrates into regression/FIPS validation for post-quantum signing behavior, especially deterministic mode + context-string handling.
- Multiple sequential case IDs (`..._196`, `..._197`, `..._198`) indicate this is part of a large exhaustive vector suite.

**Risks / fragility**
- Very high risk of silent breakage from copy/paste or single-nibble hex corruption.
- Large vectors stress parser correctness (line handling, hex decoding, buffer limits).
- Version gating (`FIPSversion`) can hide failures if test coverage is unintentionally skipped in some environments.
- Deterministic-output assertions can fail if implementation/domain-separation details drift.

**Study notes**
- Treat each block as one self-contained test case: key + controls + input -> expected signature.
- `message-encoding:1` + `hexcontext-string` are key for interpreting how input/context are bound into SLH-DSA signing.
- This chunk appears to be an internal middle segment of a much larger vector file; semantics are consistent across cases.
