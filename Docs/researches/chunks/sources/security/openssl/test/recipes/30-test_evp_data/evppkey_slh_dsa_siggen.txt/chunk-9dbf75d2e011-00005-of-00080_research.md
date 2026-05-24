## Chunk Analysis: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt` (bytes 1048576–1310720)

### Purpose
This chunk is a **test-vector payload** for EVP_PKEY signature generation tests, specifically for **SLH-DSA-SHA2-256f**.  
It encodes deterministic signing cases with fixed key/message/context and expected signature output.

### Important symbols/configuration seen
- `Ctrl = deterministic:1`  
  Forces deterministic signature behavior for reproducible vectors.
- `Ctrl = message-encoding:1`  
  Enables message-encoding mode for SLH-DSA test execution.
- `Ctrl = hexcontext-string:<hex...>` and later empty `hexcontext-string:`  
  Tests both non-empty and empty context handling.
- `PrivateKeyRaw = SLH_DSA_SHA2_256f_41 ...` / `_42 ...`  
  Raw private key material and case IDs.
- `FIPSversion = >=3.5.0`  
  Gates execution to FIPS configurations/version paths that support this.
- `Sign-Message = SLH-DSA-SHA2-256f:<case-id>`  
  Declares signing operation for each vector.
- `Extended-Test = 1`  
  Marks heavy/extended vectors.
- `Input = <hex message>`  
  Message bytes to sign.
- `Output = <hex signature>`  
  Expected deterministic signature bytes.

### Dependencies and integration role
- Consumed by OpenSSL’s **EVP test recipe framework** (`evp_test`-style parser for key/op/vector directives).
- Depends on SLH-DSA implementation being available in relevant provider(s), including FIPS-gated paths.
- Acts as a regression anchor for:
  - deterministic signing behavior
  - context-string processing
  - raw key import + sign pipeline correctness

### Risks / fragility
- Very large hex blobs are easy to corrupt (whitespace/line breaks/truncation).
- Deterministic vectors are sensitive to any internal encoding/randomness-path changes.
- Version/FIPS gating can create “works here, skipped/fails there” outcomes.
- This chunk is partial; missing surrounding metadata could affect parse assumptions.

### Study notes
- The chunk clearly contains at least two full vector blocks (`..._41`, `..._42`) and likely many similar cases around them.
- Useful quick checks when debugging:
  1. Verify `Ctrl` options are actually applied by the test harness.
  2. Confirm context parsing for both populated and empty `hexcontext-string`.
  3. Confirm deterministic mode is not bypassed by provider-specific behavior.
