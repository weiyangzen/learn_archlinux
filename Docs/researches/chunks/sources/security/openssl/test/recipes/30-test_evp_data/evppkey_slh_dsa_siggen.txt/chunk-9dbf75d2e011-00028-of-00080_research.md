### CHUNK: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt` (partial)

**Purpose**
- This chunk is a large set of **known-answer signature generation vectors** for SLH-DSA under OpenSSL’s EVP data-driven test framework.
- It validates deterministic signing behavior and byte-level output for specific private keys, messages, and controls.

**Important symbols / configuration seen**
- `Ctrl = deterministic:1`  
- `Ctrl = message-encoding:1`  
- `Ctrl = hexcontext-string:<hex>`  
- `PrivateKeyRaw = <key_label>:<alg_name>:<hex_key_material>`  
- `FIPSversion = >=3.5.0` and later `>=3.6.0`  
- `Sign-Message = <alg_name>:<key_label>`  
- `Extended-Test = 1`  
- `Input = <hex message>`  
- `Output = <hex signature>`

**What this chunk specifically contains**
- Multiple sequential SLH-DSA test cases (e.g., `SLH_DSA_SHA2_192s_179` ... `_182`, then `SLH_DSA_SHA2_256s_195`).
- Very large signature/message hex blobs plus shorter edge-style inputs.
- A version-gated follow-up case for `SLH_DSA_SHA2_256s_195` with `FIPSversion = >=3.6.0`, suggesting behavior/version-specific expected output coverage.

**Dependencies and integration role**
- Depends on OpenSSL EVP test parser/executor for recipe `30-test_evp_data`.
- Depends on SLH-DSA EVP_PKEY/provider implementation and FIPS provider version checks.
- Integrates as regression/KAT coverage to ensure provider-side signature generation stays stable across versions and control combinations.

**Risks / fragility**
- Extremely large inline hex vectors are hard to review and easy to corrupt via formatting edits.
- Any whitespace/line-break/key-label mismatch can invalidate parsing or produce misleading failures.
- Version gates (`FIPSversion`) can become stale as provider behavior changes.
- This is a **partial chunk**: first and last records are likely cut at boundaries, so standalone interpretation is incomplete.

**Study notes**
- Treat each record as a strict tuple: controls + key + version gate + sign command + input + expected output.
- For debugging failures, first verify parser-level integrity (labels, delimiters, hex length) before algorithm-level assumptions.
- Compare `>=3.5.0` vs `>=3.6.0` entries for same algorithm/key to spot intentional expected-output changes across FIPS versions.
