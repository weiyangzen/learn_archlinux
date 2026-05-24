### CHUNK: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt` (partial)

**Purpose**
- This chunk is test-vector data (not executable code) for OpenSSL EVP signing tests of **SLH-DSA** (post-quantum signature) key types.
- It defines known-answer signature generation cases for multiple parameter sets, including `SLH-DSA-SHA2-256f` and `SLH-DSA-SHAKE-128f`.

**Important symbols / configuration fields seen**
- `PrivateKeyRaw = <case-id>:<algorithm>:<hex>`: embeds raw private key material for each test case.
- `Sign-Message = <algorithm>:<case-id>`: invokes EVP signing using the referenced key case.
- `Input = <hex>` / `Output = <hex>`: message and expected signature bytes.
- `Ctrl = deterministic:1`: forces deterministic signing path.
- `Ctrl = message-encoding:1`: enables message-encoding behavior in signing path.
- `Ctrl = hexcontext-string:<hex>`: passes a context string (hex-encoded) into signing controls.
- `FIPSversion = >=3.5.0`: gates execution to FIPS provider versions that support these algorithms.
- `Extended-Test = 1`: marks larger/extended vector cases.

**Dependencies**
- OpenSSL `evp_test` parser/executor (recipe-driven EVP tests).
- EVP_PKEY/provider implementation for SLH-DSA variants.
- FIPS provider capability/version checks (cases may be skipped if unsupported).

**Integration role**
- This file feeds into the `30-test_evp_data` recipe suite; it validates end-to-end EVP sign behavior against fixed vectors.
- It specifically stress-tests parameter handling (determinism, context strings, encoding mode) and large signature/message handling.

**Risks / fragility**
- Very large hex blobs are error-prone (single-character corruption invalidates vectors).
- Format is strict; misplaced separators/whitespace can break parsing.
- `FIPSversion` gating can hide regressions on non-matching environments (tests skip rather than fail).
- Deterministic expectations may become brittle if control semantics change across provider implementations.

**Study notes**
- Treat this as declarative KAT data; behavior is defined by `evp_test` grammar plus EVP control handling.
- For deeper understanding, cross-read `test/evp_test.c` and SLH-DSA provider control handling to see how `deterministic`, `message-encoding`, and `hexcontext-string` are mapped.
- The progression of case IDs (`..._45`, `..._58`–`..._61`) suggests this is a mid/late segment of a larger vector corpus, not a complete file view.
