# Research: sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_keygen.txt

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_keygen.txt`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_keygen.txt/chunk-d6fa9773c4b5-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_keygen.txt/chunk-d6fa9773c4b5-00002-of-00003_research.md` |
| 3 | 524288-578576 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_keygen.txt/chunk-d6fa9773c4b5-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-d6fa9773c4b5-00001-of-00003`

## CHUNK Notes — `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_keygen.txt` (partial)

- **Purpose**
  - ACVP-based deterministic keygen test vectors for OpenSSL EVP PKEY ML-KEM.
  - Validates that given `hexseed`, OpenSSL outputs exact `hexpub` and `hexpriv` bytes.

- **Observed structure/symbols**
  - `Title = ML-KEM keyGen ACVP Tests`
  - Per test case fields:
    - `FIPSversion` (gate: mostly `>=3.5.0`, some `>=3.6.0`)
    - `KeyGen` (`ML-KEM-512` and later `ML-KEM-768` in this chunk)
    - `KeyName` (`tcIdN` style)
    - `Ctrl = hexseed:...`
    - `CtrlOut = hexpub:...`
    - `CtrlOut = hexpriv:...`
    - Optional `Security-Category = ...` (seen for `tcId1-security-category` and `tcId26-security-category`)
  - Header states vectors are generated from NIST ACVP server projection (`internalProjection.json`, version 42).

- **Dependencies / execution context**
  - Consumed by OpenSSL EVP data-driven test recipe runner under `test/recipes/30-test_evp_data`.
  - Depends on ML-KEM keygen implementation in providers (especially FIPS provider behavior for version-gated cases).

- **Integration role**
  - Serves as a canonical regression corpus for byte-accurate KATs.
  - Version guards let one file test behavior across FIPS feature levels (`3.5` baseline + `3.6` security-category controls).

- **Risks / maintenance concerns**
  - Extremely large literal vectors are fragile: formatting/parsing mistakes can silently invalidate many cases.
  - `FIPSversion` gating can hide regressions if CI/provider version does not include expected paths.
  - Security-category duplication cases can diverge from base cases if only one side is updated.
  - This chunk ends mid-record (`tcId42` private value), so full-file conclusions require remaining chunks.

- **Study notes**
  - Treat this file as a declarative KAT dataset, not algorithm logic.
  - When debugging failures, map by `KeyName` and compare `hexseed` → `hexpub/hexpriv` deterministically.
  - Pay attention to `*-security-category` variants: they verify control-path handling, not just cryptographic output.

### Chunk 2: `chunk-d6fa9773c4b5-00002-of-00003`

## Chunk Notes: `evppkey_ml_kem_keygen.txt` (chunk-d6fa9773c4b5-00002-of-00003)

### Purpose
This chunk is a deterministic KAT block for ML-KEM key generation in OpenSSL EVP tests.  
It enumerates many test cases (`tcId43` through at least `tcId70` in this chunk) with fixed seeds and expected public/private key outputs.

### Important Symbols / Configuration
- `FIPSversion = >=3.5.0` (most cases): gates execution by FIPS/provider version.
- `FIPSversion = >=3.6.0` (one special case): used for the `Security-Category` control test.
- `KeyGen = ML-KEM-768` then later `KeyGen = ML-KEM-1024`: this chunk spans both parameter sets.
- `KeyName = tcIdNN`: stable per-case identifier.
- `Ctrl = hexseed:<...>`: deterministic seed input for keygen.
- `CtrlOut = hexpub:<...>` and `CtrlOut = hexpriv:<...>`: expected serialized key outputs.
- `Security-Category = 5` appears in `tcId51-security-category` (same seed as `tcId51`) to verify category-control behavior.

### Dependencies
- OpenSSL EVP test parser/runner (data-driven `recipes/30-test_evp_data` format).
- ML-KEM keygen implementation in the relevant provider (default/FIPS).
- Version-gating logic honoring `FIPSversion` fields.
- Serialization format stability for ML-KEM public/private keys.

### Integration Role
- Acts as a regression and conformance oracle for ML-KEM keygen behavior.
- Validates deterministic mapping: `hexseed -> (hexpub, hexpriv)` for multiple parameter sets.
- Checks control-plane behavior (`Security-Category`) in addition to raw key generation.

### Risks / Fragility
- Very large hex payloads are hard to review and easy to corrupt by accidental edits/wrapping.
- Output-coupled tests are brittle to intentional encoding/layout changes in key serialization.
- Cross-version/provider differences can silently skip or fail cases if `FIPSversion` gates are mismatched.
- This chunk is partial; the last case shown (`tcId70`) appears cut off mid-record due to chunk boundary, so full interpretation requires adjacent chunks.

### Study Notes
- Test pattern is uniform and highly scriptable (`KeyName`, `seed`, `pub`, `priv` triplets).
- Notable transition point: ML-KEM-768 vectors end and ML-KEM-1024 vectors begin around `tcId51`.
- `tcId51` + `tcId51-security-category` is a targeted pair useful for understanding control-field semantics separate from core KAT data.
- Practical reading strategy: parse into structured records first (instead of manual line inspection), then diff by `KeyName` and `KeyGen`.

### Chunk 3: `chunk-d6fa9773c4b5-00003-of-00003`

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
