# Research: sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_1024_encap.txt

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_1024_encap.txt`
Chunk count: 6

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_1024_encap.txt/chunk-4db6175804d5-00001-of-00006_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_1024_encap.txt/chunk-4db6175804d5-00002-of-00006_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_1024_encap.txt/chunk-4db6175804d5-00003-of-00006_research.md` |
| 4 | 786432-1048576 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_1024_encap.txt/chunk-4db6175804d5-00004-of-00006_research.md` |
| 5 | 1048576-1310720 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_1024_encap.txt/chunk-4db6175804d5-00005-of-00006_research.md` |
| 6 | 1310720-1321385 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_1024_encap.txt/chunk-4db6175804d5-00006-of-00006_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-4db6175804d5-00001-of-00006`

## CHUNK: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_1024_encap.txt` (bytes 0–262144)

### Purpose
This chunk is a **known-answer test (KAT) dataset** for **ML-KEM-1024 encapsulation** in OpenSSL EVP_PKEY tests.  
It verifies that, given fixed inputs, OpenSSL produces exact expected ciphertext and shared secret outputs.

### Important symbols / configuration
- `Title = BoringSSL ML-KEM-1024 Encapsulation KATs`
- `FIPSversion = >=3.5.0`: gate for running these vectors.
- `Kem = ML-KEM-1024`: algorithm under test.
- Per test-vector fields:
  - `Entropy`: deterministic randomness input for encapsulation.
  - `EncodedPublicKey`: peer public key bytes (hex).
  - `Ciphertext`: expected encapsulation ciphertext (hex).
  - `Output`: expected shared secret (hex, appears 32-byte/64-hex).
- Commented seed lines (`# Official test vector N, seed: ...`) are metadata from source vectors.

### Dependencies
- OpenSSL EVP test-vector parser for `evp_data` recipe files (key/value format).
- ML-KEM-1024 implementation/provider path used by EVP_PKEY KEM operations.
- FIPS/provider-version handling honoring `FIPSversion` condition.
- External provenance: copied from BoringSSL’s `mlkem1024_encap_tests.txt` (linked in header comment).

### Integration role
- Acts as regression and interoperability coverage between OpenSSL and BoringSSL vector sets.
- Confirms deterministic behavior when encapsulation RNG input is fixed (`Entropy`).
- Sits in the `30-test_evp_data` recipe corpus, likely run by OpenSSL’s generic EVP data-driven tests.

### Risks / caveats
- Large static hex blobs are error-prone to manual edits (single-byte corruption breaks vectors).
- Version gating may silently skip coverage on environments below required FIPS version.
- Parser fragility risk: strict formatting/line integrity is required.
- Metadata seed is not an executable field here; test logic depends on declared fields (`Entropy`, key, outputs).

### Study notes
- This chunk includes header plus vectors `0` through `39` (partial file view; more vectors may exist later).
- Practical check when reviewing failures:
  - validate `Kem` and provider selection first,
  - then verify entropy wiring,
  - then compare exact hex lengths/content for `EncodedPublicKey`, `Ciphertext`, `Output`.

### Chunk 2: `chunk-4db6175804d5-00002-of-00006`

### CHUNK Research Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_1024_encap.txt` (bytes `262144-524288`)

**Purpose**
- This chunk is a dense block of deterministic KEM test vectors for `ML-KEM-1024` encapsulation.
- It appears to validate that encapsulation outputs match official vectors under fixed seeds/entropy, likely for EVP-level pkey KEM tests.

**Important symbols / configuration fields**
- `# Official test vector N, seed: "..."`: case id + deterministic seed metadata.
- `FIPSversion = >=3.5.0`: version gate indicating vectors apply only when FIPS-capable behavior/version is new enough.
- `Kem = ML-KEM-1024`: algorithm selection for each case.
- `Entropy = ...`: fixed randomness input for deterministic encapsulation behavior.
- `EncodedPublicKey = ...`: public key input (large hex blob).
- `Ciphertext = ...`: expected encapsulated ciphertext output.
- `Output = ...`: expected shared secret / KEM output (32-byte hex in shown cases).

**Dependencies (inferred from path/format)**
- OpenSSL EVP test data parser used by `30-test_evp_data` recipes.
- ML-KEM implementation exposed through EVP_PKEY KEM APIs.
- FIPS/provider plumbing, since each case is version-gated with `FIPSversion`.

**Integration role**
- Acts as golden-vector coverage for ML-KEM-1024 encapsulation in regression/conformance testing.
- Provides high-volume, reproducible verification across many vector ids (here roughly vectors 40–79 in this chunk).

**Risks / maintenance concerns**
- Extremely long hex records are fragile: single-character corruption can silently invalidate a case.
- Parser or line-wrap assumptions can break if formatting changes.
- Version gates (`>=3.5.0`) can become stale as provider behavior evolves.
- This chunk ends mid-case (`Official test vector 79`), so this view is incomplete and not independently runnable as-is.

**Study notes**
- Treat each vector as an independent tuple: `(Kem, Entropy, EncodedPublicKey) -> (Ciphertext, Output)`.
- `Output` length consistency (64 hex chars) suggests fixed 32-byte shared secret outputs for these cases.
- For debugging failures, compare exact hex normalization/parsing first before algorithmic diagnosis.

### Chunk 3: `chunk-4db6175804d5-00003-of-00006`

## `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_1024_encap.txt` (chunk 3/6)

### Purpose
This chunk is a large set of **EVP KEM encapsulation test vectors** for `ML-KEM-1024`, used by OpenSSL’s EVP data-driven test harness. It validates deterministic encapsulation outputs against known-answer vectors and checks rejection behavior for malformed public keys.

### Important symbols / configuration in this chunk
- `FIPSversion = >=3.5.0`: vectors are gated to OpenSSL/FIPS configurations at or above 3.5.0.
- `Kem = ML-KEM-1024`: all vectors in this chunk target that parameter set.
- Main per-test fields:
  - `Entropy`
  - `EncodedPublicKey`
  - `Ciphertext`
  - `Output` (shared secret)
- Many entries are labeled `# Official test vector <n>, seed: "<hex>"` (here mostly ~80–99).
- Negative-path vectors at the end use:
  - `Result = TEST_PARSE_PUBLIC_KEY_ERROR`
  - empty `Ciphertext` / `Output`
  - comment `# Public key not reduced`

### Dependencies / assumptions
- Consumed by OpenSSL’s `evp_test`-style recipe framework under `test/recipes/30-test_evp_data`.
- Depends on ML-KEM support exposed through EVP KEM APIs (provider implementation + parser for encoded public key).
- Depends on exact hex parsing and deterministic DRBG/entropy injection behavior in the test harness.

### Integration role
- Serves as regression coverage for:
  - correctness of encapsulation outputs (KAT-style verification),
  - strict input validation for encoded public keys.
- Bridges algorithm implementation and provider-level EVP interfaces, not just low-level primitive code.

### Risks / maintenance concerns
- Extremely large hex payloads are fragile: one-byte corruption can invalidate vectors and be hard to spot.
- Chunk boundary shows a partial token (`.5.0`) at start, indicating this is not a standalone parse unit; context from adjacent chunks is required for full-file validation.
- Repeated negative cases with similar labels can make failure triage noisy unless test logs include vector index/offset.

### Study notes
- Positive vectors are structured and deterministic; useful for tracing exact encapsulation behavior under fixed entropy.
- Negative vectors specifically target **public key canonicality/reduction checks**, which are critical for robust parsing and side-channel-safe rejection paths.
- For deeper review, compare this with neighboring chunks to confirm full coverage pattern (positive KAT block followed by malformed-key rejection block).

### Chunk 4: `chunk-4db6175804d5-00004-of-00006`

### CHUNK: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_1024_encap.txt` (bytes 786432–1048576)

**Purpose**
- This chunk is a dense set of ML-KEM-1024 encapsulation test vectors focused on **public-key validation failures** and edge handling.
- Most cases expect `Result = TEST_PARSE_PUBLIC_KEY_ERROR`, covering malformed `EncodedPublicKey` inputs.

**Important symbols / configuration**
- `FIPSversion = >=3.5.0`: version gate; these vectors are only active for newer FIPS-capable builds.
- `Kem = ML-KEM-1024`: binds each case to the ML-KEM-1024 path.
- `Entropy = ...`: deterministic seed input for reproducible encapsulation behavior.
- `EncodedPublicKey = ...`: main mutation surface (very large corpus of malformed keys).
- `Result = TEST_PARSE_PUBLIC_KEY_ERROR`: expected parser/validator rejection.
- `Ciphertext =` and `Output =`: usually empty in failure cases; populated in special edge vectors.

**Observed case families in this chunk**
- `# Public key not reduced` (many repeated malformed vectors).
- `# Public key is too short`.
- `# Public key is too long`.
- `# Zero secret and error`: includes non-empty `Ciphertext` and `Output`, indicating a non-parse-error edge test path.
- `# Zero error`: starts in this chunk and appears to continue past chunk boundary.

**Dependencies / integration role**
- Depends on OpenSSL EVP data-driven test machinery that parses this recipe format and dispatches KEM encapsulation tests.
- Exercises ML-KEM-1024 key import/parse validation and deterministic encapsulation behavior under controlled entropy.
- Integrates as negative/edge coverage within the `30-test_evp_data` recipe suite.

**Risks / maintenance concerns**
- Very large hex payloads are error-prone to edit and hard to review manually.
- High repetition can hide accidental duplicates or malformed formatting.
- Chunk ends mid-stream for at least one case (`# Zero error`), so full case completeness cannot be confirmed from this slice alone.
- Version gating (`>=3.5.0`) can silently reduce coverage on older test environments.

**Study notes**
- Treat this file as a fuzz-like corpus embedded in deterministic recipe format.
- When debugging failures, classify by comment tag first (`not reduced` / `too short` / `too long` / `zero-*`) before inspecting hex blobs.
- Verify parser behavior and field handling (`Result`, empty/non-empty `Ciphertext` and `Output`) as separate concerns from cryptographic correctness.

### Chunk 5: `chunk-4db6175804d5-00005-of-00006`

## CHUNK Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_1024_encap.txt` (chunk `00005/00006`)

### Purpose
This chunk is a large set of deterministic **ML-KEM-1024 encapsulation test vectors** for OpenSSL EVP data-driven tests.  
It validates that encapsulation produces the expected `Ciphertext` and shared-secret `Output` from fixed inputs.

### Important fields / configuration
- `FIPSversion = >=3.5.0`: gates these vectors to newer FIPS/provider behavior.
- `Kem = ML-KEM-1024`: algorithm/parameter set under test.
- `Entropy`: deterministic randomness seed input for encapsulation.
- `EncodedPublicKey`: public key input (hex).
- `Ciphertext`: expected encapsulation ciphertext (hex).
- `Output`: expected shared secret (32-byte hex).

### What this chunk specifically covers
This segment is dominated by **adversarial/edge-case labeled vectors**, including:
- `# Zero secret`
- `# Rho leads to frequent rejection on matrix expansion`
- `# Rho leads to matrix containing zeroes`
- `# Rho leads to non invertable matrix`
- `# Rho leads to a matrix with unusually large entries`

These labels indicate targeted stress cases around internal ML-KEM matrix/sample generation paths.

### Dependencies and integration role
- Consumed by OpenSSL’s EVP test recipe framework (`30-test_evp_data`).
- Depends on:
  - EVP KEM operation support for ML-KEM-1024,
  - parser support for this key/value vector format,
  - provider/FIPS behavior matching the gated version.
- Integration role: regression guard for deterministic correctness across normal and pathological seeds.

### Risks / maintenance concerns
- Very large static hex blobs are easy to corrupt and hard to review manually.
- Any parser whitespace/format sensitivity can silently break vectors.
- Version-gated vectors can drift from implementation changes if not regenerated consistently.
- Edge-case vectors are high-value but brittle; accidental truncation in edits is a major risk.

### Study notes
- This chunk starts mid-vector (begins with raw hex then `Ciphertext`), confirming it is a partial view.
- `Output` length appears consistently 64 hex chars (32 bytes), matching KEM shared-secret expectations.
- For deeper tracing, follow where these labels are interpreted in EVP test parsing and where ML-KEM encapsulation consumes `Entropy` deterministically.

### Chunk 6: `chunk-4db6175804d5-00006-of-00006`

### Chunk Notes: `evppkey_ml_kem_1024_encap.txt` (partial, end-of-file region)

**Purpose**
- This chunk is test-vector data for ML-KEM-1024 encapsulation in OpenSSL’s EVP-PKEY data-driven tests.
- It provides deterministic inputs/expected outputs for KEM encapsulation validation, including a special edge-case scenario.

**Important symbols/configuration seen**
- `FIPSversion = >=3.5.0`: gates this vector to FIPS-capable builds at/after that version.
- `Kem = ML-KEM-1024`: selects algorithm under test.
- `Entropy = ...`: fixed randomness seed/input to make encapsulation reproducible.
- `EncodedPublicKey = ...`: large serialized public key input.
- `Ciphertext = ...`: expected encapsulation ciphertext.
- `Output = ...`: expected shared secret / KEM output.
- Comment: `# Rho leads to a matrix with unusually large entries` indicates a deliberately stress-oriented vector.
- The initial unlabeled hex blob appears to be continuation from a prior field due to chunk boundary (field name not visible here).

**Dependencies**
- Depends on OpenSSL KEM/EVP test harness parsing recipe-style key/value vectors.
- Depends on ML-KEM-1024 implementation and deterministic test path using supplied entropy.
- FIPS condition implies dependency on test environment/version gating behavior.

**Integration role**
- Acts as golden test data in `30-test_evp_data`, verifying exact byte-level outputs for encapsulation.
- Helps catch regressions in encoding, randomness handling, and algorithm math under edge distributions.

**Risks / fragility**
- Extremely long hex vectors are error-prone to manual edits; one byte drift breaks tests.
- Chunked/partial context can hide field boundaries; tooling must preserve line structure exactly.
- Version gating (`FIPSversion`) can cause silent coverage gaps if CI matrix lacks matching FIPS config.

**Study notes**
- This is primarily fixture data, not executable logic; understanding requires pairing with the EVP data test parser/executor.
- The edge-case comment suggests this vector is important for numerical-boundary behavior, not just nominal correctness.
- For deeper analysis, inspect the full file start to recover missing field labels preceding the first visible blob.
