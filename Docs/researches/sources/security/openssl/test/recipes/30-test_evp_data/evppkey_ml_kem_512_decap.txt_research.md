# Research: sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_512_decap.txt

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_512_decap.txt`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_512_decap.txt/chunk-05b8defe8071-00001-of-00002_research.md` |
| 2 | 262144-508012 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_512_decap.txt/chunk-05b8defe8071-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-05b8defe8071-00001-of-00002`

## CHUNK Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_512_decap.txt` (bytes 0–262144, partial)

### Purpose
This chunk is a **Known-Answer Test (KAT) dataset** for **ML-KEM-512 decapsulation** used by OpenSSL EVP test recipes.  
It validates that decapsulation returns exact expected shared secrets for official vectors.

### Important symbols / configuration
- `Title = ML-KEM-512 Decapsulation KATs`
- Repeated per-test fields:
  - `FIPSversion = >=3.5.0` (version gate)
  - `Kem = ML-KEM-512`
  - `EncodedPrivateKey = <hex>`
  - `Input = <hex>` (decapsulation input, ciphertext)
  - `Output = <hex>` (expected shared secret)
- Comments include vector index and seed, e.g. `# Official test vector N, seed: "..."`
  - Seed appears informational in comments, not as a parsed key/value field.

### Dependencies
- OpenSSL EVP test harness that parses `evp_data` recipe files.
- ML-KEM implementation/provider path (including FIPS-capable path for gated vectors).
- Hex parsing and deterministic compare logic in test framework.

### Integration role
- Feeds the `30-test_evp_data` suite with canonical ML-KEM-512 decapsulation vectors.
- Acts as regression and conformance coverage for PQC KEM behavior in EVP/FIPS contexts.
- Helps detect behavior drift in key decoding, ciphertext handling, or shared-secret derivation.

### Risks / maintenance concerns
- Very large static hex blobs are error-prone to edit/review manually.
- Single-character corruption would silently invalidate a vector until runtime.
- Version gating (`>=3.5.0`) can hide failures in environments below threshold.
- Partial-file review risk: this chunk likely does not include all vectors or file trailer/continuation.

### Study notes
- Treat this as **data-only test spec**, not algorithm logic.
- For understanding execution flow, pair with:
  - EVP recipe parser and test runner for `30-test_evp_data`
  - ML-KEM EVP_PKEY decapsulation implementation
  - FIPS gating logic in the EVP test framework
- Quick structural check heuristic: each vector block should have the same 5 key/value fields (`FIPSversion`, `Kem`, `EncodedPrivateKey`, `Input`, `Output`) plus optional comments.

### Chunk 2: `chunk-05b8defe8071-00002-of-00002`

## `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_512_decap.txt` (chunk-05b8defe8071-00002-of-00002)

- **Purpose**
  - This chunk is a large set of ML-KEM-512 **decapsulation known-answer test vectors** used by OpenSSL EVP data tests.
  - It validates that decapsulation from an encoded private key and input ciphertext yields an exact expected shared-secret output.

- **Observed structure / key fields**
  - Repeating stanza format:
    - `# Official test vector <n>, seed: "..."`
    - `FIPSversion = >=3.5.0`
    - `Kem = ML-KEM-512`
    - `EncodedPrivateKey = <very long hex>`
    - `Input = <hex>`
    - `Output = <32-byte hex>`
  - The chunk begins mid-hex (continuation from prior stanza), confirming this is a partial view boundary from chunking.
  - This segment contains many vectors (visible range includes vector IDs in the 50s through 90s, ending at 99).

- **Important configuration / symbols**
  - `FIPSversion = >=3.5.0` gates execution to environments with the required FIPS/provider support level.
  - `Kem = ML-KEM-512` pins the algorithm parameter set for all stanzas in this file.
  - `Output` length is consistently 32 bytes (shared secret size for these KATs).

- **Dependencies**
  - Depends on OpenSSL’s EVP test recipe parser (`key = value` KAT format used by `30-test_evp_data` tests).
  - Depends on ML-KEM decapsulation implementation and provider wiring (default/FIPS provider paths).
  - Depends on version-gating behavior honoring `FIPSversion`.

- **Integration role**
  - Acts as conformance/regression coverage for deterministic ML-KEM decapsulation behavior.
  - Helps catch breakage in key decoding, KEM dispatch, provider selection, or decapsulation math.
  - Provides broad vector diversity (many independent seeds/cases), improving confidence versus single-vector smoke tests.

- **Risks / maintenance concerns**
  - High risk of silent breakage from tiny data edits (hex typo, truncation, newline/wrapping changes).
  - Chunk/file is very large; merge conflicts and accidental partial edits are likely.
  - Version gating can reduce effective coverage if CI runtime/provider doesn’t satisfy `>=3.5.0`.
  - Because the chunk starts mid-entry, manual review/editing without full-file context is error-prone.

- **Study notes**
  - Treat this file as **authoritative static test data**, not generated runtime logic.
  - If debugging failures, first verify stanza integrity (hex length/evenness, field ordering, blank-line separation).
  - For compatibility audits, compare KEM label/version gating and output sizes across adjacent ML-KEM recipe files.
