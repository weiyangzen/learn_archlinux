# Research: sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_768_decap.txt

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_768_decap.txt`
Chunk count: 9

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_768_decap.txt/chunk-9c1364838a28-00001-of-00009_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_768_decap.txt/chunk-9c1364838a28-00002-of-00009_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_768_decap.txt/chunk-9c1364838a28-00003-of-00009_research.md` |
| 4 | 786432-1048576 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_768_decap.txt/chunk-9c1364838a28-00004-of-00009_research.md` |
| 5 | 1048576-1310720 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_768_decap.txt/chunk-9c1364838a28-00005-of-00009_research.md` |
| 6 | 1310720-1572864 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_768_decap.txt/chunk-9c1364838a28-00006-of-00009_research.md` |
| 7 | 1572864-1835008 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_768_decap.txt/chunk-9c1364838a28-00007-of-00009_research.md` |
| 8 | 1835008-2097152 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_768_decap.txt/chunk-9c1364838a28-00008-of-00009_research.md` |
| 9 | 2097152-2137921 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_768_decap.txt/chunk-9c1364838a28-00009-of-00009_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-9c1364838a28-00001-of-00009`

### Chunk Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_768_decap.txt` (partial)

**Purpose**
- EVP test-vector file for **ML-KEM-768 decapsulation** KATs.
- Validates OpenSSL decapsulation behavior against externally sourced known-answer data (BoringSSL vectors).

**Important symbols / configuration**
- `Title = BoringSSL ML-KEM-768 Decapsulation KATs`
- Repeated per-vector fields:
  - `FIPSversion = >=3.5.0`
  - `Kem = ML-KEM-768`
  - `EncodedPrivateKey = <hex>`
  - `Input = <hex>`
  - `Output = <hex>`
- `Output` values are 64 hex chars (32-byte shared secret) across shown vectors.
- File header references source dataset URL and Apache 2.0 licensing notice.

**Dependencies**
- OpenSSL EVP test recipe/parser for `evp_test`-style data files.
- ML-KEM-768 implementation in provider(s) used by test execution.
- FIPS/provider version behavior, gated by `FIPSversion >= 3.5.0`.

**Integration role**
- Used in OpenSSL test suite (`30-test_evp_data`) to regression-check EVP_PKEY decapsulation correctness.
- Bridges interoperability/consistency with BoringSSL vector corpus.

**Risks / fragility**
- Extremely large inline hex blobs are easy to corrupt during edits (single-byte errors break vectors).
- Parser is strict about field names/order and hex validity.
- Version gate may silently skip vectors on older FIPS builds, reducing coverage.
- External-source drift risk if upstream vector set changes and this file is not refreshed.
- This chunk is partial and ends mid-vector (`Official test vector 36`), so local completeness cannot be inferred from this excerpt alone.

**Study notes**
- Treat as data-only test artifact; behavior is defined by harness/parser, not this file’s logic.
- For debugging failures, first verify exact hex integrity and per-vector boundaries.
- Cross-check against referenced BoringSSL source when investigating mismatches.

### Chunk 2: `chunk-9c1364838a28-00002-of-00009`

### Chunk Research Notes — `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_768_decap.txt` (chunk `00002/00009`)

**Purpose**
- This chunk is test-vector data for **ML-KEM-768 decapsulation** in OpenSSL EVP PKEY tests.
- It provides known-answer cases to verify that decapsulation returns the expected shared secret.

**Observed structure / important fields**
- Repeating blocks labeled like `# Official test vector <N>, seed: "<hex>"`.
- Per block fields:
  - `FIPSversion = >=3.5.0` (version gate)
  - `Kem = ML-KEM-768` (algorithm selector)
  - `EncodedPrivateKey = <very long hex>`
  - `Input = <hex>` (ciphertext/KEM input to decap)
  - `Output = <hex>` (expected decapsulated shared secret, 32-byte hex)
- This chunk spans vectors roughly **37 through 72** (starts mid-data from prior block and ends mid-vector 72 block).

**Dependencies / consumers**
- Consumed by OpenSSL’s EVP data-driven test framework for recipe `30-test_evp_data`.
- Depends on:
  - ML-KEM-768 EVP/PKEY decapsulation implementation
  - Parser for EVP test-data key/value format
  - FIPS/version filtering logic via `FIPSversion`

**Integration role**
- Acts as a regression/compatibility corpus for ML-KEM decap behavior.
- Validates correctness across many deterministic seeds and encoded keys, likely guarding against subtle decode/decap regressions.

**Risks / maintenance concerns**
- Extremely large inline hex blobs are fragile (copy/paste/wrap corruption risk).
- Chunk/file boundaries can split vectors (as seen here), making manual review difficult.
- If parser assumptions change (line length, whitespace, continuation), these vectors may fail non-cryptographically.
- Version gating (`>=3.5.0`) can mask failures on older build/test environments.

**Study notes**
- This file is data-heavy; best reviewed with tooling that:
  - Verifies each block has all required keys
  - Validates hex lengths per field
  - Confirms every `Input`/`Output` pair is present
- For deeper understanding, correlate this data file with the corresponding EVP test driver in `30-test_evp_data` to see exact field-to-operation mapping.

### Chunk 3: `chunk-9c1364838a28-00003-of-00009`

## `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_768_decap.txt` (chunk `00003/00009`)

**Purpose**
- This chunk is KEM decapsulation test data for `ML-KEM-768` in OpenSSL’s EVP data-driven tests.
- It supplies deterministic vectors (`EncodedPrivateKey`, `Input`, expected `Output`) and expected failures for invalid private keys.

**Key symbols / configuration seen**
- `FIPSversion = >=3.5.0`: gates these vectors to FIPS-capable builds at/after 3.5.0.
- `Kem = ML-KEM-768`: algorithm under test.
- `# Official test vector N, seed: "..."`: identifies deterministic KAT cases (here roughly vectors 73–99 are visible).
- `EncodedPrivateKey = ...`: serialized private key bytes for decapsulation.
- `Input = ...`: ciphertext input to decapsulate.
- `Output = ...`: expected shared secret for successful decapsulation.
- Negative cases:
  - `# Private key not reduced`
  - `Result = TEST_PARSE_PRIVATE_KEY_ERROR`
  - `Output =` (empty), asserting parse rejection.

**Dependencies / assumptions**
- Consumed by OpenSSL’s EVP recipe/test parser (the `evp_test` data format).
- Depends on ML-KEM implementation availability and provider wiring, including FIPS condition handling.
- Assumes strict parser handling of long hex fields and exact key-validation rules.

**Integration role**
- Acts as a high-volume conformance corpus for decapsulation correctness and error handling.
- Verifies both positive KAT behavior and strict rejection of structurally invalid private keys.
- Supports regression detection across parser, provider, and algorithm changes.

**Risks / fragility**
- Extremely large hex payloads are easy to corrupt via truncation, wrapping, or copy/edit mistakes.
- Mid-file chunk starts/ends inside long blobs, so accidental boundary damage is hard to spot.
- Version gating (`>=3.5.0`) can hide failures on older CI lanes if coverage is split.
- Negative tests rely on exact error classification (`TEST_PARSE_PRIVATE_KEY_ERROR`); parser/error refactors can break expectations.

**Study notes**
- The repeated field pattern suggests this file is machine-generated from official vectors.
- This chunk is sufficient to infer dual intent: deterministic decap KATs plus private-key validity enforcement.
- For deeper tracing, map these records to the EVP test runner’s KEM decap operation and parse-error path.

### Chunk 4: `chunk-9c1364838a28-00004-of-00009`

### `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_768_decap.txt` (chunk `00004/00009`)

- **Purpose (from this chunk):** negative test vectors for ML-KEM-768 decapsulation/private-key parsing. Repeated blocks marked `# Private key not reduced` expect parser rejection.
- **Observed test schema:**  
  - `FIPSversion = >=3.5.0` (version-gated execution)  
  - `Kem = ML-KEM-768`  
  - `EncodedPrivateKey = <large hex>`  
  - `Input = <large hex>`  
  - `Result = TEST_PARSE_PRIVATE_KEY_ERROR`  
  - `Output =` (empty, because operation should fail before producing decap output)
- **Important symbols/configuration:**  
  - `TEST_PARSE_PRIVATE_KEY_ERROR` is the key oracle in this chunk.  
  - `FIPSversion` gate indicates behavior is tied to OpenSSL/FIPS 3.5.0+ handling.
- **Dependencies/integration role:** feeds OpenSSL EVP-PKEY data-driven test harness (recipe `30-test_evp_data`) and validates ML-KEM key-validation logic in provider-side parse/decode paths.
- **Chunk-specific note:** the chunk starts with an unlabeled hex run, suggesting this is mid-record at the byte boundary (partial-view artifact).
- **Risks/maintenance concerns:**  
  - Very large static vectors increase file churn and review difficulty.  
  - Tight coupling to exact error classification (`TEST_PARSE_PRIVATE_KEY_ERROR`) may fail if internals change error mapping while behavior is still safe.  
  - Empty `Output` checks only fail-fast semantics, not richer diagnostics.
- **Study notes:** this segment is dominated by repeated malformed-key cases; likely intended to harden rejection of many non-reduced private-key encodings under FIPS-gated ML-KEM-768 parsing.

### Chunk 5: `chunk-9c1364838a28-00005-of-00009`

## Chunk Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_768_decap.txt` (chunk `00005/00009`)

**Purpose**
- This chunk is a large set of **negative decapsulation test vectors** for `ML-KEM-768`.
- Every visible case targets the same failure class: `# Private key not reduced`.
- Expected behavior is parser rejection, not decapsulation success.

**Important symbols / configuration seen**
- `FIPSversion = >=3.5.0`
- `Kem = ML-KEM-768`
- `EncodedPrivateKey = <very long hex>`
- `Input = <very long hex>`
- `Result = TEST_PARSE_PRIVATE_KEY_ERROR`
- `Output =` (empty)

**What this implies**
- The test harness should fail during **private key parsing/validation** before producing a shared secret.
- The repeated `FIPSversion` gate suggests this check is tied to behavior available/enforced from OpenSSL/FIPS 3.5.0 onward.

**Dependencies / integration role**
- Data-driven input for OpenSSL EVP/KEM recipe tests (`30-test_evp_data` suite).
- Relies on the EVP test parser plus ML-KEM key decode/validation path.
- Validates that malformed non-reduced private-key encodings are rejected consistently in the provider path used by EVP decap tests.

**Risks / maintenance concerns**
- Very large hex blobs are brittle: single-character corruption can silently change test meaning.
- Highly repetitive blocks increase copy/paste error risk.
- This is a mid-file chunk; record boundaries may be split at chunk edges, so local interpretation can miss surrounding context/fields.

**Study notes**
- When reviewing failures, focus on whether rejection happens at parse-time (matching `TEST_PARSE_PRIVATE_KEY_ERROR`) rather than decapsulation-time.
- Cross-check neighboring chunks for full stanza structure and whether additional failure classes are mixed into the same file.

### Chunk 6: `chunk-9c1364838a28-00006-of-00009`

## Chunk: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_768_decap.txt` (chunk-9c1364838a28-00006-of-00009)

**Purpose**
- This chunk is a negative-test corpus for ML-KEM-768 decapsulation/private-key parsing in OpenSSL EVP test data.
- It verifies that malformed inputs are rejected with the correct failure classifications.

**Important symbols and configuration**
- Repeated control fields:
  - `FIPSversion = >=3.5.0`
  - `Kem = ML-KEM-768`
  - `EncodedPrivateKey = <hex>`
  - `Input = <hex>`
  - `Result = TEST_PARSE_PRIVATE_KEY_ERROR` or `TEST_DECAPSULATE_ERROR`
  - `Output =` (empty for expected failures)
- Scenario markers in comments:
  - `# Private key not reduced`
  - `# Private key too short`
  - `# Private key too long`
  - `# Input too short`

**Dependencies / integration role**
- Consumed by OpenSSL’s EVP data-driven test harness (`30-test_evp_data` recipes).
- Integrates as regression coverage for ML-KEM-768 error handling in FIPS-gated builds (3.5.0+ behavior path).

**Risks / fragility**
- Extremely large hex fixtures are easy to corrupt via accidental edits, wrapping, or truncation.
- Strict parser formatting is likely required; minor field/order/spacing changes can break test loading.
- Expected-error typing is specific (`PARSE_PRIVATE_KEY_ERROR` vs `DECAPSULATE_ERROR`), so behavior changes in implementation may require vector/result updates.
- Chunk starts/ends mid-stream, so local interpretation without full file can miss test-case boundaries.

**Study notes**
- Most entries in this segment intentionally produce parse failures from malformed key encodings.
- A smaller set targets decapsulation-path validation failures with short ciphertext-like `Input`.
- Empty `Output` is part of the contract for these failure cases (no derived output on error).

### Chunk 7: `chunk-9c1364838a28-00007-of-00009`

## CHUNK Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_768_decap.txt` (chunk-9c1364838a28-00007-of-00009)

- **Purpose**
  - Data-driven negative/robustness vectors for `ML-KEM-768` decapsulation in OpenSSL EVP tests, gated by `FIPSversion = >=3.5.0`.
  - This chunk focuses on malformed private keys, malformed/oversized decapsulation inputs, and adversarial ciphertext variants.

- **Important symbols/configuration**
  - `FIPSversion`: version gate for when vectors apply.
  - `Kem = ML-KEM-768`: algorithm under test.
  - `EncodedPrivateKey`: hex-encoded private key blob (often intentionally malformed here).
  - `Input`: hex ciphertext/encapsulation input for decapsulation.
  - `Result`: expected test outcome labels:
    - `TEST_PARSE_PRIVATE_KEY_ERROR` (parse-layer rejection)
    - `TEST_DECAPSULATE_ERROR` (decapsulation-layer error path)
  - `Output`: expected shared secret output (empty for parse failures; often 32-byte hex even on decapsulation error paths).
  - Scenario markers in comments include:
    - `# Private key too long`
    - `# Input too long`
    - `# Zero secret and error`
    - `# Zero error`
    - `# Zero secret`
    - `# Random Input`
    - `# Bit flipped Input`

- **Dependencies / integration role**
  - Consumed by OpenSSL’s EVP recipe test harness for KEM vectors.
  - Validates interaction across key parsing, KEM decapsulation, and error-handling behavior for ML-KEM provider implementations under FIPS-gated conditions.
  - Acts as regression protection for both strict parsing and decapsulation failure semantics.

- **Observed behavioral intent from this chunk**
  - Oversized private keys must fail parse (`TEST_PARSE_PRIVATE_KEY_ERROR`) with no output.
  - Oversized/invalid decapsulation inputs trigger `TEST_DECAPSULATE_ERROR`, but output is still defined in many cases (fixed-length secret material expected by test vectors).
  - “Random Input” and “Bit flipped Input” sections stress error robustness and deterministic expected outputs.

- **Risks / maintenance concerns**
  - Extremely large hex vectors are fragile: formatting damage or truncation can silently invalidate cases.
  - Hard to review manually; easy to miss accidental copy/edit mistakes.
  - Behavioral subtlety: some error cases still expect output, which can be misinterpreted by downstream users if not documented clearly.
  - Version gating may hide behavior drift outside the gated range.

- **Study notes**
  - Distinguish parse-time failures vs decapsulation-time failures; they intentionally differ in expected `Output`.
  - Track why specific error-path outputs are fixed (important for KEM failure-handling semantics).
  - When extending vectors, preserve comment taxonomy and output-length consistency to keep recipe diagnostics clear.

### Chunk 8: `chunk-9c1364838a28-00008-of-00009`

## CHUNK Research Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_768_decap.txt`

### Scope
This chunk is a **partial middle/late slice** of a large EVP test-vector file. It is data-only (no code), and starts mid-record (an unlabeled hex blob ending in `Output = ...`), so one test case is cut at chunk boundaries.

### Purpose
Defines decapsulation KAT/edge-case vectors for **ML-KEM-768** in OpenSSL’s EVP data-driven test suite, with strong focus on failure-path robustness and deterministic fallback behavior.

### Important symbols/configuration seen
- `FIPSversion = >=3.5.0`
- `Kem = ML-KEM-768`
- `EncodedPrivateKey = <very large hex>`
- `Input = <hex>` (ciphertext/input blob for decap)
- `Output = <64 hex chars>` (32-byte expected shared secret)
- Scenario labels in comments:
  - `message all 0xff`
  - `Input secret and error zero`
  - `Rho leads to frequent rejection on matrix expansion`
  - `Rho leads to matrix containing zeroes`
  - `Rho leads to non invertable matrix`
  - `Rho leads to a matrix with unusually large entries`

### Dependencies
- OpenSSL EVP test recipe parser/executor (`30-test_evp_data` pipeline).
- ML-KEM decapsulation implementation/provider paths (including FIPS-capable builds).
- Hex parsing and strict formatting in EVP test data loader.

### Integration role
This file supplies adversarial and corner-case vectors that validate decapsulation correctness under malformed or pathological internal conditions (especially around `rho`-driven matrix generation), helping guard both normal and implicit-rejection/fallback semantics.

### Risks / quality concerns
- Extremely large inline hex fields make accidental truncation/format drift likely.
- Chunk boundary split confirms this file is fragile to manual edits.
- Heavy `FIPSversion` gating can hide coverage on older/non-FIPS runs.
- Repeated pathological cases imply implementation risk areas: rejection-loop handling, matrix validity checks, and deterministic error-secret output behavior.

### Study notes
- `Output` length is consistently 32 bytes (64 hex chars), useful for quick sanity checks.
- Many vectors reuse long private keys with different `Input`, indicating targeted perturbation testing.
- The comment taxonomy is valuable for mapping test intent to algorithm internals; good next step is correlating each label with decapsulation branches in the ML-KEM implementation and EVP test harness expectations.

### Chunk 9: `chunk-9c1364838a28-00009-of-00009`

## Source Chunk Notes
### `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_768_decap.txt` (chunk `...00009-of-00009`)

**Purpose**
- This file is a vector-driven EVP PKEY decapsulation test input for `ML-KEM-768` (Kyber-768) in OpenSSL’s EVP test framework.
- The chunk contains repeated decapsulation cases: `EncodedPrivateKey` + `Input` ciphertext -> expected `Output` shared secret.

**Important symbols / configuration in this chunk**
- `FIPSversion = >=3.5.0`: gates these cases to FIPS provider versions at/after 3.5.0.
- `Kem = ML-KEM-768`: selects the algorithm under test.
- `EncodedPrivateKey = ...`: very large hex-encoded private key material blob (test fixture input).
- `Input = ...`: hex ciphertext passed to decapsulation.
- `Output = ...`: expected 32-byte shared secret (64 hex chars).
- Comment marker repeated: `# Rho leads to a matrix with unusually large entries` indicates edge/stress-style vectors (not random “happy path” only).

**Dependencies**
- Consumed by OpenSSL EVP test recipe tooling (`30-test_evp_data`) and parser for key/value test vectors.
- Indirectly depends on ML-KEM decapsulation implementation and FIPS/provider version gating behavior.

**Integration role**
- Acts as deterministic regression coverage for ML-KEM-768 decapsulation correctness.
- Validates behavior under unusual internal parameter conditions (large-entry matrix cases), helping catch subtle arithmetic/implementation bugs.

**Risks / review points**
- Extremely long hex payloads are brittle: single-character corruption can silently invalidate vectors.
- Chunk starts/continues inside long blobs, so manual edits are high-risk without automated validation.
- Version gating may hide failures on earlier provider paths; test coverage is explicitly constrained.

**Study notes**
- Treat file as structured records separated by comments/blank lines, not as free-form text.
- Verify parser expectations: exact key names, hex formatting, and newline boundaries are critical.
- For deeper analysis, correlate one case end-to-end in EVP test runner to confirm field semantics and length checks.
