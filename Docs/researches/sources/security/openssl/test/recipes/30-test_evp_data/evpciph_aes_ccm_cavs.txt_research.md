# Research: sources/security/openssl/test/recipes/30-test_evp_data/evpciph_aes_ccm_cavs.txt

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/security/openssl/test/recipes/30-test_evp_data/evpciph_aes_ccm_cavs.txt`
Chunk count: 4

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evpciph_aes_ccm_cavs.txt/chunk-b97ca96acb92-00001-of-00004_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evpciph_aes_ccm_cavs.txt/chunk-b97ca96acb92-00002-of-00004_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evpciph_aes_ccm_cavs.txt/chunk-b97ca96acb92-00003-of-00004_research.md` |
| 4 | 786432-860655 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evpciph_aes_ccm_cavs.txt/chunk-b97ca96acb92-00004-of-00004_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-b97ca96acb92-00001-of-00004`

## `sources/security/openssl/test/recipes/30-test_evp_data/evpciph_aes_ccm_cavs.txt` (chunk `00001/00004`)

### Purpose
- Data-driven EVP test vectors for AES-CCM, sourced from NIST CCM CAVS / SP800-38C-style cases.
- This chunk focuses heavily on **decryption-verification** behavior (auth success vs auth failure), then begins **“NIST CCM 128 Variable Associated Data Tests.”**

### Important symbols / configuration in this chunk
- Per-test stanza fields:
  - `Cipher` (`aes-128-ccm`, `aes-192-ccm`, `aes-256-ccm`)
  - `Key`, `IV`, `AAD`, `Tag`, `Plaintext`, `Ciphertext`
  - Optional `Operation = DECRYPT`
  - Optional `Result = CIPHERUPDATE_ERROR` (expected failure cases)
- Multiple `Title = ...` blocks:
  - `NIST CCM 128 Decryption-Verification Process Tests`
  - `NIST CCM 192 Decryption-Verification Process Tests`
  - `NIST CCM 256 Decryption-Verification Process Tests`
  - Start of `NIST CCM 128 Variable Associated Data Tests`
- Coverage patterns visible:
  - Empty and non-empty `AAD`/payload combinations
  - Different nonce (`IV`) lengths (CCM parameterization)
  - Different tag lengths (short and full-length tags)
  - Many intentionally failing decrypt/auth checks (`CIPHERUPDATE_ERROR`)

### Dependencies
- Parsed by OpenSSL’s EVP data-test framework (inference from path/name and stanza format).
- Depends on AES-CCM EVP cipher implementations for 128/192/256-bit keys.
- Depends on expected error mapping where auth failure is surfaced as `CIPHERUPDATE_ERROR`.

### Integration role
- Conformance + regression guardrail for CCM behavior across key sizes and parameter variants.
- Validates both positive vectors and negative auth-failure vectors, which is critical for AEAD correctness and security guarantees.

### Risks / maintenance concerns
- Very large, repetitive vector corpus: easy to introduce copy/paste or truncation mistakes.
- Error expectation is string-matched (`CIPHERUPDATE_ERROR`), so behavior differences across implementations/providers could cause fragile failures.
- Chunk is partial (`00001/00004`), so full-file completeness/consistency cannot be verified from this view alone.

### Study notes
- Treat this as a **declarative test dataset**, not algorithm logic.
- For understanding execution semantics, pair with the EVP test parser/runner that interprets `Operation` and `Result`.
- Negative tests dominate many sections; don’t misread them as bad vectors—they are expected auth-fail cases.

### Chunk 2: `chunk-b97ca96acb92-00002-of-00004`

## Chunk Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evpciph_aes_ccm_cavs.txt` (bytes 262144–524288)

### Purpose
This chunk is a large set of **NIST CAVS AES-CCM test vectors** used by OpenSSL EVP data-driven tests. It validates that CCM encryption outputs both expected `Ciphertext` and authentication `Tag` for given `Key`/`IV`/`AAD`/`Plaintext`.

### Important symbols and configuration
- `Title` marks suite boundaries; in this chunk:
  - `NIST CCM 192 Variable Associated Data Tests`
  - `NIST CCM 256 Variable Associated Data Tests`
  - beginning of `NIST CCM 128 Variable Nonce Tests`
- Per-case fields:
  - `Cipher` (`aes-128-ccm`, `aes-192-ccm`, `aes-256-ccm`)
  - `Key`, `IV`, `AAD`, `Tag`, `Plaintext`, `Ciphertext`
- The data exercises:
  - varying AAD lengths (including empty AAD in some sections)
  - varying nonce/IV lengths (especially at the start of Variable Nonce tests)
  - multiple key sizes
- Records are key-value blocks separated by blank lines; ordering and completeness are significant.

### Dependencies
- Consumed by OpenSSL’s EVP recipe test harness/parser for `30-test_evp_data`.
- Depends on AES-CCM implementations in EVP/provider paths producing exact deterministic vectors.

### Integration role
This file is a conformance/regression oracle: it catches CCM behavior drift across providers/build options by checking byte-accurate outputs for many parameter combinations.

### Risks
- **Format fragility**: missing blank lines/fields can mis-parse subsequent vectors.
- **Boundary-condition sensitivity**: nonce-length and AAD-length handling bugs are exactly what these vectors stress.
- **Do not deduplicate “similar” cases**: repeated-looking plaintext/ciphertext patterns can still be distinct due to different inputs.
- **Chunk is partial**: it ends mid-record (`AAD = ce01369d...`), so this view alone is not self-contained.

### Study notes
- This chunk appears to span:
  - tail of earlier AES-128 CCM variable-AAD data,
  - substantial AES-192 variable-AAD data,
  - substantial AES-256 variable-AAD data,
  - start of AES-128 variable-nonce data.
- When reviewing CCM logic, map each section to the CCM parameters it is meant to stress (`key size`, `nonce length`, `AAD length`) rather than individual vector values.

### Chunk 3: `chunk-b97ca96acb92-00003-of-00004`

## `sources/security/openssl/test/recipes/30-test_evp_data/evpciph_aes_ccm_cavs.txt` (chunk `00003/00004`)

- **Purpose**
  - This chunk is a large corpus of AES-CCM known-answer test vectors (NIST CAVS style) used by OpenSSL EVP test recipes.
  - It validates authenticated encryption/decryption behavior across AES-128/192/256 CCM, including nonce-size variation and plaintext-size variation.

- **Important symbols / configuration in this chunk**
  - Record fields are structured as: `Cipher`, `Key`, `IV`, `AAD`, `Tag`, `Plaintext`, `Ciphertext`.
  - Section headers include:
    - `Title = NIST CCM 192 Variable Nonce Tests`
    - `Title = NIST CCM 256 Variable Nonce Tests`
    - `Title = NIST CCM 128 Variable Plaintext Tests`
    - Later starts of `...192 Variable Plaintext Tests` and `...256 Variable Plaintext Tests`.
  - `Tag` values are consistently 16 bytes (32 hex chars) in shown data.
  - `Plaintext`/`Ciphertext` length pairing is consistent; empty plaintext cases are explicitly present (`Plaintext =` / `Ciphertext =`).

- **Dependencies**
  - Data-only fixture consumed by OpenSSL’s EVP test framework/parser for recipe-driven crypto validation.
  - Indirectly depends on AES-CCM implementation correctness in EVP/provider layers; this file itself contains no executable logic.

- **Integration role**
  - Serves as regression/compatibility coverage for CCM parameter handling:
    - Key size changes (128/192/256)
    - Nonce length changes (CCM-valid range)
    - Plaintext length changes (including zero-length and very short inputs)
    - AAD sensitivity
    - Tag verification determinism

- **Risks / maintenance concerns**
  - High fragility to formatting errors (missing separators, malformed hex, accidental whitespace edits).
  - Large repetitive fixtures are hard to review manually; accidental truncation/corruption can silently drop coverage.
  - This chunk is a partial file view: it starts and ends mid-stream, so full-section completeness cannot be verified from this chunk alone.

- **Study notes**
  - Treat this as authoritative vector data, not generated test logic.
  - For debugging CCM failures, map failing case by nearby `Title` block and exact tuple (`Key`,`IV`,`AAD`,`Plaintext`,`Tag`).
  - Empty-plaintext vectors are important: they validate authentication-only behavior, not just encryption of payload bytes.

### Chunk 4: `chunk-b97ca96acb92-00004-of-00004`

### Chunk: `sources/security/openssl/test/recipes/30-test_evp_data/evpciph_aes_ccm_cavs.txt` (chunk-b97ca96acb92-00004-of-00004)

**Purpose**
- Data-only test vector corpus for AES-CCM EVP cipher validation.
- This chunk is the tail of the file and contains many NIST CAVS-style known-answer tests, especially **“NIST CCM 128/192/256 Variable Tag Tests”**.

**Important symbols / configuration**
- Repeating per-case fields:
  - `Cipher` (`aes-128-ccm`, `aes-192-ccm`, `aes-256-ccm`)
  - `Key`, `IV`, `AAD`, `Tag`, `Plaintext`, `Ciphertext`
- `Title = ...` markers partition scenario groups.
- Variable authentication tag sizes are encoded by `Tag` hex length (not separate metadata in this chunk).
- Record structure is key-value blocks separated by blank lines.
- Chunk begins mid-stream (`ffb` then a case), confirming it is a partial view.

**Dependencies**
- Depends on OpenSSL’s EVP data-driven test parser/runner for `30-test_evp_data` recipes.
- Format correctness (hex strings, field names, blank-line delimiters) is required by that harness.

**Integration role**
- Provides regression coverage for AES-CCM correctness across:
  - all 3 AES key sizes (128/192/256),
  - many AAD/plaintext combinations,
  - multiple tag lengths (variable-tag testing emphasis).
- Ensures encrypt/decrypt outputs and authentication tags match fixed reference vectors.

**Risks**
- Easy to break with tiny formatting/hex-length mistakes; failures may look cryptographic but be data-entry errors.
- Reused key+IV across multiple vectors is acceptable in test fixtures but dangerous in real CCM usage.
- Very large static corpus increases review difficulty; accidental truncation or line corruption is hard to spot manually.

**Study notes**
- Treat each blank-line-separated block as one test case.
- `Title` lines indicate transitions between vector suites; in this chunk: CCM-128 variable-tag, then CCM-192, then CCM-256.
- Good verification strategy: parser-level checks first (field presence/hex validity), then cryptographic KAT matching.
