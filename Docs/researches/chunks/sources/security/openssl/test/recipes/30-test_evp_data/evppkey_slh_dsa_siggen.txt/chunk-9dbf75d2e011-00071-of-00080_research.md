## CHUNK Notes — `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt` (partial)

### Purpose
This chunk is a large block of **EVP test vectors** for **SLH-DSA signature generation** (SHAKE parameter sets), used by OpenSSL’s `evp_test` recipe machinery to validate signing behavior against fixed expected outputs.

### Important symbols / configuration seen
- `PrivateKeyRaw = <case_id>:<alg_name>:<hex>`
  - Examples include `SLH-DSA-SHAKE-192s` and `SLH-DSA-SHAKE-256s`.
- `FIPSversion = >=3.5.0`
  - Cases are gated to run only when FIPS/provider version meets this threshold.
- `Sign-Message = <alg>:<case_id>`
  - Binds each test to the referenced raw private key and algorithm.
- `Extended-Test = 1`
  - Marks these as extended/large-vector tests.
- `Input = <hex>` and `Output = <hex>`
  - Message and expected signature.
- `Ctrl = ...` directives:
  - `hextest-entropy:<hex>`
  - `deterministic:0`
  - `message-encoding:1`
  - `hexcontext-string:<hex>`

### Dependencies and integration role
- Depends on OpenSSL EVP test parser/executor (`evp_test`) and SLH-DSA provider implementations.
- Integrated into recipe `30-test_evp_data` to provide regression/KAT-style coverage for post-quantum signature generation.
- `Ctrl` fields likely drive per-test signing context/entropy so outputs remain reproducible in the harness even when non-deterministic mode is selected (`deterministic:0`).

### Risks / maintenance concerns
- **High fragility**: extremely long hex blobs are easy to corrupt via truncation or whitespace/edit mistakes.
- **Silent coverage gaps**: `FIPSversion >=3.5.0` can skip these on older configs, reducing effective test coverage.
- **Debug difficulty**: failures are hard to triage due to massive vectors and many near-identical case blocks.
- **Parser sensitivity**: format drift in key/value lines or `Ctrl` ordering can break case loading.

### Study notes
- This segment includes multiple consecutive case IDs (e.g., `..._549` through `..._566`) across `192s` and `256s` SHAKE sets.
- It mixes **very short inputs** (single-byte like `4F`, `2E`) and **very large inputs**, suggesting breadth across message sizes.
- Good review strategy:
  1. Validate per-case field completeness (`PrivateKeyRaw`, `Sign-Message`, `Input`, `Output`, required `Ctrl`).
  2. Check algorithm/case ID consistency between `PrivateKeyRaw` and `Sign-Message`.
  3. Run targeted single-case replay when debugging to avoid scanning full-file failures.
