## Chunk Notes: [evppkey_ml_kem_512_encap.txt](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_512_encap.txt)

**Purpose**
- KAT dataset for **ML-KEM-512 encapsulation** in OpenSSL EVP tests.
- Validates deterministic encapsulation behavior against official vectors (commented seed per vector, plus explicit entropy/public key/ciphertext/shared-secret values).

**Important symbols / configuration**
- `Title = ML-KEM-512 Encapsulation KATs`
- `FIPSversion = >=3.5.0`: gates these cases to FIPS-capable versions supporting this algorithm.
- `Kem = ML-KEM-512`: algorithm under test for all shown vectors.
- Per test vector fields:
  - `Entropy`: deterministic random input for encapsulation.
  - `EncodedPublicKey`: recipient public key bytes.
  - `Ciphertext`: expected encapsulation output ciphertext.
  - `Output`: expected shared secret output.
- `# Official test vector N, seed: "..."`
  - Comment metadata; likely provenance/debug info, not parsed as test input.

**Dependencies**
- Depends on OpenSSL EVP KEM implementation and EVP-data test parser format.
- Depends on ML-KEM-512 encoding conventions and exact byte-level output matching.
- FIPS gating implies dependency on provider/version behavior for approved algorithm support.

**Integration role**
- Acts as a recipe input file in `30-test_evp_data`, feeding many vectorized assertions to regression/FIPS test runs.
- Provides broad coverage via many independent vectors (this chunk includes vectors 0+ through at least 74).

**Risks / fragility**
- Extremely long hex lines: easy to corrupt via wrap/truncation/whitespace edits.
- Any parser tolerance changes (line length, field naming, hex normalization) can break many tests at once.
- Version-gated behavior (`FIPSversion`) may hide failures if test environment/version mismatch occurs.
- Since this is chunk `00001/00002`, conclusions about full file completeness should be deferred until chunk 2 is reviewed.

**Study notes**
- Verify how `Entropy` is injected in the EVP KEM test harness (deterministic RNG path).
- Cross-check whether comment `seed` is documented external provenance only.
- In full-file review, confirm vector count continuity and no duplicate/missing indices across chunks.
