# Research: sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_encap_decap.txt

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_encap_decap.txt`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_encap_decap.txt/chunk-e821ea4e3681-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_encap_decap.txt/chunk-e821ea4e3681-00002-of-00003_research.md` |
| 3 | 524288-599550 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_encap_decap.txt/chunk-e821ea4e3681-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-e821ea4e3681-00001-of-00003`

## Chunk Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_encap_decap.txt` (bytes 0–262144)

### Purpose
- Data file of ACVP-derived known-answer tests for ML-KEM EVP encapsulation/decapsulation.
- Validates deterministic outputs (`Ciphertext`, shared secret `Output`) from fixed `Entropy` + `EncodedPublicKey` inputs.

### Important Symbols / Configuration
- `Title = ML-KEM encapDecap ACVP Tests`
- Per-test fields seen in this chunk:
  - `FIPSversion` (e.g., `>=3.5.0`, `>=3.6.0`)
  - `Kem` (`ML-KEM-512`, `ML-KEM-768`, later `ML-KEM-1024`)
  - `Entropy`
  - `EncodedPublicKey`
  - `Ciphertext`
  - `Output`
  - `Security-Category` (present on some `>=3.6.0` entries)
- `# tcId = N` comments identify vector IDs.
- Header states vectors were generated from NIST ACVP server projection (`internalProjection.json`, version 42).

### Dependencies
- Depends on OpenSSL’s EVP KEM test-data parser for `30-test_evp_data` recipe files.
- Depends on ML-KEM algorithm implementations in the loaded provider(s), including FIPS-version-aware behavior.
- Data is hex-encoded; parser must correctly decode long uppercase hex strings without delimiters.

### Integration Role
- Acts as conformance/regression input for OpenSSL test recipes under `test/recipes`.
- `FIPSversion` gates allow one file to carry behavior/metadata differences across OpenSSL/FIPS eras (notably `>=3.6.0` entries adding `Security-Category`).
- Duplicate `tcId` values across different `FIPSversion` blocks indicate version-conditional expectations, not necessarily duplicate tests.

### Risks / Fragility
- Very large static vectors: high risk of silent copy/truncation mistakes.
- Version-gated duplicates can be misread if test selection logic is wrong or ordering assumptions change.
- Mixed presence of `Security-Category` may break strict parsers if field handling is not optional/per-version.
- Because this is chunk 1/3, full file-level consistency (final coverage/counts/trailing vectors) is not yet verifiable.

### Study Notes
- Useful to verify expected parameter-size relationships by KEM variant (`512/768/1024`) against observed key/ciphertext lengths.
- Check how recipe harness treats `tcId` collisions across `FIPSversion` gates.
- Confirm whether `Security-Category` is enforced only for newer gated vectors or ignored for older ones.

### Chunk 2: `chunk-e821ea4e3681-00002-of-00003`

## Chunk Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_encap_decap.txt` (chunk 2/3)

### Purpose (from this chunk)
This chunk is a **KAT-heavy EVP test vector block** for ML-KEM encapsulation/decapsulation in OpenSSL tests, gated for `FIPSversion >=3.5.0`.  
It appears to validate deterministic behavior across parameter sets (`ML-KEM-1024`, later `ML-KEM-512`, `ML-KEM-768`).

### Important symbols / data fields
- `tcId`: test case identifier.
- `FIPSversion`: version gate (here consistently `>=3.5.0`).
- `Kem`: algorithm variant (`ML-KEM-512/768/1024`).
- Encapsulation-style records:
  - `Entropy`
  - `EncodedPublicKey`
  - `Ciphertext`
  - `Output` (shared secret result)
- Decapsulation-style records:
  - `EncodedPrivateKey`
  - `Input` (ciphertext)
  - `Output` (derived shared secret)
- Scenario labels visible in this chunk:
  - `# valid decapsulation`
  - `# modified ciphertext`

### Dependencies
- OpenSSL EVP test recipe parser and runner (`evp_test`-style key/value record processing).
- ML-KEM implementation in providers/FIPS module (for KEM op correctness).
- FIPS capability/version gating logic.

### Integration role
This file chunk functions as a **regression corpus**: fixed vectors ensure byte-for-byte stability for KEM outputs across provider/FIPS paths.  
The `modified ciphertext` cases likely test failure-path behavior (e.g., deterministic fallback/shared-secret handling) rather than parse or hard failure.

### Risks / maintenance concerns
- Very large hex payloads are error-prone (silent copy/paste corruption risk).
- Hard to audit manually; semantic intent is mostly implicit in field names.
- Parser strictness means minor formatting drift can break many cases.
- If algorithm/domain-separation details change, many vectors invalidate at once.

### Study notes
- Treat this as **data-driven conformance**, not algorithm explanation.
- For deeper understanding, correlate with:
  - the EVP test recipe that consumes this file,
  - ML-KEM provider implementation,
  - decapsulation failure-handling rules in FIPS/OpenSSL KEM logic.
- In this chunk, the transition from 1024-only vectors to 512/768 decapsulation blocks is a key structural marker.

### Chunk 3: `chunk-e821ea4e3681-00003-of-00003`

## `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_encap_decap.txt` (chunk `...00003-of-00003`)

### Purpose
This chunk is part of OpenSSL EVP KEM known-answer test data for ML-KEM decapsulation. It defines multiple test cases (`tcId = 99` through `105`) with fixed inputs and expected outputs.

### Important symbols / configuration seen in chunk
- `tcId`: per-vector identifier.
- `FIPSversion = >=3.5.0`: version gate for running these vectors.
- `Kem = ML-KEM-1024`: algorithm/parameter set under test.
- `EncodedPrivateKey`: very large hex-encoded private key blob (reused across many shown cases).
- `Input`: ciphertext hex for decapsulation.
- `Output`: expected 32-byte shared secret hex.
- Comments:
  - `# valid decapsulation`
  - `# modified ciphertext`

Notable pattern: both valid and tampered ciphertext cases are included, each with deterministic expected outputs.

### Dependencies
- Consumed by OpenSSL’s EVP data-driven test harness for `30-test_evp_data`.
- Depends on ML-KEM-1024 decapsulation support in the relevant provider path and FIPS gating logic.
- Depends on parser correctness for this text format (`key = value`, comments, large multiline records).

### Integration role
This file acts as a regression/KAT corpus for KEM decapsulation behavior, especially:
- Correct secret recovery for valid ciphertext.
- Stable expected behavior for altered ciphertext (important for robustness and compliance behavior checks).

### Risks / maintenance concerns
- Very large hex payloads are fragile to manual edits (single-byte corruption is hard to detect by inspection).
- Chunk starts mid-hex record, showing how easy it is to lose structural context in split views.
- Reuse of one `EncodedPrivateKey` across many vectors may limit key-diversity coverage.
- “Modified ciphertext” expected outputs lock in specific decapsulation-failure handling behavior; implementation changes can cause broad test churn.

### Study notes
- This appears to be the tail section of a much larger vector file.
- The `Output` values are fixed-length (64 hex chars), consistent with 32-byte ML-KEM shared secrets.
- For deeper analysis, cross-check parser/runner code that maps this file into EVP test operations and verifies gating on `FIPSversion`.
