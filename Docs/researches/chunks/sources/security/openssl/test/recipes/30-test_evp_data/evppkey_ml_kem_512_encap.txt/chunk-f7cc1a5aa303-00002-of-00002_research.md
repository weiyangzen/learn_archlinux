### CHUNK Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_512_encap.txt` (chunk 2/2)

**Purpose**
- This chunk is a continuation of deterministic KAT-style test records for `ML-KEM-512` encapsulation in OpenSSL’s EVP data-driven test suite.
- It contains official vectors `75` through `99` (plus a tail fragment from the prior vector at chunk start).

**Important symbols/configuration**
- Repeating per-vector fields:
  - `FIPSversion = >=3.5.0`
  - `Kem = ML-KEM-512`
  - `Entropy = ...`
  - `EncodedPublicKey = ...`
  - `Ciphertext = ...`
  - `Output = ...`
- Comment metadata (`# Official test vector N, seed: "..."`) identifies vector index and seed provenance.
- All entries in this chunk are positive/known-answer records (no failure-mode cases shown).

**Dependencies**
- Depends on EVP test-file parsing used by recipe `30-test_evp_data`.
- Depends on ML-KEM-512 implementation availability in the tested provider(s), including FIPS-gated behavior (`>=3.5.0`).
- Depends on exact byte/hex handling for large fixed-size fields.

**Integration role**
- Serves as canonical input data for regression/conformance validation of ML-KEM encapsulation output stability.
- Validates deterministic behavior under supplied entropy and public key, checking produced ciphertext/shared-secret output against known values.

**Risks**
- High copy/paste and formatting fragility due to very large hex payloads.
- A single truncated/shifted hex string can invalidate a vector and be hard to visually detect.
- `FIPSversion` gating can cause silent coverage gaps on older/non-matching build configs.
- This chunk alone only exercises success-path vectors, not malformed input or boundary-failure behavior.

**Study notes**
- Record structure is highly regular; parsing logic likely treats each block as one test case separated by blank lines/comments.
- `Output` values are fixed-length hex digests (shared-secret outputs), useful for quick spot-checking harness behavior.
- Good follow-up is automated length sanity checks per field (`pk`, `ct`, `output`) across all vectors to detect accidental corruption.
