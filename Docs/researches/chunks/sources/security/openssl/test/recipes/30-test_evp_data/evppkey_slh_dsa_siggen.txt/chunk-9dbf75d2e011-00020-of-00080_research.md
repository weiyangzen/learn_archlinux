### `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt` (chunk `00020/00080`)

**Purpose**
- This chunk is test-vector data for EVP PKEY signature-generation tests, specifically SLH-DSA variants.
- It encodes known-answer tests: given key + input + controls, expected signature output must match exactly.

**Important symbols / configuration seen**
- `Ctrl = deterministic:1`  
  Enforces deterministic signing mode for reproducible vectors.
- `Ctrl = message-encoding:0`  
  Fixed message-encoding mode used across cases in this chunk.
- `PrivateKeyRaw = <test-id>:<algorithm-name>:<hex>`  
  Inline private key material per test case.
- `FIPSversion = >=3.5.0`  
  Version gate for running these vectors.
- `Sign-Message = <algorithm-name>:<test-id>`  
  Invokes sign operation using the named key/test id.
- `Extended-Test = 1`  
  Present on some cases, indicating heavier/extended vector coverage.
- `Input = <hex>` and `Output = <hex>`  
  Message bytes and expected signature bytes (very large for SLH-DSA).

**Algorithms / cases visible in this chunk**
- `SLH-DSA-SHA2-256f` (`SLH_DSA_SHA2_256f_135`)
- `SLH-DSA-SHAKE-128f` (`SLH_DSA_SHAKE_128f_136`, `_137`, `_138`)
- Mix of very large and tiny inputs (e.g., `Input = 25`) to cover edge-case message sizes.

**Dependencies and integration role**
- Consumed by OpenSSL EVP test harness data-driven parser (`evp_test` style recipe input).
- Integrated under recipe `30-test_evp_data`, so this file feeds automated regression/KAT checks for provider-backed SLH-DSA signing.
- The FIPS gate suggests interaction with FIPS/provider feature availability/version behavior.

**Risks / fragility**
- Extremely large hex payloads are easy to corrupt via whitespace/line-wrap/editor changes.
- Deterministic-output vectors are sensitive to any implementation or encoding-mode drift.
- Partial/chunked maintenance is error-prone because stanza boundaries are long and dense.
- Runtime cost can be high due to large signatures and extended vectors.

**Study notes**
- This chunk begins and ends mid-stream relative to full file structure; first/last records may be partial in this view.
- Data format appears strictly declarative and repetitive, ideal for parser-driven KAT execution but hard to manually review.
- For future auditing, verify each stanza has complete key-value blocks (`PrivateKeyRaw`/`Sign-Message`/`Input`/`Output`) and matching algorithm/test-id pairs.
