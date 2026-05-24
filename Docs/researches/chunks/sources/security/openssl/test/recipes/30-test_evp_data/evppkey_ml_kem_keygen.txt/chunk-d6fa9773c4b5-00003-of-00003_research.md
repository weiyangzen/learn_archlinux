## CHUNK Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_keygen.txt` (bytes `524288-578576`)

### Purpose
This chunk is a **test-vector segment** for EVP PKEY ML-KEM key generation, covering at least `tcId71`–`tcId75` (and tail data from the prior case).  
It defines deterministic inputs (`hexseed`) and expected outputs (`hexpub`, `hexpriv`) for `ML-KEM-1024`.

### Important symbols / configuration
- `FIPSversion = >=3.5.0`
  - Gates these vectors to FIPS-capable builds/version range.
- `KeyGen = ML-KEM-1024`
  - Algorithm/parameter set under test.
- `KeyName = tcIdNN`
  - Stable per-case identifier (`tcId71`…`tcId75` in this chunk).
- `Ctrl = hexseed:<...>`
  - Deterministic seed input for keygen.
- `CtrlOut = hexpub:<...>`
  - Expected public key bytes.
- `CtrlOut = hexpriv:<...>`
  - Expected private key bytes (very large; appears to embed/repeat structured material including public-key-sized regions).

### Dependencies
- OpenSSL EVP test-data parser format (`KeyGen`, `Ctrl`, `CtrlOut` directives).
- ML-KEM implementation and serialization behavior in OpenSSL providers.
- FIPS/provider version behavior (`>=3.5.0`) for deterministic seeded keygen.

### Integration role
- Acts as **golden-answer conformance data** for recipe-based EVP tests.
- Verifies that, given exact seeds, ML-KEM-1024 key generation returns byte-exact public/private outputs.
- Helps detect regressions in:
  - keygen determinism,
  - key encoding/packing,
  - provider/FIPS path consistency.

### Risks
- Extremely large inline hex blobs are hard to review manually; copy/paste or truncation errors are easy.
- Tight byte-exact expectations can fail after intentional encoding/layout changes, causing noisy regressions.
- Partial-chunk view starts mid-blob, so local validation of case boundaries is limited without adjacent bytes.

### Study notes
- Case pattern is consistent and machine-generated; best reviewed with tooling, not manual inspection.
- Useful follow-up checks:
  - verify parser boundaries around `tcId70`/`tcId71` transition (chunk begins with unlabeled hex tail),
  - compare `hexpub` length consistency across cases,
  - inspect whether `hexpriv` systematically includes `hexpub` and/or seed-derived suffixes (seen repeatedly here).
