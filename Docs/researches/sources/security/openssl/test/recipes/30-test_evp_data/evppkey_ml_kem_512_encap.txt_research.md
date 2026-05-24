# Research: sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_512_encap.txt

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_512_encap.txt`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_512_encap.txt/chunk-f7cc1a5aa303-00001-of-00002_research.md` |
| 2 | 262144-349512 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_512_encap.txt/chunk-f7cc1a5aa303-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-f7cc1a5aa303-00001-of-00002`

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

### Chunk 2: `chunk-f7cc1a5aa303-00002-of-00002`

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
