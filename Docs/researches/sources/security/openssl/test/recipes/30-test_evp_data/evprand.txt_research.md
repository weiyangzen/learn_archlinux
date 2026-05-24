# Research: sources/security/openssl/test/recipes/30-test_evp_data/evprand.txt

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/security/openssl/test/recipes/30-test_evp_data/evprand.txt`
Chunk count: 31

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evprand.txt/chunk-91bb1bd1c8b7-00001-of-00031_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evprand.txt/chunk-91bb1bd1c8b7-00002-of-00031_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evprand.txt/chunk-91bb1bd1c8b7-00003-of-00031_research.md` |
| 4 | 786432-1048576 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evprand.txt/chunk-91bb1bd1c8b7-00004-of-00031_research.md` |
| 5 | 1048576-1310720 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evprand.txt/chunk-91bb1bd1c8b7-00005-of-00031_research.md` |
| 6 | 1310720-1572864 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evprand.txt/chunk-91bb1bd1c8b7-00006-of-00031_research.md` |
| 7 | 1572864-1835008 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evprand.txt/chunk-91bb1bd1c8b7-00007-of-00031_research.md` |
| 8 | 1835008-2097152 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evprand.txt/chunk-91bb1bd1c8b7-00008-of-00031_research.md` |
| 9 | 2097152-2359296 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evprand.txt/chunk-91bb1bd1c8b7-00009-of-00031_research.md` |
| 10 | 2359296-2621440 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evprand.txt/chunk-91bb1bd1c8b7-00010-of-00031_research.md` |
| 11 | 2621440-2883584 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evprand.txt/chunk-91bb1bd1c8b7-00011-of-00031_research.md` |
| 12 | 2883584-3145728 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evprand.txt/chunk-91bb1bd1c8b7-00012-of-00031_research.md` |
| 13 | 3145728-3407872 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evprand.txt/chunk-91bb1bd1c8b7-00013-of-00031_research.md` |
| 14 | 3407872-3670016 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evprand.txt/chunk-91bb1bd1c8b7-00014-of-00031_research.md` |
| 15 | 3670016-3932160 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evprand.txt/chunk-91bb1bd1c8b7-00015-of-00031_research.md` |
| 16 | 3932160-4194304 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evprand.txt/chunk-91bb1bd1c8b7-00016-of-00031_research.md` |
| 17 | 4194304-4456448 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evprand.txt/chunk-91bb1bd1c8b7-00017-of-00031_research.md` |
| 18 | 4456448-4718592 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evprand.txt/chunk-91bb1bd1c8b7-00018-of-00031_research.md` |
| 19 | 4718592-4980736 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evprand.txt/chunk-91bb1bd1c8b7-00019-of-00031_research.md` |
| 20 | 4980736-5242880 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evprand.txt/chunk-91bb1bd1c8b7-00020-of-00031_research.md` |
| 21 | 5242880-5505024 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evprand.txt/chunk-91bb1bd1c8b7-00021-of-00031_research.md` |
| 22 | 5505024-5767168 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evprand.txt/chunk-91bb1bd1c8b7-00022-of-00031_research.md` |
| 23 | 5767168-6029312 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evprand.txt/chunk-91bb1bd1c8b7-00023-of-00031_research.md` |
| 24 | 6029312-6291456 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evprand.txt/chunk-91bb1bd1c8b7-00024-of-00031_research.md` |
| 25 | 6291456-6553600 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evprand.txt/chunk-91bb1bd1c8b7-00025-of-00031_research.md` |
| 26 | 6553600-6815744 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evprand.txt/chunk-91bb1bd1c8b7-00026-of-00031_research.md` |
| 27 | 6815744-7077888 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evprand.txt/chunk-91bb1bd1c8b7-00027-of-00031_research.md` |
| 28 | 7077888-7340032 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evprand.txt/chunk-91bb1bd1c8b7-00028-of-00031_research.md` |
| 29 | 7340032-7602176 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evprand.txt/chunk-91bb1bd1c8b7-00029-of-00031_research.md` |
| 30 | 7602176-7864320 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evprand.txt/chunk-91bb1bd1c8b7-00030-of-00031_research.md` |
| 31 | 7864320-8070803 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evprand.txt/chunk-91bb1bd1c8b7-00031-of-00031_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-91bb1bd1c8b7-00001-of-00031`

### `sources/security/openssl/test/recipes/30-test_evp_data/evprand.txt` (chunk 1/31)

- **Purpose**
  - Data-driven test vectors for OpenSSL EVP RAND, focused on **CTR-DRBG** conformance/regression using NIST CAVP material.
  - Validates deterministic outputs from fixed entropy/nonce/input combinations.

- **Key symbols / config fields**
  - `RAND = CTR-DRBG`
  - `Cipher = AES-128-CTR | AES-192-CTR | AES-256-CTR`
  - `DerivationFunction = 1`
  - `PredictionResistance = 0 | 1`
  - `GenerateBits = 256 | 512`
  - Per-case inputs: `Entropy.N`, `Nonce.N`, optional `PersonalisationString.N`, `AdditionalInputA.N`, `AdditionalInputB.N`, PR-specific `EntropyPredictionResistanceA/B.N`
  - Expected result: `Output.N`
  - Section boundaries are blank lines; comments indicate parser rules and supported test keywords.

- **Dependencies**
  - Consumed by OpenSSL’s EVP test harness for recipe files in `30-test_evp_data`.
  - Depends on provider availability of CTR-DRBG and AES-CTR cipher primitives.
  - Uses external NIST CAVP vector definitions (not generated in-file).

- **Integration role**
  - Acts as a compliance anchor for DRBG behavior across instantiate/generate flows, including:
    - baseline generation,
    - personalization handling,
    - additional input mixing,
    - prediction-resistance reseed behavior.

- **Risks / fragility**
  - Very high sensitivity to formatting and hex integrity; minor edits can invalidate many vectors.
  - Hard to review manually due to volume/repetition.
  - This chunk ends mid-record (`Nonce.14 = ...`), so the final case here is incomplete **in this partial view** (likely chunk boundary, not necessarily file corruption).

- **Study notes**
  - Vector families are grouped by scenario (no additional input, with additional input, with personalization, combinations, PR on/off) and by AES key size.
  - Useful approach: diff failures by family first, then by input type (`AdditionalInput*`, `PersonalisationString`, PR entropy) to isolate state-transition bugs in DRBG implementation.

### Chunk 2: `chunk-91bb1bd1c8b7-00002-of-00031`

### CHUNK Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evprand.txt` (bytes `262144-524288`)

**Purpose**
- This chunk is a large set of deterministic test vectors for `CTR-DRBG` under OpenSSL EVP RAND tests.
- It encodes known-answer outputs to validate DRBG behavior for specific seeded inputs.

**Important symbols/configuration observed**
- Repeated block headers:
  - `RAND = CTR-DRBG`
  - `Cipher = AES-128-CTR`, later `AES-192-CTR`, then `AES-256-CTR`
  - `PredictionResistance = 0`
  - `GenerateBits = 512`
- Per-case indexed fields (`.0` … `.14`):
  - `Entropy.N` (always present)
  - Optional `PersonalisationString.N`
  - Optional `AdditionalInputA.N` and `AdditionalInputB.N`
  - `Output.N` (expected 512-bit generation result)

**Patterns in this chunk**
- Multiple scenario families are present for each cipher strength:
  - Entropy only
  - Entropy + additional inputs
  - Entropy + personalization string
  - Entropy + personalization + additional inputs
- The same structural schema is reused across AES-128/192/256 sections.

**Dependencies / integration role**
- File path and format indicate this is consumed by OpenSSL’s EVP RAND data-driven test harness (`30-test_evp_data` recipe).
- Integration role is regression coverage: detect any DRBG implementation/provider change that alters expected deterministic outputs.

**Risks / maintenance concerns**
- Extremely edit-sensitive: one hex typo invalidates a vector and can fail test suites.
- High parser fragility risk if formatting/index continuity is broken.
- Chunk is partial and ends mid-entry (`Entropy.13 = 72`), so stanza completeness cannot be validated from this slice alone.
- Vector updates must stay aligned with algorithm/provider behavior; otherwise false regressions can be introduced.

**Study notes**
- Treat this as golden KAT data, not executable logic.
- When reviewing/fixing failures, first match failing case by tuple:
  - cipher + `PredictionResistance` + `GenerateBits` + index + input combination.
- For automation/parsing, assume optional fields vary by scenario; do not assume all stanzas include personalization or additional input fields.

### Chunk 3: `chunk-91bb1bd1c8b7-00003-of-00031`

## Chunk Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evprand.txt` (chunk-91bb1bd1c8b7-00003-of-00031)

- **Purpose**
  - This chunk is a large set of DRBG known-answer test vectors for OpenSSL EVP_RAND tests.
  - It appears to validate deterministic outputs for multiple DRBG modes/configurations against fixed entropy/nonce/additional inputs (largely NIST-style vectors).

- **Important symbols/configuration seen**
  - Section headers/keys define test context:
    - `RAND = CTR-DRBG` with `Cipher = AES-256-CTR`
    - `RAND = HASH-DRBG` with `Digest = SHA-1`, later `SHA-224`, `SHA-256`
    - `PredictionResistance = 0`
    - `GenerateBits = 512`, `640`, `896`, `1024`
    - `FIPSversion = <=3.1.0` appears for some SHA-224 groups (version-scoped expectations).
  - Per-case indexed fields (`.0` … `.14`):
    - `Entropy.N`, `Nonce.N`
    - optional `PersonalisationString.N`
    - optional `AdditionalInputA.N` / `AdditionalInputB.N`
    - expected `Output.N`
  - Named test block observed: `Title = Hash DRBG No Reseed Tests (from NIST test vectors)`.

- **Dependencies / integration role**
  - This file is data-driven input for EVP RAND test recipes (likely parsed by the OpenSSL evp test harness in `30-test_evp_data` flow).
  - It ties directly to provider DRBG implementations (CTR-DRBG/HASH-DRBG) by asserting exact byte outputs for fixed inputs.
  - Inference: section keys/field names are part of a parser contract used by recipe test code; formatting stability is critical.

- **Risks / maintenance concerns**
  - Extremely high-volume hex data makes manual edits error-prone (single nibble mistakes can invalidate cases).
  - Chunk starts mid-stream (first line is trailing hex), so structural context around boundaries can be easy to break.
  - `FIPSversion <=3.1.0` scoped vectors may become stale or mismatched when behavior/version policy changes.
  - Legacy digest coverage (`SHA-1`) is necessary for compatibility testing but can confuse intent if not clearly scoped as test vectors.

- **Study notes**
  - Treat the file as a declarative vector database: stanza-level metadata + indexed case tuples.
  - Case pattern is consistent and reusable for parser comprehension:
    - set DRBG mode/config once, then enumerate indexed inputs/expected outputs.
  - For debugging failures, diff at the per-index level (`Entropy/Nonce/AddInput/Output`) rather than scanning whole blocks.
  - Because this is a **partial chunk**, confirm full stanza starts/ends and parser delimiters in adjacent chunks before drawing conclusions about block completeness.

### Chunk 4: `chunk-91bb1bd1c8b7-00004-of-00031`

## Chunk Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evprand.txt` (chunk-91bb1bd1c8b7-00004-of-00031)

### Purpose
This chunk is a **data-only test vector block** for OpenSSL EVP RAND tests, focused on **HASH-DRBG** deterministic output validation across digests and input modes.

### Important Symbols / Configuration
- `RAND = HASH-DRBG`
- `Digest = SHA-256` / `SHA-384` / `SHA-512`
- `PredictionResistance = 0`
- `GenerateBits = 1024`, `1536`, `2048`
- Optional gating:
  - `FIPSversion = <=3.1.0`
- Per-case indexed fields (`.0` … `.14`):
  - `Entropy.N`
  - `Nonce.N`
  - `PersonalisationString.N` (present in some groups)
  - `AdditionalInputA.N`, `AdditionalInputB.N` (present in some groups)
  - `Output.N`

### Dependencies
- Consumed by OpenSSL’s **EVP RAND recipe parser/harness** for the `30-test_evp_data` suite.
- Relies on strict key/value formatting and hex encoding for parser compatibility.

### Integration Role
- Acts as canonical expected-output fixtures for DRBG behavior.
- Covers permutations of:
  - digest selection,
  - personalization presence/absence,
  - additional input presence/absence,
  - FIPS-conditional expectations (`<=3.1.0` blocks).
- Supports provider/FIPS regression detection by comparing generated bytes to `Output.N`.

### Risks
- Very brittle to manual edits (single hex char/spacing change breaks tests).
- `FIPSversion`-scoped vectors can become stale or misleading if version gates aren’t updated with implementation changes.
- Large repetitive blocks raise copy/paste drift risk between cases.

### Study Notes
- Structure is scenario-driven: each header block sets algorithm knobs, then 15 indexed cases validate determinism.
- Output size tracks `GenerateBits` (e.g., 1024/1536/2048-bit outputs).
- Presence/absence of `PersonalisationString` and `AdditionalInputA/B` likely maps to separate DRBG instantiate/generate test modes.

### Chunk 5: `chunk-91bb1bd1c8b7-00005-of-00031`

### Chunk Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evprand.txt` (chunk-91bb1bd1c8b7-00005-of-00031)

**Purpose**
- This chunk is a large set of deterministic test vectors for `RAND = HASH-DRBG` in OpenSSL EVP RAND tests.
- It validates expected DRBG outputs for fixed inputs across many cases (`Entropy.N`, `Nonce.N`, optional `PersonalisationString.N`, optional `AdditionalInputA/B.N`, `Output.N`).

**Important Symbols / Configuration**
- Repeated block headers:
  - `RAND = HASH-DRBG`
  - `Digest = SHA-512` (with `GenerateBits = 2048`)
  - Later: `Digest = SHA-512/224` (with `GenerateBits = 896`)
  - `PredictionResistance = 0` throughout this chunk.
- Per-case fields:
  - `Entropy.<idx>`, `Nonce.<idx>`
  - Optional `PersonalisationString.<idx>`
  - Optional `AdditionalInputA.<idx>` and `AdditionalInputB.<idx>`
  - `Output.<idx>` expected generated bytes.
- Compatibility gating appears repeatedly:
  - `FIPSversion = <=3.1.0` before SHA-512/224 sections.

**Dependencies**
- Depends on EVP RAND HASH-DRBG behavior being stable and byte-for-byte deterministic for these inputs.
- Depends on parsing logic for the evp test data format (`key = value` lines with indexed suffixes).

**Integration Role**
- Serves as input data for the `30-test_evp_data` test recipe.
- Provides regression coverage for:
  - Different digest variants of HASH-DRBG.
  - Flows with/without personalization.
  - Flows with additional input during generation.
  - FIPS-version-conditional expectations.

**Risks / Fragility**
- Very brittle by design: any DRBG derivation/state-transition change can invalidate many vectors.
- Version-conditioned vectors (`FIPSversion = <=3.1.0`) can become stale or confusing during provider/FIPS evolution.
- Large monolithic vector blocks are hard to review/maintain.
- This chunk is truncated at the end (`AdditionalInputB.9 = ...`), so it is not self-contained.

**Study Notes**
- Test case indexing (`.0`..`.14`) is heavily reused under each config block, indicating grouped scenario batches.
- SHA-512 blocks produce much longer outputs than SHA-512/224 blocks, matching `GenerateBits` differences.
- The chunk begins mid-case and ends mid-case, so full scenario boundaries require adjacent chunks for complete interpretation.

### Chunk 6: `chunk-91bb1bd1c8b7-00006-of-00031`

## CHUNK Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evprand.txt` (bytes `1310720-1572864`)

### Purpose
This chunk is a large block of deterministic known-answer test vectors for OpenSSL EVP_RAND DRBG testing. It encodes expected outputs for multiple DRBG algorithms/configurations so the test harness can verify exact byte-for-byte behavior.

### Important symbols/configuration seen
- `FIPSversion = <=3.1.0`
  - Version gate: these vectors are expected only for specific FIPS behavior.
- `RAND = HASH-DRBG` and `RAND = HMAC-DRBG`
- Digests in this chunk:
  - `SHA-512/256` (HASH-DRBG)
  - `SHA-1` (HMAC-DRBG)
  - `SHA-224` (HMAC-DRBG)
- `PredictionResistance = 0` throughout (no PR path here).
- `GenerateBits` values:
  - `1024` (expects 256 hex chars output)
  - `640` (160 hex chars)
  - `896` (224 hex chars)
- Per-case inputs/outputs keyed by index:
  - `Entropy.N`, `Nonce.N`
  - optional `PersonalisationString.N`
  - optional `AdditionalInputA.N` / `AdditionalInputB.N`
  - `Output.N`
- Includes titled subsection: `HMAC DRBG No Reseed Tests (from NIST test vectors)`.

### Dependencies
- Consumed by OpenSSL’s EVP test recipe/parser for `evprand.txt` format.
- Semantically depends on EVP_RAND implementations for HASH-DRBG/HMAC-DRBG and digest providers.
- Behavior is tied to FIPS/provider/version semantics via `FIPSversion` guards.

### Integration role
- Acts as regression oracle data for DRBG correctness across algorithm/digest/input permutations.
- Validates deterministic generate paths (including personalization/additional-input variants) in provider-backed RAND implementations.
- Supports legacy/compat checks via explicit version constraints.

### Risks / fragility
- Very brittle by design: any DRBG behavior drift (provider change, FIPS policy change, parameter handling) breaks vectors.
- Version gating (`<=3.1.0`) can hide mismatches if misapplied in harness logic.
- File is huge and manually dense; easy to introduce formatting/indexing mistakes.
- This chunk is partial (starts/ends mid-stream), so standalone interpretation can miss surrounding case boundaries.

### Study notes
- Quick sanity checks:
  - Output hex length should match `GenerateBits / 4`.
  - Case indices (`.0` … `.14`) should be complete per block.
- Compare blocks with/without `PersonalisationString` and with/without `AdditionalInput*` to understand update/generate state transitions.
- For debugging failures, first isolate by tuple:
  - `RAND + Digest + GenerateBits + PR + presence/absence of Personalisation/AdditionalInput`.
- Since this is a chunked view, confirm neighboring bytes for complete block headers/footers before editing or attributing failures.

### Chunk 7: `chunk-91bb1bd1c8b7-00007-of-00031`

## CHUNK Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evprand.txt` (partial)

**Purpose**
- This chunk is a large set of deterministic KAT-style vectors for `EVP_RAND` DRBG testing, specifically `HMAC-DRBG`.
- It encodes fixed inputs (`Entropy`, `Nonce`, optional `PersonalisationString`, optional `AdditionalInputA/B`) and expected `Output` for reproducibility checks.

**Important Symbols / Configuration**
- Repeated block headers:
  - `FIPSversion = <=3.1.0` (version-gated expectations)
  - `RAND = HMAC-DRBG`
  - `Digest = SHA-224` / `SHA-256` / `SHA-384`
  - `PredictionResistance = 0`
  - `GenerateBits = 896` / `1024` / `1536`
- Case indexing (`.0` … `.14`) groups per block; each index is one independent test vector.
- Pattern variants in this chunk:
  - entropy+nonce only
  - entropy+nonce+personalization
  - entropy+nonce+additional inputs
  - entropy+nonce+personalization+additional inputs

**Dependencies**
- Depends on OpenSSL `EVP_RAND` HMAC-DRBG implementation behavior.
- Depends on digest implementations (`SHA-224/256/384`) and provider/FIPS compatibility handling.
- Depends on test harness/parser support for indexed key-value vector files.

**Integration Role**
- Feeds recipe `30-test_evp_data` with known outputs to catch regressions in DRBG instantiate/generate flow across digest variants and optional inputs.
- `FIPSversion` gating suggests compatibility baselines for older FIPS/provider behavior.

**Risks / Maintenance Concerns**
- High brittleness: any intentional DRBG behavior/provider change can break many vectors.
- File is very large and repetitive; easy to introduce copy/index corruption.
- Version gate (`<=3.1.0`) may become stale as behavior diverges in newer releases.
- Chunk ends mid-record (`Output.3 = 0350b4be4eb...`), so this partial view cannot be fully validated standalone.

**Study Notes**
- Data layout is highly regular; best read as block matrix: `{header config} × {indexed vectors}`.
- `GenerateBits` maps directly to expected output length and is useful for quick sanity checks.
- If debugging failures, first compare by block header (digest/bit-length/options), then by index to isolate a single vector path.

### Chunk 8: `chunk-91bb1bd1c8b7-00008-of-00031`

### Chunk `chunk-91bb1bd1c8b7-00008-of-00031` (`sources/security/openssl/test/recipes/30-test_evp_data/evprand.txt`)

**Purpose**
- This chunk is deterministic test-vector data for OpenSSL EVP RAND (DRBG) tests, specifically HMAC-DRBG expected outputs.
- It supplies known-answer vectors so the test harness can verify exact byte-for-byte generator behavior.

**Important symbols / configuration seen**
- Repeating block headers:
  - `FIPSversion = <=3.1.0`
  - `RAND = HMAC-DRBG`
  - `Digest = SHA-384` and later `Digest = SHA-512`
  - `PredictionResistance = 0`
  - `GenerateBits = 1536` (SHA-384 sections) and `GenerateBits = 2048` (SHA-512 sections)
- Per-case indexed fields (`.0` … `.14`):
  - Required inputs: `Entropy.N`, `Nonce.N`
  - Optional scenario inputs: `PersonalisationString.N`, `AdditionalInputA.N`, `AdditionalInputB.N`
  - Expected output: `Output.N`
- The chunk begins mid-stream (starts with raw hex before `Entropy.4`) and ends mid-token (`Addit...`), confirming this is a partial view.

**Dependencies**
- Depends on EVP RAND/DRBG test parser conventions in OpenSSL recipe tests (key-value format + indexed case groups).
- Cryptographic behavior under test depends on HMAC-DRBG implementation and digest selection (SHA-384/SHA-512).

**Integration role**
- Acts as fixture data for recipe `30-test_evp_data`, enabling regression checks across provider/FIPS-relevant behavior.
- Multiple input-mode permutations are covered: base entropy/nonce only, +personalization, +additional input, and combinations.

**Risks / maintenance concerns**
- Extremely large, repetitive hex data is error-prone for manual edits.
- Any parser formatting mismatch (indexing, missing fields, truncation) can cause hard-to-diagnose failures.
- `FIPSversion <=3.1.0` gating can become stale as FIPS/provider behavior evolves.
- Chunk truncation context means single-case integrity cannot be fully validated from this slice alone.

**Study notes**
- Treat each header block as a test scenario family; each family appears to include 15 cases.
- Compare SHA-384 (1536-bit output) vs SHA-512 (2048-bit output) families to understand coverage expansion.
- When auditing failures, first map failing case index to its exact family header (`Digest`, `GenerateBits`, presence of Personalisation/AdditionalInput).

### Chunk 9: `chunk-91bb1bd1c8b7-00009-of-00031`

## `sources/security/openssl/test/recipes/30-test_evp_data/evprand.txt` (chunk `chunk-91bb1bd1c8b7-00009-of-00031`)

### Purpose
This chunk is a large **known-answer test vector** segment for OpenSSL EVP RAND/DRBG testing. It encodes deterministic inputs/expected outputs so the test runner can verify exact DRBG behavior.

### Important symbols / configuration seen
- Repeated block-style key/value format:
  - `FIPSversion = <=3.1.0`
  - `RAND = HMAC-DRBG` or `RAND = CTR-DRBG`
  - `Digest = SHA-512/224` and later `Digest = SHA-512/256`
  - `Cipher = AES-128-CTR` (for CTR-DRBG blocks)
  - `DerivationFunction = 1`
  - `PredictionResistance = 0`
  - `GenerateBits = 896`, `512`, or `1024`
- Per-test indexed fields:
  - `Entropy.N`, `Nonce.N`, optional `PersonalisationString.N`
  - optional `AdditionalInputA.N` / `AdditionalInputB.N`
  - optional `ReseedEntropy.N`, `ReseedAdditionalInput.N`
  - `Output.N` expected bytes
- Section label appears for CTR vectors:
  - `Title = CTR DRBG No Reseed Tests (from NIST test vectors)`

### Dependencies
- Depends on EVP RAND DRBG implementations (HMAC-DRBG and CTR-DRBG paths).
- Depends on the test recipe/parser that interprets these key/value vector blocks in `evprand.txt`.
- Indirectly tied to FIPS-conditional behavior via `FIPSversion` tags.

### Integration role
- Serves as deterministic reference data used by OpenSSL’s `30-test_evp_data` recipe.
- Helps catch regressions in instantiate/reseed/generate flow and parameter handling (personalization/additional input/reseed combinations).
- Validates exact byte output compatibility against NIST-style vectors.

### Risks / maintenance concerns
- Very high brittleness: any parser formatting issue (missing key, wrong index, whitespace damage) can invalidate large swaths of tests.
- Large static vector corpus is hard to review manually; accidental copy/truncation errors are plausible.
- `FIPSversion = <=3.1.0` gating may become stale as behavior/policy changes across versions.
- Static KATs verify reproducibility, but not full runtime entropy quality/security properties.

### Study notes
- Vector blocks are grouped by algorithm/config, then indexed cases (`.0` … `.14`).
- Presence/absence of `PersonalisationString`, `AdditionalInput*`, and reseed fields is intentional and tests branch coverage.
- Expected output lengths align with `GenerateBits` (e.g., 1024-bit outputs shown as long hex strings).

### Chunk 10: `chunk-91bb1bd1c8b7-00010-of-00031`

### CHUNK: `sources/security/openssl/test/recipes/30-test_evp_data/evprand.txt` (bytes `2359296-2621440`)

**Purpose**
- This chunk is deterministic test-vector data for OpenSSL EVP RAND/DRBG tests, specifically CTR-DRBG known-answer tests (KATs).
- It defines inputs (`Entropy`, `Nonce`, optional `PersonalisationString`, reseed/additional inputs) and expected `Output` for validation.

**Important symbols / configuration**
- Repeated block headers:
  - `RAND = CTR-DRBG`
  - `Cipher = AES-128-CTR` / `AES-192-CTR` / `AES-256-CTR`
  - `DerivationFunction = 1`
  - `PredictionResistance = 0`
  - `GenerateBits = 512`
- Per-case indexed fields (`.0` … `.14`):
  - Mandatory: `Entropy.N`, `Nonce.N`, `ReseedEntropy.N`, `Output.N`
  - Optional scenario fields: `PersonalisationString.N`, `ReseedAdditionalInput.N`, `AdditionalInputA.N`, `AdditionalInputB.N`
- Pattern indicates multiple scenario families:
  - reseed-only
  - reseed + additional input
  - personalization + reseed
  - personalization + reseed + additional input

**Dependencies / integration role**
- Consumed by OpenSSL test recipe/parsing harness for `30-test_evp_data` EVP RAND regression tests.
- Integration role: acts as golden reference data; parser drives DRBG operations and compares generated bytes to `Output.N`.

**Risks**
- Formatting-sensitive: key names, indices, hex length, and block boundaries must remain exact.
- High edit fragility: one hex nibble change causes test failures.
- Chunk ends mid-record (`ReseedAdditionalInput.11 = 46f05c8f15bc...`), so this is an incomplete view and not independently runnable.

**Study notes**
- Treat file as declarative KAT corpus, not runtime logic.
- Parse mentally as: configure DRBG -> instantiate with entropy/nonce/personalization -> reseed (optionally with additional input) -> generate (optionally with A/B additional input) -> compare to expected output.
- This chunk shows coverage progression from AES-128 to AES-192 and AES-256 CTR-DRBG under the same DF/PR settings.

### Chunk 11: `chunk-91bb1bd1c8b7-00011-of-00031`

### Chunk `chunk-91bb1bd1c8b7-00011-of-00031` — `evprand.txt` (partial)

**Purpose**
- This chunk is a large set of deterministic known-answer vectors for `CTR-DRBG` in OpenSSL EVP RAND tests.
- It exercises instantiate/reseed/generate flows with fixed inputs and expected `Output.N` values.

**Important symbols / configuration**
- Group-level keys: `RAND`, `Cipher`, `DerivationFunction` (present in AES-256 blocks), `PredictionResistance`, `GenerateBits`.
- Per-case keys (indexed `.0`…`.14`): `Entropy`, `Nonce` (in some groups), `PersonalisationString` (in some groups), `ReseedEntropy`, `ReseedAdditionalInput` (in some groups), `AdditionalInputA`, `AdditionalInputB`, `Output`.
- Observed cipher coverage in this chunk: `AES-256-CTR`, `AES-128-CTR`, `AES-192-CTR`.
- `PredictionResistance` is consistently `0`; `GenerateBits` is consistently `512`.

**Dependencies**
- Depends on OpenSSL test recipe parsing (`key = hex` format with indexed cases).
- Depends on EVP RAND CTR-DRBG behavior and AES cipher backend consistency.
- Depends on strict hex-length and field-presence expectations per test scenario.

**Integration role**
- Serves as authoritative test data for `sources/security/openssl/test/recipes/30-test_evp_data`.
- Validates cross-provider/regression stability: same seed material must yield exact output bytes.
- Covers multiple input-shape permutations (with/without personalization and additional reseed/generate inputs).

**Risks / quality concerns**
- This is a chunked partial view: it begins and ends mid-stream, so local truncation is expected.
- Final visible line (`Output.9 = 88cc645b038009f`) is incomplete in this chunk and not independently usable.
- High copy/paste density makes silent corruption (one hex nibble off) a realistic maintenance risk.
- Parser brittleness risk: missing/misordered fields or wrong casing/spacing can invalidate a vector set.

**Study notes**
- Treat each `RAND = CTR-DRBG` block as a scenario matrix over 15 indexed cases.
- For debugging, diff failing case by index and field (`Entropy.N`, `ReseedEntropy.N`, `AdditionalInput*.N`) rather than scanning whole blocks.
- Verify continuity with adjacent chunks before concluding any vector is malformed.

### Chunk 12: `chunk-91bb1bd1c8b7-00012-of-00031`

### Chunk Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evprand.txt` (partial)

- **Purpose**
  - This chunk is test-vector data for OpenSSL EVP RAND/DRBG validation.
  - It encodes deterministic expected outputs for multiple DRBG configurations, largely matching NIST-style vector formats.

- **Important symbols/configuration observed**
  - Block-level selectors:
    - `RAND = CTR-DRBG` or `RAND = HASH-DRBG`
    - `Cipher = AES-192-CTR` / `AES-256-CTR` (for CTR-DRBG)
    - `Digest = SHA-1` (for HASH-DRBG)
    - `PredictionResistance = 0`
    - `GenerateBits = 512` (CTR sections) and `GenerateBits = 640` (HASH sections)
  - Per-case inputs/outputs (`.0`..`.14`):
    - `Entropy`, `Nonce`, `PersonalisationString`
    - `ReseedEntropy`, optional `ReseedAdditionalInput`
    - `AdditionalInputA`, `AdditionalInputB`
    - `Output`
  - Section marker:
    - `Title = Hash DRBG No Reseed Tests (from NIST test vectors)`

- **Dependencies / integration role**
  - This file is consumed by the `30-test_evp_data` recipe’s vector parser/harness.
  - Integration role is to assert that EVP RAND implementations produce exact expected bytes for fixed inputs across:
    - CTR-DRBG reseed and additional-input paths
    - Hash-DRBG no-reseed and additional-input permutations
    - Different cipher/digest backends

- **Risks / maintenance hazards**
  - Format is highly strict (`Key.index = hex`), so minor spacing/index/order mistakes can break tests.
  - Very large static vector sets are copy/paste-error-prone and hard to review manually.
  - SHA-1 here is for conformance testing; avoid misreading it as modern security guidance.
  - This chunk ends mid-record (`Output.10 = ...` truncated), so local interpretation must account for chunk boundary, not file corruption.

- **Study notes**
  - Treat each `RAND` block as a scenario matrix: algorithm + parameters + 15 numbered cases.
  - Compare how presence/absence of `PersonalisationString` and `AdditionalInput*` changes expected outputs.
  - Useful for tracing DRBG state transitions: instantiate → optional reseed/update → generate → verify fixed output.

### Chunk 13: `chunk-91bb1bd1c8b7-00013-of-00031`

### `sources/security/openssl/test/recipes/30-test_evp_data/evprand.txt` (chunk `91bb1bd1c8b7-00013-of-00031`)

- **Purpose**
  - This chunk is a large set of deterministic test vectors for `EVP_RAND` DRBG behavior, specifically `HASH-DRBG`.
  - It encodes known-answer outputs for fixed inputs (entropy, nonce, personalization, additional input).

- **Important symbols / configuration in this chunk**
  - Repeated test block headers:
    - `FIPSversion = <=3.1.0`
    - `RAND = HASH-DRBG`
    - `Digest = SHA-224` / `SHA-256` / `SHA-384`
    - `PredictionResistance = 0`
    - `GenerateBits = 896` / `1024` / `1536`
  - Per-case fields, indexed `.0`..`.14`:
    - `Entropy.N`
    - `Nonce.N`
    - optional `PersonalisationString.N`
    - optional `AdditionalInputA.N`, `AdditionalInputB.N`
    - `Output.N` (expected generated bytes)

- **Dependencies / consumers**
  - The file format is data-driven input for the OpenSSL EVP RAND recipe test harness under `30-test_evp_data`.
  - Parsing and execution depend on stable key names, block boundaries, and hex-encoded byte strings.

- **Integration role**
  - Acts as regression coverage for DRBG correctness across:
    - multiple digest algorithms,
    - different output lengths,
    - presence/absence of personalization and additional input.
  - The `FIPSversion` gate indicates version-conditional expectations for FIPS-related behavior.

- **Risks**
  - High fragility: any accidental whitespace/hex corruption breaks parsing or invalidates vectors.
  - Version gating (`<=3.1.0`) can become stale as implementations evolve.
  - Chunk ends mid-record (`Output.13` for SHA-384 block), so this view is incomplete and should not be edited in isolation.

- **Study notes**
  - Useful mapping for understanding test dimensions:
    - no additional input vs with additional input,
    - personalization on/off,
    - digest choice impact on generated output.
  - The fixed `.0`..`.14` indexing suggests a standardized set of subcases per configuration block.

### Chunk 14: `chunk-91bb1bd1c8b7-00014-of-00031`

### `sources/security/openssl/test/recipes/30-test_evp_data/evprand.txt` (chunk `91bb1bd1c8b7-00014`)
**Purpose**
- This chunk is a large deterministic test-vector corpus for EVP RAND/DRBG tests, specifically HASH-DRBG.
- It encodes fixed inputs (`Entropy`, `Nonce`, optional `PersonalisationString`, optional `AdditionalInputA/B`) and expected `Output` bytes for reproducible verification.

**Important symbols/configuration in this chunk**
- `FIPSversion = <=3.1.0` appears repeatedly, gating these vectors to legacy FIPS behavior.
- `RAND = HASH-DRBG` with:
  - `Digest = SHA-384`, `GenerateBits = 1536` (192-byte outputs),
  - then `Digest = SHA-512`, `GenerateBits = 2048` (256-byte outputs).
- `PredictionResistance = 0` across shown blocks.
- Case indexing pattern `.0` to `.14` per block (15 vectors each), with field names like `Entropy.N`, `Nonce.N`, etc.

**Dependencies and integration role**
- Depends on OpenSSL’s EVP test harness/parser for `evprand.txt` format in recipe `30-test_evp_data`.
- Integrates as oracle data: implementation output must exactly match each `Output.N` for the same input tuple.
- The repeated blocks likely cover permutations: with/without personalization and with/without additional input.

**Risks / fragility**
- High risk of silent breakage from formatting damage (hex truncation, index mismatch, wrong line labels).
- Version-gated vectors (`<=3.1.0`) can become stale or misleading when behavior changes in newer FIPS/provider code.
- File size and repetition make manual review difficult; accidental edits are hard to detect without strict validation.

**Study notes**
- In this chunk, there is a visible transition from SHA-384 vectors to SHA-512 vectors and from 1536-bit to 2048-bit generation lengths.
- The chunk starts/ends mid-stream relative to full file context, so sequence completeness must be checked in neighboring chunks before drawing coverage conclusions.
- For future analysis, map each block to test scenario type (instantiate/generate/reseed/additional-input use) and verify parser semantics for `FIPSversion` gating.

### Chunk 15: `chunk-91bb1bd1c8b7-00015-of-00031`

## Chunk Notes — `sources/security/openssl/test/recipes/30-test_evp_data/evprand.txt` (bytes `3670016-3932160`)

### Purpose
This chunk is a large set of deterministic **EVP_RAND HASH-DRBG test vectors**. It encodes known-answer cases (inputs + expected output) for multiple digest variants and input modes.

### Important Symbols / Configuration Seen
- `RAND = HASH-DRBG`
- `Digest = SHA-512`, `SHA-512/224`, `SHA-512/256`
- `PredictionResistance = 0` (all visible cases)
- `GenerateBits = 2048` (SHA-512), `896` (SHA-512/224), `1024` (SHA-512/256)
- Per-case fields:  
  `Entropy.N`, `Nonce.N`, optional `PersonalisationString.N`, optional `AdditionalInputA.N`, `AdditionalInputB.N`, and `Output.N`
- Version gating appears repeatedly:  
  `FIPSversion = <=3.1.0` (digest-specific expected outputs tied to older FIPS/provider behavior)

### Dependencies / Integration Role
- Depends on the EVP test parser’s stanza format (`key = value` records with indexed cases).
- Feeds OpenSSL’s EVP RAND regression tests for provider DRBG behavior, especially HASH-DRBG digest-specific outputs.
- `FIPSversion` tags indicate integration with version-conditional test execution paths.

### Risks / Maintenance Concerns
- Extremely large literal hex data is fragile: any whitespace, truncation, or label typo can silently break parsing or expected outputs.
- This chunk begins mid-stream (starts with unlabeled hex), so local inspection can be misleading without neighboring bytes.
- Heavy reliance on `FIPSversion <=3.1.0` vectors can become stale as provider/FIPS behavior evolves.
- Coverage in this chunk is focused on `PredictionResistance = 0`; PR-enabled paths are not visible here.

### Study Notes
- Practical schema pattern:
  1. Set global DRBG config (`RAND`, `Digest`, `PredictionResistance`, `GenerateBits`)
  2. Provide ~15 indexed cases (`.0`–`.14`)
  3. Compare generated output to `Output.N`
- This region contains multiple families:
  - SHA-512 vectors with and without additional input/personalization
  - SHA-512/224 vectors (often FIPS-version-gated), with/without personalization and additional inputs
  - SHA-512/256 vectors (also FIPS-version-gated), with/without personalization and additional inputs
- Useful for tracing provider regressions: if failures cluster by one digest family, this file’s section boundaries make triage straightforward.

### Chunk 16: `chunk-91bb1bd1c8b7-00016-of-00031`

### CHUNK Notes: [`evprand.txt`](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/30-test_evp_data/evprand.txt)

**Purpose**
- This chunk is test-vector data for OpenSSL EVP RAND/DRBG recipe tests.
- It encodes deterministic Known Answer Tests (KATs) for DRBG modes, not executable logic.

**Important symbols/configuration seen**
- Section headers:
  - `FIPSversion = <=3.1.0` (appears on many blocks, scoping expected outputs to older FIPS behavior)
  - `RAND = HASH-DRBG` and `RAND = HMAC-DRBG`
  - `Digest = SHA-512/256`, `SHA-1`, `SHA-224`, `SHA-256`
  - `PredictionResistance = 0`
  - `GenerateBits = 640`, `896`, `1024`
- Per-case fields (`.0` to `.14`):
  - `Entropy.N`, `Nonce.N`
  - Optional `PersonalisationString.N`
  - Optional `AdditionalInputA.N` and `AdditionalInputB.N`
  - `Output.N` expected generated bits in hex
- Includes a labeled suite: `Title = HMAC DRBG No Reseed Tests (from NIST test vectors)`.

**Dependencies**
- Depends on OpenSSL test harness/parser for `30-test_evp_data` vector files (format-sensitive key/value parser).
- Cryptographic behavior under test depends on EVP RAND DRBG implementations and digest backends.

**Integration role**
- Acts as authoritative golden-output input for regression tests in OpenSSL’s RAND subsystem.
- Validates correctness across algorithm families and input combinations (with/without personalization and additional input), including FIPS-version-conditioned behavior.

**Risks / maintenance concerns**
- Extremely format-fragile: key names, numbering, and hex lengths must remain exact.
- `FIPSversion <=3.1.0` constraints can become stale if behavior diverges in newer FIPS/provider code paths.
- Large static vector set increases review difficulty and accidental-edit risk.
- This chunk ends mid-record (`Output.14` appears truncated at boundary), so chunk-local validation is incomplete without adjacent chunks.

**Study notes**
- Treat each block as an independent test scenario template:
  - configure DRBG type/digest/options
  - instantiate with `Entropy`/`Nonce` (+ optional personalization)
  - generate with optional additional inputs
  - compare to `Output.N`
- Good anchor points for deeper tracing are transitions between digest families (`SHA-1` -> `SHA-224` -> `SHA-256`) and presence/absence of `AdditionalInput*`.

### Chunk 17: `chunk-91bb1bd1c8b7-00017-of-00031`

### `sources/security/openssl/test/recipes/30-test_evp_data/evprand.txt` (chunk `...00017-of-00031`)

**Purpose**
- This chunk is a large corpus of deterministic test vectors for `EVP_RAND` HMAC-DRBG.
- It validates that given fixed inputs (entropy/nonce/personalization/additional input), generation output matches exact expected bytes.

**Important symbols / configuration observed**
- Core stanza keys:
  - `RAND = HMAC-DRBG`
  - `Digest = SHA-256` / `SHA-384` / `SHA-512`
  - `PredictionResistance = 0`
  - `GenerateBits = 1024` / `1536` / `2048`
- Per-case indexed fields:
  - `Entropy.N`, `Nonce.N`
  - optional `PersonalisationString.N`
  - optional `AdditionalInputA.N`, `AdditionalInputB.N`
  - `Output.N` (expected generated bitstream)
- Compatibility gating appears:
  - `FIPSversion = <=3.1.0` before some SHA-384 groups (version-conditional expected behavior).

**Dependencies**
- Depends on OpenSSL’s EVP_RAND/HMAC-DRBG implementation and digest implementations.
- Depends on the EVP test-data parser semantics (key names, indexing, hex encoding, block boundaries).

**Integration role**
- Feeds recipe-based regression tests under `30-test_evp_data`.
- Serves as a golden-output contract across provider modes and version-specific paths (notably FIPS-gated cases).

**Risks**
- Extremely brittle to formatting or hex corruption; a single byte/spacing issue can invalidate a case.
- Version-gated vectors (`FIPSversion`) can become stale when behavior or policy changes across FIPS/provider revisions.
- High maintenance cost due to volume and repetitive manual data.

**Study notes**
- Each `Entropy.N ... Output.N` tuple is one deterministic test case.
- Presence/absence of `PersonalisationString` and `AdditionalInputA/B` indicates different DRBG instantiate/generate paths.
- Digest changes (256/384/512) and `GenerateBits` size shifts provide coverage breadth across algorithm parameters.

### Chunk 18: `chunk-91bb1bd1c8b7-00018-of-00031`

### Chunk Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evprand.txt` (partial)

**Purpose**
- This chunk is deterministic test-vector data for EVP RAND DRBG validation, specifically `HMAC-DRBG` scenarios.
- It encodes known-answer tests (KATs): fixed entropy/nonce/input values mapped to expected `Output`.

**Important symbols / configuration seen**
- Repeated block headers:
  - `RAND = HMAC-DRBG`
  - `Digest = SHA-512` (with `GenerateBits = 2048`)
  - later `Digest = SHA-512/224` (with `GenerateBits = 896`)
  - `PredictionResistance = 0`
- Per-case indexed fields (`.0` to `.14` in each block):
  - required-like: `Entropy.N`, `Nonce.N`, `Output.N`
  - optional by scenario: `PersonalisationString.N`, `AdditionalInputA.N`, `AdditionalInputB.N`
- Version-gated subsets appear:
  - `FIPSversion = <=3.1.0`

**Dependencies / integration role**
- Data-only fixture; consumed by OpenSSL’s EVP RAND test pipeline for recipe `30-test_evp_data`.
- Depends on strict parser expectations for key names, ordering, and hex encoding.
- Provides regression coverage across digest variants and input-shape variants (with/without personalization and additional input).

**Risks / fragility**
- Highly format-sensitive: small text edits, missing indices, or malformed hex can break test parsing or expected outputs.
- Chunk begins/ends mid-stream, so it is not independently valid context for full-file semantic checks.
- `FIPSversion` guards introduce behavior differences across OpenSSL/FIPS versions; changing vectors without matching guard logic can cause cross-version failures.

**Study notes**
- Treat this as canonical fixture data, not generated-at-runtime logic.
- When reviewing/fixing failures, check:
  1. correct block header (`RAND`, `Digest`, `GenerateBits`, `PredictionResistance`)
  2. per-index field completeness for that scenario
  3. exact byte-length consistency between digest mode and output size
  4. `FIPSversion` condition applicability.

### Chunk 19: `chunk-91bb1bd1c8b7-00019-of-00031`

### `sources/security/openssl/test/recipes/30-test_evp_data/evprand.txt` (chunk `00019/00031`)

**Purpose**
- This chunk is test-vector data for DRBG known-answer tests (KATs), used to verify deterministic `EVP_RAND` behavior in OpenSSL.
- It encodes expected outputs for multiple DRBG configurations and input patterns.

**Important symbols / configuration fields**
- Common control fields: `FIPSversion`, `RAND`, `GenerateBits`, `PredictionResistance`.
- HMAC-DRBG fields: `Digest` (seen: `SHA-512/224`, `SHA-512/256`), `Entropy.N`, `Nonce.N`, optional `PersonalisationString.N`, optional `AdditionalInputA/B.N`, `Output.N`.
- CTR-DRBG fields: `Cipher` (seen: `AES-128-CTR`, later `AES-192-CTR`), `DerivationFunction = 1`, `EntropyPredictionResistanceA/B.N`, optional `AdditionalInputA/B.N`, `Output.N`.
- A section marker appears: `Title = CTR DRBG Prediction Resistance Tests (from NIST test vectors)`.

**Observed test families in this chunk**
- Large HMAC-DRBG suites with `PredictionResistance = 0` and many indexed cases (`.0`–`.14` repeatedly), including with/without additional input and personalization.
- CTR-DRBG suites with `PredictionResistance = 1`, using per-generate fresh entropy (`EntropyPredictionResistanceA/B`), including:
  - AES-128-CTR groups (with and without additional input, with and without personalization).
  - AES-192-CTR groups (same pattern begins near end of chunk).

**Dependencies / integration role**
- This file is data-driven input for OpenSSL’s `30-test_evp_data` recipe runner/parser.
- The harness depends on strict key/value formatting and indexed grouping to instantiate DRBGs, feed inputs in order, and compare generated bytes against `Output.N`.
- `FIPSversion = <=3.1.0` gates applicability of some vectors to specific provider/FIPS behavior.

**Risks / maintenance concerns**
- Extremely formatting-sensitive: small whitespace/index/order changes can silently invalidate parsing or semantics.
- Version gating can become stale as FIPS/provider behavior evolves, causing false positives/negatives if not curated.
- Very large static vector sets are hard to review manually; truncation/copy errors are easy to introduce.
- Partial chunk boundaries (starts/ends mid-record) make isolated validation difficult without neighboring chunks.

**Study notes**
- This chunk transitions from HMAC-DRBG vectors into explicit NIST-derived CTR-DRBG prediction-resistance vectors.
- Data model is consistent and repetitive, suggesting automated generation/import rather than hand-authored values.
- Chunk ends mid-entry (`Entropy.13` in an AES-192-CTR block), confirming this is only a partial view of the file.

### Chunk 20: `chunk-91bb1bd1c8b7-00020-of-00031`

## Chunk Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evprand.txt` (chunk-91bb1bd1c8b7-00020-of-00031)

### Purpose
This chunk is a large set of deterministic test vectors for `CTR-DRBG` in OpenSSL EVP_RAND tests. It encodes known-good outputs for many parameter combinations so the test harness can verify DRBG behavior exactly.

### Important Symbols / Configuration
- `RAND = CTR-DRBG`: selects the DRBG algorithm under test.
- `Cipher = AES-192-CTR` / `AES-256-CTR` / `AES-128-CTR`: backend block cipher and key size variant.
- `DerivationFunction = 1`: DF-enabled instantiation/reseed path (present in most blocks here).
- `PredictionResistance = 1`: PR mode; reseed entropy is supplied before each generate call.
- `GenerateBits = 512`: expected output size per case.
- Per-case fields (`.0`…`.14`):  
  - `Entropy`, `Nonce`, optional `PersonalisationString` for instantiation.
  - optional `AdditionalInputA` / `AdditionalInputB` for generate calls.
  - `EntropyPredictionResistanceA` / `EntropyPredictionResistanceB` for PR reseeds.
  - `Output` expected 512-bit generate result.

### Dependencies
- Parsed by OpenSSL EVP test recipe machinery for data-driven RAND tests.
- Semantically depends on EVP_RAND CTR-DRBG implementation, cipher provider behavior, and DRBG state/update/reseed logic.

### Integration Role
This file is an oracle dataset: the test runner feeds each vector into the RAND API and compares produced bytes to `Output.*`. It validates correctness across:
- cipher strengths (128/192/256),
- DF-enabled flow,
- PR reseed flow,
- with/without personalization and additional input.

### Risks / Fragility
- Extremely format-sensitive; small text errors can invalidate many cases.
- High maintenance burden due to volume of hex fixtures.
- Easy to introduce copy/paste/index mismatches across numbered cases.
- Chunk ends mid-record (`EntropyPredictionResistanceA.4 = ...cc3`), so boundary-safe parsing/inspection is important when reviewing by chunks.

### Study Notes
- Treat each `RAND = ...` header block as a scenario family and `.N` entries as independent test instances.
- Compare neighboring families to see which knobs are toggled (cipher size, presence of `PersonalisationString`, `AdditionalInput*`).
- For debugging failures, first map failing case index to its exact reseed/input sequence (`A` then `B`) before checking implementation code.

### Chunk 21: `chunk-91bb1bd1c8b7-00021-of-00031`

## CHUNK Notes — `sources/security/openssl/test/recipes/30-test_evp_data/evprand.txt` (chunk-91bb1bd1c8b7-00021-of-00031)

**Purpose**
- This chunk is a large block of **deterministic test vectors** for EVP RAND CTR-DRBG behavior under `PredictionResistance = 1`.
- It validates exact output bytes (`Output.N`) for fixed entropy/additional-input sequences.

**Important symbols/configuration in this chunk**
- Section headers repeatedly set:
  - `RAND = CTR-DRBG`
  - `Cipher = AES-128-CTR` and later `Cipher = AES-192-CTR`
  - `PredictionResistance = 1`
  - `GenerateBits = 512` (so outputs are 64 bytes / 128 hex chars)
- Per-case indexed fields (`.0` … `.14`) include combinations of:
  - `Entropy.N`
  - optional `PersonalisationString.N`
  - optional `AdditionalInputA.N` / `AdditionalInputB.N`
  - `EntropyPredictionResistanceA.N`
  - `EntropyPredictionResistanceB.N`
  - `Output.N`

**Dependencies**
- Depends on the EVP RAND test-data parser format used by OpenSSL test recipes.
- Exercises CTR-DRBG implementations backed by AES-CTR for 128-bit and 192-bit key sizes.

**Integration role**
- Provides golden vectors for regression testing RNG correctness in the `30-test_evp_data` suite.
- This specific chunk covers many PR-enabled flows with varying presence/absence of personalization and additional input, broadening coverage of DRBG state transitions.

**Risks / quality concerns**
- Extremely high-volume hex data is typo-prone; a single nibble error can cause false regressions.
- Chunk starts/ends mid-stream (leading fragment `fc0c9`, trailing truncated entropy line), so this partial view alone cannot validate record completeness.
- Duplicate-like repetitive structure can hide copy/paste mistakes across indexed cases.

**Study notes**
- Treat each numbered group as one test case under a shared section header.
- Distinguish scenarios by optional fields:
  - with/without `PersonalisationString`
  - with/without `AdditionalInputA/B`
- `EntropyPredictionResistanceA/B` indicate reseed entropy inputs for PR generate calls; expected outputs confirm deterministic conformance for those reseed paths.

### Chunk 22: `chunk-91bb1bd1c8b7-00022-of-00031`

## `sources/security/openssl/test/recipes/30-test_evp_data/evprand.txt` (chunk `91bb1bd1c8b7-00022-of-00031`)

**Purpose**
- This chunk is a large set of deterministic EVP_RAND test vectors, mainly for **prediction-resistance DRBG** behavior.
- It encodes expected outputs for fixed inputs, so test code can verify exact DRBG state transitions and generate results.

**Important symbols / configuration in this chunk**
- Repeating section headers:
  - `RAND = CTR-DRBG`
  - `Cipher = AES-256-CTR`
  - `PredictionResistance = 1`
  - `GenerateBits = 512`
- Later section switches to:
  - `Title = Hash DRBG Prediction Resistance Tests (from NIST test vectors)`
  - `RAND = HASH-DRBG`
  - `Digest = SHA-1`
  - `GenerateBits = 640`
- Per-case fields include:
  - `Entropy.N`, `Nonce.N`, `PersonalisationString.N`
  - `AdditionalInputA.N`, `AdditionalInputB.N`
  - `EntropyPredictionResistanceA.N`, `EntropyPredictionResistanceB.N`
  - `Output.N`
- Case indices (`.0` … `.14`) indicate multiple independent vector instances per configuration block.

**Dependencies / consumers**
- Data format is intended for the EVP_RAND recipe parser in OpenSSL test infrastructure (`30-test_evp_data` flow).
- Depends on strict hex parsing and exact field-name matching; consumer must map section-level params plus indexed per-case values.

**Integration role**
- Acts as conformance/regression fixture for DRBG implementations (CTR-DRBG and Hash-DRBG).
- Validates prediction-resistance paths (extra entropy on generate/reseed points), plus handling of optional personalization and additional input.

**Risks / fragility**
- Extremely format-sensitive: small key-name, index, or hex-length mistakes will silently mis-test or fail parse.
- Large manual vector blocks are high-maintenance and typo-prone.
- Includes SHA-1-based Hash-DRBG vectors (legacy algorithm coverage), which can be misread as modern recommendation if context is ignored.
- Chunk ends mid-configuration (`Digest = SHA`), confirming partial view; interpretation must not assume final section completeness.

**Study notes**
- In this chunk, CTR-DRBG vectors appear in several variants: with/without personalization and with/without additional input.
- Prediction-resistance vectors consistently use paired entropy injections (`...A` and `...B`) before expected `Output.N`.
- Good follow-up is to inspect parser logic for how it binds section headers + indexed fields and enforces expected bit/byte lengths.

### Chunk 23: `chunk-91bb1bd1c8b7-00023-of-00031`

### `sources/security/openssl/test/recipes/30-test_evp_data/evprand.txt` (chunk `91bb1bd1c8b7-00023-of-00031`)

**Purpose**
- This chunk is a large set of deterministic KAT-style test vectors for `EVP_RAND` `HASH-DRBG` generation paths.
- It exercises prediction-resistance flows (`PredictionResistance = 1`) across multiple digests and input combinations.

**Important symbols / configuration seen**
- Core scenario selectors:
  - `RAND = HASH-DRBG`
  - `Digest = SHA-1`, `SHA-224`, `SHA-256`
  - `GenerateBits = 640`, `896`, `1024`
- Per-case indexed inputs (`.0` … `.14`):
  - `Entropy.N`, `Nonce.N`
  - Optional `PersonalisationString.N`
  - Optional `AdditionalInputA.N` / `AdditionalInputB.N`
  - `EntropyPredictionResistanceA.N` / `EntropyPredictionResistanceB.N`
  - Expected `Output.N`
- Compatibility guard:
  - `FIPSversion = <=3.1.0` appears before some blocks, indicating version-scoped expectations.

**Dependencies and integration role**
- Depends on OpenSSL test harness parsing this key-value vector format in `30-test_evp_data` recipes.
- Integrates as golden-output data for DRBG behavior regression checks (provider/FIPS behavior and reseed paths), not executable logic itself.

**Risks / fragility**
- Format-sensitive: tiny formatting/indexing mistakes can invalidate many cases.
- Version drift risk: `FIPSversion` guards can become stale as FIPS/provider behavior changes.
- Algorithm-policy risk: SHA-1/SHA-224/SHA-256 blocks may fail/skip differently under stricter provider settings.
- This chunk is partial (starts/ends mid-stream), so individual record completeness cannot be assumed from this slice alone.

**Study notes**
- The chunk repeatedly covers four scenario families per digest:
  - Base PR reseed-only,
  - PR + additional input,
  - PR + personalization,
  - PR + personalization + additional input.
- Case indexing is consistent (`0..14`), useful for tracing a failing vector back to one scenario/seed path quickly.

### Chunk 24: `chunk-91bb1bd1c8b7-00024-of-00031`

## `sources/security/openssl/test/recipes/30-test_evp_data/evprand.txt` (chunk view)

### Purpose
This chunk is part of OpenSSL’s data-driven RNG KAT vectors for `EVP_RAND` DRBG testing.  
It encodes expected outputs for `HASH-DRBG` under fixed inputs, mainly to validate deterministic behavior and prediction-resistance paths.

### Important symbols/configuration in this chunk
- `RAND = HASH-DRBG`
- `Digest = SHA-256` and `Digest = SHA-384`
- `PredictionResistance = 1`
- `GenerateBits = 1024` (SHA-256 blocks) and `1536` (SHA-384 blocks)
- Optional compatibility gate: `FIPSversion = <=3.1.0`
- Per-case inputs/outputs:
  - `Entropy.N`, `Nonce.N`
  - `PersonalisationString.N` (present in some blocks)
  - `AdditionalInputA.N`, `AdditionalInputB.N` (present in some blocks)
  - `EntropyPredictionResistanceA.N`, `EntropyPredictionResistanceB.N`
  - `Output.N` (expected generated bits)

### Dependencies
- Depends on OpenSSL’s EVP test-vector parser/runner for `evprand.txt` recipe files.
- Hex formatting/field naming are strict; parser correctness is required.

### Integration role
- Feeds regression tests for DRBG behavior across input permutations:
  - with/without personalization
  - with/without additional input
  - prediction-resistance reseed inputs
  - SHA-256 vs SHA-384
- `FIPSversion` tags indicate version-specific expected behavior for legacy FIPS/provider paths.

### Risks / maintenance concerns
- Very brittle to formatting errors (misnumbered indices, truncated hex, missing fields).
- Large static vectors are hard to review manually.
- Algorithm/provider behavior changes can cause widespread test churn.
- Chunk boundaries here are mid-record (starts/ends inside cases), so partial inspection can mislead.

### Study notes
- Cases are indexed (`.0`..`.14`) repeatedly per scenario block.
- Output lengths match `GenerateBits` expectations (1024-bit and 1536-bit vectors).
- This chunk begins and ends mid-stream, so full-case validation requires adjacent chunks/file context.

### Chunk 25: `chunk-91bb1bd1c8b7-00025-of-00031`

### `sources/security/openssl/test/recipes/30-test_evp_data/evprand.txt` (chunk `91bb1bd1c8b7-00025-of-00031`)

- **Purpose**
  - Data-driven KAT/known-answer vectors for OpenSSL EVP RAND testing, specifically HASH-DRBG generate flows under prediction resistance.
  - This chunk is a **partial slice**: it starts mid-record and ends mid-`Output.13`, so case boundaries are incomplete here.

- **Important symbols/configuration seen**
  - Global headers per block: `FIPSversion`, `RAND = HASH-DRBG`, `Digest` (`SHA-384` and mostly `SHA-512` in this slice), `PredictionResistance = 1`, `GenerateBits` (`1536` or `2048`).
  - Per-case fields (`.0` to `.14`): `Entropy.N`, `Nonce.N`, optional `PersonalisationString.N`, optional `AdditionalInputA/B.N`, `EntropyPredictionResistanceA/B.N`, `Output.N`.
  - `FIPSversion = <=3.1.0` appears on some sections, indicating version-scoped expectations.

- **Dependencies**
  - Relies on EVP RAND test harness parsing this text format.
  - Depends on HASH-DRBG implementations and digest backends (SHA-384/SHA-512) producing deterministic outputs for fixed seeds/inputs.
  - Likely aligned to NIST-style DRBG vector structure.

- **Integration role**
  - Acts as an oracle dataset for regression testing: ensures provider/EVP RAND behavior remains stable across algorithm options, personalization/additional-input modes, and prediction-resistance reseeding paths.

- **Risks / fragility**
  - Very large static vectors are error-prone (single hex typo can invalidate cases).
  - Strict parser sensitivity: malformed separators/indices or truncated lines break tests.
  - Version-gated expectations (`FIPSversion`) can become stale across provider/FIPS behavior changes.
  - This chunk itself is incomplete, so standalone interpretation/validation is unsafe.

- **Study notes**
  - Field pattern maps cleanly to DRBG lifecycle: instantiate (`Entropy`+`Nonce`+optional personalization), generate with PR reseed A/B entropy and optional additional inputs, compare `Output`.
  - `GenerateBits` implies expected output size (`1536` bits = 192 bytes, `2048` bits = 256 bytes), useful for quick sanity checks on hex length.
  - Repeated `.0`–`.14` suites suggest broad scenario coverage rather than one-off edge cases.

### Chunk 26: `chunk-91bb1bd1c8b7-00026-of-00031`

## Chunk Notes — `sources/security/openssl/test/recipes/30-test_evp_data/evprand.txt` (chunk-91bb1bd1c8b7-00026-of-00031)

### Purpose
This chunk is test-vector data for EVP RAND DRBG validation, focused on `HASH-DRBG` under FIPS-gated expectations (`FIPSversion = <=3.1.0`). It defines deterministic known-answer cases for prediction-resistance behavior.

### Important fields / configuration
- `RAND = HASH-DRBG`
- `Digest` variants in this chunk:
  - `SHA-512/224` with `GenerateBits = 896`
  - later `SHA-512/256` with `GenerateBits = 1024`
- `PredictionResistance = 1` throughout (PR enabled).
- Per-case indexed inputs/outputs (`.0` … `.14`), including:
  - `Entropy`, `Nonce`
  - optional `PersonalisationString`
  - optional `AdditionalInputA` / `AdditionalInputB`
  - `EntropyPredictionResistanceA` / `EntropyPredictionResistanceB`
  - expected `Output`

### Dependencies and integration role
- Data-format dependency: EVP test parser for RAND vectors (key-value block format with indexed fields).
- Crypto dependency: OpenSSL HASH-DRBG implementation and digest backends for SHA-512 truncated variants.
- Integration role: feeds the `30-test_evp_data` RAND recipe as static oracle data; test code compares produced bytes with `Output.*`.

### Risks / maintenance concerns
- High fragility: single hex typo breaks deterministic assertions.
- Format coupling: parser expects exact key names/indexing; schema drift causes silent coverage loss or parse failures.
- Version gating (`<=3.1.0`) can hide vectors from newer FIPS behavior, potentially reducing forward coverage if not mirrored elsewhere.
- Large repetitive blocks are hard to review manually; accidental duplication or truncation is easy.
- This chunk is partial (starts/ends mid-stream), so local consistency cannot be fully validated without neighboring chunks.

### Study notes
- Treat each numbered case as a full DRBG scenario with controlled entropy/nonce and expected generate output.
- Compare blocks with/without `PersonalisationString` and `AdditionalInput*` to understand which code paths are exercised.
- The digest/bit-length switch (`SHA-512/224`→`SHA-512/256`, `896`→`1024`) indicates matrix-style coverage across hash variants and output sizes.

### Chunk 27: `chunk-91bb1bd1c8b7-00027-of-00031`

## CHUNK: `sources/security/openssl/test/recipes/30-test_evp_data/evprand.txt` (partial)

- **Purpose:** Data-driven known-answer vectors for OpenSSL EVP RAND DRBG tests, focused here on **prediction-resistance** behavior (reseed-on-generate paths) for `HASH-DRBG` and `HMAC-DRBG`.
- **What this chunk covers:** Large blocks of indexed test cases (`.0`–`.14`) with fixed hex inputs/outputs for:
  - `RAND = HASH-DRBG`, `Digest = SHA-512/256`, `GenerateBits = 1024`
  - `RAND = HMAC-DRBG`, `Digest = SHA-1`, `GenerateBits = 640`
  - `RAND = HMAC-DRBG`, `Digest = SHA-224`, `GenerateBits = 896`
  - Several blocks are gated by `FIPSversion = <=3.1.0`.
- **Important symbols/configuration:**
  - Scenario headers: `FIPSversion`, `RAND`, `Digest`, `PredictionResistance`, `GenerateBits`, optional `Title`.
  - Per-case inputs: `Entropy.N`, `Nonce.N`, optional `PersonalisationString.N`, optional `AdditionalInputA/B.N`, `EntropyPredictionResistanceA/B.N`.
  - Expected result: `Output.N` (length matches `GenerateBits`).
- **Dependencies & integration role:** Consumed by OpenSSL’s EVP test recipe/parser (`evp_test`-style data files). This file is effectively a compliance/regression corpus ensuring deterministic DRBG outputs for specific provider/version behavior.
- **Risks / maintenance concerns:**
  - Extremely brittle format: one malformed hex string or index misalignment breaks tests.
  - `FIPSversion <=3.1.0` gates can become stale as provider behavior evolves.
  - High copy/paste density increases silent human-error risk.
  - Chunk ends mid-entry (`Entropy.13 ... E`), so this view is incomplete and should not be used alone to validate that block.
- **Study notes:** Treat each header block as a separate test context, then each `.N` entry as an independent vector. `A/B` fields model two PR-enabled generate phases (with fresh entropy each time), and optional `PersonalisationString`/`AdditionalInput` variants broaden coverage of DRBG state-update paths.

### Chunk 28: `chunk-91bb1bd1c8b7-00028-of-00031`

## CHUNK Notes — `sources/security/openssl/test/recipes/30-test_evp_data/evprand.txt` (chunk-91bb1bd1c8b7-00028-of-00031)

### Purpose
This chunk is a large block of **KAT-style test vectors** for `EVP_RAND` DRBG testing, specifically **`HMAC-DRBG`** with `PredictionResistance = 1`.  
It encodes deterministic inputs/outputs for regression and FIPS-compat validation in OpenSSL test recipes.

### Important symbols / configuration in this chunk
- Section-level keys:
  - `FIPSversion = <=3.1.0` (present in many groups)
  - `RAND = HMAC-DRBG`
  - `Digest = SHA-224` / `SHA-256` / `SHA-384`
  - `PredictionResistance = 1`
  - `GenerateBits = 896` / `1024` / `1536`
- Per-case indexed fields (`.0` … `.14`):
  - `Entropy.N`, `Nonce.N`
  - Optional `PersonalisationString.N`
  - Optional `AdditionalInputA.N`, `AdditionalInputB.N`
  - `EntropyPredictionResistanceA.N`, `EntropyPredictionResistanceB.N`
  - `Output.N`

### Dependencies
- Depends on OpenSSL’s EVP test-data parser format (`key = value`, indexed case naming).
- Consumed by test harness in `test/recipes/30-test_evp_data` (via EVP/RAND data-driven tests).
- Semantically tied to DRBG implementation behavior and FIPS/provider policy gates.

### Integration role
- Acts as a **golden output source** for DRBG behavior under fixed entropy/additional-input/personalization combinations.
- Covers multiple digest variants and input-shape permutations, ensuring the RAND provider path remains stable across compatible versions.

### Risks / maintenance concerns
- Very brittle: any cryptographic behavior change (provider, digest handling, reseed semantics, FIPS changes) can invalidate many vectors.
- High accidental-edit risk due to size and repetitive hex fields.
- Version gating (`<=3.1.0`) suggests expected-output divergence across releases; mis-scoping can cause false failures.
- Chunk ends mid-stream (partial file view), so case completeness must be checked in full file.

### Study notes
- Parse by section headers (`RAND`, `Digest`, `GenerateBits`) and case indices resetting to `.0`.
- Output size matches `GenerateBits` (e.g., 896/1024/1536-bit outputs).
- This chunk primarily exercises **prediction-resistance reseed paths** with and without personalization/additional input across SHA-224/256/384.

### Chunk 29: `chunk-91bb1bd1c8b7-00029-of-00031`

## Chunk Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evprand.txt` (chunk-91bb1bd1c8b7-00029-of-00031)

### Purpose
This chunk is test-vector data for OpenSSL EVP RAND tests, specifically deterministic expected outputs for `HMAC-DRBG` under prediction-resistance mode.  
It is data-only (no executable logic), used to verify RNG behavior matches known-answer vectors.

### Important symbols / configuration seen
- Repeated section headers:
  - `FIPSversion = <=3.1.0`
  - `RAND = HMAC-DRBG`
  - `Digest = SHA-384` and later `Digest = SHA-512`
  - `PredictionResistance = 1`
  - `GenerateBits = 1536` (SHA-384 blocks) and `GenerateBits = 2048` (SHA-512 blocks)
- Per-case indexed fields (`.0` … `.14`):
  - `Entropy.N`
  - `Nonce.N`
  - Optional `PersonalisationString.N`
  - Optional `AdditionalInputA.N` / `AdditionalInputB.N`
  - `EntropyPredictionResistanceA.N` / `EntropyPredictionResistanceB.N`
  - `Output.N`

### Dependencies
- Parsed by OpenSSL test harness for EVP RAND recipe data files.
- Semantically depends on:
  - EVP RAND HMAC-DRBG implementation
  - Digest backend behavior for SHA-384/SHA-512
  - FIPS-version-conditional test selection (`<=3.1.0`)

### Integration role
- Acts as regression/compatibility fixture for DRBG known-answer tests.
- Confirms exact output stability for specific seeds/nonces/personalization/additional-input permutations, especially with prediction-resistance reseeding paths.

### Risks
- High brittleness: any byte/hex typo breaks deterministic KAT comparisons.
- Formatting sensitivity: index mismatches, missing fields, or accidental wraps corrupt case parsing.
- Chunk boundaries here are mid-stream (starts/ends inside records), so edits without full-file context are risky.
- Version guard (`FIPSversion <=3.1.0`) can become stale or ambiguous if harness semantics evolve.

### Study notes
- Treat this as canonical fixture data, not “refactorable” text.
- Verify case completeness by index grouping before/after edits.
- When auditing failures, first map by `(Digest, GenerateBits, case index)` and check presence/absence of `PersonalisationString` and `AdditionalInput*` fields, since scenarios are intentionally mixed.

### Chunk 30: `chunk-91bb1bd1c8b7-00030-of-00031`

### `sources/security/openssl/test/recipes/30-test_evp_data/evprand.txt` (chunk `91bb1bd1c8b7-00030-of-00031`)

**Purpose**
- This chunk is a large set of deterministic test vectors for `EVP_RAND` DRBG testing, specifically `HMAC-DRBG`.
- It encodes known-answer cases: fixed entropy/nonce/additional-input/personalization inputs with expected `Output.N`.

**Key symbols/configuration in this chunk**
- Block-level config keys:
  - `RAND = HMAC-DRBG`
  - `Digest = SHA-512` and later `Digest = SHA-512/224`
  - `PredictionResistance = 1`
  - `GenerateBits = 2048` (SHA-512 blocks) and `GenerateBits = 896` (SHA-512/224 blocks)
  - `FIPSversion = <=3.1.0` appears before SHA-512/224 sections.
- Per-test-case indexed fields (`.0` … `.14`):
  - `Entropy.N`, `Nonce.N`
  - Optional `PersonalisationString.N`
  - Optional `AdditionalInputA.N` / `AdditionalInputB.N`
  - `EntropyPredictionResistanceA.N` / `EntropyPredictionResistanceB.N`
  - `Output.N`

**Dependencies and integration role**
- Depends on OpenSSL test harness logic that parses this key/value format (recipe `30-test_evp_data` flow).
- Validates `HMAC-DRBG` behavior under EVP RAND with:
  - prediction resistance reseeding paths,
  - multiple digest backends,
  - optional personalization/additional-input permutations,
  - FIPS-version-scoped expected outputs.
- This file is data-only, but tightly coupled to DRBG implementation semantics and parser expectations.

**Risks / maintenance concerns**
- Very high brittleness: single-character drift in vectors or keys can break many KATs.
- Version-gated vectors (`FIPSversion <=3.1.0`) risk stale expectations if behavior changes across FIPS/provider versions.
- Large repetitive structure increases copy/paste and indexing mismatch risk (`.N` fields must align).
- Chunk is partial (starts/ends mid-stream), so local continuity/integrity cannot be verified from this slice alone.

**Study notes**
- Treat each `RAND=...` header as a new vector block with shared config.
- Validate output size sanity against `GenerateBits` when auditing.
- Track optional fields carefully: some blocks include personalization/additional input, some omit them.
- For debugging failures, compare failing case index `N` across all inputs (`Entropy`, `Nonce`, PR entropy, optional additional inputs) before comparing output bytes.

### Chunk 31: `chunk-91bb1bd1c8b7-00031-of-00031`

### CHUNK Notes — `sources/security/openssl/test/recipes/30-test_evp_data/evprand.txt` (chunk-91bb1bd1c8b7-00031-of-00031)

**Purpose**
- This chunk is a large set of deterministic EVP_RAND test vectors and policy checks for DRBGs in FIPS mode.
- It validates output reproducibility for `HMAC-DRBG` / `HASH-DRBG` under specific entropy/nonce/additional-input/personality inputs, plus FIPS compliance behavior for digest selection.

**Important symbols/configuration in this chunk**
- Core keys repeated across cases: `FIPSversion`, `RAND`, `Digest`, `PredictionResistance`, `GenerateBits`, `Entropy.N`, `Nonce.N`, `PersonalisationString.N`, `AdditionalInputA/B.N`, `EntropyPredictionResistanceA/B.N`, `Output.N`.
- Version gating:
  - `FIPSversion = <=3.1.0` for many legacy vectors.
  - `FIPSversion = >=3.1.0` and `>=3.4.0` for newer policy/indicator behavior.
- Compliance-result fields:
  - `Result = EVP_RAND_CTX_set_params`
  - `Reason = digest not allowed`
  - `Unapproved = 1`
  - `CtrlInit = digest-check:0` (explicitly bypasses digest restriction for unapproved operation tests).

**Dependencies**
- Parsed by OpenSSL EVP test recipe machinery (`30-test_evp_data` framework).
- Depends on EVP RAND implementations (`HASH-DRBG`, `HMAC-DRBG`) and FIPS provider policy logic.
- For `>=3.4.0` entries, depends on FIPS indicator callback/reporting paths.

**Integration role**
- Acts as a regression corpus ensuring DRBG behavior is stable and standards-aligned across FIPS provider versions.
- Confirms truncated-digest policy transitions: rejected in approved mode, optionally allowed only when explicit unapproved controls are set.

**Risks / maintenance concerns**
- Very high-volume hex vectors are fragile to manual edits; one byte drift breaks determinism.
- Version-gated behavior can silently go stale if provider policy changes without updating vector expectations.
- `Reason` strings are assertion-sensitive; wording changes can cause test failures without semantic regressions.
- Mixed approved/unapproved test intent in one file requires careful review to avoid misreading policy expectations.

**Study notes**
- Case numbering (`.0` … `.14`) denotes independent vector instances within one parameter block.
- Distinguish “functional vector tests” from “policy rejection tests” by presence of `Result`/`Reason`.
- `CtrlInit = digest-check:0` is the key knob to understand why otherwise disallowed digests are accepted in designated unapproved tests.
