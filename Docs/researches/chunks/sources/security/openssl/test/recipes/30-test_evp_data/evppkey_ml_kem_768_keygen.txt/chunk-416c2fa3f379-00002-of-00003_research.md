## CHUNK Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_768_keygen.txt` (bytes 262144–524288)

### Purpose
This chunk is a **deterministic KAT dataset** for `ML-KEM-768` EVP_PKEY key generation tests. It records expected outputs for fixed seeds, so the test harness can verify exact keygen behavior.

### Important symbols / configuration in this chunk
- `# Official test vector N, seed: "..."`: human-readable vector index and source seed label.
- `FIPSversion = >=3.5.0`: version gate; vectors are only valid/expected under that FIPS/provider level.
- `KeyGen = ML-KEM-768`: operation under test.
- `Ctrl = hexseed:...`: deterministic seed injected into keygen.
- `CtrlOut = hexpub:...`: expected public key bytes.
- `CtrlOut = hexpriv:...`: expected private key bytes.

Observed scope in this partial view:
- Vectors around **35 through 69**.
- The chunk starts mid-hex (continuation from prior vector) and ends mid-structure, confirming it is not a full-file boundary.

### Dependencies
- Parsed by OpenSSL’s EVP test recipe/data runner (the `evp_test` style format).
- Depends on ML-KEM-768 keygen implementation and key serialization layout in the active provider.
- Depends on FIPS/provider version behavior (`>=3.5.0`) matching these KAT outputs.

### Integration role
- Acts as a regression lock for:
  - deterministic keygen output from a provided seed,
  - exact public/private key encodings,
  - provider/FIPS conformance for ML-KEM-768 in EVP_PKEY.
- Any implementation drift in derivation or encoding should fail these vectors immediately.

### Risks / maintenance concerns
- Very high-volume hex payload: easy to introduce copy/paste or truncation mistakes.
- Chunk/file edits are fragile because one wrong nibble breaks test determinism.
- Version gate coupling: provider/FIPS output changes may require coordinated vector refresh.
- Because this is partial chunk data, local review must avoid assuming global counts or file-end validity.

### Study notes
- `hexpriv` values visibly include long structured payloads; in several vectors, the `hexpub` sequence appears embedded within private-key material, consistent with composite ML-KEM private-key encoding expectations.
- For debugging failures, compare in order:
  1. `hexseed` consumed by control path,
  2. `hexpub` exact match,
  3. `hexpriv` exact match (including embedded subfields/order).
