# Research: sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_768_keygen.txt

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_768_keygen.txt`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_768_keygen.txt/chunk-416c2fa3f379-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_768_keygen.txt/chunk-416c2fa3f379-00002-of-00003_research.md` |
| 3 | 524288-752922 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_768_keygen.txt/chunk-416c2fa3f379-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-416c2fa3f379-00001-of-00003`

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

### Chunk 2: `chunk-416c2fa3f379-00002-of-00003`

## CHUNK Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_768_keygen.txt` (bytes 262144–524288)

### Purpose
This chunk is a **deterministic KAT dataset** for `ML-KEM-768` EVP_PKEY key generation tests. It records expected outputs for fixed seeds, so the test harness can verify exact keygen behavior.

### Important symbols / configuration in this chunk
- `# Official test vector N, seed: "..."`: human-readable vector index and source seed label.
- `FIPSversion = >=3.5.0`: version gate; vectors are only valid/expected under that FIPS/provider level.
- `KeyGen = ML-KEM-768`: operation under test.
- `Ctrl = hexseed:...`: deterministic seed injected into keygen.
- `CtrlOut = hexpub:...`: expected public key bytes.
- `CtrlOut = hexpriv:...`: expected private key bytes.

Observed scope in this partial view:
- Vectors around **35 through 69**.
- The chunk starts mid-hex (continuation from prior vector) and ends mid-structure, confirming it is not a full-file boundary.

### Dependencies
- Parsed by OpenSSL’s EVP test recipe/data runner (the `evp_test` style format).
- Depends on ML-KEM-768 keygen implementation and key serialization layout in the active provider.
- Depends on FIPS/provider version behavior (`>=3.5.0`) matching these KAT outputs.

### Integration role
- Acts as a regression lock for:
  - deterministic keygen output from a provided seed,
  - exact public/private key encodings,
  - provider/FIPS conformance for ML-KEM-768 in EVP_PKEY.
- Any implementation drift in derivation or encoding should fail these vectors immediately.

### Risks / maintenance concerns
- Very high-volume hex payload: easy to introduce copy/paste or truncation mistakes.
- Chunk/file edits are fragile because one wrong nibble breaks test determinism.
- Version gate coupling: provider/FIPS output changes may require coordinated vector refresh.
- Because this is partial chunk data, local review must avoid assuming global counts or file-end validity.

### Study notes
- `hexpriv` values visibly include long structured payloads; in several vectors, the `hexpub` sequence appears embedded within private-key material, consistent with composite ML-KEM private-key encoding expectations.
- For debugging failures, compare in order:
  1. `hexseed` consumed by control path,
  2. `hexpub` exact match,
  3. `hexpriv` exact match (including embedded subfields/order).

### Chunk 3: `chunk-416c2fa3f379-00003-of-00003`

## CHUNK Notes: `evppkey_ml_kem_768_keygen.txt` (bytes `524288-752922`)

### Purpose
- This chunk is a deterministic **ML-KEM-768 key generation** vector set for OpenSSL EVP data tests.
- It captures late-file official vectors (`#70` through `#99`) used to verify that given seed/control input produces exact expected public/private key outputs.

### Important symbols / configuration
- `FIPSversion = >=3.5.0`
  - Gates execution to builds/providers that expose this capability at or above that version.
- `KeyGen = ML-KEM-768`
  - Selects the algorithm under test.
- `Ctrl = hexseed:<...>`
  - Injects deterministic seed/control bytes for keygen.
- `CtrlOut = hexpub:<...>`
  - Expected public key bytes.
- `CtrlOut = hexpriv:<...>`
  - Expected private key bytes.
- Comment headers (`# Official test vector N, seed: "..."`) map each case to a known official vector identity.

### Dependencies / integration role
- Consumed by OpenSSL EVP test recipe flow (`30-test_evp_data`) via the EVP data parser.
- Depends on:
  - ML-KEM-768 implementation being available in the active provider set.
  - EVP test command handling for `KeyGen`, `Ctrl`, and `CtrlOut`.
- Acts as a **conformance + regression oracle**: if key encoding, deterministic expansion, or provider behavior changes, these vectors fail immediately.

### Risks / fragility
- Extremely long hex literals are highly error-prone for manual edits (single-byte typo invalidates a case).
- Parser is format-sensitive (`CtrlOut` ordering, line integrity, hex validity).
- `FIPSversion` gating can hide failures on older/non-matching environments by skipping tests.
- If internal/private-key serialization format changes (even with same cryptographic content), these tests can fail due to byte-for-byte matching.

### Study notes
- This slice is dominated by repeated vector blocks and appears to be the tail section of the file.
- Pattern is consistent across vectors: `FIPSversion` -> `KeyGen` -> `Ctrl` -> `CtrlOut hexpub` -> `CtrlOut hexpriv`.
- Useful follow-up when auditing failures: compare parser/driver behavior for `Ctrl` handling first, then inspect key serialization expectations (`hexpriv`) since those blobs are the largest mismatch surface.
