### CHUNK `chunk-9dbf75d2e011-00031-of-00080`  
`source: sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt`

- **Purpose**: Data-driven EVP test vectors for **SLH-DSA signature generation** (SHAKE parameter sets), validating exact signature outputs from fixed private keys and inputs.
- **What this chunk contains**: Multiple test cases for `SLH-DSA-SHAKE-128s` (e.g., ids `216`–`220`) and `SLH-DSA-SHAKE-192s` (e.g., ids `233`–`236`), each with very large hex messages/signatures plus control directives.
- **Important symbols/config**:
  - `PrivateKeyRaw = <id>:<alg>:<hex>`: injects raw private key material.
  - `Sign-Message = <alg>:<id>`: runs sign operation using that key id.
  - `Input` / `Output`: message and expected signature bytes (hex).
  - `Ctrl = deterministic:1`: forces deterministic signing behavior.
  - `Ctrl = message-encoding:1`: message interpreted as encoded test data (hex-style EVP test convention).
  - `Ctrl = hexcontext-string:<hex>`: explicit context string for SLH-DSA signing.
  - `FIPSversion = >=3.5.0`: gate so vectors only run when provider/version supports this functionality.
  - `Extended-Test = 1`: marks heavier/extended vectors.
- **Dependencies**: Consumed by OpenSSL EVP data-test machinery in `30-test_evp_data`; relies on parser support for these directives and provider-side SLH-DSA implementations with SHAKE variants.
- **Integration role**: Acts as conformance/regression coverage for post-quantum signature generation paths, especially deterministic + context-bound signing in FIPS-capable builds.
- **Risks/maintenance concerns**:
  - Extremely large hex blobs are fragile (copy/edit corruption risk).
  - Deterministic mode is test-friendly but may not cover all non-deterministic/runtime paths.
  - Version gate (`>=3.5.0`) can silently skip coverage on older configs.
  - Chunk begins/ends mid-stream, so local continuity checks need full-file context.
- **Study notes**:
  - Case naming pattern: `SLH_DSA_SHAKE_<params>_<index>`.
  - Context-string coverage is central here; many vectors couple fixed key + context + message to fixed signature.
  - Includes both tiny inputs (e.g., `Input = 41`) and huge inputs to stress parser/engine behavior.
