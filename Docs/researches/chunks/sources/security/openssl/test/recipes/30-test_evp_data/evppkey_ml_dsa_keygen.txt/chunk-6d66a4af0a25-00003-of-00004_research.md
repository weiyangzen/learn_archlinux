## CHUNK Research Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_dsa_keygen.txt` (chunk-6d66a4af0a25-00003-of-00004)

- **Purpose**
  - This chunk is a large block of deterministic KAT-style test vectors for `ML-DSA-87` key generation in OpenSSL EVP test data format.
  - It validates that, given a fixed `hexseed`, keygen produces exact expected outputs (`hexpub` and `hexpriv`).

- **Important symbols / configuration seen**
  - Repeated per-test fields: `FIPSversion`, `KeyGen = ML-DSA-87`, `KeyName = tcIdNN`, `Ctrl = hexseed:...`, `CtrlOut = hexpub:...`, `CtrlOut = hexpriv:...`.
  - Test IDs in this chunk are mainly `tcId51` through `tcId67` (with one labeled `tcId51-security-category`).
  - `FIPSversion` gates are mostly `>=3.5.0`; one case is `>=3.6.0`.
  - `Security-Category = 5` appears explicitly for `tcId51-security-category`.
  - The chunk begins mid-stream with raw hex, indicating continuation from previous chunk (partial record at boundary).

- **Dependencies**
  - Depends on OpenSSL EVP data-driven test harness/parser behavior for `Ctrl`/`CtrlOut` directives.
  - Depends on ML-DSA implementation/provider determinism for seeded key generation.
  - Depends on FIPS-version-aware test gating (cases conditionally active by module version).

- **Integration role**
  - Serves as regression and conformance coverage for post-quantum signature keygen (`ML-DSA-87`) in OpenSSL test recipes.
  - Ensures stable serialized key material generation across versions/builds when deterministic seeds are provided.

- **Risks / fragility**
  - Extremely large inline hex vectors are hard to review and easy to corrupt via formatting or wrap/edit mistakes.
  - Chunk-boundary context loss can hide malformed record starts/ends.
  - Incorrect `FIPSversion` gating can cause false pass/fail in mixed-version CI.
  - Duplicate-looking long prefixes between `hexpub`/`hexpriv` make manual validation error-prone.

- **Study notes**
  - `hexseed` lengths appear fixed-size and deterministic; verify expected seed size rules for ML-DSA keygen API.
  - `hexpriv` entries appear to include/align with public material prefix plus private encoding payload; useful when tracing serialization format behavior.
  - For deeper understanding, pair this with surrounding file regions that define earlier/later `tcId` blocks and any parser comments/header conventions.
