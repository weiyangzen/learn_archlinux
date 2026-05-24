## Chunk Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt` (chunk-9dbf75d2e011-00017)

**Purpose**
- This chunk is test-vector data for EVP PKEY signature-generation tests of **SLH-DSA** variants.
- It encodes known-answer cases with fixed private keys, messages, controls, and expected signatures (`Output`).

**Important Symbols / Configuration Seen**
- `PrivateKeyRaw = <case-id>:<alg-name>:<hex>`  
  - Seen variants: `SLH-DSA-SHA2-192f` and `SLH-DSA-SHA2-256f`.
- `Sign-Message = <alg-name>:<case-id>`  
  - Binds each case to a specific algorithm and key fixture.
- `Input = <hex>` and `Output = <hex>`  
  - Message and expected signature bytes (very large, consistent with SLH-DSA signature sizes).
- `Ctrl = deterministic:1`  
  - Forces deterministic signing behavior for reproducible vector matching.
- `Ctrl = message-encoding:0`  
  - Uses raw message path (non-encoded mode in EVP test controls).
- `FIPSversion = >=3.5.0`  
  - Gate: test is only valid/run when FIPS provider/version condition is met.
- `Extended-Test = 1` appears on one case, suggesting optional/heavier vector coverage.

**Dependencies**
- OpenSSL EVP test framework/parser for `30-test_evp_data` vector files.
- Provider-side SLH-DSA implementation and control handling (`deterministic`, `message-encoding`).
- FIPS-capable build/runtime meeting `>= 3.5.0` for gated cases.

**Integration Role**
- Feeds recipe-driven regression tests to verify SLH-DSA signing outputs exactly match published vectors.
- Validates algorithm wiring (key import, sign API path, controls, and provider dispatch), not just cryptographic primitives.

**Risks / Maintenance Concerns**
- Extremely long hex blobs are fragile: minor formatting/copy errors can silently break cases.
- Deterministic-vector coupling can fail if provider behavior/encoding semantics change.
- FIPS gating may hide regressions in non-FIPS runs.
- Chunk is mid-file; missing surrounding case headers/comments may contain important context for naming and expected skip behavior.

**Study Notes**
- Cross-check the top of this file for operation directives and case naming conventions used by the parser.
- Verify how `message-encoding:0` is interpreted in the EVP test harness for SLH-DSA.
- Confirm whether `Extended-Test` changes execution policy (always vs optional/slow path) in this recipe suite.
