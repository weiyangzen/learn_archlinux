# Research: sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_1024_keygen.txt

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_1024_keygen.txt`
Chunk count: 4

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_1024_keygen.txt/chunk-391d2e9508b1-00001-of-00004_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_1024_keygen.txt/chunk-391d2e9508b1-00002-of-00004_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_1024_keygen.txt/chunk-391d2e9508b1-00003-of-00004_research.md` |
| 4 | 786432-983429 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_1024_keygen.txt/chunk-391d2e9508b1-00004-of-00004_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-391d2e9508b1-00001-of-00004`

## CHUNK: `evppkey_ml_kem_1024_keygen.txt` (partial, vectors 0–26)

### Purpose
- Data-driven Known Answer Tests (KATs) for deterministic `ML-KEM-1024` key generation in OpenSSL EVP tests.
- Validates OpenSSL output against BoringSSL-sourced vectors (explicit URL in file header), so this is also an interoperability regression asset.

### Important symbols / configuration
- `Title = BoringSSL ML-KEM-1024 Key Generation KATs`
- `FIPSversion = >=3.5.0`
  - Gates execution to OpenSSL/FIPS versions that support this algorithm path.
- `KeyGen = ML-KEM-1024`
  - Selects the keygen operation under EVP test harness.
- `Ctrl = hexseed:<...>`
  - Forces deterministic key generation from a provided seed.
- `CtrlOut = hexpub:<...>`
  - Expected serialized public key bytes.
- `CtrlOut = hexpriv:<...>`
  - Expected serialized private key bytes.

### Dependencies
- OpenSSL EVP test recipe parser (`30-test_evp_data` framework) that understands `KeyGen`, `Ctrl`, and `CtrlOut`.
- ML-KEM-1024 provider implementation and key serialization logic.
- FIPS/provider version behavior (`>=3.5.0` gate).
- External vector provenance from BoringSSL dataset.

### Integration role
- Sits in security/crypto conformance tests as a deterministic keygen oracle.
- Ensures provider/key serialization changes do not silently alter ML-KEM key material encoding or derivation.
- Cross-project consistency check: OpenSSL behavior is pinned to BoringSSL vectors for this mode.

### Risks / fragility
- Extremely long hex blobs are error-prone during edits (copy/truncation/whitespace mistakes).
- Version gating can mask regressions on builds not meeting `>=3.5.0`.
- Coverage is deterministic positive-path only; this chunk does not show malformed input/negative cases.
- If upstream BoringSSL vectors evolve, local vectors can become stale unless periodically synchronized.

### Study notes
- Structure is repetitive and machine-oriented: each vector block is self-contained.
- In this chunk, vectors are labeled `Official test vector 0` through at least `26`, indicating this file is large and likely split across multiple chunks.
- `hexpriv` values appear to include embedded components beyond minimal secret scalar bytes (consistent with full KEM private key encoding behavior), so tests verify full serialization format, not just derivation math.

### Chunk 2: `chunk-391d2e9508b1-00002-of-00004`

## Chunk Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_1024_keygen.txt` (bytes `262144-524288`)

### Purpose
- This chunk is a large block of **ML-KEM-1024 key-generation known-answer test data**.
- It contains repeated “Official test vector” entries (visible here: vectors `27` through `53`).
- Each vector binds a deterministic seed/control input to expected public/private key outputs.

### Important symbols/configuration
- `FIPSversion = >=3.5.0`
- `KeyGen = ML-KEM-1024`
- `Ctrl = hexseed:<...>` (deterministic keygen control input)
- `CtrlOut = hexpub:<...>` (expected public key bytes)
- `CtrlOut = hexpriv:<...>` (expected private key bytes)
- `# Official test vector N, seed: "<...>"` comments identify vector index + source seed metadata.

### Dependencies
- Depends on OpenSSL EVP test-data parsing conventions (`KeyGen`, `Ctrl`, `CtrlOut` records).
- Depends on ML-KEM-1024 implementation availability in the tested provider/module.
- Depends on FIPS-version gating logic honoring `>=3.5.0`.

### Integration role
- Feeds recipe-driven EVP tests for deterministic ML-KEM-1024 keygen verification.
- Serves as regression/compliance coverage: same control seed must produce exact serialized key material.
- Helps catch encoding/layout drift, provider behavior changes, or silent algorithm regressions.

### Risks
- Extremely large hex payloads are fragile: one nibble error causes hard-to-diagnose failures.
- High noise for diffs/reviews; accidental edits are easy.
- Version gate can hide failures outside the gated runtime/version.
- As a chunk view, start/end context is partial (begins/ends mid-file), so file-level assumptions should be validated against full source.

### Study notes
- The data schema is regular and script-parseable; a parser/checker is useful for integrity checks (hex validity, duplicate/missing fields, vector count).
- Several `hexpriv` values visibly contain long repeated segments; this likely reflects serialized private-key structure, but exact layout should be confirmed from full-file/spec context.
- Good follow-up: verify per-vector lengths against expected ML-KEM-1024 key sizes and ensure all vector IDs are contiguous in the full file.

### Chunk 3: `chunk-391d2e9508b1-00003-of-00004`

## `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_1024_keygen.txt` (chunk `391d2e9508b1-00003-of-00004`)

### Purpose
This chunk is deterministic test data for **ML-KEM-1024 key generation** in OpenSSL EVP tests.  
It encodes known-answer vectors so the test harness can verify that a fixed seed yields exact expected key material.

### Important symbols / configuration seen here
- `# Official test vector N, seed: "..."`  
  Human-readable vector index and seed metadata.
- `FIPSversion = >=3.5.0`  
  Gating condition: vectors apply when FIPS/provider version is at least 3.5.0.
- `KeyGen = ML-KEM-1024`  
  Operation under test.
- `Ctrl = hexseed:<...>`  
  Deterministic seed input for key generation.
- `CtrlOut = hexpub:<...>` and `CtrlOut = hexpriv:<...>`  
  Expected serialized public/private outputs.

### Dependencies
- Parsed by OpenSSL EVP test-data runner (same format used in `30-test_evp_data` recipe files).
- Depends on ML-KEM-1024 implementation behavior and key serialization format being stable.
- Depends on FIPS/provider feature/version gating honoring `FIPSversion`.

### Integration role
- Acts as a KAT corpus for the recipe test suite.
- Confirms reproducibility and serialization correctness of ML-KEM-1024 keygen under seeded control input.
- Helps catch regressions in provider wiring, EVP_PKEY keygen path, or encoded key layout.

### Risks / fragility
- **Chunk boundary truncation:** this chunk starts/ends mid-stream (first line begins with raw hex; final vector is incomplete), so it is not independently executable.
- **Very large hex payloads:** easy to introduce copy/paste or line-edit corruption.
- **Format sensitivity:** `Ctrl`/`CtrlOut` token spelling and ordering are strict; minor syntax drift can invalidate parsing.
- **Version coupling:** behavior/encoding changes across versions may require vector refresh; gating reduces but does not eliminate drift risk.

### Study notes
- This segment contains vectors in the `54`–`79` range (plus tail/head fragments around boundaries).
- Repeated pattern per vector is consistent: comment → `FIPSversion` → `KeyGen` → `Ctrl` seed → expected `hexpub`/`hexpriv`.
- For deeper tracing, pair this file with the EVP test parser/runner in the OpenSSL test framework to map each `CtrlOut` assertion to runtime checks.

### Chunk 4: `chunk-391d2e9508b1-00004-of-00004`

## CHUNK Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_1024_keygen.txt` (chunk 4/4)

### Purpose
This chunk is the tail of an EVP test-vector data file for **ML-KEM-1024 key generation**. It provides deterministic known-answer vectors so OpenSSL’s EVP test harness can verify generated public/private keys from fixed seeds.

### Important symbols / configuration
- `# Official test vector <N>, seed: "<hex>"`
  - Human-readable vector index and source seed metadata.
- `FIPSversion = >=3.5.0`
  - Gating condition: vectors are expected to run only for FIPS-capable builds/version paths at or above 3.5.0.
- `KeyGen = ML-KEM-1024`
  - Operation under test.
- `Ctrl = hexseed:<hex>`
  - Deterministic seed input for key generation.
- `CtrlOut = hexpub:<hex>`
  - Expected public key.
- `CtrlOut = hexpriv:<hex>`
  - Expected private key blob (very large; appears to include structured material, likely including public-key bytes inside the private encoding).

### What this specific chunk contains
- Vectors in this chunk are high-number tail entries (visible: **80 through 99**).
- Chunk begins with a dangling hex fragment before vector 80, indicating this is a partial byte-range view, not a clean file start.
- Pattern is consistent across vectors: one `hexseed`, one expected `hexpub`, one expected `hexpriv`.

### Dependencies / integration role
- Consumed by OpenSSL’s EVP test recipe machinery (`30-test_evp_data` flow).
- Depends on:
  - EVP data-file parser semantics (`Ctrl`, `CtrlOut`, algorithm dispatch).
  - ML-KEM-1024 keygen implementation.
  - FIPS/provider version gating behavior.
- Integration role: regression and conformance guardrail for deterministic ML-KEM keygen outputs.

### Risks
- **High brittleness to formatting/copy errors**: huge hex literals make single-character corruption hard to spot.
- **Version-gate drift risk**: if FIPS/version semantics change, vectors may skip or fail unexpectedly.
- **Maintenance/readability cost**: very large static fixtures are difficult to review and diff safely.
- **Partial-chunk analysis risk**: this chunk alone cannot prove full-file completeness/ordering.

### Study notes
- Validate invariants when reviewing full file:
  - vector index continuity,
  - expected lengths for ML-KEM-1024 `hexpub`/`hexpriv`,
  - one-to-one mapping of seed -> pub/priv.
- Useful follow-up checks:
  - confirm whether `hexpriv` format intentionally embeds `hexpub` bytes,
  - verify parser tolerance for long single-line hex payloads and comment handling.
