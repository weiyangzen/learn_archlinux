# Research: sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_512_keygen.txt

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_512_keygen.txt`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_512_keygen.txt/chunk-4e5fb286eb1a-00001-of-00002_research.md` |
| 2 | 262144-522414 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_512_keygen.txt/chunk-4e5fb286eb1a-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-4e5fb286eb1a-00001-of-00002`

## `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_512_keygen.txt` (chunk 1/2)

**Purpose**
- EVP test data file for deterministic **ML-KEM-512 key-generation KATs** (Known Answer Tests).
- Validates that given seed input produces exact public/private key bytes.

**Important symbols / configuration**
- `Title = ML-KEM-512 Key Generation KATs`
- Per-case fields:
  - `FIPSversion = >=3.5.0` (gate: run only for OpenSSL/FIPS versions at or above 3.5.0)
  - `KeyGen = ML-KEM-512`
  - `Ctrl = hexseed:<...>` (deterministic seed/control input)
  - `CtrlOut = hexpub:<...>` and `CtrlOut = hexpriv:<...>` (expected outputs)
- Comment lines like `# Official test vector N, seed: "..."` provide provenance metadata.

**Dependencies**
- OpenSSL EVP test harness/parser for `evp_test` data files.
- ML-KEM implementation/provider support enabled in the build.
- FIPS/provider version behavior consistent with `>=3.5.0` gating.

**Integration role**
- Feeds recipe-driven regression tests under `test/recipes/30-test_evp_data`.
- Acts as a byte-for-byte conformance check for ML-KEM-512 keygen determinism and encoding.

**Risks / maintenance concerns**
- Very large hex blobs are fragile: single-character corruption causes failures.
- Parser is format-sensitive (key/value syntax, no accidental whitespace/wrap damage).
- Version-gated tests may silently skip on older environments, hiding regressions.
- Vectors can become stale if serialization or algorithm handling changes.

**Study notes**
- This chunk covers vectors `0..50` and is clearly partial (file continues; vector 50 is truncated in this chunk).
- `hexpriv` entries appear to include substantial structured data (often including public material), so failures may indicate encoding/packing mismatches, not only math errors.
- Inference: the commented `"seed"` and `Ctrl = hexseed` values are not identical textually, implying the comment is source provenance while `hexseed` is the harness-ready deterministic input.

### Chunk 2: `chunk-4e5fb286eb1a-00002-of-00002`

## Chunk Notes — `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_512_keygen.txt` (chunk 2/2)

- **Purpose**
  - This chunk is deterministic KAT data for `ML-KEM-512` key generation in OpenSSL EVP tests.
  - It provides many official vectors (shown here mainly vectors **51–99**, with the chunk start containing the tail of a prior vector).

- **Important Symbols / Structure**
  - Repeating record format:
    - `# Official test vector N, seed: "..."`
    - `FIPSversion = >=3.5.0`
    - `KeyGen = ML-KEM-512`
    - `Ctrl = hexseed:<...>`
    - `CtrlOut = hexpub:<...>`
    - `CtrlOut = hexpriv:<...>`
  - `Ctrl` is the deterministic input seed; `CtrlOut` values are expected byte-exact outputs for public/private key encodings.

- **Configuration Signals**
  - `FIPSversion = >=3.5.0` gates these vectors to FIPS-capable builds at/after that version.
  - Algorithm is fixed to `ML-KEM-512` throughout this chunk (no mixed parameter sets here).

- **Dependencies**
  - Consumed by OpenSSL test harness for EVP data-driven tests (`evp_test`-style recipe input).
  - Depends on ML-KEM implementation and key serialization behavior being stable and deterministic under seeded keygen.
  - Depends on provider/FIPS wiring honoring `FIPSversion` and algorithm name parsing.

- **Integration Role**
  - Acts as regression and conformance coverage for seeded ML-KEM keygen outputs.
  - Ensures OpenSSL output bytes match official vectors exactly, protecting against subtle algorithm/encoding drift.

- **Risks / Fragility**
  - Extremely sensitive to single-byte edits or line corruption; any accidental character change invalidates a vector.
  - Large blob-like content is hard to review manually and easy to damage in merges/reformats.
  - Version gating can silently reduce coverage on older environments if not noticed.
  - Because this is chunked, record boundaries at the chunk edges are partial; edits should be validated against the full file.

- **Study Notes**
  - Treat this file as immutable test data, not logic.
  - Best verification approach is automated: run the OpenSSL recipe and compare exact `hexpub`/`hexpriv` matches.
  - If updating vectors, preserve field order and naming exactly (`Ctrl`, `CtrlOut`, `hexseed`, `hexpub`, `hexpriv`) to avoid parser/test breakage.
