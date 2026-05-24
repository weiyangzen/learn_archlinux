# Research: sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_768_encap.txt

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_768_encap.txt`
Chunk count: 4

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_768_encap.txt/chunk-adb44b2caded-00001-of-00004_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_768_encap.txt/chunk-adb44b2caded-00002-of-00004_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_768_encap.txt/chunk-adb44b2caded-00003-of-00004_research.md` |
| 4 | 786432-991191 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_768_encap.txt/chunk-adb44b2caded-00004-of-00004_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-adb44b2caded-00001-of-00004`

## CHUNK Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_768_encap.txt` (bytes 0–262144)

- **Purpose**: This is an EVP data-driven KAT file for **ML-KEM-768 encapsulation**. It feeds deterministic vectors into OpenSSL’s test harness to verify that encapsulation output is exactly reproducible.
- **Vector source/provenance**: Header states vectors are from BoringSSL’s `mlkem768_encap_tests.txt`, giving cross-implementation validation coverage.
- **Important fields/configuration**:
  - `Title` identifies the vector set.
  - `FIPSversion = >=3.5.0` gates execution to compatible provider/build versions.
  - `Kem = ML-KEM-768` selects the algorithm.
  - Per-case inputs/expected values: `Entropy`, `EncodedPublicKey`, `Ciphertext`, `Output`.
- **Structure in this chunk**:
  - Contains a long sequence of “Official test vector N” blocks (starting at 0).
  - Each block is deterministic: fixed entropy + fixed encoded public key -> expected ciphertext + expected shared secret output.
  - This chunk is a **partial file view** (first quarter); data continues beyond what is shown.
- **Dependencies / integration role**:
  - Consumed by OpenSSL’s EVP recipe/test parser in `30-test_evp_data`.
  - Depends on ML-KEM-768 support in the provider and recipe framework support for KEM operations and entropy injection.
  - Version gate ties this file to OpenSSL/FIPS behavior introduced by/for `>=3.5.0`.
- **Risks / maintenance concerns**:
  - Very large static vectors are easy to corrupt (single hex typo causes failures that are hard to review manually).
  - If algorithm encoding rules, DRBG wiring, or provider semantics change, deterministic KATs can fail noisily.
  - Version gating can hide regressions on older or misconfigured test environments (tests skipped rather than failed).
  - Upstream BoringSSL vector updates may require synchronized refresh to avoid drift.
- **Study notes**:
  - Treat this as a **golden-data artifact**, not logic.
  - Most value is in verifying parser behavior, deterministic entropy plumbing, and byte-exact KEM outputs.
  - For debugging, compare failing case by vector index and field (`Entropy`, `EncodedPublicKey`, `Ciphertext`, `Output`) to isolate encode-vs-crypto-vs-randomness issues quickly.

### Chunk 2: `chunk-adb44b2caded-00002-of-00004`

## `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_768_encap.txt` (chunk 2/4)

**Purpose**
- This chunk is a large EVPPKEY KAT dataset for **ML-KEM-768 encapsulation** in OpenSSL tests.
- It encodes deterministic known-answer vectors (KATs) and parser/validation negative cases.

**Important symbols / configuration fields**
- `# Official test vector N, seed: "..."`: vector identifier and seed provenance.
- `FIPSversion = >=3.5.0`: gates execution to FIPS-capable versions.
- `Kem = ML-KEM-768`: algorithm under test.
- `Entropy = ...`: deterministic entropy input for encapsulation.
- `EncodedPublicKey = ...`: serialized public key input.
- `Ciphertext = ...`: expected encapsulation ciphertext.
- `Output = ...`: expected derived shared secret (32-byte hex output in these entries).
- Negative cases later use:
  - `# Public key not reduced`
  - `Result = TEST_PARSE_PUBLIC_KEY_ERROR`
  - Empty `Ciphertext` / `Output` fields (expected failure path, no success outputs).

**Dependencies and integration role**
- Consumed by OpenSSL’s EVP test recipe runner (`30-test_evp_data`) and its key-value test parser.
- Depends on ML-KEM-768 EVP/KEM implementation and strict decode/validation logic.
- Acts as regression coverage for:
  - deterministic encapsulation correctness,
  - FIPS version gating behavior,
  - malformed/non-reduced public key rejection.

**Risks / fragility observed in this chunk**
- Very high-volume hex payloads are easy to corrupt via truncation/editing.
- Parser is likely whitespace/field-order sensitive.
- The chunk ends mid-record (`EncodedPublicKey = ...` abruptly cut), so this view is incomplete by design.
- Negative tests rely on exact failure token `TEST_PARSE_PUBLIC_KEY_ERROR`; token mismatch would break expected results.

**Study notes**
- In this chunk, vectors progress through official cases (~54 onward) with full positive KAT tuples.
- Then transitions into repeated malformed-public-key cases expecting parse failure.
- Useful mental model: same schema supports both success vectors and expected-error vectors, distinguished by `Result` and empty output fields.

### Chunk 3: `chunk-adb44b2caded-00003-of-00004`

## Chunk Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_768_encap.txt` (chunk 3/4)

### Purpose
This chunk is a **negative-test corpus** for ML-KEM-768 encapsulation key parsing in OpenSSL EVP test recipes.  
It feeds malformed `EncodedPublicKey` values and expects hard failure (`Result = TEST_PARSE_PUBLIC_KEY_ERROR`).

### Important symbols / configuration seen
- `FIPSversion = >=3.5.0`
- `Kem = ML-KEM-768`
- `Entropy = <32-byte hex>`
- `EncodedPublicKey = <hex blob>`
- Expected outputs for these cases:
  - `Result = TEST_PARSE_PUBLIC_KEY_ERROR`
  - `Ciphertext =` (empty)
  - `Output =` (empty)

Labeled case groups in this chunk:
- `# Public key not reduced`
- `# Public key is too short`
- `# Public key is too long`
- `# Zero secret and error`

### Dependencies and integration role
- Data is consumed by OpenSSL’s EVP data-driven test harness (recipe under `30-test_evp_data`).
- Validates ML-KEM-768 public-key decoding/validation behavior under FIPS-gated runs.
- Acts as regression coverage for parser strictness and error-path behavior (no ciphertext/secret output on invalid input).

### Risks / maintenance concerns
- Very large inline hex fixtures are hard to review manually; accidental truncation/corruption is easy.
- Chunk starts mid-stream (begins with raw hex before a `Result`), so local context can be fragmented during edits.
- Error expectations are binary; if parser error taxonomy changes, many vectors may need synchronized updates.

### Study notes
- Pattern is consistent: one entropy seed + malformed public key + guaranteed parse failure.
- “Not reduced” likely targets structural validity with algebraic invalidity; “too short/too long” target strict length checks.
- The explicit empty `Ciphertext`/`Output` fields confirm no accidental partial success or secret emission on invalid keys.

### Chunk 4: `chunk-adb44b2caded-00004-of-00004`

## `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_768_encap.txt` (chunk 4/4)

### Purpose
This chunk is a dense set of **ML-KEM-768 encapsulation test vectors** for OpenSSL EVP/KEM tests.  
It focuses on edge-case public keys (`EncodedPublicKey`) and verifies deterministic outputs when `Entropy` is fixed.

### Important symbols / configuration
- `FIPSversion = >=3.5.0`: gates these vectors to newer FIPS-capable builds.
- `Kem = ML-KEM-768`: algorithm under test.
- `Entropy = ...`: deterministic randomness input for encapsulation.
- `EncodedPublicKey = ...`: test public key bytes (many pathological constructions).
- `Ciphertext = ...`: expected encapsulation ciphertext.
- `Output = ...`: expected shared secret.
- Comment labels define scenario classes:
  - `# Zero error`
  - `# Zero secret`
  - `# Rho leads to frequent rejection on matrix expansion`
  - `# Rho leads to matrix containing zeroes`
  - `# Rho leads to non invertable matrix`
  - `# Rho leads to a matrix with unusually large entries`

### Dependencies
- Relies on OpenSSL EVP test-data parser format (`key = value` blocks + comments).
- Consumed by the `30-test_evp_data` recipe/harness for KEM verification.
- Depends on ML-KEM-768 implementation behavior being deterministic under supplied entropy.

### Integration role
- Provides **regression coverage for difficult internal sampling/matrix-generation paths** in ML-KEM.
- Ensures encapsulation remains correct even when internal `rho`-derived structures are adversarial/pathological.
- Enforces expected ciphertext/shared-secret outputs for known vectors in FIPS-gated environments.

### Risks / maintenance concerns
- Very large hex vectors are hard to review and easy to corrupt with tiny edits.
- If parser or field-size validation changes, failures may be noisy and hard to diagnose.
- `FIPSversion` gating can hide regressions on older configurations (tests may skip).
- Labels imply specific internal conditions, but data file alone does not encode step-level diagnostics.

### Study notes
- All cases in this chunk are **success vectors** (expected `Ciphertext` and `Output` are provided), even for hostile `rho` scenarios.
- Repeated entropy with varying keys appears intentional to isolate public-key/pathology effects.
- Good follow-up: cross-check field sizes against ML-KEM-768 spec expectations and inspect harness-side interpretation of these scenario comments.
