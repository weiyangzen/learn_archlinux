# Research: sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_1024_decap.txt

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_1024_decap.txt`
Chunk count: 11

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_1024_decap.txt/chunk-05a95b74deae-00001-of-00011_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_1024_decap.txt/chunk-05a95b74deae-00002-of-00011_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_1024_decap.txt/chunk-05a95b74deae-00003-of-00011_research.md` |
| 4 | 786432-1048576 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_1024_decap.txt/chunk-05a95b74deae-00004-of-00011_research.md` |
| 5 | 1048576-1310720 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_1024_decap.txt/chunk-05a95b74deae-00005-of-00011_research.md` |
| 6 | 1310720-1572864 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_1024_decap.txt/chunk-05a95b74deae-00006-of-00011_research.md` |
| 7 | 1572864-1835008 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_1024_decap.txt/chunk-05a95b74deae-00007-of-00011_research.md` |
| 8 | 1835008-2097152 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_1024_decap.txt/chunk-05a95b74deae-00008-of-00011_research.md` |
| 9 | 2097152-2359296 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_1024_decap.txt/chunk-05a95b74deae-00009-of-00011_research.md` |
| 10 | 2359296-2621440 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_1024_decap.txt/chunk-05a95b74deae-00010-of-00011_research.md` |
| 11 | 2621440-2870852 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_1024_decap.txt/chunk-05a95b74deae-00011-of-00011_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-05a95b74deae-00001-of-00011`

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

### Chunk 2: `chunk-05a95b74deae-00002-of-00011`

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

### Chunk 3: `chunk-05a95b74deae-00003-of-00011`

## File: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_1024_decap.txt` (chunk `524288-786432`)

### Purpose
This chunk is a **data-driven KAT block** for ML-KEM-1024 decapsulation in OpenSSL EVP tests.  
It provides many “official test vector” cases (visible here: vectors ~54–80), each mapping:
- private key material
- decapsulation input (ciphertext)
- expected decapsulation output (shared secret)

### Important symbols/configuration
- `# Official test vector N, seed: "..."`  
  Per-case identifier and deterministic seed reference.
- `FIPSversion = >=3.5.0`  
  Gating condition: vectors are intended for FIPS-capable versions at/after 3.5.0.
- `Kem = ML-KEM-1024`  
  Algorithm/parameter set under test.
- `EncodedPrivateKey = ...`  
  Long serialized private key blob used by the test harness.
- `Input = ...`  
  Decapsulation input (ciphertext bytes, hex).
- `Output = ...`  
  Expected shared secret (32-byte hex output).
- The leading unlabeled hex + `Output = ...` at chunk start appears to be a continuation from a prior vector due to chunk boundary.

### Dependencies
- OpenSSL EVP test parser/runner for recipe `30-test_evp_data`.
- EVP_PKEY ML-KEM implementation (specifically decapsulation path for ML-KEM-1024).
- FIPS/version gating logic in the test framework.

### Integration role
This file is a **ground-truth corpus** used by OpenSSL’s regression/validation flow.  
During test execution, each stanza is parsed and fed into EVP decapsulation; the produced secret must match `Output`.

### Risks / maintenance concerns
- Very large hex payloads are fragile: a single character change silently invalidates a vector.
- Chunk boundary makes stanza continuity easy to break when editing.
- Line-wrap/whitespace/tooling normalization can corrupt values.
- Version gate drift (`FIPSversion`) can cause unexpected skips/failures if framework semantics change.

### Study notes
- Structure strongly indicates NIST-style KAT usage for post-quantum KEM decapsulation.
- `Output` length is consistently 32 bytes (hex length 64), matching shared-secret expectations.
- Seeds are comments only in this format; the executable test values are the provided hex blobs.

### Chunk 4: `chunk-05a95b74deae-00004-of-00011`

## `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_1024_decap.txt` (chunk `00004/00011`)

- **Purpose**
  - This chunk is test data for **ML-KEM-1024 decapsulation** in OpenSSL EVP data tests.
  - It contains many deterministic vectors (`Official test vector 81` through at least `99`) plus negative cases.

- **Important symbols / configuration**
  - Repeating fields per case:
    - `FIPSversion = >=3.5.0`
    - `Kem = ML-KEM-1024`
    - `EncodedPrivateKey = ...` (long hex)
    - `Input = ...` (long hex; decapsulation input ciphertext, inferred)
    - `Output = ...` (32-byte hex shared secret, inferred)
  - Negative-path cases:
    - Comment: `# Private key not reduced`
    - `Result = TEST_PARSE_PRIVATE_KEY_ERROR`
    - `Output =` empty
  - This chunk begins in the middle of prior data, so one record is partially truncated at the start.

- **Dependencies / integration role**
  - Designed for OpenSSL’s EVP test harness (the `30-test_evp_data` recipe family).
  - Validates both:
    - successful KEM decapsulation against official vectors
    - parser/validation rejection of malformed private keys
  - Gated by FIPS/provider behavior for versions `>=3.5.0`.

- **Risks / fragility**
  - Extremely large hex blobs are copy/edit fragile; a single nibble error changes outcomes.
  - Format appears line-oriented and strict; whitespace/newline mistakes can break parsing.
  - Chunk-local view cannot confirm surrounding metadata, test section headers, or total case count.

- **Study notes**
  - Positive vectors use exact expected shared-secret outputs (fixed-length hex outputs).
  - Negative vectors focus on key-encoding validity, not decapsulation math correctness.
  - Good follow-up is cross-checking parser semantics for `TEST_PARSE_PRIVATE_KEY_ERROR` in the EVP test engine and ML-KEM key decode path.

### Chunk 5: `chunk-05a95b74deae-00005-of-00011`

## `evppkey_ml_kem_1024_decap.txt` (chunk `00005/00011`) — research notes

### Purpose
This chunk is a **negative-test vector region** for ML‑KEM‑1024 private-key handling in OpenSSL EVP data tests.  
Nearly every visible case is marked `# Private key not reduced` and expects:

- `Result = TEST_PARSE_PRIVATE_KEY_ERROR`
- `Output =` (empty)

So this part is validating that malformed/non-canonical private keys are rejected at parse/import time.

### Important symbols / configuration in chunk
- `FIPSversion = >=3.5.0`
- `Kem = ML-KEM-1024`
- `EncodedPrivateKey = <very large hex blob>`
- `Input = <very large hex blob>`
- `Result = TEST_PARSE_PRIVATE_KEY_ERROR`
- `Output =`

Observed pattern: repeated test blocks with different `EncodedPrivateKey`/`Input` pairs but same expected failure outcome.

### Dependencies
- OpenSSL EVP test-data parser/runner (the recipe framework under `test/recipes/30-test_evp_data`).
- ML‑KEM‑1024 KEM implementation and key decoder/import logic.
- FIPS-provider/version gating (`>=3.5.0`) to decide whether these vectors execute.

### Integration role
This chunk feeds the `30-test_evp_data` recipe as a compliance/safety guardrail:  
it ensures decapsulation/key loading paths do **not** accept non-reduced private key encodings for ML‑KEM‑1024, especially in FIPS-qualified paths.

### Risks / review flags
- This chunk is data-heavy and repetitive; manual review is error-prone.
- Since expected result is a generic parse error, tests may miss finer-grained failure-mode regressions (wrong reject reason but still rejected).
- Strict formatting is critical (`key = value`, blank `Output`); parser fragility could cause false failures.
- Because this is a mid-file chunk, first/last records may be cut; continuity should be checked in full file.

### Study notes
- Treat this as a **schema-driven test corpus** rather than algorithm code.
- To understand semantics, inspect the EVP test harness handling of `TEST_PARSE_PRIVATE_KEY_ERROR`.
- Cross-check other chunks/files for corresponding **positive** ML‑KEM‑1024 parse/decap cases to verify coverage balance (accept valid, reject invalid).

### Chunk 6: `chunk-05a95b74deae-00006-of-00011`

### CHUNK Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_1024_decap.txt` (chunk-05a95b74deae-00006-of-00011)

- **Purpose**
  - This chunk is a dense set of **negative test vectors** for ML-KEM-1024 private-key parsing in EVP KEM decapsulation tests.
  - Every visible case is tagged `# Private key not reduced`, indicating malformed/non-canonical private key material should be rejected.

- **Important symbols / configuration**
  - `FIPSversion = >=3.5.0`: test cases are conditional on FIPS provider/runtime version.
  - `Kem = ML-KEM-1024`: algorithm under test.
  - `EncodedPrivateKey = <hex...>`: large malformed key payload.
  - `Input = <hex...>`: ciphertext/input blob paired with key.
  - `Result = TEST_PARSE_PRIVATE_KEY_ERROR`: expected parser failure.
  - `Output =` (empty): no decapsulation output expected on parse failure.

- **Dependencies**
  - Relies on OpenSSL EVP test-vector harness format (`key = value` records + expected `Result` token matching).
  - Depends on ML-KEM-1024 implementation and FIPS-gated behavior being available in the test environment.

- **Integration role**
  - Guards parser validation paths before decapsulation logic; ensures invalid key encodings are rejected deterministically.
  - Contributes to FIPS-facing compliance/regression coverage for ML-KEM private-key canonicality checks.

- **Risks / maintenance concerns**
  - Very large inline hex vectors are hard to review and easy to corrupt via truncation/formatting errors.
  - Version gate (`>=3.5.0`) can silently skip these checks on older environments, reducing effective coverage.
  - Homogeneous expected result (`TEST_PARSE_PRIVATE_KEY_ERROR`) may mask overly broad error handling if not paired with finer-grained diagnostics elsewhere.

- **Study notes**
  - The visible pattern suggests bulk corpus/fuzz-derived invalid-key cases rather than hand-authored vectors.
  - Useful follow-up is checking adjacent chunks/files for complementary **positive** decapsulation vectors and other error classes to verify balanced coverage.

### Chunk 7: `chunk-05a95b74deae-00007-of-00011`

## Chunk Notes: `evppkey_ml_kem_1024_decap.txt` (chunk-05a95b74deae-00007-of-00011)

**Source file:** [sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_1024_decap.txt](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_1024_decap.txt)

### Purpose
This chunk is a **data-driven negative test corpus** for ML-KEM-1024 key handling in OpenSSL EVP tests, focused on malformed private keys.

### Important symbols / configuration seen
- `# Private key not reduced`
- `FIPSversion = >=3.5.0`
- `Kem = ML-KEM-1024`
- `EncodedPrivateKey = <very long hex>`
- `Input = <hex>`
- `Result = TEST_PARSE_PRIVATE_KEY_ERROR`
- `Output =` (empty)

The repeated expectation is parse-time failure for invalid private key encoding.

### Dependencies
- OpenSSL `evp_test` recipe parser format (`key = value` records).
- ML-KEM-1024 support in provider-side EVP/KEM implementation.
- FIPS provider/version gating via `FIPSversion = >=3.5.0`.
- Test harness semantics for `TEST_PARSE_PRIVATE_KEY_ERROR`.

### Integration role
This file feeds `30-test_evp_data` and validates that EVP/FIPS logic rejects non-reduced ML-KEM private keys before successful decapsulation flow.

### Risks / fragility
- Large opaque hex vectors are hard to audit manually.
- If parser/provider error classification changes, expected `TEST_PARSE_PRIVATE_KEY_ERROR` may become brittle.
- Version gate (`>=3.5.0`) can silently skip or alter coverage across environments.
- Empty `Output` assertions depend on stable failure-reporting behavior.

### Study notes
- This chunk is almost entirely structured test vectors, not executable logic.
- Repetition indicates broad fuzz-style coverage of the same failure class (“private key not reduced”).
- When modifying, preserve exact field names/order and FIPS gating to avoid unintended test parser behavior.

### Chunk 8: `chunk-05a95b74deae-00008-of-00011`

## Chunk Notes — `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_1024_decap.txt` (chunk-05a95b74deae-00008-of-00011)

### Purpose
This chunk is a **negative-test vector block** for ML-KEM-1024 decapsulation/key parsing in OpenSSL EVP tests, focused on rejecting malformed private keys and malformed ciphertexts.

### Important Symbols / Configuration
- `FIPSversion = >=3.5.0`  
  - Gates these vectors to newer FIPS/provider behavior.
- `Kem = ML-KEM-1024`  
  - Fixes algorithm under test.
- `EncodedPrivateKey = <hex>`  
  - Serialized private key input (many intentionally invalid forms).
- `Input = <hex>`  
  - Decapsulation input ciphertext (some intentionally short/invalid).
- `Result = TEST_PARSE_PRIVATE_KEY_ERROR | TEST_DECAPSULATE_ERROR`  
  - Expected failure class.
- `Output =` (empty)  
  - Confirms failure path produces no successful derived output.

### Scenario Types Seen in This Chunk
- `# Private key not reduced`
- `# Private key too short`
- `# Private key too long`
- `# Ciphertext too short`

### Dependencies
- OpenSSL `evp_test` recipe parser/executor (`30-test_evp_data` flow).
- EVP KEM implementation for `ML-KEM-1024`.
- FIPS/provider version gating logic (`>=3.5.0`) for expected behavior.

### Integration Role
This data drives regression coverage for strict input validation:
- Ensures malformed ML-KEM private keys fail at parse time.
- Ensures malformed ciphertext lengths fail decapsulation.
- Verifies correct **error category mapping** (`parse` vs `decapsulate`), not just generic failure.

### Risks / Maintenance Concerns
- Very large hex vectors are hard to review manually and easy to corrupt with formatting edits.
- Tight coupling to exact failure class can become brittle if internal validation staging changes.
- FIPS version gates may hide behavior drift across provider versions if not mirrored with non-FIPS/other-version coverage.

### Study Notes
- Error semantics are split deliberately:
  - Key format defects → `TEST_PARSE_PRIVATE_KEY_ERROR`
  - Ciphertext shape defects with parseable key → `TEST_DECAPSULATE_ERROR`
- The repeated structure suggests this file functions as a curated corpus for parser/decap boundary validation rather than cryptographic correctness vectors.

### Chunk 9: `chunk-05a95b74deae-00009-of-00011`

### `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_1024_decap.txt` (chunk-05a95b74deae-00009-of-00011)

- **Purpose:** Data-driven EVP test vectors for **ML-KEM-1024 decapsulation**, focused in this chunk on malformed/edge-case decap inputs and expected failure or fallback-secret behavior.
- **Key fields and controls observed:**  
  `FIPSversion = >=3.5.0`, `Kem = ML-KEM-1024`, `EncodedPrivateKey`, `Input`, `Output`, `Result`.  
  Error/result tags include `TEST_PARSE_PRIVATE_KEY_ERROR` and `TEST_DECAPSULATE_ERROR`.  
  Case labels include `# Private key too long`, `# Ciphertext too long`, `# Zero secret and error`, `# Zero error`, `# Zero secret`, `# Random ciphertext`.
- **Dependencies/integration role:**  
  This file is consumed by OpenSSL’s EVP recipe test harness (`30-test_evp_data`). It exercises parser + decapsulation behavior for ML-KEM-1024 under FIPS-version-gated expectations.
- **Behavioral coverage in this chunk:**  
  Many vectors verify rejection of oversized private keys/ciphertexts. Later vectors provide concrete 32-byte outputs for invalid/edge ciphertext scenarios, indicating deterministic expected decap outputs (in addition to explicit error-tagged cases).
- **Risks:**  
  Very long single-line hex records are fragile to accidental edits. Formatting is parser-sensitive (`Result`/`Output` presence, blank lines). Since this chunk is a byte-slice view, some records are boundary-truncated in the excerpt and must be validated in full-file context.
- **Study notes:**  
  This segment is heavily negative-testing oriented and appears aimed at robustness/security invariants (input-length validation and invalid-ciphertext handling). The all-zero-key style vectors are notable edge probes.

### Chunk 10: `chunk-05a95b74deae-00010-of-00011`

### CHUNK Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_1024_decap.txt` (chunk `00010/00011`)

**Purpose**
- This chunk is a large set of ML-KEM-1024 decapsulation test vectors for OpenSSL EVP data tests.
- It focuses on adversarial/edge inputs, not just normal KAT flow.

**Important symbols / configuration in chunk**
- `FIPSversion = >=3.5.0`: gate test execution to newer FIPS-capable versions.
- `Kem = ML-KEM-1024`: algorithm/parameter set under test.
- `EncodedPrivateKey = <hex>`: serialized private key input per case.
- `Input = <hex>`: decapsulation input ciphertext (including malformed/crafted cases).
- `Output = <hex>`: expected derived shared secret (32-byte/64-hex form throughout visible cases).
- Scenario markers via comments:
  - `# Bit flipped ciphertext`
  - `# message all 0xff`
  - `# ciphertext secret and error zero`
  - `# Rho leads to frequent rejection on matrix expansion`
  - `# Rho leads to matrix containing zeroes`

**Dependencies**
- Depends on OpenSSL EVP test-data parser and KEM decapsulation test driver in `30-test_evp_data`.
- Depends on ML-KEM-1024 implementation and key decode/encapsulation internals.
- Depends on FIPS-version conditional handling in the test harness.

**Integration role**
- Provides regression coverage for robustness and CCA-style failure-path behavior in ML-KEM decapsulation.
- Ensures deterministic expected shared-secret output for malformed/crafted ciphertext classes.
- Acts as conformance/stability data for post-quantum KEM handling in EVP-layer tests.

**Risks / maintenance concerns**
- Very large inline hex blobs are fragile (copy/paste/transcription/line-wrap mistakes are hard to detect).
- Version gate (`>=3.5.0`) can silently reduce coverage on older CI/runtime environments.
- This partial chunk does not show outer operation headers, so semantics rely on surrounding file context.

**Study notes**
- The repeated key/value pattern indicates independent vector cases.
- Output size appears consistently fixed while input classes vary, which is consistent with decapsulation KAT behavior under error/corruption tests.
- For full interpretation, check adjacent chunks for the exact EVP operation stanza that consumes these vectors.

### Chunk 11: `chunk-05a95b74deae-00011-of-00011`

## `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_1024_decap.txt` (chunk `11/11`)

### Purpose
This chunk is the tail of an EVP data-driven decapsulation test vector file for `ML-KEM-1024`. It provides many negative/edge-case KAT-style records to verify decapsulation behavior in FIPS-gated builds.

### Important symbols / configuration
- `FIPSversion = >=3.5.0`: gates these vectors to newer FIPS-capable behavior.
- `Kem = ML-KEM-1024`: selects algorithm under test.
- `EncodedPrivateKey = <hex>`: serialized private key input for decapsulation.
- `Input = <hex>`: decapsulation input (ciphertext-like blob).
- `Output = <hex>`: expected shared secret (32-byte value, 64 hex chars).
- Inline comments classify edge classes, especially:
  - `Rho leads to matrix containing zeroes`
  - `Rho leads to non invertable matrix`
  - `Rho leads to a matrix with unusually large entries`

### Dependencies
- Parsed by OpenSSL EVP test infrastructure (the EVP data recipe runner/parser).
- Depends on ML-KEM-1024 decapsulation implementation and its FIPS/provider path.
- Depends on strict parser formatting (`Key = Value`, hex continuity, record boundaries).

### Integration role
This file is part of regression/security validation for PQC KEM decapsulation. The vectors stress pathological internal polynomial/matrix-generation conditions (`rho`-driven) and assert deterministic expected outputs, helping catch correctness and provider-regression bugs.

### Risks / maintenance concerns
- Very large opaque hex blobs are easy to corrupt with minor edits.
- Chunk starts/ends mid-stream in places, so record-boundary mistakes are hard to spot in review.
- If parser rules or ML-KEM encoding formats change, failures may be noisy and difficult to triage.
- Duplicate-looking key blocks with different `Input`/`Output` pairs can hide accidental copy/paste errors.

### Study notes
- This final chunk is heavily edge-case focused rather than “happy path”.
- Output size consistency (64 hex chars) is a useful quick integrity check.
- Comments suggest this set validates robustness under mathematically degenerate/near-degenerate matrix states, not just standard decapsulation flow.
