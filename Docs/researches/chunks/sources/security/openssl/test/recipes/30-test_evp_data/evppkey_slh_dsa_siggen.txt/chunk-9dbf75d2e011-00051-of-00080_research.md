## CHUNK: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt` (chunk-9dbf75d2e011-00051-of-00080)

- **Purpose**
  - This chunk is test-vector data for SLH-DSA signature generation in OpenSSL’s EVP data-driven test suite.
  - It captures randomized signing cases that are made reproducible via fixed test entropy.

- **Important symbols/configuration seen**
  - `Ctrl = hextest-entropy:<hex>`: injects fixed entropy so non-deterministic signing can be replayed exactly.
  - `Ctrl = deterministic:0`: explicitly tests randomized (not deterministic) signature generation.
  - `Ctrl = message-encoding:1`: message input is hex-encoded bytes.
  - `Ctrl = hexcontext-string:` and `Ctrl = hexcontext-string:<hex>`: exercises context-string handling (empty and non-empty cases).
  - `PrivateKeyRaw = SLH_DSA_SHAKE_256f_409/..._410:SLH-DSA-SHAKE-256f:<hex>`: raw private key fixtures for parameter set `SLH-DSA-SHAKE-256f`.
  - `FIPSversion = >=3.5.0`: version gate for FIPS/provider behavior.
  - `Sign-Message = SLH-DSA-SHAKE-256f:<key-id>`: operation under test.
  - `Extended-Test = 1`: marks expanded/large vector coverage.
  - `Input = ...`, `Output = ...`: message bytes and expected signature bytes.

- **Dependencies**
  - Depends on OpenSSL EVP test harness parsing this recipe format (`Ctrl`, `PrivateKeyRaw`, `Sign-Message`, `Input`, `Output` fields).
  - Depends on SLH-DSA implementation availability in the configured provider(s), and on the FIPS version gate.
  - Depends on deterministic test-RNG plumbing (`hextest-entropy`) to stabilize randomized signatures.

- **Integration role**
  - Acts as regression corpus for SLH-DSA siggen correctness, especially for randomized signing with controlled entropy.
  - Validates message/context encoding paths and large-signature handling for `SLH-DSA-SHAKE-256f`.
  - Feeds `30-test_evp_data` recipe execution with known-good expected outputs.

- **Risks / fragility points**
  - Very large hex payloads are brittle: any truncation, whitespace, or line corruption breaks parsing/comparison.
  - Randomized-signature tests are sensitive to RNG/control semantics; implementation or harness RNG changes can invalidate vectors.
  - Version-gated vectors (`FIPSversion >=3.5.0`) can silently skip on mismatched environments, reducing effective coverage.
  - Context-string edge cases (empty vs non-empty hex context) can regress if encoding rules drift.

- **Study notes**
  - This chunk appears to contain tail data from a prior case plus full records for `_409` and `_410` (with very large outputs).
  - Useful review path: verify output lengths against expected SLH-DSA-SHAKE-256f signature size, and confirm how `deterministic:0` + `hextest-entropy` is wired in the EVP test harness.

