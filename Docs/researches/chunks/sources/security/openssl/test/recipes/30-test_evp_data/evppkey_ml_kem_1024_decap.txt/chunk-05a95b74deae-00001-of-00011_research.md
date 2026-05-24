### `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_1024_decap.txt` (chunk 1/11)

**Purpose**
- Supplies Known Answer Tests (KATs) for `ML-KEM-1024` decapsulation in OpenSSL’s EVP test framework.
- Validates that a fixed private key + ciphertext (`Input`) yields the expected shared secret (`Output`).
- The header states vectors are sourced from BoringSSL’s `mlkem1024_decap_tests.txt`.

**Important Symbols / Configuration**
- `Title = BoringSSL ML-KEM-1024 Decapsulation KATs`
- Per-test fields:
  - `FIPSversion = >=3.5.0` (version gate)
  - `Kem = ML-KEM-1024` (algorithm selector)
  - `EncodedPrivateKey = ...` (large hex private-key material)
  - `Input = ...` (ciphertext, hex)
  - `Output = ...` (expected shared secret, 32-byte hex)
- Comment lines include `Official test vector N` and seed metadata for provenance.

**Dependencies**
- OpenSSL `evp_test` parser/runner used by `30-test_evp_data` recipes.
- Provider-side ML-KEM decapsulation implementation exposed through EVP_PKEY/KEM APIs.
- FIPS-capable builds meeting the declared `FIPSversion` constraint.

**Integration Role**
- Acts as deterministic interoperability/regression coverage for ML-KEM-1024 decapsulation.
- Confirms OpenSSL behavior matches external reference vectors (BoringSSL) at the EVP layer, not just internal primitives.
- Helps catch regressions in key decoding, ciphertext handling, and shared-secret derivation.

**Risks / Caveats**
- File is large, hex-dense test data: easy to introduce silent copy/edit corruption.
- Vector import is one-way snapshot; upstream BoringSSL updates may not automatically sync.
- This chunk shows valid-path KAT style; failure-path/invalid-ciphertext behavior is not represented here.
- FIPS gating may hide failures in configurations below the required version.

**Study Notes**
- This chunk is a partial view (1/11) and includes vectors starting at `0` through at least `26`.
- `Output` values are consistently 64 hex chars (32 bytes), matching KEM shared-secret expectations.
- Practical reading pattern: treat each block as a full decapsulation testcase keyed by `Kem` + `FIPSversion` + three hex blobs.
