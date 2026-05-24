## Chunk Notes — `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt` (chunk-9dbf75d2e011-00039-of-00080)

### Purpose
This chunk is a **test-vector block** for EVP_PKEY SLH-DSA signature generation. It encodes known-answer cases (private key + message input + expected signature output) for SHAKE-based SLH-DSA parameter sets.

### Important Symbols / Configuration
- `PrivateKeyRaw = <case-id>:<algorithm>:<hex>`
  - Case IDs seen here include:
    - `SLH_DSA_SHAKE_192s_302` … `SLH_DSA_SHAKE_192s_305`
    - `SLH_DSA_SHAKE_256s_306`, `..._307`
- `Sign-Message = <algorithm>:<case-id>`
  - Binds each vector to a specific sign operation.
- `Ctrl = deterministic:1`
  - Forces deterministic signing behavior for reproducible KAT outputs.
- `Ctrl = message-encoding:0`
  - Signals a specific message handling mode (raw/direct mode in this test format).
- `FIPSversion = >=3.5.0`
  - Gates execution to FIPS-capable versions supporting these vectors.
- `Extended-Test = 1`
  - Marks these as extended/heavier vectors.
- `Input` / `Output`
  - Hex message payload and expected signature; sizes vary from very short (`Input = F5`) to very large.

### Dependencies
- OpenSSL EVP_PKEY SLH-DSA implementation (SHAKE-192s / SHAKE-256s variants).
- EVP test recipe parser used by `30-test_evp_data` infrastructure.
- FIPS provider/version logic for `FIPSversion` conditional execution.

### Integration Role
This data file chunk is consumed by OpenSSL’s EVP data-driven test harness to validate that SLH-DSA signing returns exact expected signatures under deterministic controls across multiple parameter sets and message sizes.

### Risks / Fragility
- **Data integrity risk:** very long hex blobs are easy to corrupt via truncation/whitespace edits.
- **Parser sensitivity:** key names and separators (`=`, `:`) are strict; minor format drift can silently skip or fail tests.
- **Chunk boundary ambiguity:** this partial view starts with raw hex before a `Ctrl` line, likely continuation of a prior vector—manual edits here are high-risk without whole-file context.
- **Runtime cost:** `Extended-Test = 1` vectors are large and can increase test runtime/memory pressure.

### Study Notes
- Focus on the recurring record schema: `Ctrl* -> PrivateKeyRaw -> FIPSversion -> Sign-Message -> Extended-Test -> Input -> Output`.
- Compare 192s vs 256s blocks for coverage breadth (same control model, different parameter sets).
- Treat this file as canonical KAT material: prefer tooling/generation paths over manual editing.
