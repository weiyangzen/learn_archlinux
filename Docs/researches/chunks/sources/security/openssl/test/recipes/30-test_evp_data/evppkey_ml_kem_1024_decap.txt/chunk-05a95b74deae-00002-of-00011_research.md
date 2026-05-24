### CHUNK Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_1024_decap.txt` (chunk-05a95b74deae-00002-of-00011)

**Purpose**
- This chunk is part of a data-driven Known Answer Test set for `ML-KEM-1024` decapsulation in OpenSSL EVP/PKEY tests.
- It records expected decapsulation outputs for official vectors (seen here: vectors 27 through 53, plus tail of previous vector).

**Important symbols / configuration**
- `# Official test vector N, seed: "..."`: human-readable vector index and deterministic seed provenance.
- `FIPSversion = >=3.5.0`: gates execution to FIPS-capable builds at/after 3.5.0.
- `Kem = ML-KEM-1024`: algorithm/parameter set under test.
- `EncodedPrivateKey = ...`: hex-encoded private key material used for decapsulation.
- `Input = ...`: hex ciphertext/KEM input.
- `Output = ...`: expected decapsulation result (32-byte hex value in this chunk).

**Dependencies**
- Depends on OpenSSL’s EVP test-file parser conventions (key-value records + comment lines).
- Depends on ML-KEM-1024 implementation availability in provider(s), including FIPS path due to `FIPSversion` guard.
- Depends on strict hex parsing and exact byte fidelity; any single-byte corruption invalidates a vector.

**Integration role**
- Serves as canonical test corpus consumed by EVP KEM test recipes to verify deterministic decapsulation correctness.
- Provides regression coverage across many independent vectors, strengthening confidence in key decoding + decapsulation pipeline behavior.

**Risks / maintenance concerns**
- Very large inline hex blobs are error-prone for manual edits and hard to review.
- Line truncation/wrapping/copy errors are high-impact and difficult to spot visually.
- Version gating (`>=3.5.0`) can hide failures on older CI targets or mixed provider setups.
- This chunk begins/ends mid-context (starts after prior vector output, ends mid vector 53 input), so full record boundaries require adjacent chunks.

**Study notes**
- Treat this file as generated/authoritative vector data, not hand-authored logic.
- When debugging failures, first verify exact `EncodedPrivateKey`/`Input` bytes and parser record boundaries before suspecting algorithm code.
- Cross-check vector index + seed comments with upstream official vector source when validating provenance.
