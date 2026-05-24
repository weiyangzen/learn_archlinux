### `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_768_keygen.txt` (chunk 1/3)

**Purpose**
- Test-vector recipe for **ML-KEM-768 key generation** in OpenSSL EVP tests.
- Uses deterministic KATs (Known Answer Tests) sourced from BoringSSL to verify OpenSSL outputs exact public/private key bytes for fixed seeds.

**Important symbols / configuration**
- `Title = BoringSSL ML-KEM-768 Key Generation KATs`
- Per test case:
  - `FIPSversion = >=3.5.0` (gates vectors to FIPS-capable versions)
  - `KeyGen = ML-KEM-768`
  - `Ctrl = hexseed:<...>` (injects deterministic seed)
  - `CtrlOut = hexpub:<...>` and `CtrlOut = hexpriv:<...>` (expected outputs)
- Data appears in large contiguous hex payloads; each “Official test vector N” is self-contained.

**Dependencies**
- OpenSSL EVP test framework/parser for recipe files (`evp_test`-style key/value and control directives).
- ML-KEM provider/keygen implementation that supports seed control in test mode.
- FIPS build/version behavior (because of `FIPSversion` condition).

**Integration role**
- Interop/regression anchor between OpenSSL and BoringSSL for ML-KEM-768 deterministic keygen behavior.
- Guards against subtle changes in:
  - keygen determinism from seed input,
  - serialized key output format,
  - provider/FIPS path differences.

**Risks / fragility**
- Extremely long hex lines are error-prone (copy/paste, truncation, single-byte corruption).
- Test vectors are format-sensitive; tiny whitespace or delimiter mistakes can break parsing.
- Private-key expected blobs are very large; they appear to include additional structured material (inference: likely includes public component and seed-related bytes), so format changes can cause widespread failures even if core math is correct.
- This chunk is partial (ends mid-file), so full vector count/completeness cannot be confirmed from this view alone.

**Study notes**
- Validate parser expectations for repeated `CtrlOut` entries (`hexpub` then `hexpriv`) per vector.
- Cross-check one vector end-to-end first (seed → pub/priv exact match) before bulk debugging.
- For maintenance, consider tooling to regenerate/verify line-length and checksum per vector block to reduce manual corruption risk.
