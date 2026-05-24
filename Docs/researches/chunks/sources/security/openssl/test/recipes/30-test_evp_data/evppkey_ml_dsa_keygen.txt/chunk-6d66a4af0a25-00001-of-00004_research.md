### CHUNK Notes: [evppkey_ml_dsa_keygen.txt](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_dsa_keygen.txt) (chunk-6d66a4af0a25-00001-of-00004)

- **Purpose**
  - Deterministic ACVP-based test vectors for ML-DSA key generation in OpenSSL EVP tests.
  - Validates that a fixed `hexseed` produces exact expected `hexpub` and `hexpriv` outputs.

- **Important symbols / configuration**
  - `FIPSversion = >=3.5.0` and `>=3.6.0`: version-gated expectations.
  - `KeyGen = ML-DSA-44` and `ML-DSA-65`: parameter sets covered in this chunk.
  - `KeyName = tcIdN`: per-test-case identifier.
  - `Ctrl = hexseed:<...>`: deterministic seed input.
  - `CtrlOut = hexpub:<...>` and `CtrlOut = hexpriv:<...>`: expected generated key material.
  - `Security-Category = 2` / `3`: appears only in `>=3.6.0` cases to validate new control-path behavior.

- **Dependencies**
  - OpenSSL EVP test recipe parser (`evp_test`) and keygen control plumbing (`Ctrl`/`CtrlOut` semantics).
  - ML-DSA implementation/provider behavior (likely FIPS provider path, given FIPS gates).
  - ACVP source alignment (header cites NIST ACVP server projection, versioned data).

- **Integration role**
  - Regression/compatibility oracle for post-quantum keygen output encoding and determinism.
  - Ensures provider/API changes do not alter canonical key outputs for known seeds.
  - Confirms version-dependent feature support (`Security-Category`) without breaking prior expectations.

- **Risks**
  - Very large embedded hex blobs are brittle; minor formatting or truncation breaks tests.
  - Version gating can hide regressions if CI matrix does not exercise both `<3.6` and `>=3.6` paths.
  - Duplicate-seed cases with and without `Security-Category` require exact parser behavior; control handling bugs can cause false failures.
  - Hardcoded expected private/public encodings may fail if serialization format changes intentionally.

- **Study notes**
  - In this chunk, `tcId1` is repeated with/without `Security-Category`, same seed and outputs: useful to isolate control-path support from algorithm output.
  - Chunk is a partial file view; likely additional parameter sets/test IDs continue in later chunks.
  - If debugging failures, first confirm parser interpretation of repeated `CtrlOut` lines and control ordering.
