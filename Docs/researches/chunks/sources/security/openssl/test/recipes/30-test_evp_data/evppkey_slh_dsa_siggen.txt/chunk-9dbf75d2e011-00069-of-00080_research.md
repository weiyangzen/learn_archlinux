## CHUNK Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt` (partial)

**Purpose**
- This chunk is a dense set of SLH-DSA signature-generation test vectors for OpenSSL’s EVP test framework.
- It validates signing behavior across parameter sets (seen here: `SLH-DSA-SHA2-256s` and `SLH-DSA-SHAKE-128s`) using fixed keys, inputs, and expected outputs.

**Important symbols / configuration fields**
- `PrivateKeyRaw = <label>:<alg-name>:<hex>`: inline raw private-key material bound to an internal test key label.
- `Sign-Message = <alg-name>:<key-label>`: tells EVP tests to sign with that key and algorithm.
- `Input = ...` and `Output = ...`: message bytes and expected signature bytes (very large for SLH-DSA).
- `Ctrl = hextest-entropy:...`: explicit entropy injection for randomized signing tests.
- `Ctrl = deterministic:0`: marks non-deterministic signing mode.
- `Ctrl = message-encoding:1`: test harness encoding mode for message handling.
- `Ctrl = hexcontext-string:...`: context string control (present in some cases, empty in one shown case).
- `FIPSversion = >=3.5.0`: gates these vectors to FIPS-capable versions at/after 3.5.0.
- `Extended-Test = 1`: marks these as extended/long-running vector tests.

**Dependencies**
- Consumed by OpenSSL EVP test runner (recipe `30-test_evp_data` + EVP data parser).
- Depends on SLH-DSA EVP_PKEY/provider implementations being available (default/FIPS provider context depending on run).
- Depends on parser support for `PrivateKeyRaw`, `Ctrl`, and algorithm-specific signing controls.

**Integration role**
- Acts as regression coverage for SLH-DSA signing correctness and provider behavior.
- Serves as a FIPS-aligned conformance layer via version gating and fixed expected signatures under controlled entropy/context inputs.

**Risks / maintenance concerns**
- Extremely large hex blobs are hard to review and easy to corrupt with small edit mistakes.
- Because this is a chunked partial view, boundaries may split vectors; edits near boundaries are high risk.
- `deterministic:0` plus explicit entropy means behavior is tightly coupled to control parsing; parser/provider drift can break many vectors.
- FIPS gate (`>=3.5.0`) may silently skip coverage on older branches/builds.

**Study notes**
- Read this file as a sequence of independent test blocks, each anchored by `PrivateKeyRaw` + `Sign-Message` + `Input` + `Output`.
- The suffixes in key labels (`..._512`, `..._513`, `..._526` etc.) appear to identify distinct vector instances.
- To debug failures, first verify control application order (`entropy`, `deterministic`, `context`) before checking crypto math.
