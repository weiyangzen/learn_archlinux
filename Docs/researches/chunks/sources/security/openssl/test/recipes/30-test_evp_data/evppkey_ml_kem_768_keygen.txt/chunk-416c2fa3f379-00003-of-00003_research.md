## CHUNK Notes: `evppkey_ml_kem_768_keygen.txt` (bytes `524288-752922`)

### Purpose
- This chunk is a deterministic **ML-KEM-768 key generation** vector set for OpenSSL EVP data tests.
- It captures late-file official vectors (`#70` through `#99`) used to verify that given seed/control input produces exact expected public/private key outputs.

### Important symbols / configuration
- `FIPSversion = >=3.5.0`
  - Gates execution to builds/providers that expose this capability at or above that version.
- `KeyGen = ML-KEM-768`
  - Selects the algorithm under test.
- `Ctrl = hexseed:<...>`
  - Injects deterministic seed/control bytes for keygen.
- `CtrlOut = hexpub:<...>`
  - Expected public key bytes.
- `CtrlOut = hexpriv:<...>`
  - Expected private key bytes.
- Comment headers (`# Official test vector N, seed: "..."`) map each case to a known official vector identity.

### Dependencies / integration role
- Consumed by OpenSSL EVP test recipe flow (`30-test_evp_data`) via the EVP data parser.
- Depends on:
  - ML-KEM-768 implementation being available in the active provider set.
  - EVP test command handling for `KeyGen`, `Ctrl`, and `CtrlOut`.
- Acts as a **conformance + regression oracle**: if key encoding, deterministic expansion, or provider behavior changes, these vectors fail immediately.

### Risks / fragility
- Extremely long hex literals are highly error-prone for manual edits (single-byte typo invalidates a case).
- Parser is format-sensitive (`CtrlOut` ordering, line integrity, hex validity).
- `FIPSversion` gating can hide failures on older/non-matching environments by skipping tests.
- If internal/private-key serialization format changes (even with same cryptographic content), these tests can fail due to byte-for-byte matching.

### Study notes
- This slice is dominated by repeated vector blocks and appears to be the tail section of the file.
- Pattern is consistent across vectors: `FIPSversion` -> `KeyGen` -> `Ctrl` -> `CtrlOut hexpub` -> `CtrlOut hexpriv`.
- Useful follow-up when auditing failures: compare parser/driver behavior for `Ctrl` handling first, then inspect key serialization expectations (`hexpriv`) since those blobs are the largest mismatch surface.
