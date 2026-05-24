## Chunk Notes — `evppkey_slh_dsa_siggen.txt` (chunk-00050/00080)

**Purpose**
- This chunk is test-vector data for OpenSSL EVP PKEY signature-generation tests focused on **SLH-DSA (SPHINCS+) SHAKE variants**.
- It appears to define reproducible sign-generation cases (inputs + expected signatures) for the EVP test harness.

**Important symbols / configuration seen**
- `PrivateKeyRaw = <case-id>:<algorithm>:<hexkey>`  
  - Seen variants: `SLH-DSA-SHAKE-192f` (`..._393`, `..._394`, `..._395`) and `SLH-DSA-SHAKE-256f` (`..._408`).
- `FIPSversion = >=3.5.0`  
  - Explicit gating: these vectors are intended only when FIPS/provider version meets this threshold.
- `Sign-Message = <alg>:<case-id>`
- `Extended-Test = 1`
- `Input = <hex message>`
- `Output = <hex signature>`
- `Ctrl = ...` controls, including:
  - `hextest-entropy:<hex>`
  - `deterministic:0`
  - `message-encoding:1`
  - `hexcontext-string:<hex>`

**Dependencies / assumptions**
- Depends on OpenSSL’s EVP test recipe parser (`test/recipes/30-test_evp_data` flow) and SLH-DSA implementation in enabled providers.
- Depends on support for control directives (`Ctrl`) and raw private key loading for these PQC key types.
- FIPS/provider behavior is part of expected test routing because of `FIPSversion` constraints.

**Integration role**
- Serves as regression/KAT-style verification that EVP signing for SLH-DSA produces exact expected outputs under supplied entropy/context controls.
- Helps validate multiple parameter sets (192f/256f) and larger-message cases in one recipe stream.

**Risks / fragility**
- Very large hex blobs make this file high-risk for silent corruption from truncation, whitespace, or copy/paste errors.
- `deterministic:0` combined with explicit entropy/context implies reproducibility is control-driven; missing control handling would cause false failures.
- Version-gated vectors can be skipped on older environments, reducing effective coverage without obvious breakage.

**Study notes**
- This chunk is a **partial view** and starts/ends mid-stream; record boundaries may be outside the chunk.
- For deeper understanding, read adjacent chunks for header/comments and compare with EVP test parser docs to confirm exact meaning of `message-encoding:1` and control semantics.
