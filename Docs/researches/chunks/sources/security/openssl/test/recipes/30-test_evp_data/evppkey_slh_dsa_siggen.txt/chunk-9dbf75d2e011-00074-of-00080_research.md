## `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt` (CHUNK `chunk-9dbf75d2e011-00074-of-00080`)

**Purpose**
- This chunk is a dense block of EVP test vectors for **SLH-DSA SHA2-192s** signature generation.
- It encodes expected sign outputs for specific private keys, inputs, and control settings, used by OpenSSL’s EVP data-driven test harness.

**Important symbols / configuration seen**
- `PrivateKeyRaw = SLH_DSA_SHA2_192s_<id>:SLH-DSA-SHA2-192s:<hex>`
- `FIPSversion = >=3.5.0` (gates these cases to newer FIPS-capable versions)
- `Sign-Message = SLH-DSA-SHA2-192s:SLH_DSA_SHA2_192s_<id>`
- `Extended-Test = 1` (marks heavier/extended vectors)
- `Ctrl = hextest-entropy:<hex>` (injects entropy for test reproducibility)
- `Ctrl = deterministic:0` (explicit non-deterministic signing mode)
- `Ctrl = message-encoding:0`
- `Input = <hex message>`
- `Output = <hex expected signature>`

**Dependencies**
- OpenSSL EVP test framework/parser (`evp_test` style key-value vector format).
- Provider-side SLH-DSA implementation supporting `SLH-DSA-SHA2-192s`.
- Test control hooks for entropy injection and algorithm-specific controls.

**Integration role**
- Serves as regression/conformance coverage for SLH-DSA siggen behavior (including randomized signing path) under fixed entropy.
- Helps verify that provider output matches canonical vectors across many key/message combinations (seen IDs around `591`–`596` in this chunk).

**Risks / maintenance concerns**
- Extremely large hex blobs are fragile: one-byte edits can silently invalidate vectors.
- Version gating (`FIPSversion >=3.5.0`) can mask failures on older branches/configs.
- File size and extended vectors can increase CI runtime and make review/debugging difficult.
- Chunk begins/ends mid-stream, so local context boundaries are easy to misread during manual edits.

**Study notes**
- Treat this as machine-generated or NIST-style known-answer data; avoid hand-editing.
- For debugging failures, diff by test case ID (`SLH_DSA_SHA2_192s_<id>`) and check `Ctrl` values first.
- To fully understand semantics, pair this file with the EVP test parser logic and adjacent recipe files for SLH-DSA sign/verify.
