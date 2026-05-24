## CHUNK Notes — `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt` (chunk-00006)

**Purpose**
- This chunk is data-driven test content for EVP PKEY signature generation, specifically `SLH-DSA-SHA2-256f`.
- It contains large known-answer-style vectors for signing, not executable logic.

**Important Symbols / Configuration Seen**
- `PrivateKeyRaw = <label>:SLH-DSA-SHA2-256f:<hex>`  
  - Two entries appear in this chunk: `SLH_DSA_SHA2_256f_43` and `..._44`.
- `FIPSversion = >=3.5.0`  
  - Gates these vectors to FIPS-capable builds at/after that version threshold.
- `Sign-Message = SLH-DSA-SHA2-256f:<key_label>`  
  - Binds operation to algorithm + named key entry.
- `Extended-Test = 1`  
  - Marks this as extended/large test data.
- `Ctrl = deterministic:1`
- `Ctrl = message-encoding:1`
- `Ctrl = hexcontext-string:<hex>`
- `Input = <very large hex message>`
- `Output = <very large hex signature>`

**Dependencies**
- Parsed by OpenSSL EVP test recipe infrastructure (`30-test_evp_data` flow / EVP test harness).
- Depends on SLH-DSA provider implementation supporting:
  - raw private key import,
  - deterministic signing mode control,
  - message encoding control,
  - context string handling via hex.

**Integration Role**
- Validates deterministic SLH-DSA signature generation for specific private keys/messages/contexts.
- Acts as regression protection for provider behavior, FIPS gating, and control-parameter handling.

**Risks / Fragility**
- Extremely large inline hex blobs are error-prone (single-character corruption breaks vectors).
- Parser sensitivity: whitespace/newline/field ordering must stay exact.
- Version gating (`FIPSversion >=3.5.0`) can silently skip coverage on mismatched environments.
- Deterministic mode testing may not cover nondeterministic/signing randomness paths.

**Study Notes**
- This chunk is mostly raw vector payload; semantic structure repeats per case.
- Follow-up should inspect neighboring chunks for case boundaries/count and confirm any additional controls/options used across the full file.
- Useful audit focus: how `deterministic`, `message-encoding`, and `hexcontext-string` map to provider API parameters in the EVP test runner.
