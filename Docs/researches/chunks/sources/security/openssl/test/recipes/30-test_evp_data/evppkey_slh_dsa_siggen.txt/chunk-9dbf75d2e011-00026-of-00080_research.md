## Chunk Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt` (partial)

### Purpose
This chunk is test-vector data for **EVP_PKEY SLH-DSA signature generation** in OpenSSL’s EVP data-driven test framework.  
It encodes expected signatures for specific SLH-DSA parameter sets and control modes.

### Important symbols / configuration
- `Sign-Message = <alg>:<case_id>`  
  Binds each test block to an algorithm variant and case label.
- `PrivateKeyRaw = <case_id>:<alg-name>:<hex>`  
  Raw private key material used for signing.
- `Input = <hex>` / `Output = <hex>`  
  Message and expected signature.
- `Ctrl = deterministic:1`  
  Forces deterministic signing path (stable output vectors).
- `Ctrl = message-encoding:0|1`  
  Switches message-encoding behavior in signing.
- `Ctrl = hexcontext-string:<hex>`  
  Context string input (seen with `message-encoding:1` case).
- `FIPSversion = >=3.5.0` and `>=3.6.0`  
  Version-gates vectors by FIPS/provider capability.
- `Extended-Test = 1`  
  Marks heavier/extended coverage cases.
- `Security-Category = 1`  
  Additional parameterization for a newer-gated case.

### Dependencies
- OpenSSL EVP test harness (`evp_test` parser/executor).
- Provider-side SLH-DSA implementation (including SHAKE/SHA2 variants).
- FIPS/provider feature set matching the `FIPSversion` constraints.

### Integration role
This file feeds the `30-test_evp_data` recipe suite, acting as a **regression/consistency corpus** for SLH-DSA signing behavior:
- parameter-set correctness,
- deterministic output stability,
- message-encoding/context handling,
- version-specific feature behavior.

### Risks / maintenance concerns
- Extremely long hex blobs are fragile (line-wrap/copy/truncation errors are hard to spot).
- Version-gated vectors may be silently skipped on older environments, reducing effective coverage.
- Dense data format is parser-sensitive; minor delimiter mistakes can invalidate entire blocks.

### Study notes
- The chunk shows multiple consecutive SLH-DSA blocks, including:
  - `SLH-DSA-SHAKE-256f`,
  - `SLH-DSA-SHA2-128s`,
  with both `message-encoding:0` and `message-encoding:1` paths.
- The `>=3.6.0` + `hexcontext-string` + `Security-Category` combination appears to target newer feature semantics.
