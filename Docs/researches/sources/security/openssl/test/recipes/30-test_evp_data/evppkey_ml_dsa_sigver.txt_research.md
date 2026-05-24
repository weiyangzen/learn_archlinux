# Research: sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_dsa_sigver.txt

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_dsa_sigver.txt`
Chunk count: 6

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_dsa_sigver.txt/chunk-ff20d375e175-00001-of-00006_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_dsa_sigver.txt/chunk-ff20d375e175-00002-of-00006_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_dsa_sigver.txt/chunk-ff20d375e175-00003-of-00006_research.md` |
| 4 | 786432-1048576 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_dsa_sigver.txt/chunk-ff20d375e175-00004-of-00006_research.md` |
| 5 | 1048576-1310720 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_dsa_sigver.txt/chunk-ff20d375e175-00005-of-00006_research.md` |
| 6 | 1310720-1412080 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_dsa_sigver.txt/chunk-ff20d375e175-00006-of-00006_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-ff20d375e175-00001-of-00006`

## Chunk `chunk-ff20d375e175-00001-of-00006` — `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_dsa_sigver.txt`

- **Purpose**
  - ACVP-derived ML-DSA signature-verification vector file for OpenSSL EVP data tests.
  - Exercises ML-DSA verify behavior (mostly `ML-DSA-44` in this chunk, then start of `ML-DSA-65`) with both expected failures and expected successes.

- **Important symbols / config**
  - `PublicKeyRaw = <id>:<alg>:<hex>` defines reusable public keys (`ML_DSA_44_1` … `_15`, then `ML_DSA_65_31` begins).
  - `FIPSversion = >=3.5.0` gates vectors to OpenSSL versions with ML-DSA support.
  - `Verify-Message-Public = <alg>:<key-id>` binds each case to algorithm + key.
  - `Input` / `Output` are large hex payloads (message/signature pair in EVP test grammar usage).
  - `Ctrl = message-encoding:1`, `Ctrl = hexcontext-string:<hex>`, optional `Ctrl = mu:0` configure verification mode/context.
  - `Result = VERIFY_ERROR` marks negative tests; “valid signature … should verify successfully” cases omit explicit error and are intended to pass.

- **Dependencies**
  - Consumed by OpenSSL’s EVP test harness in recipe `30-test_evp_data`.
  - Depends on ML-DSA EVP/PKEY implementation and FIPS/provider capability in OpenSSL 3.5+.
  - Data provenance is explicitly ACVP server projection (`FIPS204`, internal projection version 42).

- **Integration role**
  - Regression/compatibility corpus for ML-DSA verification parsing and cryptographic checks.
  - Validates handling of altered signature components (`hint`, `z`, `commitment`) and altered messages/context.

- **Risks / maintenance concerns**
  - Extremely large inline hex vectors are brittle (easy to corrupt via wrap/whitespace edits).
  - Subtle semantics (`Input` vs `Output`, default pass when `Result` absent) can cause mistaken edits/reviews.
  - Version gate can silently skip coverage on older builds.
  - Chunk is partial; some records start near boundary and may complete in later chunks, so conclusions on completeness must wait for full file.

- **Study notes**
  - Confirm exact EVP test-field semantics (`Input`/`Output` roles) against parser docs when doing refactors.
  - Track negative-test taxonomy (`modified signature - hint/z/commitment`, `modified message`) as coverage map.
  - After processing remaining chunks, build a quick matrix: algorithm (`44/65`), control flags used, expected pass/fail counts.

### Chunk 2: `chunk-ff20d375e175-00002-of-00006`

## Chunk Notes — `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_dsa_sigver.txt` (chunk 2/6)

### Purpose
This chunk is a large ML-DSA-65 signature-verification vector set for OpenSSL EVP data tests, focused on both rejection and acceptance behavior for `Verify-Message-Public`.

### Important Symbols / Configuration
- `FIPSversion = >=3.5.0`: gates these cases to FIPS versions that include this support.
- `PublicKeyRaw = <id>:ML-DSA-65:<hex>`: defines raw public keys (`ML_DSA_65_31` … `ML_DSA_65_43` in this chunk).
- `Verify-Message-Public = ML-DSA-65:<id>`: selects algorithm + key fixture.
- `Input = <hex>` and `Output = <hex>`: message/signature pair used by verifier (per EVP test-file conventions).
- `Ctrl = message-encoding:1`: message treated as encoded binary.
- `Ctrl = hexcontext-string:<hex>`: explicit context string input.
- `Ctrl = mu:0`: extra verify control present in some cases.
- `Result = VERIFY_ERROR`: explicit expected failure on negative vectors.
- Comment tags indicate mutation class: `modified signature - z`, `- hint`, `- commitment`, and `modified message`; plus `valid signature and message` blocks.

### Dependencies
- OpenSSL EVP test parser/runner (`evp_test` data-file format).
- ML-DSA implementation availability in the provider stack used by the test run.
- FIPS behavior/version compatibility due to the `FIPSversion` gate.

### Integration Role
This chunk is part of recipe-driven regression coverage for PQC signatures in OpenSSL’s test suite, validating that:
- malformed signatures/messages are rejected (`VERIFY_ERROR`), and
- valid vectors are accepted (some appear to rely on default-success semantics when `Result` is omitted, inferred from file style).

### Risks / Fragility
- Extremely long hex payloads are copy/edit fragile; one character error can invalidate a case.
- Case boundaries are easy to misread in chunked views (especially where positive cases omit `Result`).
- Heavy static vectors increase maintenance cost and review difficulty.
- Version-gated tests may silently skip on older FIPS builds, reducing effective coverage.

### Study Notes
- This chunk appears to cover a contiguous block of ML-DSA-65 key IDs (`31` through `43`).
- Negative testing is systematic across signature internals (`z`, `hint`, `commitment`) and message tampering.
- For full interpretation of pass/fail expectations, read adjacent chunks to confirm each vector block’s complete terminator/context.

### Chunk 3: `chunk-ff20d375e175-00003-of-00006`

## `evppkey_ml_dsa_sigver.txt` (chunk `524288–786432`) — ML-DSA verify negative/edge vectors

**Purpose**
- This chunk is a dense set of EVP test vectors for **ML-DSA signature verification** (post-quantum signatures), focused on **tamper detection** and verification failure behavior.
- Most cases are intentionally malformed and end with `Result = VERIFY_ERROR`.

**Important symbols / config fields**
- `FIPSversion = >=3.5.0`: gates these vectors to FIPS-capable builds/version behavior.
- `Verify-Message-Public = <alg>:<key-id>`: selects verify operation with a named public key.
- `PublicKeyRaw = <key-id>:<alg>:<hex...>`: inline raw public key material.
- `Input = <hex...>` / `Output = <hex...>`: message/signature payloads (hex-encoded test data).
- `Ctrl = message-encoding:1`: tells parser how to interpret message bytes.
- `Ctrl = hexcontext-string:<hex...>`: context string passed into ML-DSA verification.
- `Ctrl = mu:0` appears in some blocks (algorithm-specific control path).
- Comments like `# modified signature - commitment|hint|z|message` label corruption type being tested.

**Dependencies**
- Consumed by OpenSSL’s EVP test framework (`evp_test` style recipe parser).
- Depends on ML-DSA implementation in EVP/PKEY provider paths and FIPS gating logic.
- Depends on strict parser handling of very large hex blobs and control directives.

**Integration role**
- Acts as regression coverage for **signature integrity checks**:
  - modified commitment/hint/z/message components must fail.
  - wrong/altered signatures with valid key/context must fail.
- Also includes “valid signature” annotations (e.g., ML_DSA_87_65, ML_DSA_87_70) intended to assert successful verification; in this chunk view, success `Result` lines appear truncated or outside boundary.

**Risks / fragility**
- Extremely large inline hex makes this file hard to review and easy to accidentally corrupt.
- Chunk-boundary truncation can hide whether expected success/failure assertions are fully present.
- Test semantics rely heavily on exact `Ctrl` values; small parser/provider behavior changes can cause broad failures.
- Name/key-id consistency (`ML_DSA_87_66`, etc.) is critical; typo risk is high.

**Study notes**
- This portion is mostly a **negative-test matrix** for ML-DSA-65 and ML-DSA-87.
- Useful way to reason about it: each block varies one signature subcomponent while keeping key/context plumbing explicit.
- For follow-up review, verify around chunk boundaries that “valid signature” cases include explicit success `Result` entries and are not accidentally stranded between blocks.

### Chunk 4: `chunk-ff20d375e175-00004-of-00006`

### `evppkey_ml_dsa_sigver.txt` (chunk `00004/00006`) — research notes

- **Purpose in this chunk:** large ML-DSA verification vector set for EVP data-driven tests, mostly negative verification cases (`Result = VERIFY_ERROR`) plus periodic positive baseline cases marked by comments like `# valid signature and message - signature should verify successfully`.
- **Chunk state:** begins in the middle of an existing vector (starts with raw hex before an `Output = ...`), so first case is partial.

- **Key symbols/config fields observed:**
  - `FIPSversion = >=3.5.0`: gates these vectors to OpenSSL/FIPS builds with ML-DSA support.
  - `Verify-Message-Public = <alg>:<key-id>`: verification operation selector (examples: `ML-DSA-87`, `ML-DSA-65`, `ML-DSA-44`).
  - `PublicKeyRaw = <key-id>:<alg>:<hex>`: inline raw public key fixture definition.
  - `Input = <hex>` and `Output = <hex>`: message/signature payloads used by verify tests (hex-form).
  - `Ctrl = message-encoding:1`: input is hex-encoded message bytes.
  - `Ctrl = hexcontext-string:<hex>`: context-binding input for ML-DSA verification.
  - `Ctrl = mu:0|1`: toggles alternate verify mode/parameter path (both exercised here).
  - `Result = VERIFY_ERROR`: expected failure for tampered vectors.

- **Test intent patterns in this chunk:**
  - Explicit tampering categories: `modified signature - commitment`, `- hint`, `- z`, and `modified message`.
  - Multiple security levels are covered (`44`, `65`, `87`) with repeated malformed variants to ensure rejection behavior.

- **Dependencies/integration role:**
  - Consumed by OpenSSL EVP recipe harness (`test/recipes/30-test_evp_data`), exercising provider-level ML-DSA verify paths and control-parameter handling (`mu`, context string, encoding).
  - Acts as a conformance/regression layer for rejection semantics, not performance.

- **Risks/maintenance concerns:**
  - Extremely long hex vectors are copy/edit fragile; one-byte drift can invalidate many expectations.
  - Mid-record chunk boundaries make manual review error-prone.
  - Format sensitivity (`Ctrl` ordering, key-id references) can cause false negatives if edited inconsistently.

- **Study notes:**
  - Treat each block as a fixture transaction: key declaration + verify invocation + controls + expected result.
  - Positive cases appear to rely on implicit success (often no explicit `Result`) versus explicit `VERIFY_ERROR` for negatives.

### Chunk 5: `chunk-ff20d375e175-00005-of-00006`

### Chunk `chunk-ff20d375e175-00005-of-00006` — `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_dsa_sigver.txt`

- **Purpose**
  - This chunk is a large set of EVP data-driven verification vectors for **ML-DSA** signatures (parameter sets `ML-DSA-65` and `ML-DSA-87`).
  - It primarily exercises **negative verification paths** (`Result = VERIFY_ERROR`) for deliberately modified signatures/messages, plus occasional known-good pairs (“valid signature and message”).

- **Important symbols / configuration**
  - `FIPSversion = >=3.5.0`: gates these tests to FIPS versions where ML-DSA support is expected.
  - `Verify-Message-Public = <alg>:<key-id>`: verification operation using a named public key fixture.
  - `PublicKeyRaw = <key-id>:<alg>:<hex>`: inline raw public key material.
  - `Input = <hex>`: message bytes.
  - `Output = <hex>`: signature bytes (in EVP test recipe format, `Output` is verifier input signature).
  - `Ctrl = message-encoding:1` and `Ctrl = mu:1`: verifier control flags; this chunk consistently forces these settings.
  - Comment markers like `# modified signature - z|hint|commitment` and `# modified message` indicate targeted corruption category.

- **Dependencies**
  - OpenSSL EVP test framework/parser (the recipe DSL under `test/recipes/30-test_evp_data`).
  - ML-DSA implementation/provider support (including FIPS-capable path due to `FIPSversion` guard).
  - Deterministic test harness behavior for large inline hex blobs.

- **Integration role**
  - Acts as regression and conformance coverage for ML-DSA verify behavior:
    - Reject malformed/tampered signatures (`z`, `hint`, `commitment` corruption).
    - Reject altered messages against otherwise valid key/signature structures.
    - Confirm baseline acceptance with known-valid vectors (entries labeled valid).
  - Helps ensure strict failure semantics in EVP-level verification across algorithm variants.

- **Risks / maintenance concerns**
  - Extremely large inline hex data is error-prone (copy/paste/truncation misalignment).
  - Mixed pass/fail blocks rely on subtle conventions (e.g., explicit `Result = VERIFY_ERROR` vs implied success), which can be easy to misread.
  - High churn cost: changing one parser/control behavior may invalidate many vectors at once.
  - Hard to audit manually without tooling due to file size and repetitive structure.

- **Study notes**
  - Treat this file as a **vector corpus**, not algorithm logic.
  - For debugging failures, diff by block boundaries: `PublicKeyRaw` + `Input` + `Output` + `Ctrl` + `Result`.
  - If adding new vectors, keep corruption labels (`z/hint/commitment/message`) explicit and maintain consistent control flags to isolate failure causes.

### Chunk 6: `chunk-ff20d375e175-00006-of-00006`

### `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_dsa_sigver.txt` (chunk `ff20d375e175-00006-of-00006`)

**Purpose**
- This tail chunk is a large ML-DSA signature-verification test vector set (mostly `ML-DSA-87`) for OpenSSL EVP data-driven tests.
- It mixes positive and negative verify cases to confirm verifier correctness under FIPS-gated behavior.

**Important symbols / configuration in this chunk**
- `FIPSversion = >=3.5.0`: gates these vectors to FIPS-capable versions.
- `Verify-Message-Public = ML-DSA-87:<key-id>`: selects verify operation + public key label.
- `PublicKeyRaw = <key-id>:ML-DSA-87:<hex>`: embeds raw public key material.
- `Input = <hex>`: message bytes.
- `Output = <hex>`: signature bytes.
- `Ctrl = message-encoding:1` and `Ctrl = mu:1`: verification controls applied to the EVP test context.
- `Result = VERIFY_ERROR`: expected failure for tampered cases.
- Comment markers classify mutation type: `modified message`, `modified signature - hint/commitment/z`, and `valid signature and message`.

**Dependencies**
- Consumed by OpenSSL’s EVP test harness (the recipe-based parser/executor for `.txt` vector files).
- Depends on ML-DSA support and FIPS/provider behavior matching these controls and vector encodings.

**Integration role**
- Acts as conformance/regression coverage for ML-DSA-87 verification paths:
  - Accept valid `(public key, message, signature)` tuples.
  - Reject altered messages or altered signature components.
- Strengthens negative-path assurance around structured signature internals (e.g., hint/commitment/z mutation buckets).

**Risks / maintenance concerns**
- Extremely large hex payloads are fragile: single-character corruption can silently invalidate intent.
- Chunk begins mid-stream (partial view), so case boundaries/context from earlier chunks may be required for full traceability.
- Readability is low; reviewing semantic intent without helper tooling is difficult.

**Study notes**
- Case pattern is consistent and script-friendly: key declaration -> vector -> controls -> optional explicit expected result.
- In this chunk, negative tests explicitly declare `VERIFY_ERROR`; “valid signature and message” blocks appear to represent expected success paths.
- Good follow-up for maintainers: map each mutation label (`message`, `hint`, `commitment`, `z`) to the corresponding ML-DSA verification stage in implementation code.
