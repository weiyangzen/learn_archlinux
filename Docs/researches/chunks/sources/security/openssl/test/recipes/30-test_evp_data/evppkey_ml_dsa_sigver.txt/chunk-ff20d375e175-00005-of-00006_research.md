### Chunk `chunk-ff20d375e175-00005-of-00006` — `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_dsa_sigver.txt`

- **Purpose**
  - This chunk is a large set of EVP data-driven verification vectors for **ML-DSA** signatures (parameter sets `ML-DSA-65` and `ML-DSA-87`).
  - It primarily exercises **negative verification paths** (`Result = VERIFY_ERROR`) for deliberately modified signatures/messages, plus occasional known-good pairs (“valid signature and message”).

- **Important symbols / configuration**
  - `FIPSversion = >=3.5.0`: gates these tests to FIPS versions where ML-DSA support is expected.
  - `Verify-Message-Public = <alg>:<key-id>`: verification operation using a named public key fixture.
  - `PublicKeyRaw = <key-id>:<alg>:<hex>`: inline raw public key material.
  - `Input = <hex>`: message bytes.
  - `Output = <hex>`: signature bytes (in EVP test recipe format, `Output` is verifier input signature).
  - `Ctrl = message-encoding:1` and `Ctrl = mu:1`: verifier control flags; this chunk consistently forces these settings.
  - Comment markers like `# modified signature - z|hint|commitment` and `# modified message` indicate targeted corruption category.

- **Dependencies**
  - OpenSSL EVP test framework/parser (the recipe DSL under `test/recipes/30-test_evp_data`).
  - ML-DSA implementation/provider support (including FIPS-capable path due to `FIPSversion` guard).
  - Deterministic test harness behavior for large inline hex blobs.

- **Integration role**
  - Acts as regression and conformance coverage for ML-DSA verify behavior:
    - Reject malformed/tampered signatures (`z`, `hint`, `commitment` corruption).
    - Reject altered messages against otherwise valid key/signature structures.
    - Confirm baseline acceptance with known-valid vectors (entries labeled valid).
  - Helps ensure strict failure semantics in EVP-level verification across algorithm variants.

- **Risks / maintenance concerns**
  - Extremely large inline hex data is error-prone (copy/paste/truncation misalignment).
  - Mixed pass/fail blocks rely on subtle conventions (e.g., explicit `Result = VERIFY_ERROR` vs implied success), which can be easy to misread.
  - High churn cost: changing one parser/control behavior may invalidate many vectors at once.
  - Hard to audit manually without tooling due to file size and repetitive structure.

- **Study notes**
  - Treat this file as a **vector corpus**, not algorithm logic.
  - For debugging failures, diff by block boundaries: `PublicKeyRaw` + `Input` + `Output` + `Ctrl` + `Result`.
  - If adding new vectors, keep corruption labels (`z/hint/commitment/message`) explicit and maintain consistent control flags to isolate failure causes.
