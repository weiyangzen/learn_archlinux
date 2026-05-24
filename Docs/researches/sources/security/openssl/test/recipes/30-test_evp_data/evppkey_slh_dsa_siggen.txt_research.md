# Research: sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt`
Chunk count: 80

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt/chunk-9dbf75d2e011-00001-of-00080_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt/chunk-9dbf75d2e011-00002-of-00080_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt/chunk-9dbf75d2e011-00003-of-00080_research.md` |
| 4 | 786432-1048576 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt/chunk-9dbf75d2e011-00004-of-00080_research.md` |
| 5 | 1048576-1310720 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt/chunk-9dbf75d2e011-00005-of-00080_research.md` |
| 6 | 1310720-1572864 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt/chunk-9dbf75d2e011-00006-of-00080_research.md` |
| 7 | 1572864-1835008 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt/chunk-9dbf75d2e011-00007-of-00080_research.md` |
| 8 | 1835008-2097152 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt/chunk-9dbf75d2e011-00008-of-00080_research.md` |
| 9 | 2097152-2359296 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt/chunk-9dbf75d2e011-00009-of-00080_research.md` |
| 10 | 2359296-2621440 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt/chunk-9dbf75d2e011-00010-of-00080_research.md` |
| 11 | 2621440-2883584 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt/chunk-9dbf75d2e011-00011-of-00080_research.md` |
| 12 | 2883584-3145728 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt/chunk-9dbf75d2e011-00012-of-00080_research.md` |
| 13 | 3145728-3407872 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt/chunk-9dbf75d2e011-00013-of-00080_research.md` |
| 14 | 3407872-3670016 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt/chunk-9dbf75d2e011-00014-of-00080_research.md` |
| 15 | 3670016-3932160 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt/chunk-9dbf75d2e011-00015-of-00080_research.md` |
| 16 | 3932160-4194304 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt/chunk-9dbf75d2e011-00016-of-00080_research.md` |
| 17 | 4194304-4456448 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt/chunk-9dbf75d2e011-00017-of-00080_research.md` |
| 18 | 4456448-4718592 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt/chunk-9dbf75d2e011-00018-of-00080_research.md` |
| 19 | 4718592-4980736 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt/chunk-9dbf75d2e011-00019-of-00080_research.md` |
| 20 | 4980736-5242880 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt/chunk-9dbf75d2e011-00020-of-00080_research.md` |
| 21 | 5242880-5505024 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt/chunk-9dbf75d2e011-00021-of-00080_research.md` |
| 22 | 5505024-5767168 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt/chunk-9dbf75d2e011-00022-of-00080_research.md` |
| 23 | 5767168-6029312 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt/chunk-9dbf75d2e011-00023-of-00080_research.md` |
| 24 | 6029312-6291456 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt/chunk-9dbf75d2e011-00024-of-00080_research.md` |
| 25 | 6291456-6553600 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt/chunk-9dbf75d2e011-00025-of-00080_research.md` |
| 26 | 6553600-6815744 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt/chunk-9dbf75d2e011-00026-of-00080_research.md` |
| 27 | 6815744-7077888 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt/chunk-9dbf75d2e011-00027-of-00080_research.md` |
| 28 | 7077888-7340032 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt/chunk-9dbf75d2e011-00028-of-00080_research.md` |
| 29 | 7340032-7602176 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt/chunk-9dbf75d2e011-00029-of-00080_research.md` |
| 30 | 7602176-7864320 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt/chunk-9dbf75d2e011-00030-of-00080_research.md` |
| 31 | 7864320-8126464 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt/chunk-9dbf75d2e011-00031-of-00080_research.md` |
| 32 | 8126464-8388608 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt/chunk-9dbf75d2e011-00032-of-00080_research.md` |
| 33 | 8388608-8650752 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt/chunk-9dbf75d2e011-00033-of-00080_research.md` |
| 34 | 8650752-8912896 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt/chunk-9dbf75d2e011-00034-of-00080_research.md` |
| 35 | 8912896-9175040 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt/chunk-9dbf75d2e011-00035-of-00080_research.md` |
| 36 | 9175040-9437184 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt/chunk-9dbf75d2e011-00036-of-00080_research.md` |
| 37 | 9437184-9699328 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt/chunk-9dbf75d2e011-00037-of-00080_research.md` |
| 38 | 9699328-9961472 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt/chunk-9dbf75d2e011-00038-of-00080_research.md` |
| 39 | 9961472-10223616 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt/chunk-9dbf75d2e011-00039-of-00080_research.md` |
| 40 | 10223616-10485760 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt/chunk-9dbf75d2e011-00040-of-00080_research.md` |
| 41 | 10485760-10747904 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt/chunk-9dbf75d2e011-00041-of-00080_research.md` |
| 42 | 10747904-11010048 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt/chunk-9dbf75d2e011-00042-of-00080_research.md` |
| 43 | 11010048-11272192 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt/chunk-9dbf75d2e011-00043-of-00080_research.md` |
| 44 | 11272192-11534336 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt/chunk-9dbf75d2e011-00044-of-00080_research.md` |
| 45 | 11534336-11796480 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt/chunk-9dbf75d2e011-00045-of-00080_research.md` |
| 46 | 11796480-12058624 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt/chunk-9dbf75d2e011-00046-of-00080_research.md` |
| 47 | 12058624-12320768 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt/chunk-9dbf75d2e011-00047-of-00080_research.md` |
| 48 | 12320768-12582912 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt/chunk-9dbf75d2e011-00048-of-00080_research.md` |
| 49 | 12582912-12845056 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt/chunk-9dbf75d2e011-00049-of-00080_research.md` |
| 50 | 12845056-13107200 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt/chunk-9dbf75d2e011-00050-of-00080_research.md` |
| 51 | 13107200-13369344 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt/chunk-9dbf75d2e011-00051-of-00080_research.md` |
| 52 | 13369344-13631488 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt/chunk-9dbf75d2e011-00052-of-00080_research.md` |
| 53 | 13631488-13893632 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt/chunk-9dbf75d2e011-00053-of-00080_research.md` |
| 54 | 13893632-14155776 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt/chunk-9dbf75d2e011-00054-of-00080_research.md` |
| 55 | 14155776-14417920 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt/chunk-9dbf75d2e011-00055-of-00080_research.md` |
| 56 | 14417920-14680064 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt/chunk-9dbf75d2e011-00056-of-00080_research.md` |
| 57 | 14680064-14942208 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt/chunk-9dbf75d2e011-00057-of-00080_research.md` |
| 58 | 14942208-15204352 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt/chunk-9dbf75d2e011-00058-of-00080_research.md` |
| 59 | 15204352-15466496 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt/chunk-9dbf75d2e011-00059-of-00080_research.md` |
| 60 | 15466496-15728640 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt/chunk-9dbf75d2e011-00060-of-00080_research.md` |
| 61 | 15728640-15990784 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt/chunk-9dbf75d2e011-00061-of-00080_research.md` |
| 62 | 15990784-16252928 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt/chunk-9dbf75d2e011-00062-of-00080_research.md` |
| 63 | 16252928-16515072 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt/chunk-9dbf75d2e011-00063-of-00080_research.md` |
| 64 | 16515072-16777216 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt/chunk-9dbf75d2e011-00064-of-00080_research.md` |
| 65 | 16777216-17039360 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt/chunk-9dbf75d2e011-00065-of-00080_research.md` |
| 66 | 17039360-17301504 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt/chunk-9dbf75d2e011-00066-of-00080_research.md` |
| 67 | 17301504-17563648 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt/chunk-9dbf75d2e011-00067-of-00080_research.md` |
| 68 | 17563648-17825792 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt/chunk-9dbf75d2e011-00068-of-00080_research.md` |
| 69 | 17825792-18087936 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt/chunk-9dbf75d2e011-00069-of-00080_research.md` |
| 70 | 18087936-18350080 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt/chunk-9dbf75d2e011-00070-of-00080_research.md` |
| 71 | 18350080-18612224 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt/chunk-9dbf75d2e011-00071-of-00080_research.md` |
| 72 | 18612224-18874368 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt/chunk-9dbf75d2e011-00072-of-00080_research.md` |
| 73 | 18874368-19136512 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt/chunk-9dbf75d2e011-00073-of-00080_research.md` |
| 74 | 19136512-19398656 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt/chunk-9dbf75d2e011-00074-of-00080_research.md` |
| 75 | 19398656-19660800 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt/chunk-9dbf75d2e011-00075-of-00080_research.md` |
| 76 | 19660800-19922944 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt/chunk-9dbf75d2e011-00076-of-00080_research.md` |
| 77 | 19922944-20185088 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt/chunk-9dbf75d2e011-00077-of-00080_research.md` |
| 78 | 20185088-20447232 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt/chunk-9dbf75d2e011-00078-of-00080_research.md` |
| 79 | 20447232-20709376 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt/chunk-9dbf75d2e011-00079-of-00080_research.md` |
| 80 | 20709376-20844910 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt/chunk-9dbf75d2e011-00080-of-00080_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-9dbf75d2e011-00001-of-00080`

## CHUNK Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt` (partial)

### Purpose
- ACVP-derived conformance vectors for **SLH-DSA SHA2-128f** signature generation in OpenSSL EVP tests.
- Verifies deterministic `Sign-Message` behavior against fixed known-answer outputs, including FIPS-version-gated behavior.

### Important Symbols / Configuration
- `PrivateKeyRaw = <id>:SLH-DSA-SHA2-128f:<hex>`  
  - Defines named raw private keys (seen: `SLH_DSA_SHA2_128f_1` through `_5` in this chunk).
- `FIPSversion = >=3.5.0` / `>=3.6.0`  
  - Gates vector applicability by FIPS provider version.
- `Sign-Message = SLH-DSA-SHA2-128f:<key-id>`  
  - Test operation and key binding.
- `Extended-Test = 1`  
  - Marks larger/extended vectors.
- `Input = <hex>`, `Output = <hex>`  
  - Message and expected signature KAT values (very large for this algorithm family).
- `Ctrl = deterministic:1`  
  - Forces deterministic signature generation.
- `Ctrl = message-encoding:1`  
  - Enables message-encoding mode used by these vectors.
- `Ctrl = hexcontext-string:<hex>`  
  - Context string input (empty in one case, non-empty in others).
- `Security-Category = 1`  
  - Appears with `>=3.6.0` case; adds explicit parameterization for that provider behavior.

### Dependencies
- OpenSSL EVP test harness/parser for `30-test_evp_data` recipe files.
- Provider implementation for SLH-DSA (default/FIPS), including control handling (`deterministic`, `message-encoding`, context string, security category).
- ACVP/NIST projection source noted in header (`internalProjection.json`, version 53).

### Integration Role
- Acts as regression/KAT corpus for SLH-DSA sigGen path.
- Ensures compatibility with ACVP expectations and captures version-specific FIPS semantics (notably 3.5 vs 3.6 gating and extra fields).

### Risks / Fragility
- Extremely large hex vectors are hard to review and easy to corrupt with minor edits.
- Duplicated long cases across version gates increase maintenance and merge-conflict risk.
- Misordered or misplaced `Ctrl`/parameter lines can silently alter test meaning.
- Parser/provider changes around context/security-category handling may cause subtle failures.

### Study Notes
- File follows EVP test stanza pattern: key definitions + operation blocks with controls and expected outputs.
- For SLH-DSA-128f, very large signature blobs are expected; do not infer corruption from size alone.
- The `>=3.6.0` block appears to codify newer parameter requirements while retaining same core KAT style.

### Chunk 2: `chunk-9dbf75d2e011-00002-of-00080`

### CHUNK: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt` (chunk-00002)

**Purpose**
- This chunk is test-vector data for EVP_PKEY signing tests, specifically SLH-DSA parameter sets.
- It defines deterministic signature-generation cases with fixed keys, inputs, controls, and expected outputs.

**What appears in this chunk**
- Multiple case blocks with directives like:
  - `PrivateKeyRaw = <label>:<alg-name>:<hex>`
  - `FIPSversion = >=3.5.0`
  - `Sign-Message = <alg-name>:<key-label>`
  - `Input = <hex>`
  - `Output = <hex>`
  - `Ctrl = deterministic:1`
  - `Ctrl = message-encoding:1`
  - `Ctrl = hexcontext-string:<hex>`
  - Optional `Extended-Test = 1`
- Algorithms visible here include:
  - `SLH-DSA-SHA2-128f` (e.g., labels `_6`, `_7`)
  - `SLH-DSA-SHA2-192f` (e.g., labels `_20`, `_21`, `_22`)

**Important symbols/config behavior**
- `deterministic:1` suggests signatures are expected to be reproducible for vector matching.
- `message-encoding:1` and `hexcontext-string` indicate message/context handling is part of what’s being validated.
- `FIPSversion >=3.5.0` gates these vectors to builds/providers with the required FIPS capability/version.

**Dependencies**
- Depends on OpenSSL EVP test recipe infrastructure that parses these key-value directives.
- Depends on SLH-DSA support in the active provider(s), and on FIPS-capable builds for gated cases.

**Integration role**
- Serves as regression coverage for SLH-DSA signing behavior under deterministic and context-bound settings.
- Helps ensure provider and EVP-layer consistency for post-quantum signature paths.

**Risks / maintenance concerns**
- Very large hex blobs are fragile: a single character error invalidates vectors.
- Chunk begins/ends mid-stream, so record boundaries are easy to misread during manual edits.
- Version-gated tests may be silently skipped in some environments, reducing effective coverage.

**Study notes**
- Treat this file as structured data, not prose; verify by directive boundaries.
- When auditing failures, first check `Ctrl` fields and exact key-label/algorithm pairing before suspecting implementation bugs.
- Because this is a partial chunk, confirm neighboring chunks for full case start/end and any shared setup context.

### Chunk 3: `chunk-9dbf75d2e011-00003-of-00080`

## `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt` (chunk `9dbf75d2e011-00003-of-00080`)

**Purpose**
- This chunk is part of OpenSSL EVP test-vector data for **SLH-DSA signature generation** (`siggen`).
- It contains long known-answer style cases mapping `Input` message bytes to expected `Output` signatures for `SLH-DSA-SHA2-192f`.

**Important symbols/configuration seen**
- `PrivateKeyRaw = <case-id>:SLH-DSA-SHA2-192f:<hex>` defines per-case raw private keys.
- `Sign-Message = SLH-DSA-SHA2-192f:<case-id>` binds operation + key case.
- `Ctrl = deterministic:1` requests deterministic signing behavior for reproducible vectors.
- `Ctrl = message-encoding:1` and `Ctrl = hexcontext-string:<hex>` add algorithm/context controls for these sign operations.
- `FIPSversion = >=3.5.0` gates execution to newer FIPS-capable versions.
- `Extended-Test = 1` marks these as extended/large tests.
- Repeated `Input = <hex>` / `Output = <hex>` pairs are the core KAT payloads.

**Dependencies and integration role**
- Consumed by the EVP test harness in recipe `30-test_evp_data`; parsed as structured test records.
- Depends on SLH-DSA support in providers and the EVP_PKEY control path.
- Version gate indicates reliance on behavior/config introduced by FIPS 3.5.0+.

**Risks**
- Chunk begins/ends mid-stream, so boundary integrity matters; any truncation/newline corruption breaks parsing.
- Extremely large hex blobs increase risk of copy/edit mistakes and difficult diff review.
- Deterministic/context controls are provider-sensitive; mismatches can cause false negatives.
- `FIPSversion` gating can hide regressions when run on older environments (tests skipped).

**Study notes**
- Treat this file as data-driven KAT definitions rather than logic code.
- For debugging failures, first verify: selected case-id, parsed `Ctrl` options, and exact hex length of `Input`/`Output`.
- Compare failures against version/provider selection before suspecting algorithm implementation bugs.

### Chunk 4: `chunk-9dbf75d2e011-00004-of-00080`

### Chunk Research Notes: `evppkey_slh_dsa_siggen.txt` (partial view)

**Purpose**
- This chunk is a data-driven test vector segment for SLH-DSA signature generation in OpenSSL EVP tests.
- It defines expected signing outputs for specific SLH-DSA parameter sets, including deterministic/context-aware signing behavior.

**Important symbols / configuration fields**
- `PrivateKeyRaw = <case-id>:<alg-name>:<hex-key>`: inline private key material for each test case.
- `FIPSversion = >=3.5.0`: gates these vectors to FIPS-capable builds/version scope.
- `Sign-Message = <alg-name>:<key-id>`: binds algorithm + key alias for the sign operation.
- `Input = <hex>`: message bytes to sign (both short and very large inputs appear).
- `Output = <hex>`: expected signature bytes.
- `Ctrl = deterministic:1`: requires deterministic signing mode.
- `Ctrl = message-encoding:1`: enforces message-encoding behavior in signing path.
- `Ctrl = hexcontext-string:<hex or empty>`: explicit signing context (non-empty and empty cases both appear).
- `Extended-Test = 1`: marks longer/expanded vector cases.

**Observed algorithm coverage in this chunk**
- `SLH-DSA-SHA2-192f` case(s), e.g. `SLH_DSA_SHA2_192f_26`.
- `SLH-DSA-SHA2-256f` case(s), e.g. `SLH_DSA_SHA2_256f_39`, `_40`.

**Dependencies**
- OpenSSL EVP test harness/parser for `evppkey_*` recipe files.
- SLH-DSA implementation/provider support (including deterministic + context controls).
- FIPS-capable configuration matching the `>=3.5.0` gate.

**Integration role**
- Acts as oracle data for recipe-based regression tests (`30-test_evp_data` flow).
- Verifies exact byte-level reproducibility of SLH-DSA signatures under specific controls and contexts.
- Confirms algorithm-name routing and parameter-set handling in EVP PKEY operations.

**Risks / maintenance concerns**
- Very large hex blobs are brittle and hard to review; easy to introduce truncation/copy errors.
- Deterministic expected outputs can break if implementation semantics change (context handling, encoding rules, provider behavior).
- Format sensitivity: minor field/name/order mistakes can cause parser/test failures.
- High merge-conflict likelihood in monolithic vector files.

**Study notes**
- Treat this as structured test DSL, not prose: parse by case boundaries around `PrivateKeyRaw`/`Sign-Message`/`Input`/`Output`.
- Track control combinations (`deterministic`, `message-encoding`, `hexcontext-string`) as the key behavioral axis.
- Distinguish normal vs `Extended-Test` vectors when debugging failures/perf differences.

### Chunk 5: `chunk-9dbf75d2e011-00005-of-00080`

## Chunk Analysis: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt` (bytes 1048576–1310720)

### Purpose
This chunk is a **test-vector payload** for EVP_PKEY signature generation tests, specifically for **SLH-DSA-SHA2-256f**.  
It encodes deterministic signing cases with fixed key/message/context and expected signature output.

### Important symbols/configuration seen
- `Ctrl = deterministic:1`  
  Forces deterministic signature behavior for reproducible vectors.
- `Ctrl = message-encoding:1`  
  Enables message-encoding mode for SLH-DSA test execution.
- `Ctrl = hexcontext-string:<hex...>` and later empty `hexcontext-string:`  
  Tests both non-empty and empty context handling.
- `PrivateKeyRaw = SLH_DSA_SHA2_256f_41 ...` / `_42 ...`  
  Raw private key material and case IDs.
- `FIPSversion = >=3.5.0`  
  Gates execution to FIPS configurations/version paths that support this.
- `Sign-Message = SLH-DSA-SHA2-256f:<case-id>`  
  Declares signing operation for each vector.
- `Extended-Test = 1`  
  Marks heavy/extended vectors.
- `Input = <hex message>`  
  Message bytes to sign.
- `Output = <hex signature>`  
  Expected deterministic signature bytes.

### Dependencies and integration role
- Consumed by OpenSSL’s **EVP test recipe framework** (`evp_test`-style parser for key/op/vector directives).
- Depends on SLH-DSA implementation being available in relevant provider(s), including FIPS-gated paths.
- Acts as a regression anchor for:
  - deterministic signing behavior
  - context-string processing
  - raw key import + sign pipeline correctness

### Risks / fragility
- Very large hex blobs are easy to corrupt (whitespace/line breaks/truncation).
- Deterministic vectors are sensitive to any internal encoding/randomness-path changes.
- Version/FIPS gating can create “works here, skipped/fails there” outcomes.
- This chunk is partial; missing surrounding metadata could affect parse assumptions.

### Study notes
- The chunk clearly contains at least two full vector blocks (`..._41`, `..._42`) and likely many similar cases around them.
- Useful quick checks when debugging:
  1. Verify `Ctrl` options are actually applied by the test harness.
  2. Confirm context parsing for both populated and empty `hexcontext-string`.
  3. Confirm deterministic mode is not bypassed by provider-specific behavior.

### Chunk 6: `chunk-9dbf75d2e011-00006-of-00080`

## CHUNK Notes — `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt` (chunk-00006)

**Purpose**
- This chunk is data-driven test content for EVP PKEY signature generation, specifically `SLH-DSA-SHA2-256f`.
- It contains large known-answer-style vectors for signing, not executable logic.

**Important Symbols / Configuration Seen**
- `PrivateKeyRaw = <label>:SLH-DSA-SHA2-256f:<hex>`  
  - Two entries appear in this chunk: `SLH_DSA_SHA2_256f_43` and `..._44`.
- `FIPSversion = >=3.5.0`  
  - Gates these vectors to FIPS-capable builds at/after that version threshold.
- `Sign-Message = SLH-DSA-SHA2-256f:<key_label>`  
  - Binds operation to algorithm + named key entry.
- `Extended-Test = 1`  
  - Marks this as extended/large test data.
- `Ctrl = deterministic:1`
- `Ctrl = message-encoding:1`
- `Ctrl = hexcontext-string:<hex>`
- `Input = <very large hex message>`
- `Output = <very large hex signature>`

**Dependencies**
- Parsed by OpenSSL EVP test recipe infrastructure (`30-test_evp_data` flow / EVP test harness).
- Depends on SLH-DSA provider implementation supporting:
  - raw private key import,
  - deterministic signing mode control,
  - message encoding control,
  - context string handling via hex.

**Integration Role**
- Validates deterministic SLH-DSA signature generation for specific private keys/messages/contexts.
- Acts as regression protection for provider behavior, FIPS gating, and control-parameter handling.

**Risks / Fragility**
- Extremely large inline hex blobs are error-prone (single-character corruption breaks vectors).
- Parser sensitivity: whitespace/newline/field ordering must stay exact.
- Version gating (`FIPSversion >=3.5.0`) can silently skip coverage on mismatched environments.
- Deterministic mode testing may not cover nondeterministic/signing randomness paths.

**Study Notes**
- This chunk is mostly raw vector payload; semantic structure repeats per case.
- Follow-up should inspect neighboring chunks for case boundaries/count and confirm any additional controls/options used across the full file.
- Useful audit focus: how `deterministic`, `message-encoding`, and `hexcontext-string` map to provider API parameters in the EVP test runner.

### Chunk 7: `chunk-9dbf75d2e011-00007-of-00080`

### CHUNK: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt` (partial)

**Purpose**
- This chunk is test-vector data (not executable code) for OpenSSL EVP signing tests of **SLH-DSA** (post-quantum signature) key types.
- It defines known-answer signature generation cases for multiple parameter sets, including `SLH-DSA-SHA2-256f` and `SLH-DSA-SHAKE-128f`.

**Important symbols / configuration fields seen**
- `PrivateKeyRaw = <case-id>:<algorithm>:<hex>`: embeds raw private key material for each test case.
- `Sign-Message = <algorithm>:<case-id>`: invokes EVP signing using the referenced key case.
- `Input = <hex>` / `Output = <hex>`: message and expected signature bytes.
- `Ctrl = deterministic:1`: forces deterministic signing path.
- `Ctrl = message-encoding:1`: enables message-encoding behavior in signing path.
- `Ctrl = hexcontext-string:<hex>`: passes a context string (hex-encoded) into signing controls.
- `FIPSversion = >=3.5.0`: gates execution to FIPS provider versions that support these algorithms.
- `Extended-Test = 1`: marks larger/extended vector cases.

**Dependencies**
- OpenSSL `evp_test` parser/executor (recipe-driven EVP tests).
- EVP_PKEY/provider implementation for SLH-DSA variants.
- FIPS provider capability/version checks (cases may be skipped if unsupported).

**Integration role**
- This file feeds into the `30-test_evp_data` recipe suite; it validates end-to-end EVP sign behavior against fixed vectors.
- It specifically stress-tests parameter handling (determinism, context strings, encoding mode) and large signature/message handling.

**Risks / fragility**
- Very large hex blobs are error-prone (single-character corruption invalidates vectors).
- Format is strict; misplaced separators/whitespace can break parsing.
- `FIPSversion` gating can hide regressions on non-matching environments (tests skip rather than fail).
- Deterministic expectations may become brittle if control semantics change across provider implementations.

**Study notes**
- Treat this as declarative KAT data; behavior is defined by `evp_test` grammar plus EVP control handling.
- For deeper understanding, cross-read `test/evp_test.c` and SLH-DSA provider control handling to see how `deterministic`, `message-encoding`, and `hexcontext-string` are mapped.
- The progression of case IDs (`..._45`, `..._58`–`..._61`) suggests this is a mid/late segment of a larger vector corpus, not a complete file view.

### Chunk 8: `chunk-9dbf75d2e011-00008-of-00080`

### Chunk Notes — `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt` (chunk-9dbf75d2e011-00008-of-00080)

**Purpose**
- This chunk is a large set of deterministic SLH-DSA signature-generation test vectors for OpenSSL’s EVP test harness.
- It encodes known-answer tests: given a fixed private key + controls + input message, output must match an exact signature blob.

**Important symbols / configuration in this chunk**
- `PrivateKeyRaw = <id>:<algorithm>:<hex>`  
  Example ids include `SLH_DSA_SHAKE_128f_62`, `_63`, `_64`, and `SLH_DSA_SHAKE_192f_77`.
- `Sign-Message = <algorithm>:<key-id>` ties signing operation to a defined raw key.
- `Ctrl = deterministic:1` forces reproducible signatures (critical for KAT-style comparisons).
- `Ctrl = message-encoding:1` and `Ctrl = hexcontext-string:<hex>` add explicit signing controls (context/encoding path exercise).
- `FIPSversion = >=3.5.0` and later `>=3.6.0` gate vectors by FIPS provider version.
- `Extended-Test = 1` appears on some cases (extra-path coverage flag in EVP recipe format).
- `Input` / `Output` are very large hex payloads; output size is consistent with SLH-DSA’s large signature format.

**Dependencies**
- OpenSSL `evp_test` recipe parser and `Sign-Message` operation support.
- EVP_PKEY SLH-DSA implementation (`SLH-DSA-SHAKE-128f` / `192f`) in the active provider.
- FIPS provider version-selection logic honoring `FIPSversion` guards.

**Integration role**
- Acts as regression protection for SLH-DSA siggen behavior in EVP tests.
- Verifies byte-exact determinism and control handling (`deterministic`, context-string, message-encoding).
- Version-gated entries help keep expected outputs aligned with provider/FIPS evolution.

**Risks / maintenance concerns**
- Extremely long hex vectors are fragile to truncation, formatting, or copy errors.
- Deterministic KATs are intentionally strict; legitimate internal encoding changes can break tests.
- Version-gated duplicated cases can drift if one branch is updated and another is not.
- This chunk mostly exercises deterministic paths; non-deterministic/randomized behavior is not visible here.

**Study notes**
- Compare these siggen vectors with corresponding sigver recipe(s) to confirm round-trip coverage.
- Trace exact semantics of `message-encoding` and `hexcontext-string` in EVP test parser/provider code.
- Check whether the repeated `SLH_DSA_SHAKE_192f_77` case under `>=3.5.0` and `>=3.6.0` is intentional compatibility locking or version-specific branching.

### Chunk 9: `chunk-9dbf75d2e011-00009-of-00080`

## CHUNK Notes — `evppkey_slh_dsa_siggen.txt` (chunk-9dbf75d2e011-00009-of-00080)

### Purpose
This chunk is a **large block of deterministic SLH-DSA signature-generation test vectors** for OpenSSL EVP test recipes.  
It includes multiple cases for `SLH-DSA-SHAKE-192f` (e.g., IDs `_78`, `_79`, `_80`) with fixed inputs and expected outputs.

### Important Symbols / Configuration Seen
- `Ctrl = deterministic:1`
- `Ctrl = message-encoding:1`
- `Ctrl = hexcontext-string:<hex...>`
- `Security-Category = 3`
- `PrivateKeyRaw = SLH_DSA_SHAKE_192f_<id>:SLH-DSA-SHAKE-192f:<hex key>`
- `FIPSversion = >=3.5.0`
- `Sign-Message = SLH-DSA-SHAKE-192f:SLH_DSA_SHAKE_192f_<id>`
- `Extended-Test = 1`
- `Input = <hex message>`
- `Output = <hex expected signature>`

The chunk begins/ends mid-record in places (because it is a byte-range slice), so some very long hex blobs are partial carry-over from adjacent vectors.

### Dependencies
- OpenSSL EVP test framework (recipe-driven parser/executor).
- SLH-DSA implementation with `SHAKE-192f` parameter set.
- FIPS capability/version gating via `FIPSversion >=3.5.0`.

### Integration Role
- Feeds known-answer tests into the `30-test_evp_data` pipeline.
- Validates that SLH-DSA signing behavior is reproducible under deterministic controls and context-string settings.
- Helps enforce conformance for algorithm/parameter-set handling in EVP_PKEY paths.

### Risks / Fragility
- Extremely long hex payloads are prone to truncation, line-wrap, or copy corruption.
- Chunk-boundary partial records can mislead manual inspection.
- `FIPSversion` gate can cause silent test exclusion on older builds, masking regressions.
- Deterministic mode + context controls are strict; parser/control mismatches could fail vectors even if core signing works.

### Study Notes
- The repeating field template indicates auto-generated vector blocks.
- For understanding behavior, focus on **field semantics** (`Ctrl`, `PrivateKeyRaw`, `Sign-Message`, `Input`, `Output`) rather than raw hex body.
- Verify in full-file context that each vector record is complete and properly delimited before drawing conclusions about failures.

### Chunk 10: `chunk-9dbf75d2e011-00010-of-00080`

## CHUNK: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt` (partial)

**Purpose**
- This chunk is EVP test-data for **SLH-DSA signature generation** KAT-style checks.
- It validates that signing outputs exact expected hex signatures for specific private keys, messages, and controls.

**Observed structure in this chunk**
- Large hex blocks (likely prior/ongoing `Output` or context data), then repeated per-test records:
  - `Ctrl = deterministic:1`
  - `Ctrl = message-encoding:1`
  - `Ctrl = hexcontext-string:<hex>`
  - `PrivateKeyRaw = <label>:<algorithm>:<hex>`
  - `FIPSversion = >=3.5.0` (on many cases)
  - `Sign-Message = <algorithm>:<key-label>`
  - `Extended-Test = 1` (present on some)
  - `Input = <hex message>`
  - `Output = <hex signature>`

**Important symbols/configuration**
- Algorithms seen:
  - `SLH-DSA-SHAKE-192f` (`SLH_DSA_SHAKE_192f_81`, `_82`, `_83`)
  - `SLH-DSA-SHAKE-256f` (`SLH_DSA_SHAKE_256f_96`)
- Deterministic mode is explicitly enabled, making signature output byte-stable for vector comparison.
- `message-encoding:1` and `hexcontext-string` indicate domain/context binding is part of the signed input processing path.
- `FIPSversion >=3.5.0` gates execution to compatible FIPS-capable builds.

**Dependencies and integration role**
- Consumed by OpenSSL’s EVP data-driven test framework (recipe under `30-test_evp_data`).
- Depends on SLH-DSA key/sign implementation and EVP_PKEY sign plumbing, including context-string handling.
- Serves as regression coverage for provider/FIPS behavior and exact output compatibility.

**Risks / maintenance concerns**
- Very large inline vectors are hard to review and easy to corrupt via formatting or truncation.
- Deterministic output checks are brittle to intentional encoding/domain-separation changes.
- FIPS-version gating can hide failures on non-matching environments (tests skipped, not failed).
- Partial chunk begins/ends mid-stream; accidental line-wrap or truncation would break parser expectations.

**Study notes**
- Treat this file as declarative test grammar, not code.
- When debugging failures, first verify:
  1. parser field boundaries (`Ctrl`, `PrivateKeyRaw`, `Input`, `Output`);
  2. algorithm/key label pairing in `Sign-Message`;
  3. deterministic/context controls are applied identically in implementation.

### Chunk 11: `chunk-9dbf75d2e011-00011-of-00080`

## `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt` (chunk `00011/00080`)

### Purpose
This chunk is test-vector data for **EVP SLH-DSA signature generation** (SHAKE-256f parameter set), likely consumed by OpenSSL’s `evp_test` framework in recipe `30-test_evp_data`.

### Important symbols/config seen in this chunk
- `Sign-Message = SLH-DSA-SHAKE-256f:SLH_DSA_SHAKE_256f_96` and `_97`
- `Input = ...` / `Output = ...` very large hex vectors (message and expected signature output)
- `Ctrl = deterministic:1` (forces reproducible signing output)
- `Ctrl = message-encoding:1`
- `Ctrl = hexcontext-string:<hex...>` (explicit context binding for signature domain separation)
- `FIPSversion = >=3.6.0` (for `_96`) and `>=3.5.0` (for `_97`)
- `Security-Category = 5`
- `PrivateKeyRaw = ...` (raw key material for `_97`)
- `Extended-Test = 1` (marks long/heavy vector path)

### Dependencies and integration role
- Depends on EVP/provider support for:
  - `SLH-DSA-SHAKE-256f` key/sign operations
  - control commands above (`deterministic`, context/message-encoding controls)
- Version gates show compatibility differences across FIPS/provider versions.
- Integrates as conformance/regression coverage for deterministic siggen behavior and context-handling correctness.

### Risks / maintenance concerns
- Extremely large inline hex blobs are brittle (hard to review, easy to corrupt by whitespace/newline edits).
- Deterministic outputs can change if algorithm/provider internals or control semantics shift, causing noisy regressions.
- Multiple FIPS gates in one file increase matrix complexity and can hide silent coverage gaps if version predicates are wrong.

### Study notes
- This chunk is mostly payload, not logic; the key value is in the **control metadata** and **version gating** around vectors.
- The `_96` and `_97` cases appear to target slightly different capability/version paths (`>=3.6.0` vs `>=3.5.0`, plus `Extended-Test` and explicit raw key usage).

### Chunk 12: `chunk-9dbf75d2e011-00012-of-00080`

### CHUNK Notes — `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt` (partial)

**Purpose**
- This chunk is part of OpenSSL’s data-driven EVP_PKEY signature-generation tests for **SLH-DSA-SHAKE-256f**.
- It defines very large deterministic sign test vectors (`Input` -> expected `Output`) tied to raw private keys.

**Important symbols / config seen**
- `PrivateKeyRaw = SLH_DSA_SHAKE_256f_98:SLH-DSA-SHAKE-256f:<hex>`
- `PrivateKeyRaw = SLH_DSA_SHAKE_256f_99:SLH-DSA-SHAKE-256f:<hex>`
- `FIPSversion = >=3.5.0`
- `Sign-Message = SLH-DSA-SHAKE-256f:<key-id>`
- `Extended-Test = 1`
- `Ctrl = deterministic:1`
- `Ctrl = message-encoding:1`
- `Ctrl = hexcontext-string:<hex>`
- `Input = <very large hex message>`
- `Output = <very large expected signature>`

**Dependencies**
- OpenSSL EVP test framework (`evp_test`) parsing this recipe format.
- Provider/algorithm support for `SLH-DSA-SHAKE-256f`.
- FIPS-capable build/version where SLH-DSA tests are enabled (`>=3.5.0` gate in data).

**Integration role**
- Feeds known-answer vectors into recipe `30-test_evp_data`, validating that EVP signing for SLH-DSA produces exact signatures under deterministic mode and given message/context controls.
- Acts as regression coverage for provider behavior and encoding/context handling.

**Risks / fragility**
- Extremely long hex lines are hard to review and easy to corrupt with whitespace/wrapping edits.
- Deterministic expectations are strict; any provider behavioral drift breaks vectors.
- Version gate can hide failures on older environments (tests skipped rather than failed).
- Chunk starts/ends mid-file; partial view can obscure nearby metadata or grouping assumptions.

**Study notes**
- Record pattern in this chunk is: key declaration -> version gate -> sign command -> controls -> input/output KAT.
- `hexcontext-string` + `message-encoding:1` likely targets domain/context-bound signing behavior.
- The very large `Input`/`Output` sizes suggest stress coverage in addition to correctness.

### Chunk 13: `chunk-9dbf75d2e011-00013-of-00080`

## Chunk Notes: `evppkey_slh_dsa_siggen.txt` (chunk-9dbf75d2e011-00013-of-00080)

**Scope**
- This chunk is a partial view of one large EVP test-vector file and starts mid-hex payload (previous test case tail).
- It contains full SLH-DSA test records for key IDs `SLH_DSA_SHAKE_256f_100` and `..._101`, and a record for `..._102` appears present in this chunk.

**Purpose**
- Data-only regression vectors for EVP signature generation (`siggen`) using `SLH-DSA-SHAKE-256f`.
- Verifies exact deterministic signature bytes for fixed key material, context, and message input.

**Important Symbols / Configuration**
- `PrivateKeyRaw = <id>:SLH-DSA-SHAKE-256f:<hex>`: injects raw private key bytes for a named test key.
- `Sign-Message = SLH-DSA-SHAKE-256f:<key-id>`: runs sign operation with that key.
- `Input = <hex>` and `Output = <hex>`: message and expected signature.
- `Ctrl = deterministic:1`: forces deterministic signing path.
- `Ctrl = message-encoding:1`: enables encoded-message mode for this algorithm path.
- `Ctrl = hexcontext-string:<hex>`: sets signing context/domain-separation input.
- `FIPSversion = >=3.5.0`: gates these vectors to newer FIPS-capable builds.
- `Extended-Test = 1`: marks larger/extended coverage vectors.

**Dependencies**
- OpenSSL EVP test harness parser (the `evp_test` recipe machinery).
- Provider/implementation support for `SLH-DSA-SHAKE-256f` and raw key import.
- FIPS provider/version behavior due explicit `FIPSversion` gating.

**Integration Role**
- Part of recipe `30-test_evp_data`; used during test runs to catch algorithm/provider regressions at byte-for-byte output level.
- Complements shorter vectors by including very large messages and context-heavy cases.

**Risks / Maintenance Concerns**
- Extremely long hex blobs are fragile to whitespace/newline corruption.
- Deterministic expected signatures make tests strict; any provider behavior drift or encoding mismatch causes hard failures.
- FIPS version gate can hide failures on older setups (tests skipped rather than failed).
- Chunk boundaries in research tooling can obscure record starts/ends; parsing must rely on directive markers, not chunk edges.

**Study Notes**
- Compare this file’s directive grammar with other `30-test_evp_data` files to confirm shared semantics of `Ctrl` fields.
- Validate the exact meaning of `message-encoding` and `hexcontext-string` in EVP test docs/source before modifying vectors.
- Use these cases (`_100/_101/_102`) as anchors when tracing SLH-DSA sign path behavior across providers.

### Chunk 14: `chunk-9dbf75d2e011-00014-of-00080`

## CHUNK Notes: `evppkey_slh_dsa_siggen.txt` (chunk-9dbf75d2e011-00014-of-00080)

**Purpose**
- This chunk is a data-driven EVP signing test vector block for `SLH-DSA-SHA2-128f`, with fixed expected signatures (`Output`) for known private keys and messages.
- The opening of the chunk is mid-stream hex, indicating a partial cut through a prior vector; complete structured entries visible here are for IDs `_115` through `_119`.

**Important Symbols / Configuration**
- `Ctrl = deterministic:1`: signatures are expected to be reproducible byte-for-byte.
- `Ctrl = message-encoding:{0|1}`: exercises at least two message-encoding modes.
- `Ctrl = hexcontext-string:` appears with an empty context in the `message-encoding:1` case.
- `PrivateKeyRaw = <name>:SLH-DSA-SHA2-128f:<hex>`: per-test key material.
- `FIPSversion = >=3.5.0`: test execution is gated on FIPS provider version.
- `Sign-Message = SLH-DSA-SHA2-128f:<key-id>` binds operation to algorithm/key alias.
- `Extended-Test = 1` appears on later cases, likely marking heavier/expanded coverage.
- `Input`/`Output` are very large hex payloads (long-message signing and full signature comparison).

**Dependencies**
- Requires EVP_PKEY SLH-DSA support in OpenSSL test runtime.
- Requires parser support for these directives/fields in the EVP test harness.
- Requires a FIPS-capable build/runtime meeting `>=3.5.0` for gated cases.

**Integration Role**
- This file segment contributes deterministic regression vectors to recipe `30-test_evp_data`, ensuring SLH-DSA sign generation is stable across provider/runtime changes.
- It validates both parameter handling (controls, key selection, FIPS gating) and exact signature output generation.

**Risks**
- Very brittle-by-design: any behavioral drift in deterministic signing path or encoding handling will fail exact-output checks.
- Large inline hex vectors are easy to corrupt via wrapping/whitespace edits and hard to review manually.
- FIPS-version gating can hide failures in non-FIPS or older-FIPS CI lanes if matrix coverage is incomplete.

**Study Notes**
- Focus review on transitions between control flags and their paired expected outputs (`message-encoding:1` vs `0`).
- Confirm each `Sign-Message` key alias maps to the matching `PrivateKeyRaw` declaration.
- Because this is a chunked partial view, verify boundary integrity with adjacent chunks before making structural conclusions about ordering/completeness.

### Chunk 15: `chunk-9dbf75d2e011-00015-of-00080`

### CHUNK Notes — `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt` (chunk-9dbf75d2e011-00015-of-00080)

**Purpose**
- This chunk is a dense set of **EVP test vectors** for **SLH-DSA signature generation** (post-quantum signature scheme variants).
- It validates that signing outputs match fixed known-answer vectors under deterministic settings.

**What appears in this chunk**
- Repeating test-case records with fields like:
  - `Ctrl = deterministic:1`
  - `Ctrl = message-encoding:0`
  - `PrivateKeyRaw = <test-id>:<alg-name>:<hex-key>`
  - `FIPSversion = >=3.5.0`
  - `Sign-Message = <alg-name>:<key-id>`
  - `Extended-Test = 1` (present on some cases)
  - `Input = <message-hex>`
  - `Output = <signature-hex>`
- Algorithms seen here:
  - `SLH-DSA-SHA2-128f` (`SLH_DSA_SHA2_128f_120`, `_121`)
  - `SLH-DSA-SHA2-192f` (`SLH_DSA_SHA2_192f_122`, `_123`)

**Important symbols/configuration**
- `deterministic:1`: signatures are expected to be reproducible byte-for-byte for KAT validation.
- `message-encoding:0`: test input is treated as raw/binary hex message data.
- `FIPSversion >=3.5.0`: these vectors are gated to newer FIPS-capable builds.
- `Extended-Test = 1`: marks heavier/extended cases (likely larger vectors or extra coverage).

**Dependencies and integration role**
- Consumed by OpenSSL’s EVP data-driven test harness in the `30-test_evp_data` recipe path.
- Depends on:
  - SLH-DSA provider implementation being available.
  - EVP sign path for these algorithm identifiers.
  - FIPS/provider version logic honoring `FIPSversion` constraints.
- Role in suite: regression and conformance checks for PQ signature generation outputs.

**Risks / maintenance concerns**
- Extremely long hex blobs are fragile; a single character error invalidates vectors.
- Chunk begins/ends mid-stream (partial file view), so some records may be incomplete at boundaries.
- Deterministic KATs can fail if internal domain-separation/encoding behavior changes, even if algorithm code is otherwise functional.
- Version gating can hide coverage on older CI/FIPS configurations.

**Study notes**
- This file is structured as sequential blocks; parsing by field names is straightforward despite size.
- For auditing, validate each block by:
  1. matching `PrivateKeyRaw` ID to `Sign-Message`,
  2. confirming algorithm family consistency (`128f` vs `192f`),
  3. checking `Input`/`Output` lengths against expected SLH-DSA parameter-set sizes.
- Because this is a chunk view, verify upstream/downstream continuity in the full file before editing vectors.

### Chunk 16: `chunk-9dbf75d2e011-00016-of-00080`

## CHUNK Notes — `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt` (chunk-9dbf75d2e011-00016-of-00080)

### Purpose
This chunk is part of OpenSSL EVP test-vector data for **SLH-DSA signature generation** (`siggen`). It encodes deterministic sign-message test cases used by the EVP test harness to verify exact expected signatures.

### Key Symbols / Configuration Seen
- `Ctrl = deterministic:1`  
  Forces deterministic behavior so `Output` can be matched exactly.
- `Ctrl = message-encoding:0`  
  Indicates raw/binary message interpretation mode in this vector format.
- `PrivateKeyRaw = <case_id>:SLH-DSA-SHA2-192f:<hex>`  
  Per-case private key material for signing.
- `FIPSversion = >=3.5.0`  
  Gates these vectors to environments/providers meeting this FIPS version condition.
- `Sign-Message = SLH-DSA-SHA2-192f:<case_id>`  
  Binds operation + algorithm + key reference.
- `Extended-Test = 1`  
  Marks expanded/heavy test vectors.
- `Input = <hex>` / `Output = <hex>`  
  Message bytes and expected signature bytes.

### Structure in This Chunk
- Starts mid-stream with a long hex block (likely tail of a prior `Output` from earlier chunk content).
- Contains full consecutive cases for:
  - `SLH_DSA_SHA2_192f_124`
  - `SLH_DSA_SHA2_192f_125` (notably `Input = 0A`, very short message)
  - `SLH_DSA_SHA2_192f_126`
  - `SLH_DSA_SHA2_192f_127` (ends mid-case at chunk boundary)

### Dependencies / Integration Role
- Consumed by OpenSSL EVP data-driven tests in `test/recipes/30-test_evp_data`.
- Relies on EVP parser/token handlers understanding these directives.
- Relies on SLH-DSA implementation/provider availability and FIPS version gating.
- Acts as regression oracle for byte-exact siggen output under deterministic mode.

### Risks / Fragility
- Very large hex payloads are error-prone to edit (single-byte corruption breaks vectors).
- Chunk/file boundary truncation can hide case starts/ends, complicating manual review.
- Deterministic vectors validate reproducibility, but may underrepresent production randomized behavior if that differs by mode/provider.
- Version gating (`>=3.5.0`) can silently skip coverage on older environments.

### Study Notes
- Treat each block as: controls → key → gating → operation → input/output.
- For review/debug, index by case IDs (`..._124` etc.) and verify parser resolves references correctly.
- The tiny-message case (`Input = 0A`) is useful to test edge behavior independent of message size.

### Chunk 17: `chunk-9dbf75d2e011-00017-of-00080`

## Chunk Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt` (chunk-9dbf75d2e011-00017)

**Purpose**
- This chunk is test-vector data for EVP PKEY signature-generation tests of **SLH-DSA** variants.
- It encodes known-answer cases with fixed private keys, messages, controls, and expected signatures (`Output`).

**Important Symbols / Configuration Seen**
- `PrivateKeyRaw = <case-id>:<alg-name>:<hex>`  
  - Seen variants: `SLH-DSA-SHA2-192f` and `SLH-DSA-SHA2-256f`.
- `Sign-Message = <alg-name>:<case-id>`  
  - Binds each case to a specific algorithm and key fixture.
- `Input = <hex>` and `Output = <hex>`  
  - Message and expected signature bytes (very large, consistent with SLH-DSA signature sizes).
- `Ctrl = deterministic:1`  
  - Forces deterministic signing behavior for reproducible vector matching.
- `Ctrl = message-encoding:0`  
  - Uses raw message path (non-encoded mode in EVP test controls).
- `FIPSversion = >=3.5.0`  
  - Gate: test is only valid/run when FIPS provider/version condition is met.
- `Extended-Test = 1` appears on one case, suggesting optional/heavier vector coverage.

**Dependencies**
- OpenSSL EVP test framework/parser for `30-test_evp_data` vector files.
- Provider-side SLH-DSA implementation and control handling (`deterministic`, `message-encoding`).
- FIPS-capable build/runtime meeting `>= 3.5.0` for gated cases.

**Integration Role**
- Feeds recipe-driven regression tests to verify SLH-DSA signing outputs exactly match published vectors.
- Validates algorithm wiring (key import, sign API path, controls, and provider dispatch), not just cryptographic primitives.

**Risks / Maintenance Concerns**
- Extremely long hex blobs are fragile: minor formatting/copy errors can silently break cases.
- Deterministic-vector coupling can fail if provider behavior/encoding semantics change.
- FIPS gating may hide regressions in non-FIPS runs.
- Chunk is mid-file; missing surrounding case headers/comments may contain important context for naming and expected skip behavior.

**Study Notes**
- Cross-check the top of this file for operation directives and case naming conventions used by the parser.
- Verify how `message-encoding:0` is interpreted in the EVP test harness for SLH-DSA.
- Confirm whether `Extended-Test` changes execution policy (always vs optional/slow path) in this recipe suite.

### Chunk 18: `chunk-9dbf75d2e011-00018-of-00080`

## Chunk Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt` (partial)

### Purpose
This chunk is test-vector data for EVP_PKEY SLH-DSA signature generation, specifically `SLH-DSA-SHA2-256f`.  
It defines deterministic sign inputs and expected outputs for numbered key/vector variants (`..._130`, `..._131`, `..._132`).

### Important Symbols / Configuration Seen
- `Ctrl = deterministic:1`
- `Ctrl = message-encoding:0`
- `PrivateKeyRaw = <test-id>:SLH-DSA-SHA2-256f:<hex>`
- `FIPSversion = >=3.5.0`
- `Sign-Message = SLH-DSA-SHA2-256f:<test-id>`
- `Extended-Test = 1`
- `Input = <hex message>`
- `Output = <expected signature hex>`

Observed pattern: each block binds one raw private key + one message to one expected signature.

### Dependencies / Integration Role
- Consumed by OpenSSL’s EVP data-driven test harness under `30-test_evp_data`.
- Depends on:
  - SLH-DSA algorithm support in EVP/provider path.
  - Control handling for deterministic mode and message-encoding toggle.
  - FIPS capability/version gate (`>= 3.5.0`) for these vectors.
- Integration role: regression oracle ensuring byte-for-byte stable signature generation for these known vectors.

### Risks / Maintenance Concerns
- Very large hex vectors are error-prone (copy/edit corruption, truncation, accidental whitespace/newline issues).
- Strict deterministic expected outputs can fail if implementation details or encoding behavior change.
- FIPS version gating can mask failures on older/non-FIPS paths.
- Chunk is partial; boundary context may be needed to confirm block completeness around edges.

### Study Notes
- This excerpt includes at least three sequential cases (`_130`, `_131`, `_132`).
- Case `_132` includes very short `Input = 1F`, suggesting an edge-case message-length check alongside very large expected signature output.
- The data density implies this file is primarily a vector corpus rather than executable logic.

### Chunk 19: `chunk-9dbf75d2e011-00019-of-00080`

### Chunk Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt` (chunk-9dbf75d2e011-00019-of-00080)

- **Purpose**
  - This chunk is part of OpenSSL EVP-data KAT vectors for **SLH-DSA signature generation** (`SLH-DSA-SHA2-256f`).
  - It defines deterministic sign test cases, including at least key IDs `SLH_DSA_SHA2_256f_133` and `_134`, with fixed message input and expected signature output.

- **Important symbols / configuration fields observed**
  - `PrivateKeyRaw = <test-id>:SLH-DSA-SHA2-256f:<hex>`: raw private key material plus internal test identifier.
  - `FIPSversion = >=3.5.0`: version gate for FIPS-capable execution.
  - `Sign-Message = SLH-DSA-SHA2-256f:<test-id>`: operation + key binding.
  - `Extended-Test = 1`: marks these as extended/heavier vectors.
  - `Input = <hex>`: message bytes to sign.
  - `Output = <hex>`: expected signature bytes.
  - `Ctrl = deterministic:1`: deterministic signing behavior expected.
  - `Ctrl = message-encoding:0`: raw/binary message handling mode.
  - The chunk starts with a very large hex block that appears to be tail content from the preceding case (partial-view boundary artifact).

- **Dependencies**
  - Consumed by OpenSSL’s EVP test recipe/parser framework (`30-test_evp_data` flow).
  - Relies on SLH-DSA implementation/provider support for `SLH-DSA-SHA2-256f`.
  - FIPS-gated execution depends on runtime/provider version and FIPS-capable build path.

- **Integration role**
  - Serves as a regression and conformance fixture: parser loads each record, applies controls, signs `Input`, and byte-compares against `Output`.
  - `Sign-Message` references the `PrivateKeyRaw` test ID, so naming consistency is part of test linkage.

- **Risks / fragility**
  - Extremely large hex payloads increase parse/runtime cost and make diff/review error-prone.
  - Format is strict; missing separators/newlines or malformed hex can silently break case loading.
  - Deterministic KAT assumptions can fail if implementation/provider behavior changes (e.g., randomness use, encoding behavior, or algorithm parameter interpretation).
  - `FIPSversion` thresholds can cause unexpected skips/failures across environments.

- **Study notes**
  - Record pattern here is consistent and repeatable: `PrivateKeyRaw` -> policy/operation fields -> `Input` -> expected `Output` -> `Ctrl`.
  - For debugging failures, check in order: key ID match, control flags, exact input hex, then output length/content.
  - Because this is a chunked partial, surrounding context (previous/next cases) should be read when validating parser boundary behavior.

### Chunk 20: `chunk-9dbf75d2e011-00020-of-00080`

### `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt` (chunk `00020/00080`)

**Purpose**
- This chunk is test-vector data for EVP PKEY signature-generation tests, specifically SLH-DSA variants.
- It encodes known-answer tests: given key + input + controls, expected signature output must match exactly.

**Important symbols / configuration seen**
- `Ctrl = deterministic:1`  
  Enforces deterministic signing mode for reproducible vectors.
- `Ctrl = message-encoding:0`  
  Fixed message-encoding mode used across cases in this chunk.
- `PrivateKeyRaw = <test-id>:<algorithm-name>:<hex>`  
  Inline private key material per test case.
- `FIPSversion = >=3.5.0`  
  Version gate for running these vectors.
- `Sign-Message = <algorithm-name>:<test-id>`  
  Invokes sign operation using the named key/test id.
- `Extended-Test = 1`  
  Present on some cases, indicating heavier/extended vector coverage.
- `Input = <hex>` and `Output = <hex>`  
  Message bytes and expected signature bytes (very large for SLH-DSA).

**Algorithms / cases visible in this chunk**
- `SLH-DSA-SHA2-256f` (`SLH_DSA_SHA2_256f_135`)
- `SLH-DSA-SHAKE-128f` (`SLH_DSA_SHAKE_128f_136`, `_137`, `_138`)
- Mix of very large and tiny inputs (e.g., `Input = 25`) to cover edge-case message sizes.

**Dependencies and integration role**
- Consumed by OpenSSL EVP test harness data-driven parser (`evp_test` style recipe input).
- Integrated under recipe `30-test_evp_data`, so this file feeds automated regression/KAT checks for provider-backed SLH-DSA signing.
- The FIPS gate suggests interaction with FIPS/provider feature availability/version behavior.

**Risks / fragility**
- Extremely large hex payloads are easy to corrupt via whitespace/line-wrap/editor changes.
- Deterministic-output vectors are sensitive to any implementation or encoding-mode drift.
- Partial/chunked maintenance is error-prone because stanza boundaries are long and dense.
- Runtime cost can be high due to large signatures and extended vectors.

**Study notes**
- This chunk begins and ends mid-stream relative to full file structure; first/last records may be partial in this view.
- Data format appears strictly declarative and repetitive, ideal for parser-driven KAT execution but hard to manually review.
- For future auditing, verify each stanza has complete key-value blocks (`PrivateKeyRaw`/`Sign-Message`/`Input`/`Output`) and matching algorithm/test-id pairs.

### Chunk 21: `chunk-9dbf75d2e011-00021-of-00080`

### Chunk Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt` (chunk-00021)

**Purpose**
- This chunk is a dense set of EVP test vectors for **SLH-DSA signature generation** using SHAKE parameter sets.
- It encodes known-answer tests (fixed private key + input message + expected output signature) for regression/FIPS validation.

**Important Symbols / Configuration**
- `Ctrl = deterministic:1`  
  Forces deterministic signing behavior for reproducible vectors.
- `Ctrl = message-encoding:0`  
  Explicitly sets message handling mode used by the signer.
- `PrivateKeyRaw = <test-id>:<algorithm>:<hex>`  
  Raw key material per vector instance (e.g., `SLH_DSA_SHAKE_128f_139`).
- `FIPSversion = >=3.5.0`  
  Gates these vectors to FIPS-capable builds at/after 3.5.0.
- `Sign-Message = <algorithm>:<key-id>`  
  Binds operation to a specific algorithm/key entry.
- `Extended-Test = 1`  
  Marks vectors as extended/long-form tests.
- `Input = <hex>` / `Output = <hex>`  
  Message and expected signature bytes.

**Algorithms Seen in This Chunk**
- `SLH-DSA-SHAKE-128f` (multiple sequential cases, IDs around `_139` to `_142`)
- `SLH-DSA-SHAKE-192f` (cases beginning around `_143`, `_144`)

**Dependencies / Harness Assumptions**
- Depends on OpenSSL EVP test-data parser conventions (`key = value`, hex blobs).
- Consumed by the EVP data recipe test flow (`30-test_evp_data`) rather than standalone code.
- Requires SLH-DSA implementation availability plus matching control options in provider/FIPS paths.

**Integration Role**
- Serves as authoritative test corpus to verify:
  - deterministic SLH-DSA signature generation
  - algorithm/parameter-set routing (`128f`, `192f`)
  - compatibility of output bytes against fixed vectors
  - FIPS-version-conditional behavior

**Risks / Maintenance Concerns**
- Extremely large inline hex blocks are fragile: one-character corruption invalidates vectors.
- Chunk begins/ends inside long data regions; boundary context can hide whether a case is complete.
- Manual edits are high-risk due to strict parser formatting and massive literal payloads.
- FIPS gate (`>=3.5.0`) can silently skip vectors in older environments, masking failures.

**Study Notes**
- Verify vector completeness across chunk boundaries (especially around `Output` tails/next `Ctrl` headers).
- Cross-check whether all `PrivateKeyRaw` IDs referenced by `Sign-Message` are unique and contiguous.
- Confirm whether any non-deterministic or `message-encoding:1` cases exist elsewhere in the file for contrast coverage.

### Chunk 22: `chunk-9dbf75d2e011-00022-of-00080`

## CHUNK Research Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt`

- **Purpose:** This chunk is test-vector data for EVP PKEY signature generation using `SLH-DSA-SHAKE-192f` in OpenSSL’s `evp_test` recipe suite.
- **What this chunk contains:** Repeated siggen cases with large hex fixtures plus control fields:
  - `Ctrl = deterministic:1`
  - `Ctrl = message-encoding:0`
  - `PrivateKeyRaw = <case-id>:SLH-DSA-SHAKE-192f:<hex>`
  - `FIPSversion = >=3.5.0`
  - `Sign-Message = SLH-DSA-SHAKE-192f:<case-id>`
  - `Extended-Test = 1`
  - `Input = <hex message>`
  - `Output = <hex signature>`
- **Important symbols/configuration:**
  - Case IDs observed: `SLH_DSA_SHAKE_192f_145`, `_146`, `_147`.
  - `FIPSversion >=3.5.0` gates execution to newer FIPS-capable builds/providers.
  - `deterministic:1` implies fixed/reproducible signature outputs for these vectors.
  - `message-encoding:0` indicates raw hex message handling (no alternate text encoding in these cases).
- **Dependencies:** Requires OpenSSL EVP test harness parsing this format, provider/keymgmt/signature implementations for `SLH-DSA-SHAKE-192f`, and (for gated rows) an environment satisfying FIPS version constraints.
- **Integration role:** Acts as a regression/compatibility corpus ensuring EVP-level SLH-DSA siggen behavior (key import + sign output) remains stable across provider/FIPS changes.
- **Risks in this data style:**
  - Extremely large hex blobs are error-prone to manual edits (single-character corruption breaks vectors).
  - Deterministic expected outputs can become fragile if implementation/domain-separation details change.
  - File size can increase test runtime and review difficulty.
- **Study notes:**
  - Treat each `PrivateKeyRaw` + `Input` + `Output` block as an atomic vector.
  - If investigating failures, first check parser handling of `Ctrl` flags and FIPS gating before debugging crypto math.
  - Given huge signature outputs, automated validation/hash-based fixture checks are preferable to manual diffing.

### Chunk 23: `chunk-9dbf75d2e011-00023-of-00080`

## CHUNK Notes — `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt` (chunk-9dbf75d2e011-00023-of-00080)

**Purpose**
- This chunk is vector data for EVP PKEY signature-generation tests, specifically SLH-DSA with SHAKE parameter sets.
- It defines deterministic sign cases with fixed private keys, inputs, and expected signature outputs.

**Important symbols / configuration seen**
- `Ctrl = deterministic:1`: requests deterministic signing behavior for reproducible vectors.
- `Ctrl = message-encoding:0`: controls how input message bytes are interpreted during signing (raw/encoded mode control in test harness context).
- `PrivateKeyRaw = <case-id>:<alg-name>:<hex>`: raw private key material for each case.
- `FIPSversion = >=3.5.0`: gates these vectors to FIPS builds/version support.
- `Sign-Message = <alg-name>:<case-id>`: links algorithm + key fixture for the operation.
- `Extended-Test = 1`: marks these as extended/long test vectors.
- `Input = <hex>` and `Output = <hex>`: message and expected signature bytes.
- Cases visible here include `SLH_DSA_SHAKE_192f_148`, `_149`, and `SLH_DSA_SHAKE_256f_150`.

**Dependencies / execution path**
- Consumed by OpenSSL’s EVP test framework in the `30-test_evp_data` recipe path.
- Depends on SLH-DSA support in providers and test harness parsing of `evppkey_*` vector files.
- FIPS gating implies dependence on provider/version capability negotiation at runtime.

**Integration role**
- Acts as regression and conformance coverage for SLH-DSA signature generation in EVP, including FIPS-conditioned behavior.
- Validates byte-for-byte determinism and algorithm-specific output stability for large-message inputs.

**Risks / maintenance concerns**
- Very large inline hex vectors are fragile: easy to corrupt, hard to review diffs.
- Tight deterministic-output assertions can break with implementation/encoding changes, even when cryptographically valid.
- `FIPSversion` gating can hide regressions on non-matching environments.
- This is a partial chunk; boundaries cut through data, so full case completeness must be confirmed in the full file.

**Study notes**
- Treat each case as a record: controls → key fixture → operation declaration → input/output.
- Cross-check algorithm labels (`SLH-DSA-SHAKE-192f`, `...256f`) against provider name mapping to avoid false negatives from naming drift.
- Because chunk starts mid-stream, verify preceding/trailing records for case count and any file-level defaults not visible here.

### Chunk 24: `chunk-9dbf75d2e011-00024-of-00080`

## `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt` (chunk `00024/00080`)

This chunk is a **data-only segment** of OpenSSL EVP test vectors for **SLH-DSA signature generation** (SHAKE-256f parameter set), likely consumed by the generic EVP test runner.

- **Purpose**
  - Supplies deterministic, reproducible sign-generation vectors (very large hex `Input`/`Output` blobs and raw private keys).
  - Exercises EVP_PKEY/SLH-DSA behavior under fixed controls and FIPS gating.

- **Important symbols / config in this chunk**
  - `Ctrl = deterministic:1`
  - `Ctrl = message-encoding:0`
  - `PrivateKeyRaw = SLH_DSA_SHAKE_256f_151:SLH-DSA-SHAKE-256f:<hex>`
  - `PrivateKeyRaw = SLH_DSA_SHAKE_256f_152:SLH-DSA-SHAKE-256f:<hex>`
  - `FIPSversion = >=3.5.0`
  - `Sign-Message = SLH-DSA-SHAKE-256f:<key-label>`
  - `Extended-Test = 1`
  - Per-case `Input = <hex>` and `Output = <hex>`.

- **Dependencies**
  - OpenSSL EVP test framework/parser for recipe data files.
  - SLH-DSA implementation/provider support (and likely OQS-backed path depending build config).
  - FIPS-capable build/provider version checks (`>=3.5.0`).

- **Integration role**
  - Acts as regression/KAT-like fixture data in recipe `30-test_evp_data`, validating that generated signatures exactly match expected outputs for named keys/messages when deterministic mode is enabled.

- **Risks / maintenance concerns**
  - Extremely large inline hex vectors are fragile to accidental whitespace/newline edits.
  - Mid-chunk starts/ends inside huge blobs; manual editing/review is error-prone.
  - `deterministic:1` is test-specific behavior; mismatches with provider/control handling can cause broad failures.
  - `FIPSversion` gating can hide failures on older/non-FIPS environments.

- **Study notes**
  - Treat each block as a structured test case keyed by `PrivateKeyRaw` label + `Sign-Message`.
  - For debugging failures: verify control parsing first (`deterministic`, `message-encoding`), then key import, then exact hex normalization of `Input`/`Output`.
  - First giant hex region before the shown `Ctrl` lines appears to be trailing data from a previous case due to chunk boundary.

### Chunk 25: `chunk-9dbf75d2e011-00025-of-00080`

### Chunk Notes: `evppkey_slh_dsa_siggen.txt` (partial view)

**Purpose**
- This chunk is test-vector data for EVP_PKEY **SLH-DSA SHAKE-256f** signature generation in OpenSSL’s EVP data-driven test suite.
- It captures large known-answer cases where a fixed private key + input must produce an exact signature output.

**Important symbols / configuration seen**
- `Ctrl = deterministic:1`: signature generation is expected to be deterministic for these vectors.
- `Ctrl = message-encoding:0`: toggles message encoding behavior in the signer path.
- `PrivateKeyRaw = <case-id>:SLH-DSA-SHAKE-256f:<hex>`: raw private key material per case (`..._153`, `..._154`, `..._155` appear here).
- `FIPSversion = >=3.5.0`: case is gated to FIPS provider/version support.
- `Sign-Message = SLH-DSA-SHAKE-256f:<case-id>`: binds the operation to algorithm + key label.
- `Extended-Test = 1`: marks these as extended/heavier vectors.
- `Input = <hex>` / `Output = <hex>`: message and expected signature bytes (very large).

**Dependencies**
- OpenSSL EVP test recipe/parser framework (`30-test_evp_data` format).
- SLH-DSA implementation and provider wiring (including FIPS-capable path).
- Deterministic signing controls and message-encoding control handling.

**Integration role**
- Acts as regression/KAT coverage for SLH-DSA sign path correctness.
- Verifies provider control handling (`deterministic`, `message-encoding`) and exact byte-for-byte output stability across builds/providers (when version-gated conditions are met).

**Risks / maintenance concerns**
- Extremely large hex fixtures are hard to review and easy to corrupt (single-byte edit breaks case).
- Parser/line-format fragility: malformed separators or accidental wrapping can invalidate many downstream checks.
- Deterministic-output assumptions can fail if implementation/control semantics change.
- Runtime/memory cost is higher due to large `Input`/`Output` blobs and multiple extended cases.

**Study notes**
- The file follows a repeated stanza pattern: controls → key definition → gating → operation → input/output.
- Case labels (`SLH_DSA_SHAKE_256f_153..155`) suggest this is part of a long sequential vector corpus.
- This chunk starts/ends mid-stream, so it should be read as a partial slice of one continuous vector file rather than standalone cases.

### Chunk 26: `chunk-9dbf75d2e011-00026-of-00080`

## Chunk Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt` (partial)

### Purpose
This chunk is test-vector data for **EVP_PKEY SLH-DSA signature generation** in OpenSSL’s EVP data-driven test framework.  
It encodes expected signatures for specific SLH-DSA parameter sets and control modes.

### Important symbols / configuration
- `Sign-Message = <alg>:<case_id>`  
  Binds each test block to an algorithm variant and case label.
- `PrivateKeyRaw = <case_id>:<alg-name>:<hex>`  
  Raw private key material used for signing.
- `Input = <hex>` / `Output = <hex>`  
  Message and expected signature.
- `Ctrl = deterministic:1`  
  Forces deterministic signing path (stable output vectors).
- `Ctrl = message-encoding:0|1`  
  Switches message-encoding behavior in signing.
- `Ctrl = hexcontext-string:<hex>`  
  Context string input (seen with `message-encoding:1` case).
- `FIPSversion = >=3.5.0` and `>=3.6.0`  
  Version-gates vectors by FIPS/provider capability.
- `Extended-Test = 1`  
  Marks heavier/extended coverage cases.
- `Security-Category = 1`  
  Additional parameterization for a newer-gated case.

### Dependencies
- OpenSSL EVP test harness (`evp_test` parser/executor).
- Provider-side SLH-DSA implementation (including SHAKE/SHA2 variants).
- FIPS/provider feature set matching the `FIPSversion` constraints.

### Integration role
This file feeds the `30-test_evp_data` recipe suite, acting as a **regression/consistency corpus** for SLH-DSA signing behavior:
- parameter-set correctness,
- deterministic output stability,
- message-encoding/context handling,
- version-specific feature behavior.

### Risks / maintenance concerns
- Extremely long hex blobs are fragile (line-wrap/copy/truncation errors are hard to spot).
- Version-gated vectors may be silently skipped on older environments, reducing effective coverage.
- Dense data format is parser-sensitive; minor delimiter mistakes can invalidate entire blocks.

### Study notes
- The chunk shows multiple consecutive SLH-DSA blocks, including:
  - `SLH-DSA-SHAKE-256f`,
  - `SLH-DSA-SHA2-128s`,
  with both `message-encoding:0` and `message-encoding:1` paths.
- The `>=3.6.0` + `hexcontext-string` + `Security-Category` combination appears to target newer feature semantics.

### Chunk 27: `chunk-9dbf75d2e011-00027-of-00080`

## CHUNK: `evppkey_slh_dsa_siggen.txt` (partial, bytes `6815744-7077888`)

### Purpose
This chunk is a dense block of **EVP signature-generation test vectors** for **SLH-DSA** variants in OpenSSL test data.  
It defines fixed key/message/control inputs and expected `Output` signatures for deterministic verification.

### Important symbols/configuration
- `PrivateKeyRaw = <case-id>:<algorithm>:<hex>`
  - Case IDs like `SLH_DSA_SHA2_128s_160` … `_163`, then `SLH_DSA_SHA2_192s_176` … `_178`.
- `Sign-Message = <algorithm>:<case-id>`
  - Binds a test operation to a specific vector case.
- `Input = <hex>`
  - Message payload to sign (sizes vary from tiny like `1B` to very large).
- `Output = <hex>`
  - Expected signature bytes.
- `Ctrl = deterministic:1`
  - Enforces deterministic signing behavior for reproducible vectors.
- `Ctrl = message-encoding:1`
  - Enables a message-encoding mode expected by SLH-DSA implementation.
- `Ctrl = hexcontext-string:<hex>`
  - Supplies explicit context string in hex for domain/context separation.
- `FIPSversion = >=3.5.0` and one case `>=3.6.0`
  - Version-gates vectors by FIPS provider capabilities.
- `Extended-Test = 1`
  - Marks heavier/extended vector coverage.
- `Security-Category = 3`
  - Present for a 192s case, asserting security category metadata.

### Dependencies and integration role
- Consumed by OpenSSL’s EVP test parser in recipe `30-test_evp_data`.
- Depends on SLH-DSA EVP_PKEY/provider support (including FIPS behavior and version checks).
- Acts as regression coverage for:
  - deterministic output stability,
  - context-string handling,
  - algorithm/profile-specific signing paths.

### Risks
- Very large hex blobs are error-prone (copy/truncation/line-break issues).
- Deterministic expected outputs may break if provider semantics/options change.
- FIPS version guards can cause silent coverage gaps if version parsing/conditions drift.
- Context-string and message-encoding controls are easy to mis-handle across codepaths.

### Study notes
- This chunk is vector-heavy and mostly declarative; behavior understanding comes from mapping these fields to EVP test harness control parsing.
- Useful next read: EVP test parser/control handling and SLH-DSA provider sign implementation to confirm how `deterministic`, `message-encoding`, and `hexcontext-string` map to runtime parameters.

### Chunk 28: `chunk-9dbf75d2e011-00028-of-00080`

### CHUNK: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt` (partial)

**Purpose**
- This chunk is a large set of **known-answer signature generation vectors** for SLH-DSA under OpenSSL’s EVP data-driven test framework.
- It validates deterministic signing behavior and byte-level output for specific private keys, messages, and controls.

**Important symbols / configuration seen**
- `Ctrl = deterministic:1`  
- `Ctrl = message-encoding:1`  
- `Ctrl = hexcontext-string:<hex>`  
- `PrivateKeyRaw = <key_label>:<alg_name>:<hex_key_material>`  
- `FIPSversion = >=3.5.0` and later `>=3.6.0`  
- `Sign-Message = <alg_name>:<key_label>`  
- `Extended-Test = 1`  
- `Input = <hex message>`  
- `Output = <hex signature>`

**What this chunk specifically contains**
- Multiple sequential SLH-DSA test cases (e.g., `SLH_DSA_SHA2_192s_179` ... `_182`, then `SLH_DSA_SHA2_256s_195`).
- Very large signature/message hex blobs plus shorter edge-style inputs.
- A version-gated follow-up case for `SLH_DSA_SHA2_256s_195` with `FIPSversion = >=3.6.0`, suggesting behavior/version-specific expected output coverage.

**Dependencies and integration role**
- Depends on OpenSSL EVP test parser/executor for recipe `30-test_evp_data`.
- Depends on SLH-DSA EVP_PKEY/provider implementation and FIPS provider version checks.
- Integrates as regression/KAT coverage to ensure provider-side signature generation stays stable across versions and control combinations.

**Risks / fragility**
- Extremely large inline hex vectors are hard to review and easy to corrupt via formatting edits.
- Any whitespace/line-break/key-label mismatch can invalidate parsing or produce misleading failures.
- Version gates (`FIPSversion`) can become stale as provider behavior changes.
- This is a **partial chunk**: first and last records are likely cut at boundaries, so standalone interpretation is incomplete.

**Study notes**
- Treat each record as a strict tuple: controls + key + version gate + sign command + input + expected output.
- For debugging failures, first verify parser-level integrity (labels, delimiters, hex length) before algorithm-level assumptions.
- Compare `>=3.5.0` vs `>=3.6.0` entries for same algorithm/key to spot intentional expected-output changes across FIPS versions.

### Chunk 29: `chunk-9dbf75d2e011-00029-of-00080`

### CHUNK Notes — `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt` (`chunk-9dbf75d2e011-00029-of-00080`)

**Purpose**
- This chunk is a dense block of **SLH-DSA signature-generation KAT-style vectors** for OpenSSL EVP data-driven tests.
- It verifies that signing outputs match fixed expected signatures for specific keys, messages, and controls.

**Important symbols/configuration seen**
- `PrivateKeyRaw = SLH_DSA_SHA2_256s_196/197/198:SLH-DSA-SHA2-256s:<hex>`
- `Sign-Message = SLH-DSA-SHA2-256s:<case-id>`
- `Input = <hex message>`
- `Output = <hex signature>`
- `Ctrl = deterministic:1`
- `Ctrl = message-encoding:1`
- `Ctrl = hexcontext-string:<hex>`
- `Security-Category = 5` (present in this chunk)
- `Extended-Test = 1`
- `FIPSversion = >=3.5.0`

**Dependencies / execution context**
- Depends on OpenSSL’s EVP test recipe framework (`30-test_evp_data`) and the EVP test parser handling these field names.
- Depends on SLH-DSA implementation support and parameter-set registration for `SLH-DSA-SHA2-256s`.
- FIPS gating indicates tests are version-conditional and may be skipped on older FIPS configurations.

**Integration role**
- Acts as test data, not executable logic.
- Integrates into regression/FIPS validation for post-quantum signing behavior, especially deterministic mode + context-string handling.
- Multiple sequential case IDs (`..._196`, `..._197`, `..._198`) indicate this is part of a large exhaustive vector suite.

**Risks / fragility**
- Very high risk of silent breakage from copy/paste or single-nibble hex corruption.
- Large vectors stress parser correctness (line handling, hex decoding, buffer limits).
- Version gating (`FIPSversion`) can hide failures if test coverage is unintentionally skipped in some environments.
- Deterministic-output assertions can fail if implementation/domain-separation details drift.

**Study notes**
- Treat each block as one self-contained test case: key + controls + input -> expected signature.
- `message-encoding:1` + `hexcontext-string` are key for interpreting how input/context are bound into SLH-DSA signing.
- This chunk appears to be an internal middle segment of a much larger vector file; semantics are consistent across cases.

### Chunk 30: `chunk-9dbf75d2e011-00030-of-00080`

## `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt` (chunk `9dbf75d2e011-00030-of-00080`, partial)

**Purpose**
- This chunk is a deterministic signature-generation vector corpus for SLH-DSA in OpenSSL EVP data tests.
- It encodes known-answer test cases (KAT-style) for multiple SLH-DSA parameter sets.

**Important symbols / configuration fields**
- `Ctrl = deterministic:1`: forces deterministic behavior for reproducible signatures.
- `Ctrl = message-encoding:1`: message is interpreted as encoded bytes (hex input in this file).
- `Ctrl = hexcontext-string:<hex>`: optional signing context/domain-separation input.
- `PrivateKeyRaw = <case-id>:<alg-name>:<hexkey>`: raw private key fixture plus symbolic test id.
- `FIPSversion = >=3.5.0`: gate test execution to FIPS provider/version support.
- `Sign-Message = <alg-name>:<case-id>`: operation selector tying algorithm to key id.
- `Extended-Test = 1`: marks heavier/extended vectors.
- `Input = <hex>` and `Output = <hex>`: message bytes and expected signature bytes.

**Dependencies**
- EVP test recipe parser/executor (OpenSSL test harness).
- EVP_PKEY SLH-DSA implementation for `SLH-DSA-SHA2-256s` and `SLH-DSA-SHAKE-128s`.
- FIPS/provider feature gating (`FIPSversion`) for conditional execution.

**Integration role**
- Acts as regression and conformance coverage for SLH-DSA siggen paths.
- Verifies exact signature bytes under deterministic controls, including context-string handling.
- Provides cross-parameter-set coverage (visible transition from `...SHA2_256s_199/200/201` to `...SHAKE_128s_214/215`).

**Risks / fragility**
- Chunk starts/ends mid-record with giant hex blobs, so stanza boundary/copy corruption is easy.
- Deterministic vectors validate reproducibility but do not exercise randomness-dependent behavior.
- `FIPSversion` gating can silently reduce coverage on unsupported builds.
- Extremely large hex fixtures increase maintenance burden and make diffs/reviews error-prone.

**Study notes**
- Record format is stanza-based key/value blocks separated by blank lines.
- Test IDs embedded in `PrivateKeyRaw` and reused by `Sign-Message` are the linkage mechanism.
- Input sizes vary widely (including very short input like `5A`), which helps cover edge-length behavior.

### Chunk 31: `chunk-9dbf75d2e011-00031-of-00080`

### CHUNK `chunk-9dbf75d2e011-00031-of-00080`  
`source: sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt`

- **Purpose**: Data-driven EVP test vectors for **SLH-DSA signature generation** (SHAKE parameter sets), validating exact signature outputs from fixed private keys and inputs.
- **What this chunk contains**: Multiple test cases for `SLH-DSA-SHAKE-128s` (e.g., ids `216`–`220`) and `SLH-DSA-SHAKE-192s` (e.g., ids `233`–`236`), each with very large hex messages/signatures plus control directives.
- **Important symbols/config**:
  - `PrivateKeyRaw = <id>:<alg>:<hex>`: injects raw private key material.
  - `Sign-Message = <alg>:<id>`: runs sign operation using that key id.
  - `Input` / `Output`: message and expected signature bytes (hex).
  - `Ctrl = deterministic:1`: forces deterministic signing behavior.
  - `Ctrl = message-encoding:1`: message interpreted as encoded test data (hex-style EVP test convention).
  - `Ctrl = hexcontext-string:<hex>`: explicit context string for SLH-DSA signing.
  - `FIPSversion = >=3.5.0`: gate so vectors only run when provider/version supports this functionality.
  - `Extended-Test = 1`: marks heavier/extended vectors.
- **Dependencies**: Consumed by OpenSSL EVP data-test machinery in `30-test_evp_data`; relies on parser support for these directives and provider-side SLH-DSA implementations with SHAKE variants.
- **Integration role**: Acts as conformance/regression coverage for post-quantum signature generation paths, especially deterministic + context-bound signing in FIPS-capable builds.
- **Risks/maintenance concerns**:
  - Extremely large hex blobs are fragile (copy/edit corruption risk).
  - Deterministic mode is test-friendly but may not cover all non-deterministic/runtime paths.
  - Version gate (`>=3.5.0`) can silently skip coverage on older configs.
  - Chunk begins/ends mid-stream, so local continuity checks need full-file context.
- **Study notes**:
  - Case naming pattern: `SLH_DSA_SHAKE_<params>_<index>`.
  - Context-string coverage is central here; many vectors couple fixed key + context + message to fixed signature.
  - Includes both tiny inputs (e.g., `Input = 41`) and huge inputs to stress parser/engine behavior.

### Chunk 32: `chunk-9dbf75d2e011-00032-of-00080`

## CHUNK Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt` (bytes 8126464–8388608)

### Purpose
- This chunk is a large set of EVP test vectors for **SLH-DSA signature generation** (SHAKE parameter sets), used to verify deterministic signing behavior and exact expected signature bytes.

### Important Symbols / Configuration
- `PrivateKeyRaw = <case-id>:<algorithm>:<hexkey>` defines per-case private key material.
- `Sign-Message = <algorithm>:<case-id>` triggers a sign operation using the named key.
- `Input = <hex>` is the message to sign.
- `Output = <hex>` is the expected signature output (KAT-style exact match).
- `FIPSversion = >=3.5.0` gates these vectors to FIPS-capable builds/providers at or above that version.
- `Ctrl = deterministic:1` enforces deterministic signing mode for reproducible vectors.
- `Ctrl = message-encoding:1` indicates encoded/hex message handling mode in the EVP test harness.
- `Ctrl = hexcontext-string:<hex-or-empty>` sets optional context data; this chunk includes both populated and empty context cases.
- `Extended-Test = 1` appears on some entries, marking expanded/long-form cases.

### Dependencies
- Parsed by OpenSSL’s EVP test framework (`evp_test`) through the `30-test_evp_data` recipe.
- Depends on provider support for SLH-DSA variants shown here (`SLH-DSA-SHAKE-192s`, `SLH-DSA-SHAKE-256s`).
- Depends on FIPS/provider version logic due to explicit `FIPSversion` constraints.

### Integration Role
- Acts as conformance regression data: if SLH-DSA signing logic, encoding, context handling, or provider behavior changes, these vectors detect drift immediately.
- Bridges algorithm implementation and test harness parser semantics (key loading, control flags, sign operation wiring).

### Risks
- Very large inline hex payloads are hard to review and easy to corrupt via whitespace/truncation/edit mistakes.
- Chunk begins/ends mid-stream, so accidental record boundary damage is a practical maintenance risk.
- `hexcontext-string` variability (present vs empty) can expose parser edge cases.
- Deterministic vectors may fail if provider defaults or RNG/signing mode behavior changes unexpectedly.

### Study Notes
- This slice includes multiple sequential case IDs (`..._237` to `..._239`, `..._252` to `..._253`), suggesting systematic coverage across parameter sets.
- Compare signature lengths and key lengths between `192s` and `256s` entries to validate parameter-set-specific sizing expectations.
- Use these records as canonical examples when adding new SLH-DSA EVP test vectors: keep field order and control flags consistent.

### Chunk 33: `chunk-9dbf75d2e011-00033-of-00080`

### `evppkey_slh_dsa_siggen.txt` (chunk `00033/00080`) research notes

- **Purpose**
  - This chunk is a large block of **EVP test vectors** for `SLH-DSA-SHAKE-256s` signature generation in OpenSSL’s `30-test_evp_data` suite.
  - It encodes deterministic sign cases with fixed private keys, messages, and expected signatures.

- **Visible record structure / important symbols**
  - `Ctrl = deterministic:1` forces reproducible signing output.
  - `Ctrl = message-encoding:1` indicates binary message handling encoded as hex text in-file.
  - `Ctrl = hexcontext-string:...` supplies per-test deterministic context/domain-separation input.
  - `PrivateKeyRaw = <test-id>:SLH-DSA-SHAKE-256s:<hex>` defines raw private key material plus a named key id (e.g., `_254`, `_255`, `_256`, `_257`).
  - `FIPSversion = >=3.5.0` gates these vectors to supported FIPS-capable builds/versions.
  - `Sign-Message = SLH-DSA-SHAKE-256s:<key-id>` defines the operation under test.
  - `Extended-Test = 1` marks heavy/extended vectors.
  - `Input = <hex>` is message bytes.
  - `Output = <hex>` is expected signature bytes.

- **Chunk-local observations**
  - Contains complete cases for `SLH_DSA_SHAKE_256s_254` through `_256`, and begins `_257`.
  - Starts and ends mid-stream (chunk boundary), so the very first/last hex blocks are partial from adjacent records.

- **Dependencies / integration role**
  - Depends on OpenSSL EVP test harness parsing this recipe format (the `evp_test`-style data runner used by `30-test_evp_data` recipes).
  - Depends on provider/algorithm availability for `SLH-DSA-SHAKE-256s`, and version gating via `FIPSversion`.
  - Acts as a regression oracle: implementation must produce exactly these signatures under deterministic controls.

- **Risks / maintenance concerns**
  - Extremely long single-line hex payloads are fragile to accidental edits/line-wrap corruption.
  - Deterministic-output tests can fail from subtle control-path changes (context handling, encoding, key parse rules) even when core math is correct.
  - Name coupling risk: mismatches between `PrivateKeyRaw` ids and `Sign-Message` references will silently invalidate intent.
  - Partial/chunked review makes it easy to miss record separators or malformed boundaries.

- **Study notes**
  - For understanding semantics, map one full record end-to-end in the complete file (outside this chunk) to confirm parser behavior.
  - Verify how `hexcontext-string` and `message-encoding` are consumed in the EVP test engine; these are likely the most behavior-sensitive knobs in this data block.

### Chunk 34: `chunk-9dbf75d2e011-00034-of-00080`

## `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt` (chunk-9dbf75d2e011-00034-of-00080)

### Purpose
This chunk is test-vector data for EVP_PKEY SLH-DSA signature generation (`siggen`) in OpenSSL’s EVP data-driven test framework.  
It encodes deterministic known-answer cases for multiple SLH-DSA parameter sets.

### Important symbols/configuration seen in this chunk
- `Ctrl = deterministic:1`: forces deterministic signing behavior for reproducible expected outputs.
- `Ctrl = message-encoding:{0|1}`: toggles message-encoding mode across cases.
- `Ctrl = hexcontext-string:<hex>`: per-test context/domain-separation input (present in some cases).
- `PrivateKeyRaw = <case-id>:<alg-name>:<hex>`: raw private key material bound to a named vector ID.
- `FIPSversion = >=3.5.0`: gates these vectors to FIPS/provider versions at or above 3.5.0.
- `Sign-Message = <alg-name>:<case-id>`: links operation to the declared key/vector.
- `Extended-Test = 1`: marks extended/long-form test vectors.
- `Input = <hex>` and `Output = <hex>`: message and expected signature.
- Parameter sets visible: `SLH-DSA-SHAKE-256s`, `SLH-DSA-SHA2-128s` (vector IDs like `_258`, `_271`…`_277`).

### Dependencies
- OpenSSL EVP test harness parser for `evp_test`-style recipe files.
- SLH-DSA implementation in providers (including FIPS provider path due to `FIPSversion` constraints).
- Deterministic signing controls and message-encoding controls supported by the SLH-DSA EVP_PKEY layer.

### Integration role
This file acts as regression/KAT coverage for post-quantum SLH-DSA signature generation in recipe `30-test_evp_data`, validating that EVP signing outputs exactly match fixed vectors under specific controls and algorithm variants.

### Risks / maintenance concerns
- Very high fragility: a single hex typo invalidates vectors.
- Low readability: massive inline hex blobs make review/debug difficult.
- Parsing/perf overhead from extremely large vectors.
- Chunk shows mixed modes (`message-encoding` 0 and 1); mode/key/vector mismatches are easy to introduce.

### Study notes
- Treat each block as an independent vector: `Ctrl*` + `PrivateKeyRaw` + `Sign-Message` + `Input` => expected `Output`.
- Case IDs (`SLH_DSA_SHA2_128s_27x`, etc.) are the stable handles for debugging failures.
- For failures, first verify control flags (`deterministic`, `message-encoding`, `hexcontext-string`) before suspecting key/signature bytes.

### Chunk 35: `chunk-9dbf75d2e011-00035-of-00080`

## Chunk: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt` (partial)

**Purpose**
- This chunk is pure EVP test-vector data for **SLH-DSA signature generation**, specifically repeated cases for `SLH-DSA-SHA2-192s`.
- It validates that signing with fixed private keys and fixed inputs yields exact expected signatures.

**Important symbols/configuration**
- `Ctrl = deterministic:1`: forces deterministic signing behavior for reproducible vector checks.
- `Ctrl = message-encoding:0`: uses raw message input mode (no alternate encoding path).
- `PrivateKeyRaw = <case-id>:SLH-DSA-SHA2-192s:<hex>`: embeds per-case private key material.
- `FIPSversion = >=3.5.0`: gates these vectors to FIPS/provider versions that support this algorithm path.
- `Sign-Message = SLH-DSA-SHA2-192s:<case-id>`: declares operation + key reference.
- `Extended-Test = 1`: marks these as extended/large vector tests.
- `Input` / `Output`: message bytes and expected signature bytes (hex), often very large.

**Dependencies**
- OpenSSL EVP test harness/parser (the `evp_test` data-file format).
- Provider implementations exposing `SLH-DSA-SHA2-192s` (default/FIPS as configured by the recipe).
- FIPS capability/version handling logic due to `FIPSversion` constraints.

**Integration role**
- Feeds recipe-level regression tests (`30-test_evp_data`) to verify interoperability and stability of SLH-DSA signing outputs.
- Acts as conformance data rather than executable logic; failures point to provider/signature behavior or parsing/regression issues.

**Risks**
- Extremely long hex blobs are error-prone (truncation, transcription, accidental whitespace edits).
- Deterministic-only vectors may miss bugs that appear in non-deterministic/randomized paths.
- Version gating can silently skip coverage on older or mismatched FIPS builds.
- File size and large vectors can increase test I/O and parsing cost.

**Study notes**
- Each block is self-contained and repeatable: controls → key → gating → sign command → input/output oracle.
- In this slice, case IDs appear sequential (`..._278` through `..._284`) under one parameter set, suggesting batch-generated coverage for the same algorithm family.
- One visible short-message case (`Input = F7`) alongside very large inputs indicates coverage across message sizes.

### Chunk 36: `chunk-9dbf75d2e011-00036-of-00080`

### CHUNK Notes — `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt` (chunk-9dbf75d2e011-00036-of-00080)

- **Purpose (observed in chunk):** This chunk is a large set of **SLH-DSA signature-generation test vectors** for OpenSSL EVP tests, with per-case key material, controls, input message, and expected signature output.
- **Format/signals:** Repeating key-value blocks using fields like:
  - `Ctrl = deterministic:1`
  - `Ctrl = message-encoding:0`
  - `PrivateKeyRaw = <case-id>:SLH-DSA-SHA2-256s:<hex>`
  - `FIPSversion = >=3.5.0`
  - `Sign-Message = SLH-DSA-SHA2-256s:<case-id>`
  - `Extended-Test = 1`
  - `Input = <hex>`
  - `Output = <hex>`
- **Important symbols/configuration in this slice:**
  - Case IDs shown: `SLH_DSA_SHA2_256s_285` through `..._288`.
  - Algorithm label is consistently `SLH-DSA-SHA2-256s`.
  - Deterministic signing is explicitly required (`deterministic:1`), so output must match exact vectors.
  - `message-encoding:0` indicates a specific signing mode/config expected by the harness.
  - `FIPSversion >=3.5.0` gates execution to newer FIPS-capable contexts.
- **Dependencies (inferred from structure):**
  - Depends on OpenSSL EVP test harness parsing this vector format.
  - Depends on provider support for SLH-DSA SHA2-256s and deterministic mode.
  - Depends on FIPS version gating logic honoring `FIPSversion` lines.
- **Integration role:** Feeds recipe `30-test_evp_data` with deterministic known-answer tests (KAT-style) to verify EVP_PKEY sign behavior for post-quantum SLH-DSA parameter set `256s`.
- **Risks/fragility:**
  - Extremely long hex blobs make manual review/error detection difficult; one-byte corruption can break vectors.
  - Deterministic outputs are brittle to implementation/config changes.
  - Version gate can silently skip coverage in older FIPS environments.
  - Very large vectors can increase test runtime/memory pressure.
- **Study notes:**
  - This is clearly **data**, not algorithm logic; correctness depends on parser + EVP/provider path.
  - Vector `..._288` in this chunk includes tiny input (`Input = 58`), useful as a boundary/short-message case among much larger inputs.
  - To fully understand semantics of `Ctrl` fields, correlate with the EVP test parser/driver implementation (outside this chunk).

### Chunk 37: `chunk-9dbf75d2e011-00037-of-00080`

### `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt` (chunk `chunk-9dbf75d2e011-00037-of-00080`)

**Purpose**
- This chunk is test-vector data for EVP_PKEY SLH-DSA signature generation tests.
- It defines deterministic sign cases with fixed private keys, messages (`Input`), and expected signatures (`Output`).

**Important symbols/config**
- `Ctrl = deterministic:1`: requests deterministic signing behavior for reproducible vectors.
- `Ctrl = message-encoding:0`: indicates raw/binary-style message handling in this vector format.
- `PrivateKeyRaw = <case-id>:<alg-name>:<hex>`: embeds raw private key material and algorithm mapping.
- `FIPSversion = >=3.5.0`: gates these vectors to environments with FIPS/provider support at or above 3.5.0.
- `Sign-Message = <alg-label>:<case-id>`: links operation to the keyed test case.
- `Extended-Test = 1`: marks extended/large test coverage mode.
- `Input` / `Output`: message bytes and expected signature bytes (hex).

**What appears in this specific chunk**
- Multiple sequential cases for `SLH-DSA-SHA2-256s` (`..._289`, `..._290`, `..._291`).
- Transition into `SLH-DSA-SHAKE-128s` (`..._292`, `..._293`).
- The chunk starts/ends mid-stream (very large hex blocks), so some records are partial from chunk boundaries.

**Dependencies and integration role**
- Consumed by OpenSSL EVP data-driven test harness (recipe-driven test execution under `30-test_evp_data`).
- Depends on provider-side SLH-DSA implementations and naming consistency between labels (`SLH_DSA_*` vs `SLH-DSA-*`).
- FIPS gating means behavior differs by build/provider configuration.

**Risks / maintenance notes**
- High fragility: a one-character hex edit breaks expected signature matching.
- Large vectors increase diff noise and merge-conflict risk.
- Deterministic/fixed-output expectations can fail if provider behavior, encoding rules, or algorithm identifiers change.
- Partial-chunk review risk: final case completeness (e.g., full `Input`/`Output`) must be confirmed from adjacent chunks.

**Study notes**
- Treat each block as an independent KAT-style sign test record.
- Verify parser assumptions on `Ctrl` directives and `Sign-Message` label resolution.
- When debugging failures, first check algorithm label mapping and FIPS-version gating before suspecting cryptographic core logic.

### Chunk 38: `chunk-9dbf75d2e011-00038-of-00080`

### Chunk: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt` (`chunk-9dbf75d2e011-00038-of-00080`)

**Purpose**
- This chunk is a dense set of **SLH-DSA signature-generation test vectors** in OpenSSL EVP test-data format.
- It validates that signing produces exact expected `Output` signatures for fixed private keys and messages.

**Key symbols / configuration in this chunk**
- `Ctrl = deterministic:1`
  - Forces deterministic signing behavior (no entropy variance in expected output).
- `Ctrl = message-encoding:0`
  - Explicitly pins message processing mode for vector reproducibility.
- `PrivateKeyRaw = <alias>:<algorithm>:<hex>`
  - Raw private key fixture definitions, e.g. `SLH_DSA_SHAKE_128s_294`, `..._295`, ... up through `SLH_DSA_SHAKE_192s_301`.
- `FIPSversion = >=3.5.0`
  - Gating condition: vectors are intended for FIPS provider versions at or above 3.5.0.
- `Sign-Message = <algorithm>:<key-alias>`
  - Test action binding algorithm + key fixture.
- `Extended-Test = 1`
  - Marks these as extended/large-vector tests.
- `Input = <hex>` / `Output = <hex>`
  - Message bytes and expected signature bytes (very large hex payloads).

**What this chunk specifically covers**
- Multiple sequential SLH-DSA SHAKE parameter sets:
  - `SLH-DSA-SHAKE-128s` vectors (`..._294` to `..._298`).
  - Transition into `SLH-DSA-SHAKE-192s` vectors (`..._299` onward).
- Includes both large-message cases and very short input case (`Input = 03`) for edge coverage.

**Dependencies / integration role**
- Depends on OpenSSL EVP test harness parsing key-value vector files in `30-test_evp_data`.
- Exercises SLH-DSA provider implementation (including FIPS-conditional paths).
- Acts as a regression anchor: detects behavioral drift in deterministic signing, encoding handling, and parameter-set-specific outputs.

**Risks / fragility**
- Extremely large hex blocks are corruption-prone (single-character error breaks expected results).
- Deterministic vectors can fail after legitimate algorithm/provider behavior changes unless vectors are updated in lockstep.
- `FIPSversion` gating may hide failures in environments not matching `>=3.5.0`.
- Mixed parameter sets in one long file increase maintenance/debug cost when a single vector fails.

**Study notes**
- Vector naming is sequential and useful for bisecting failures (`..._294`, `..._295`, etc.).
- The `Ctrl` fields are critical context; signature mismatches should first check deterministic and encoding controls before cryptographic internals.
- Useful follow-up is mapping each alias to expected key/signature sizes per SLH-DSA parameter set to quickly spot truncation/format errors.

### Chunk 39: `chunk-9dbf75d2e011-00039-of-00080`

## Chunk Notes — `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt` (chunk-9dbf75d2e011-00039-of-00080)

### Purpose
This chunk is a **test-vector block** for EVP_PKEY SLH-DSA signature generation. It encodes known-answer cases (private key + message input + expected signature output) for SHAKE-based SLH-DSA parameter sets.

### Important Symbols / Configuration
- `PrivateKeyRaw = <case-id>:<algorithm>:<hex>`
  - Case IDs seen here include:
    - `SLH_DSA_SHAKE_192s_302` … `SLH_DSA_SHAKE_192s_305`
    - `SLH_DSA_SHAKE_256s_306`, `..._307`
- `Sign-Message = <algorithm>:<case-id>`
  - Binds each vector to a specific sign operation.
- `Ctrl = deterministic:1`
  - Forces deterministic signing behavior for reproducible KAT outputs.
- `Ctrl = message-encoding:0`
  - Signals a specific message handling mode (raw/direct mode in this test format).
- `FIPSversion = >=3.5.0`
  - Gates execution to FIPS-capable versions supporting these vectors.
- `Extended-Test = 1`
  - Marks these as extended/heavier vectors.
- `Input` / `Output`
  - Hex message payload and expected signature; sizes vary from very short (`Input = F5`) to very large.

### Dependencies
- OpenSSL EVP_PKEY SLH-DSA implementation (SHAKE-192s / SHAKE-256s variants).
- EVP test recipe parser used by `30-test_evp_data` infrastructure.
- FIPS provider/version logic for `FIPSversion` conditional execution.

### Integration Role
This data file chunk is consumed by OpenSSL’s EVP data-driven test harness to validate that SLH-DSA signing returns exact expected signatures under deterministic controls across multiple parameter sets and message sizes.

### Risks / Fragility
- **Data integrity risk:** very long hex blobs are easy to corrupt via truncation/whitespace edits.
- **Parser sensitivity:** key names and separators (`=`, `:`) are strict; minor format drift can silently skip or fail tests.
- **Chunk boundary ambiguity:** this partial view starts with raw hex before a `Ctrl` line, likely continuation of a prior vector—manual edits here are high-risk without whole-file context.
- **Runtime cost:** `Extended-Test = 1` vectors are large and can increase test runtime/memory pressure.

### Study Notes
- Focus on the recurring record schema: `Ctrl* -> PrivateKeyRaw -> FIPSversion -> Sign-Message -> Extended-Test -> Input -> Output`.
- Compare 192s vs 256s blocks for coverage breadth (same control model, different parameter sets).
- Treat this file as canonical KAT material: prefer tooling/generation paths over manual editing.

### Chunk 40: `chunk-9dbf75d2e011-00040-of-00080`

## Chunk Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt` (chunk-9dbf75d2e011-00040-of-00080)

### Purpose
This chunk is test-vector data (not executable code) for EVP_PKEY signature-generation tests of **SLH-DSA-SHAKE-256s** in OpenSSL’s `evp_test` framework. It validates that signing produces exact expected outputs for fixed inputs/keys.

### Important symbols/configuration seen
- `Ctrl = deterministic:1`
- `Ctrl = message-encoding:0`
- `PrivateKeyRaw = <case-id>:SLH-DSA-SHAKE-256s:<hex>`
- `FIPSversion = >=3.5.0`
- `Sign-Message = SLH-DSA-SHAKE-256s:<case-id>`
- `Extended-Test = 1`
- `Input = <very large hex message>`
- `Output = <very large hex signature>`

This chunk includes multiple sequential cases, notably `SLH_DSA_SHAKE_256s_308`, `_309`, and start of `_310`.

### Dependencies and integration role
- Depends on OpenSSL EVP test parser/runner accepting this key-value stanza format.
- Depends on provider support for `SLH-DSA-SHAKE-256s` and raw private-key import.
- `FIPSversion` gate ties execution to FIPS provider/version behavior.
- Integrated into the `30-test_evp_data` recipe suite as regression/KAT-style coverage for post-quantum signature paths.

### Risks
- Extremely long hex payloads are fragile: a single character error breaks vector validity.
- Chunk begins/ends mid-stream, so stanza boundary damage is possible if edited manually.
- Deterministic/signing control semantics must match implementation; parser/control drift could cause false failures.
- Version-gated tests may silently skip in mismatched FIPS environments, hiding regressions.

### Study notes
- This is primarily conformance data; review value comes from field semantics and case coverage, not algorithm logic.
- For deeper verification, compare adjacent chunks to confirm full stanza boundaries and continuity of `_310`.
- Useful follow-up: confirm expected signature sizes and whether `message-encoding:0` maps to raw-message mode in current EVP test docs.

### Chunk 41: `chunk-9dbf75d2e011-00041-of-00080`

### Chunk Notes — `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt` (chunk-9dbf75d2e011-00041-of-00080)

**Purpose**
- This chunk is a large block of **SLH-DSA signature-generation test vectors** used by OpenSSL EVP data-driven tests.
- It defines multiple named test cases (e.g., `SLH_DSA_SHAKE_256s_311`, `_312`, `SLH_DSA_SHA2_128f_313`, `_314`, `_315`) with fixed private keys, inputs, controls, and expected outputs.

**Important Symbols / Configuration**
- `PrivateKeyRaw = <case-id>:<alg-name>:<hexkey>`  
  - Binds a test alias to algorithm + raw private key bytes.
- `FIPSversion = >=3.5.0`  
  - Gating: these tests are intended to run only when FIPS version condition is met.
- `Sign-Message = <alg-name>:<case-id>`  
  - Executes signing using the referenced key/algorithm entry.
- `Extended-Test = 1`  
  - Marks some vectors as extended/heavier.
- `Input = <hex>` / `Output = <hex>`  
  - Message bytes and expected signature bytes.
- `Ctrl = ...` controls seen here:
  - `deterministic:1` and `deterministic:0`
  - `message-encoding:0` and `message-encoding:1`
  - `hextest-entropy:<hex>`
  - `hexcontext-string:<hex>`

**Dependencies**
- Depends on EVP test recipe parser accepting this key/value vector format.
- Depends on SLH-DSA implementations/providers for:
  - `SLH-DSA-SHAKE-256s`
  - `SLH-DSA-SHA2-128f`
- Depends on support for control-channel options (`Ctrl`) in signing path.

**Integration Role**
- Serves as **golden-answer regression coverage** for SLH-DSA signing behavior across:
  - deterministic vs randomized signing,
  - message-encoding modes,
  - explicit entropy/context inputs,
  - multiple parameter sets.
- Helps ensure algorithm/provider/FIPS path changes do not alter expected signatures for fixed vectors.

**Risks / Fragility**
- Extremely large hex blobs are format-fragile (single-character corruption breaks tests).
- Algorithm-name or case-id mismatch between `PrivateKeyRaw` and `Sign-Message` would silently invalidate intent.
- Conditional execution (`FIPSversion`) can hide failures if environment/version gating is misunderstood.
- Randomized-mode vectors (`deterministic:0`) rely on explicit entropy/context controls; parser/control handling bugs could cause non-reproducible failures.

**Study Notes**
- Track each test case as a block boundary: `PrivateKeyRaw` → optional `Ctrl`/`Extended-Test` → `Sign-Message` → `Input` → `Output`.
- For debugging failures, first verify:
  1. control values applied (`deterministic`, `message-encoding`, entropy/context),
  2. algorithm string exactness,
  3. expected signature length vs selected SLH-DSA parameter set.
- This chunk appears deep in a very large vector file and is likely one of many sequential SLH-DSA siggen cases.

### Chunk 42: `chunk-9dbf75d2e011-00042-of-00080`

## Chunk Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt` (chunk-9dbf75d2e011-00042-of-00080)

### Purpose
This chunk is test-vector data for EVP signature generation with SLH-DSA (post-quantum). It provides known-answer style sign cases: private key + message + controls + expected signature output.

### Key Symbols / Configuration Seen
- `PrivateKeyRaw = <label>:<algorithm>:<hex>`  
- `Sign-Message = <algorithm>:<label>`
- `Input = <hex message>`
- `Output = <hex signature>`
- `Ctrl = hextest-entropy:<hex>`  
- `Ctrl = deterministic:0`
- `Ctrl = message-encoding:1`
- `Ctrl = hexcontext-string:<hex or empty>`
- `FIPSversion = >=3.5.0`
- `Extended-Test = 1` (present on many entries)

### What This Chunk Covers
- Multiple sequential vectors for `SLH-DSA-SHA2-128f` (`..._316` to `..._319` visible).
- Then vectors for `SLH-DSA-SHA2-192f` (`..._332`, `..._333` visible).
- Very large `Input` and `Output` blobs, consistent with large SLH-DSA signatures/messages.
- Chunk begins/ends mid-stream, so some case boundaries are split across chunks.

### Dependencies / Integration Role
- Depends on EVP test-file parser understanding these directives.
- Depends on SLH-DSA algorithm availability in the tested OpenSSL build/provider stack.
- `FIPSversion >=3.5.0` gates these vectors to suitable FIPS-capable versions.
- `hextest-entropy` + `deterministic:0` indicates randomized signing path is exercised with injected deterministic entropy for reproducible expected outputs.

### Risks / Fragility
- Extremely large hex literals are hard to review and easy to corrupt by accidental edits.
- Parser/format sensitivity: missing delimiter/newline/field order issues can invalidate a case.
- Any behavioral changes in entropy injection, message encoding, or context handling can break many vectors.
- Because this is a partial chunk, local correctness checks can miss cross-boundary structural issues.

### Study Notes
- `hexcontext-string` varies and is sometimes empty, likely to exercise context-bound and no-context signing paths.
- Security-level transition is visible (`128f` to `192f`), useful for comparing expected size/performance implications across parameter sets.
- `Extended-Test` suggests these cases may be optional/heavier-path vectors in the broader test run.

### Chunk 43: `chunk-9dbf75d2e011-00043-of-00080`

### Chunk Notes: `evppkey_slh_dsa_siggen.txt` (bytes 11010048–11272192)

- **Purpose**
  - This chunk is test-vector data for OpenSSL EVP signature generation using `SLH-DSA-SHA2-192f`.
  - It encodes expected signer outputs (`Output`) for fixed inputs, keys, and control parameters.

- **Important symbols/configuration observed**
  - `PrivateKeyRaw = SLH_DSA_SHA2_192f_334/335/336:SLH-DSA-SHA2-192f:<hex>`
  - `Sign-Message = SLH-DSA-SHA2-192f:<key-id>`
  - `FIPSversion = >=3.5.0` (test gating by FIPS/provider capability version)
  - `Extended-Test = 1`
  - `Input = <hex message>`
  - `Output = <hex signature>`
  - `Ctrl` fields:
    - `hextest-entropy:<hex>` (fixed entropy to make non-deterministic signing reproducible)
    - `deterministic:0`
    - `message-encoding:1`
    - `hexcontext-string:<hex>` (explicit context/domain-separation input)

- **Dependencies**
  - Consumed by OpenSSL’s EVP data-driven test harness (recipe under `test/recipes/30-test_evp_data`).
  - Requires provider support for `SLH-DSA-SHA2-192f` and FIPS version condition satisfaction.
  - Relies on parser conventions for stanza boundaries and field names.

- **Integration role**
  - Serves as regression/compatibility vectors to verify exact signature bytes under controlled entropy and context.
  - Helps ensure stable behavior for SLH-DSA integration in EVP and provider layers, including FIPS-gated paths.

- **Risks / fragility**
  - Extremely large hex blobs are easy to corrupt via whitespace, truncation, or copy/edit mistakes.
  - `deterministic:0` plus fixed entropy can be misunderstood; removing/changing entropy will break expected outputs.
  - Version gate (`>=3.5.0`) can cause silent skips/mismatched expectations across environments.

- **Study notes**
  - This chunk includes at least three clear test stanzas (`..._334`, `..._335`, `..._336`) and likely the tail of a previous one.
  - To understand failures, first confirm stanza parsing, then verify entropy/context controls before investigating algorithm/provider bugs.

### Chunk 44: `chunk-9dbf75d2e011-00044-of-00080`

## `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt` (chunk `00044/00080`)

**Purpose**
- This chunk is part of EVP test-vector data for **SLH-DSA signature generation**.
- It encodes reproducible sign tests for parameter sets like `SLH-DSA-SHA2-192f` and `SLH-DSA-SHA2-256f`.

**Important symbols/configuration seen**
- `PrivateKeyRaw = <case-id>:<alg-name>:<hex>` defines raw private key material per case.
- `Sign-Message = <alg-name>:<case-id>` binds the operation to a named key case.
- `Input = <hex>` is the message payload (already hex-encoded in file).
- `Output = <hex>` is the expected signature.
- `Ctrl = hextest-entropy:<hex>` injects deterministic entropy for reproducible non-deterministic signing paths.
- `Ctrl = deterministic:0` explicitly exercises randomized signing behavior.
- `Ctrl = message-encoding:1` enables a non-default message handling mode in the EVP test harness.
- `Ctrl = hexcontext-string:<hex or empty>` tests context-string handling, including empty context.
- `FIPSversion = >=3.5.0` gates these vectors to newer FIPS-capable builds.
- `Extended-Test = 1` appears on some cases, indicating additional checks for those vectors.

**Dependencies**
- OpenSSL EVP test harness/parser (the `30-test_evp_data` pipeline).
- SLH-DSA provider implementation and keymgmt/signature plumbing.
- FIPS provider/version gating logic.

**Integration role**
- Supplies high-volume golden vectors used by automated recipe tests to verify SLH-DSA sign output stability and control-path behavior under fixed entropy/context settings.

**Risks**
- Chunk starts/ends mid-record, so direct manual parsing from this slice alone is unsafe.
- Very large hex blobs increase CI I/O and can make failures hard to triage.
- Tight coupling to entropy/control semantics may cause brittle failures if provider/test-control behavior changes.

**Study notes**
- Case IDs (`..._337`, `..._338`, `..._351`) suggest sequential vector expansion.
- The mix of `192f` and `256f` cases in one area helps compare parameter-set behavior under identical harness controls.

### Chunk 45: `chunk-9dbf75d2e011-00045-of-00080`

### Chunk Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt` (chunk-9dbf75d2e011-00045-of-00080)

**Purpose**
- This chunk is test-vector data for SLH-DSA signature generation in OpenSSL’s EVP data-driven test suite.
- It defines known inputs, key material, and expected signatures for `SLH-DSA-SHA2-256f` cases.

**What appears in this chunk**
- Very large hex blobs (likely signature/output payloads and/or continuation of prior records).
- Per-test controls such as:
  - `Ctrl = hextest-entropy:...`
  - `Ctrl = deterministic:0`
  - `Ctrl = message-encoding:1`
  - `Ctrl = hexcontext-string:...`
- Raw key entries:
  - `PrivateKeyRaw = SLH_DSA_SHA2_256f_352:SLH-DSA-SHA2-256f:...`
  - `PrivateKeyRaw = SLH_DSA_SHA2_256f_353:SLH-DSA-SHA2-256f:...`
- Version gating and execution directives:
  - `FIPSversion = >=3.5.0`
  - `Sign-Message = SLH-DSA-SHA2-256f:...`
  - `Extended-Test = 1`
  - `Input = ...`
  - `Output = ...`

**Important symbols/configuration**
- `FIPSversion >=3.5.0` gates these vectors to newer FIPS-capable builds.
- `Extended-Test = 1` marks these as heavier/extended coverage vectors.
- `deterministic:0` indicates non-deterministic signing mode, while explicit `hextest-entropy` and `hexcontext-string` make test outputs reproducible in harness context.
- `message-encoding:1` toggles a specific message encoding mode expected by the test parser/engine.

**Dependencies**
- OpenSSL EVP test recipe parser (`test/recipes/30-test_evp_data` machinery).
- SLH-DSA implementation/provider support (`SLH-DSA-SHA2-256f`).
- FIPS/provider version behavior due to explicit `FIPSversion` condition.

**Integration role**
- This data is consumed by the EVP signature-generation regression tests to verify exact signature bytes under controlled entropy/context inputs.
- It contributes algorithm-specific coverage for post-quantum SLH-DSA in OpenSSL’s automated test pipeline.

**Risks / fragility**
- Extremely long hex lines are easy to corrupt with accidental edits, wrapping, truncation, or whitespace changes.
- Any parser-format deviation (`key = value`, delimiter placement, label naming) can break test ingestion.
- Version-gated vectors may silently skip on older environments, reducing apparent coverage.

**Study notes**
- The chunk starts mid-stream in a large hex blob, so some surrounding test-case boundaries are outside this view.
- For deeper understanding, compare with adjacent chunks to map full case boundaries and confirm how each `Ctrl` block maps to each `Sign-Message` record.

### Chunk 46: `chunk-9dbf75d2e011-00046-of-00080`

### Chunk Notes — `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt` (partial)

**Purpose**
- This chunk is part of OpenSSL EVP data-driven signature-generation vectors for **SLH-DSA (SHA2-256f)**.
- It defines reproducible `Sign-Message` test cases with fixed entropy and expected signature output.

**Important symbols / configuration seen**
- `PrivateKeyRaw = SLH_DSA_SHA2_256f_354|355|356:SLH-DSA-SHA2-256f:<hex>`  
  - Declares named raw private keys plus algorithm binding.
- `FIPSversion = >=3.5.0`  
  - Gates these cases to FIPS/provider versions supporting this algorithm.
- `Sign-Message = SLH-DSA-SHA2-256f:<key-id>`  
  - Binds operation + algorithm + key fixture.
- `Extended-Test = 1`  
  - Marks these as extended/heavier vectors.
- `Ctrl` fields:
  - `hextest-entropy:<hex>`: deterministic entropy injection for reproducible randomized signing.
  - `deterministic:0`: signing path is non-deterministic by design, stabilized via test entropy.
  - `message-encoding:1`
  - `hexcontext-string:<hex or empty>`: context parameter coverage (empty and non-empty shown).
- `Input = <very long hex>` and `Output = <very long hex>`  
  - Message bytes and expected generated signature bytes.

**Dependencies**
- Consumed by OpenSSL EVP test harness for `30-test_evp_data` recipes.
- Depends on SLH-DSA implementation/provider availability (and FIPS-capable build for gated cases).
- Parser dependency on strict `key = value` formatting and contiguous hex payloads.

**Integration role**
- Acts as conformance/regression data for SLH-DSA signature generation in EVP.
- Ensures provider behavior (including context handling and entropy plumbing) matches expected vectors.
- Supports FIPS-path validation by conditionally enabling vectors per `FIPSversion`.

**Risks / fragility**
- Extremely large hex blobs are hard to review and easy to corrupt by whitespace/line-wrap edits.
- Mis-set `Ctrl` knobs (`deterministic`, entropy, context) can cause false failures that look crypto-related.
- Version gating (`>=3.5.0`) can silently skip coverage on older test environments.

**Study notes**
- This chunk appears to transition across adjacent cases (`_354` → `_355` → `_356`) and includes tail/head overlap of neighboring vectors.
- For debugging failures, first verify: algorithm label match, key-id linkage, `Ctrl` values, then exact `Input`/`Output` hex integrity.
- If failures are environment-specific, check whether tests were skipped by `FIPSversion` before investigating signature mismatch.

### Chunk 47: `chunk-9dbf75d2e011-00047-of-00080`

### Chunk Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt` (chunk `...00047-of-00080`)

**Purpose**
- This chunk is test-vector data for EVP_PKEY signature generation of **SLH-DSA** (SPHINCS+-family) in OpenSSL’s `evp_test` recipe format.
- It validates that signing outputs match fixed known-answer vectors across parameter sets (seen here: `SLH-DSA-SHA2-256f`, `SLH-DSA-SHAKE-128f`).

**Important symbols/configuration seen**
- `PrivateKeyRaw = <id>:<alg-name>:<hex>`: raw private key material for a named test case.
- `Sign-Message = <alg-name>:<id>`: execute signing using that key/algorithm.
- `Input = <hex>` / `Output = <hex>`: message and expected signature bytes.
- `Ctrl = hextest-entropy:<hex>`: inject fixed entropy for randomized signing paths.
- `Ctrl = deterministic:0`: explicitly non-deterministic mode; entropy control is required for reproducible KATs.
- `Ctrl = message-encoding:1` and `Ctrl = hexcontext-string:<hex>`: enable encoded-message/context behavior for SLH-DSA tests.
- `FIPSversion = >=3.5.0`: gate these vectors to FIPS/provider versions that support this behavior.
- `Extended-Test = 1` appears on some cases, likely enabling extra checks for that vector set.

**Dependencies / integration role**
- Consumed by OpenSSL’s `evp_test` parser and SLH-DSA EVP_PKEY implementation.
- Depends on provider support for these algorithm names and key import/sign paths (default/FIPS provider behavior).
- This file acts as regression/KAT coverage in the OpenSSL test suite (`recipes/30-test_evp_data`).

**Risks / fragility**
- Very large inline hex vectors are hard to review and easy to corrupt with whitespace/line edits.
- Parser-format sensitivity (`Ctrl`, colon-delimited fields, ordering) can cause silent mis-tests or parse failures.
- Version gating (`FIPSversion`) can mask regressions if not kept aligned with provider feature rollout.
- Non-deterministic mode without proper `hextest-entropy` would make tests flaky.

**Study notes**
- This chunk starts/ends mid-stream; the leading giant hex block is likely continuation of a prior vector record.
- For deeper understanding, cross-check:
  - `evp_test` control handling for `hextest-entropy`, `message-encoding`, and context string fields.
  - SLH-DSA signing path in provider code to see exactly how `deterministic:0` + injected entropy affects signature generation.

### Chunk 48: `chunk-9dbf75d2e011-00048-of-00080`

## `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt` (chunk `00048/00080`)

**Purpose**
- This chunk is a large block of **SLH-DSA signature-generation test vectors** for OpenSSL’s EVP test framework.
- It validates that signing outputs match fixed expected signatures under controlled entropy/context inputs.

**Important symbols / configuration seen**
- `PrivateKeyRaw = <case-id>:SLH-DSA-SHAKE-<param-set>:<hex>`
- `Sign-Message = SLH-DSA-SHAKE-<param-set>:<case-id>`
- `Input = <hex message>`
- `Output = <hex signature>`
- `Ctrl = hextest-entropy:<hex>` and `Ctrl = deterministic:0`
- `Ctrl = message-encoding:1`
- `Ctrl = hexcontext-string:<hex>` (sometimes empty)
- `FIPSversion = >=3.5.0`
- `Extended-Test = 1`
- Param sets in this chunk include `SLH-DSA-SHAKE-128f` and later `SLH-DSA-SHAKE-192f`.

**Dependencies / integration role**
- Consumed by OpenSSL EVP data-driven tests (the `30-test_evp_data` recipe path indicates EVP parser/executor integration).
- Depends on provider-side SLH-DSA implementation and control handling (`entropy`, context string, encoding).
- `FIPSversion` gating ties vectors to FIPS-capable behavior/version constraints.

**Risks / maintenance concerns**
- Very large hex vectors are fragile: minor formatting or parser-rule mistakes can break many tests.
- `deterministic:0` would normally imply variability, so reproducibility relies on fixed `hextest-entropy`; any entropy-control behavior drift can cause false regressions.
- Version gating (`>=3.5.0`) can cause silent skips in older environments if not tracked.

**Study notes**
- Treat each block as an independent known-answer test case keyed by `case-id`.
- Focus on how `Ctrl` fields alter signing behavior, especially entropy and context.
- The chunk appears to be from a high-volume conformance dataset rather than handcrafted unit tests, so parser correctness and provider interoperability are central.

### Chunk 49: `chunk-9dbf75d2e011-00049-of-00080`

## CHUNK: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt`

### Purpose
This chunk is test-vector data for OpenSSL EVP signature-generation tests, specifically **SLH-DSA SHAKE-192f** cases. It defines reproducible sign operations and expected signatures for the `evp_test`-style recipe runner.

### Important symbols / configuration seen
- `Ctrl = hextest-entropy:<hex>`: injects fixed entropy for test reproducibility.
- `Ctrl = deterministic:0`: marks randomized signing mode (not deterministic signing).
- `Ctrl = message-encoding:1`: enables a specific message-encoding mode for these vectors.
- `Ctrl = hexcontext-string:<hex or empty>`: optional context string input.
- `PrivateKeyRaw = <case-id>:SLH-DSA-SHAKE-192f:<hex>`: raw private key material and alias.
- `FIPSversion = >=3.5.0`: gates these vectors to newer FIPS-capable builds.
- `Sign-Message = SLH-DSA-SHAKE-192f:<key-alias>`: operation under test.
- `Extended-Test = 1`: marks as extended/large vector coverage.
- `Input = <hex>` and `Output = <hex>`: message and expected signature.

### Dependencies
- OpenSSL EVP test parser/runner (`30-test_evp_data` recipe flow).
- SLH-DSA implementation/provider support (post-quantum signature path).
- FIPS provider/version behavior due to explicit `FIPSversion` guards.

### Integration role
This file feeds the regression suite with known-answer tests for SLH-DSA signing. It validates that EVP signing output matches expected vectors under controlled entropy and context settings, and that provider/FIPS gating behaves correctly.

### Risks / gotchas
- Chunk starts/ends mid-record (initial raw hex line), so local interpretation can miss boundaries.
- Very large hex payloads are fragile to copy/edit mistakes.
- `deterministic:0` + injected entropy is easy to misread; failures may look nondeterministic if entropy handling regresses.
- Version gating (`>=3.5.0`) can silently skip coverage on older environments.

### Study notes
- Treat each vector block as a structured record keyed by `Ctrl`, `PrivateKeyRaw`, `Sign-Message`, `Input`, `Output`.
- For debugging, verify alias linkage (`Sign-Message` key name matches `PrivateKeyRaw` label).
- If a test fails, first check entropy/context controls before suspecting core SLH-DSA math.

### Chunk 50: `chunk-9dbf75d2e011-00050-of-00080`

## Chunk Notes — `evppkey_slh_dsa_siggen.txt` (chunk-00050/00080)

**Purpose**
- This chunk is test-vector data for OpenSSL EVP PKEY signature-generation tests focused on **SLH-DSA (SPHINCS+) SHAKE variants**.
- It appears to define reproducible sign-generation cases (inputs + expected signatures) for the EVP test harness.

**Important symbols / configuration seen**
- `PrivateKeyRaw = <case-id>:<algorithm>:<hexkey>`  
  - Seen variants: `SLH-DSA-SHAKE-192f` (`..._393`, `..._394`, `..._395`) and `SLH-DSA-SHAKE-256f` (`..._408`).
- `FIPSversion = >=3.5.0`  
  - Explicit gating: these vectors are intended only when FIPS/provider version meets this threshold.
- `Sign-Message = <alg>:<case-id>`
- `Extended-Test = 1`
- `Input = <hex message>`
- `Output = <hex signature>`
- `Ctrl = ...` controls, including:
  - `hextest-entropy:<hex>`
  - `deterministic:0`
  - `message-encoding:1`
  - `hexcontext-string:<hex>`

**Dependencies / assumptions**
- Depends on OpenSSL’s EVP test recipe parser (`test/recipes/30-test_evp_data` flow) and SLH-DSA implementation in enabled providers.
- Depends on support for control directives (`Ctrl`) and raw private key loading for these PQC key types.
- FIPS/provider behavior is part of expected test routing because of `FIPSversion` constraints.

**Integration role**
- Serves as regression/KAT-style verification that EVP signing for SLH-DSA produces exact expected outputs under supplied entropy/context controls.
- Helps validate multiple parameter sets (192f/256f) and larger-message cases in one recipe stream.

**Risks / fragility**
- Very large hex blobs make this file high-risk for silent corruption from truncation, whitespace, or copy/paste errors.
- `deterministic:0` combined with explicit entropy/context implies reproducibility is control-driven; missing control handling would cause false failures.
- Version-gated vectors can be skipped on older environments, reducing effective coverage without obvious breakage.

**Study notes**
- This chunk is a **partial view** and starts/ends mid-stream; record boundaries may be outside the chunk.
- For deeper understanding, read adjacent chunks for header/comments and compare with EVP test parser docs to confirm exact meaning of `message-encoding:1` and control semantics.

### Chunk 51: `chunk-9dbf75d2e011-00051-of-00080`

## CHUNK: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt` (chunk-9dbf75d2e011-00051-of-00080)

- **Purpose**
  - This chunk is test-vector data for SLH-DSA signature generation in OpenSSL’s EVP data-driven test suite.
  - It captures randomized signing cases that are made reproducible via fixed test entropy.

- **Important symbols/configuration seen**
  - `Ctrl = hextest-entropy:<hex>`: injects fixed entropy so non-deterministic signing can be replayed exactly.
  - `Ctrl = deterministic:0`: explicitly tests randomized (not deterministic) signature generation.
  - `Ctrl = message-encoding:1`: message input is hex-encoded bytes.
  - `Ctrl = hexcontext-string:` and `Ctrl = hexcontext-string:<hex>`: exercises context-string handling (empty and non-empty cases).
  - `PrivateKeyRaw = SLH_DSA_SHAKE_256f_409/..._410:SLH-DSA-SHAKE-256f:<hex>`: raw private key fixtures for parameter set `SLH-DSA-SHAKE-256f`.
  - `FIPSversion = >=3.5.0`: version gate for FIPS/provider behavior.
  - `Sign-Message = SLH-DSA-SHAKE-256f:<key-id>`: operation under test.
  - `Extended-Test = 1`: marks expanded/large vector coverage.
  - `Input = ...`, `Output = ...`: message bytes and expected signature bytes.

- **Dependencies**
  - Depends on OpenSSL EVP test harness parsing this recipe format (`Ctrl`, `PrivateKeyRaw`, `Sign-Message`, `Input`, `Output` fields).
  - Depends on SLH-DSA implementation availability in the configured provider(s), and on the FIPS version gate.
  - Depends on deterministic test-RNG plumbing (`hextest-entropy`) to stabilize randomized signatures.

- **Integration role**
  - Acts as regression corpus for SLH-DSA siggen correctness, especially for randomized signing with controlled entropy.
  - Validates message/context encoding paths and large-signature handling for `SLH-DSA-SHAKE-256f`.
  - Feeds `30-test_evp_data` recipe execution with known-good expected outputs.

- **Risks / fragility points**
  - Very large hex payloads are brittle: any truncation, whitespace, or line corruption breaks parsing/comparison.
  - Randomized-signature tests are sensitive to RNG/control semantics; implementation or harness RNG changes can invalidate vectors.
  - Version-gated vectors (`FIPSversion >=3.5.0`) can silently skip on mismatched environments, reducing effective coverage.
  - Context-string edge cases (empty vs non-empty hex context) can regress if encoding rules drift.

- **Study notes**
  - This chunk appears to contain tail data from a prior case plus full records for `_409` and `_410` (with very large outputs).
  - Useful review path: verify output lengths against expected SLH-DSA-SHAKE-256f signature size, and confirm how `deterministic:0` + `hextest-entropy` is wired in the EVP test harness.

### Chunk 52: `chunk-9dbf75d2e011-00052-of-00080`

## CHUNK Notes — `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt` (partial view)

### Purpose
- This chunk is test-vector data for **SLH-DSA signature generation** in OpenSSL’s EVP data test framework.
- It encodes large ACVP-style known-answer vectors for `SLH-DSA-SHAKE-256f`, including message input and expected signature output.

### Important Symbols / Configuration Seen
- `Ctrl = hextest-entropy:<hex>`: per-case entropy control for reproducible randomized signing behavior in test mode.
- `Ctrl = deterministic:0`: explicitly marks non-deterministic signing mode (with controlled entropy input).
- `Ctrl = message-encoding:1`: indicates how `Input` should be interpreted by the harness.
- `Ctrl = hexcontext-string:<hex>`: context/domain-separation input for the signature operation.
- `PrivateKeyRaw = <case_id>:SLH-DSA-SHAKE-256f:<hex>`: raw private key material per vector (`..._411`, `..._412` visible).
- `FIPSversion = >=3.5.0`: version gate for running these vectors.
- `Sign-Message = SLH-DSA-SHAKE-256f:<case_id>`
- `Extended-Test = 1`
- `Input = <very long hex message>`
- `Output = <very long expected signature>`

### Dependencies
- Depends on OpenSSL EVP test-data parser semantics (`Ctrl`, `Input`, `Output`, key labels).
- Depends on SLH-DSA implementation availability in the provider stack and FIPS version compatibility (`>=3.5.0`).
- Depends on test harness support for huge hex payloads and controlled entropy injection.

### Integration Role
- Serves as high-volume conformance vectors in the `30-test_evp_data` recipe path.
- Validates that OpenSSL’s SLH-DSA-SHAKE-256f signing path produces exact expected signatures under controlled randomness/context settings.

### Risks / Maintenance Concerns
- Extremely large hex blobs are fragile: single-character corruption will invalidate vectors.
- Partial/chunked handling is risky: this chunk starts/ends across record boundaries, so local edits can accidentally break adjacent cases.
- Multiple `Ctrl` fields must stay aligned to the intended test case; mis-ordering silently changes test meaning.
- Version gating can hide regressions if CI/runtime versions differ from vector expectations.

### Study Notes
- This slice includes transition from one prior vector tail into full records around `SLH_DSA_SHAKE_256f_411` and `..._412`, then onward.
- Record pattern is consistent and repeatable: `Ctrl* -> PrivateKeyRaw -> FIPSversion -> Sign-Message -> Extended-Test -> Input -> Output`.
- `Extended-Test = 1` and message/signature lengths here are stress-level vectors, not minimal sanity checks.

### Chunk 53: `chunk-9dbf75d2e011-00053-of-00080`

### `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt` (chunk `9dbf75d2e011-00053-of-00080`)

**Purpose**
- This chunk is a large EVP test-vector block for **SLH-DSA signature generation** (post-quantum signatures), including very long message/signature cases.
- It appears to contain multiple case records (e.g., `SLH_DSA_SHAKE_256f_413`, `..._414`, `SLH_DSA_SHA2_128f_427`).

**Important symbols / config**
- `Ctrl = hextest-entropy:<hex>`: injects deterministic entropy into test RNG path.
- `Ctrl = deterministic:0`: explicitly tests randomized signing mode.
- `Ctrl = message-encoding:1`: enables SLH-DSA message encoding option.
- `Ctrl = hexcontext-string:<hex>`: sets context string used during signing.
- `PrivateKeyRaw = <id>:<alg>:<hex>`: raw private-key material for case-local key setup.
- `FIPSversion = >=3.5.0`: gates execution to FIPS-capable versions.
- `Sign-Message = <alg>:<id>`: performs sign operation for the named key/case.
- `Extended-Test = 1` (present in some records): marks heavy/long-vector coverage.
- `Input` / `Output`: message bytes and expected signature bytes (hex).

**Dependencies**
- OpenSSL EVP test harness/parser for recipe data files (`Ctrl`, `PrivateKeyRaw`, `Sign-Message` directives).
- SLH-DSA algorithm support in provider layer (default/FIPS provider paths).
- FIPS-capable build/runtime meeting `>=3.5.0`.

**Integration role**
- Acts as regression/KAT-style coverage for SLH-DSA sign behavior with explicit control parameters.
- Validates that provider option plumbing (`deterministic`, `message-encoding`, context string) and raw-key handling work correctly in EVP tests.
- Provides long-input stress coverage for signature generation.

**Risks / maintenance concerns**
- Extremely large hex blobs are fragile; a 1-byte edit breaks tests and is hard to review.
- Version gating can cause silent skip patterns in older environments.
- Failures may come from provider/FIPS configuration mismatches, not core algorithm defects.
- Large vectors increase test runtime and parsing overhead.

**Study notes**
- Record boundaries are best tracked by `PrivateKeyRaw` + `Sign-Message` pairs.
- This chunk starts/ends mid-stream relative to the full file, so treat it as partial context.
- For debugging, first verify control fields (`deterministic`, entropy, context) before checking algorithm internals.

### Chunk 54: `chunk-9dbf75d2e011-00054-of-00080`

## `evppkey_slh_dsa_siggen.txt` (chunk `00054/00080`)

### Purpose
This chunk is part of OpenSSL EVP test-vector data for **SLH-DSA signature generation** (`SLH-DSA-SHA2-128f`). It defines deterministic test fixtures for a normally randomized signer by pinning entropy and checking exact signature bytes.

### Important symbols / configuration seen
- `PrivateKeyRaw = <alias>:SLH-DSA-SHA2-128f:<hex>`
- `Sign-Message = SLH-DSA-SHA2-128f:<alias>`
- `Input = <hex message>`
- `Output = <hex signature>`
- `Ctrl = hextest-entropy:<hex>`: fixed entropy injection for reproducible randomized signing.
- `Ctrl = deterministic:0`: explicitly tests non-deterministic signing mode.
- `Ctrl = message-encoding:0`: raw/normal message handling path (non-prehash/alt encoding path in this format).
- `Extended-Test = 1`: long/heavy vectors enabled.
- `FIPSversion = >=3.5.0`: version-gated behavior for FIPS-capable runs.

### Structure observations in this chunk
- Repeated cases with key aliases `SLH_DSA_SHA2_128f_428` through at least `_433`.
- Very large `Input` and `Output` blobs dominate; one edge-style short input appears (`Input = 0F`).
- Chunk begins mid-stream (starts with unlabeled hex), indicating this is a partial continuation of a prior vector.

### Dependencies and integration role
- Depends on OpenSSL EVP test harness parsing this recipe format (the `30-test_evp_data` path).
- Depends on provider support for `SLH-DSA-SHA2-128f` and raw key import via `PrivateKeyRaw`.
- Serves as regression/conformance coverage for:
  - PQ signature generation correctness,
  - randomness plumbing under fixed entropy,
  - FIPS-gated algorithm availability/behavior.

### Risks / maintenance concerns
- Extremely large vectors can increase test I/O and runtime.
- Format is brittle: any parser/token change (`Ctrl`, alias mapping, key labels) can break many cases.
- Because randomness is artificially pinned, tests may miss issues that only appear with real entropy behavior.
- Version gating (`>=3.5.0`) can hide failures in mixed-version CI if expectations are unclear.

### Study notes
- This file is data-only; behavior is defined by the EVP data-test engine and provider implementation.
- To understand failures, map one failing alias (`_428`, etc.) to:
  1. key import path,
  2. entropy control handling,
  3. signature encoding/verification of the expected `Output`.
- The tiny-message case (`0F`) is useful for checking boundary handling separate from huge-message stress vectors.

### Chunk 55: `chunk-9dbf75d2e011-00055-of-00080`

## `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt` (chunk `00055/00080`)

**Purpose**
- This chunk is test-vector data for EVP signature generation using `SLH-DSA-SHA2-192f`.
- It encodes known-answer-style signing cases with fixed entropy so randomized signing becomes reproducible.

**Key symbols / config seen**
- `Ctrl = hextest-entropy:<hex>`: injects deterministic entropy into test RNG.
- `Ctrl = deterministic:0`: algorithm is in randomized signing mode.
- `Ctrl = message-encoding:0`: message handling mode flag for the test harness.
- `PrivateKeyRaw = <case-id>:SLH-DSA-SHA2-192f:<hex>`: raw private key bytes per case.
- `FIPSversion = >=3.5.0`: gate this case to FIPS/provider versions meeting that floor.
- `Sign-Message = SLH-DSA-SHA2-192f:<case-id>`: operation under test.
- `Extended-Test = 1`: enabled on later cases in this chunk (e.g., `_435+`).
- `Input` / `Output`: message and expected signature (very large hex payloads).

**Dependencies / execution path**
- Consumed by OpenSSL EVP test recipe runner (`30-test_evp_data`) via EVP test-file parser.
- Depends on SLH-DSA implementation support in the active provider/FIPS build and matching control-command semantics (`hextest-entropy`, message encoding, etc.).

**Integration role**
- Validates that EVP signing for SLH-DSA-192f matches canonical vectors under controlled entropy.
- Acts as regression coverage for provider behavior, parser handling of huge buffers, and FIPS-gated algorithm availability.

**Risks / maintenance concerns**
- Extremely large hex vectors are fragile to copy/edit errors and hard to review manually.
- Heavy I/O/parse cost can increase test runtime and memory pressure.
- Chunk starts/ends mid-stream, so case boundaries are easy to misread without full-file context.
- Primarily positive-vector matching; limited behavioral insight unless paired with negative/error tests elsewhere.

**Study notes**
- Treat each case as a block from `Ctrl...` through `Output`.
- For randomized algorithms here, reproducibility comes from `hextest-entropy`, not `deterministic:1`.
- In this chunk, visible case IDs include `SLH_DSA_SHA2_192f_434` through `_437` (with `_437` cut off at the end).

### Chunk 56: `chunk-9dbf75d2e011-00056-of-00080`

## Chunk Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt` (chunk-9dbf75d2e011-00056-of-00080)

### Purpose
This chunk is part of OpenSSL EVP test-vector data for **SLH-DSA signature generation** (`siggen`).  
It encodes known-answer style cases used by the EVP data-driven test harness to verify signing behavior and exact outputs.

### Key Symbols / Configuration Seen
- `Ctrl = hextest-entropy:<hex>`  
  - Injects deterministic entropy input into the test harness so randomized signing can still produce reproducible outputs.
- `Ctrl = deterministic:0`  
  - Explicitly exercises non-deterministic signing mode (with controlled entropy).
- `Ctrl = message-encoding:0`  
  - Message is treated as raw bytes (hex-decoded `Input`).
- `PrivateKeyRaw = <id>:SLH-DSA-SHA2-192f:<hex>`  
  - Defines raw private key material for a named key id.
- `FIPSversion = >=3.5.0`  
  - Gates these vectors to FIPS-capable builds/providers at or above this version.
- `Sign-Message = SLH-DSA-SHA2-192f:<key-id>`  
  - Declares the sign operation and key binding.
- `Extended-Test = 1`  
  - Marks this as a heavier/extended vector set.
- `Input = <hex>`, `Output = <hex>`  
  - Input message and expected signature bytes.

### Dependencies / Parsing Context
- Consumed by OpenSSL’s EVP recipe/test framework (data-driven parser used by `30-test_evp_data`).
- Depends on SLH-DSA implementation availability in provider(s), including FIPS path when version condition matches.
- Relies on strict field grammar/order; malformed hex or labels will break parsing.

### Integration Role
- Provides high-volume regression coverage for SLH-DSA-SHA2-192f signing with different key ids (`..._438`, `..._439`, `..._440`).
- Confirms that entropy-controlled randomized signing yields exact expected signatures.
- Acts as interoperability/stability guard for provider changes and algorithm wiring inside EVP.

### Risks / Fragility
- Extremely large hex blobs are error-prone (copy/edit corruption is hard to spot).
- Small formatting mistakes (missing separators, bad hex length) can invalidate entire cases.
- Tight output pinning can cause churn if internal signing behavior/encoding rules change.
- Chunk is partial: starts/ends mid-stream, so full-case boundaries outside this window must be checked in the full file.

### Study Notes
- The file format is essentially declarative test scripts; learning the EVP test grammar is key to maintaining these vectors.
- Signature outputs are very large, consistent with SLH-DSA’s large signature sizes.
- A tiny `Input` (e.g., `D3`) still has a huge `Output`, reinforcing fixed/large signature-size behavior independent of short message length.
- `FIPSversion` and entropy controls are central to reproducing vectors across provider configurations.

### Chunk 57: `chunk-9dbf75d2e011-00057-of-00080`

## Chunk Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt` (bytes `14680064-14942208`)

### Purpose
This chunk is a **data-only EVP test vector segment** for OpenSSL’s SLH-DSA signature generation tests (`siggen`). It defines concrete signing cases that the EVP test harness must reproduce exactly.

### Important symbols/configuration in this chunk
The chunk contains consecutive cases for:
- `SLH_DSA_SHA2_256f_441`
- `SLH_DSA_SHA2_256f_442`
- `SLH_DSA_SHA2_256f_443`

Per case, key fields are:
- `PrivateKeyRaw = <case-id>:SLH-DSA-SHA2-256f:<hex>`
- `FIPSversion = >=3.5.0`  
  - Gates execution to FIPS/provider versions that support this path.
- `Sign-Message = SLH-DSA-SHA2-256f:<case-id>`
- `Input = <hex message>`
- `Output = <hex signature>`
- `Ctrl` directives:
  - `Ctrl = hextest-entropy:<hex>` (injects deterministic entropy source for test reproducibility)
  - `Ctrl = deterministic:0` (non-deterministic signing mode)
  - `Ctrl = message-encoding:0` (raw/hex message handling mode for harness)

Additional flag:
- `Extended-Test = 1` appears in `_442` and `_443` blocks, marking these as heavier/extended vectors.

### Dependencies
- Parsed by OpenSSL’s `evp_test` recipe runner (not executable by itself).
- Depends on SLH-DSA implementation availability in the active provider.
- Depends on control-channel support for `hextest-entropy`, deterministic mode selection, and message encoding.
- Depends on FIPS/version gating logic honoring `FIPSversion`.

### Integration role
- Serves as a regression/validation corpus for SLH-DSA SHA2-256f signing behavior.
- Confirms that:
  - provider key parsing from raw bytes works,
  - message-to-signature mapping is stable under injected entropy,
  - non-deterministic path with fixed entropy still matches known answers,
  - extended vectors remain compatible for longer-running coverage.

### Risks / fragility
- **Format sensitivity**: any typo in long hex fields (`Input`, `Output`, key material, entropy) causes hard mismatches.
- **Parser sensitivity**: reordering/missing `Ctrl` lines can change effective signing behavior.
- **Version gating drift**: if provider/FIPS behavior changes, vectors may silently skip or fail unexpectedly.
- **Large-vector maintenance cost**: huge blobs are difficult to review manually and easy to corrupt in edits.

### Study notes
- Treat each block as atomic; avoid partial edits.
- For debugging failures, first confirm:
  1. selected provider supports `SLH-DSA-SHA2-256f`,
  2. `deterministic` and entropy controls are being applied,
  3. `FIPSversion` gate did not skip/re-route execution.
- `Extended-Test = 1` cases are useful for deeper interoperability/performance-stability checks, not just smoke coverage.

### Chunk 58: `chunk-9dbf75d2e011-00058-of-00080`

### Chunk Notes — `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt` (`chunk-9dbf75d2e011-00058-of-00080`)

**Purpose**
- This chunk is a Known-Answer-Test dataset for **EVP signature generation** using **SLH-DSA-SHA2-256f**.
- It records fixed inputs and expected signature outputs for multiple test vectors (visible IDs include `_444` and `_445`), plus an earlier stanza that appears to start mid-record due to chunking.

**Important symbols / configuration**
- `PrivateKeyRaw = <id>:SLH-DSA-SHA2-256f:<hex>` defines raw private key material and a reusable key alias.
- `Sign-Message = SLH-DSA-SHA2-256f:<key-id>` selects the operation and key alias.
- `Input = <hex>` is the message bytes to sign.
- `Output = <hex>` is the expected signature blob.
- `Ctrl = hextest-entropy:<hex>` injects fixed entropy so randomized signing is reproducible.
- `Ctrl = deterministic:0` keeps deterministic mode off; reproducibility is achieved via injected entropy instead.
- `Ctrl = message-encoding:0` sets signing input handling mode (no alternate encoding path).
- `Extended-Test = 1` marks extended/large vectors.
- `FIPSversion = >=3.5.0` gates these vectors to OpenSSL builds with that FIPS/provider capability level.

**Dependencies**
- Depends on OpenSSL EVP test harness parsing this recipe format.
- Depends on provider support for `SLH-DSA-SHA2-256f` and control parameters (`hextest-entropy`, `deterministic`, `message-encoding`).
- Depends on FIPS/provider version behavior matching the `>=3.5.0` expectation.

**Integration role**
- Acts as regression coverage for SLH-DSA signature generation path in EVP/provider layers.
- Verifies that RNG-control plumbing and message handling produce exact expected signatures under fixed entropy.
- Serves as compatibility guard for FIPS-gated behavior and algorithm parameter handling.

**Risks / maintenance concerns**
- Very large hex payloads are fragile: one-character corruption silently invalidates vectors.
- Chunk begins mid-stream, so stanza boundaries are easy to misread when reviewing partial extracts.
- Misinterpreting `deterministic:0` with fixed entropy can cause false assumptions about runtime behavior.
- Version gating (`FIPSversion`) can hide failures on older/newer provider combinations if not tested across matrix.

**Study notes**
- Treat each stanza as: controls -> key binding -> operation -> input -> expected output.
- Focus on how reproducibility is achieved for a randomized PQ signature algorithm (entropy injection rather than deterministic mode).
- `_444` and `_445` indicate sequential vector IDs for the same parameter set (`SLH-DSA-SHA2-256f`), useful for diffing parser/provider behavior across cases.

### Chunk 59: `chunk-9dbf75d2e011-00059-of-00080`

### `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt` (chunk `9dbf75d2e011-00059-of-00080`)

**Purpose**
- Data-driven EVP_PKEY signature-generation test vectors for `SLH-DSA-SHA2-256f`.
- Verifies that OpenSSL produces exact expected signatures under controlled RNG/entropy inputs.

**What this chunk contains**
- Very large hex payloads (likely `Output` signatures and/or continuation from previous case at chunk start).
- Two full test records keyed as:
  - `PrivateKeyRaw = SLH_DSA_SHA2_256f_446:SLH-DSA-SHA2-256f:...`
  - `PrivateKeyRaw = SLH_DSA_SHA2_256f_447:SLH-DSA-SHA2-256f:...`
- Per-record controls and metadata:
  - `Ctrl = hextest-entropy:<hex>`
  - `Ctrl = deterministic:0`
  - `Ctrl = message-encoding:0`
  - `FIPSversion = >=3.5.0`
  - `Sign-Message = SLH-DSA-SHA2-256f:<key-id>`
  - `Extended-Test = 1`
  - `Input = <hex message>`
  - `Output = <hex signature>`

**Important symbols/configuration**
- `hextest-entropy`: injects fixed entropy so randomized signing can still be reproducible.
- `deterministic:0`: explicitly tests non-deterministic mode (randomized signing path).
- `message-encoding:0`: raw hex message handling mode in the EVP test harness.
- `FIPSversion >=3.5.0`: gates vectors to environments/providers meeting that version floor.

**Dependencies and integration role**
- Consumed by OpenSSL’s EVP test harness (recipe `30-test_evp_data`) and parser for key-value/vector test files.
- Depends on availability of `SLH-DSA-SHA2-256f` support in provider/EVP layers and the FIPS-version-gated path.
- Acts as regression coverage for SLH-DSA sign generation interoperability and exact-byte outputs.

**Risks / maintenance concerns**
- Chunk starts mid-hex stream, so record boundaries are easy to misread during manual edits.
- Extremely long hex lines are brittle (copy/paste truncation, whitespace/newline corruption).
- If `hextest-entropy` handling regresses, `deterministic:0` tests may become flaky or mismatched.
- Version gating can mask failures on older/non-FIPS runs, reducing visibility unless matrix coverage is explicit.

**Study notes**
- Treat each block as a KAT-style stanza: controls → key/material → operation → input/output.
- For debugging failures, first verify parser alignment and exact hex length before crypto-layer analysis.
- Pay special attention to interaction between entropy override and randomized signing mode; that is the core test mechanism here.

### Chunk 60: `chunk-9dbf75d2e011-00060-of-00080`

## CHUNK Notes — `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt` (partial)

- **Purpose**
  - This chunk is a dense set of **EVP signing test vectors** for `SLH-DSA-SHAKE-128f` in OpenSSL’s EVP data-driven test format.
  - It validates `Sign-Message` behavior using raw private keys, explicit inputs, and expected signature outputs.

- **Important symbols / configuration seen**
  - `Ctrl = hextest-entropy:<hex>`: fixed entropy input for reproducible randomized signing.
  - `Ctrl = deterministic:0`: explicitly exercises non-deterministic signing path.
  - `Ctrl = message-encoding:0`: raw hex message mode (no alternate encoding transform).
  - `PrivateKeyRaw = SLH_DSA_SHAKE_128f_<id>:SLH-DSA-SHAKE-128f:<hex>`
  - `FIPSversion = >=3.5.0`: vector is gated to newer FIPS-capable behavior.
  - `Sign-Message = SLH-DSA-SHAKE-128f:SLH_DSA_SHAKE_128f_<id>`
  - `Extended-Test = 1` appears in later cases with very large `Input`/`Output` blobs.
  - Case IDs visible in this chunk include `_448` through at least `_454`.

- **Dependencies**
  - Depends on OpenSSL EVP test parser/runtime that consumes recipe files under `test/recipes/30-test_evp_data/`.
  - Depends on provider/keymgmt/signature implementations for `SLH-DSA-SHAKE-128f`.
  - Depends on FIPS-version conditional execution support.

- **Integration role**
  - Serves as regression coverage for post-quantum SLH-DSA signature generation in the EVP layer.
  - Ensures signatures match expected vectors under controlled entropy and configuration flags, including extended/large-message scenarios.

- **Risks / maintenance concerns**
  - Chunk begins/ends mid-stream in huge hex blocks; accidental truncation or line corruption is easy and hard to spot.
  - Very large vector payloads can increase test runtime and parser memory pressure.
  - `deterministic:0` requires entropy controls; if control semantics change, expected outputs can break.
  - Version gating (`>=3.5.0`) can silently skip coverage on older build/test environments.

- **Study notes**
  - Record format is highly regular; each test case follows: controls → key → FIPS gate → sign op → input/output.
  - The `hextest-entropy` + expected output pairing is central for reproducibility of randomized signatures.
  - `Extended-Test = 1` likely marks stress vectors (large messages/signatures) rather than basic correctness only.

### Chunk 61: `chunk-9dbf75d2e011-00061-of-00080`

## Chunk Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt` (partial)

### Purpose
This chunk is test-vector data for **SLH-DSA signature generation** in OpenSSL EVP data-driven tests, specifically for `SLH-DSA-SHAKE-192f`. It defines known key/message/control inputs and expected signature outputs for regression and conformance checking.

### Important symbols/configuration seen
- `PrivateKeyRaw = SLH_DSA_SHAKE_192f_<id>:SLH-DSA-SHAKE-192f:<hex>`
- `FIPSversion = >=3.5.0`
- `Sign-Message = SLH-DSA-SHAKE-192f:SLH_DSA_SHAKE_192f_<id>`
- `Input = <hex>`
- `Output = <hex>`
- `Ctrl = hextest-entropy:<hex>`
- `Ctrl = deterministic:0`
- `Ctrl = message-encoding:0`
- `Extended-Test = 1` appears on some vectors (`..._456`, `..._457`).

### Dependencies and assumptions
- Parsed by OpenSSL’s EVP test recipe framework (`evp_test`-style key/value vector files).
- Requires SLH-DSA algorithm support in the active provider(s).
- `FIPSversion >=3.5.0` gates these vectors to FIPS-capable builds/new enough versions.

### Integration role
- Feeds automated recipe tests under `30-test_evp_data`.
- Validates that signing with specific raw private keys and control settings yields exact expected signatures.
- Helps ensure provider behavior remains stable across changes in EVP/signature code paths.

### Risks and fragility
- Extremely large hex blobs are error-prone to edit manually.
- A single truncated/misaligned line can invalidate many downstream vectors.
- `deterministic:0` plus explicit entropy control implies reproducibility depends on correct entropy-hook behavior; parser/control regressions can cause hard-to-debug mismatches.
- Because this is a chunk view, record boundaries can be misread if preceding/following context is missing.

### Study notes
- This chunk includes the tail of one vector and full/near-full records for IDs `..._455`, `..._456`, and start of `..._457`.
- Record pattern is consistent: controls + key + version gate + operation + message + expected signature.
- `Extended-Test = 1` likely marks extra/slow/deeper coverage cases for the same algorithm family.

### Chunk 62: `chunk-9dbf75d2e011-00062-of-00080`

### CHUNK Notes — `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt`

- **Purpose**
  - This chunk is test-vector data for EVP signature-generation tests (`siggen`) targeting **SLH-DSA SHAKE-192f**.  
  - It defines known-answer style cases where signing inputs are expected to produce exact hex `Output` signatures.

- **Important symbols / config in this chunk**
  - `PrivateKeyRaw = <label>:SLH-DSA-SHAKE-192f:<hex>`: embeds raw private keys with per-case labels (`..._458`, `..._459`, `..._460`).
  - `Sign-Message = SLH-DSA-SHAKE-192f:<label>`: binds a test action to one key entry.
  - `FIPSversion = >=3.5.0`: gates these vectors to FIPS-capable builds/version path.
  - `Extended-Test = 1`: marks these as extended/heavier vectors.
  - `Input` / `Output`: message bytes and expected signature bytes (hex).
  - `Ctrl = hextest-entropy:<hex>`, `Ctrl = deterministic:0`, `Ctrl = message-encoding:0`: control signing behavior and parser/test mode.

- **Observed structure in this partial chunk**
  - Starts mid-stream with a large hex block (tail of a previous case), then complete blocks for cases `458`, `459`, and start of `460`.
  - Mixes very large and very small messages (`Input = 9A` in one case) to vary coverage.
  - Signature outputs are very large, consistent with SLH-DSA/SPHINCS+-style signature sizes.

- **Dependencies / integration role**
  - Consumed by OpenSSL’s EVP test recipe runner (`30-test_evp_data`) via the EVP test data parser.
  - Depends on provider/algorithm support for `SLH-DSA-SHAKE-192f`, raw key import, and signature generation paths.
  - `Ctrl` directives imply harness support for entropy injection and non-deterministic signing normalization in tests.

- **Risks / maintenance concerns**
  - Extremely large vectors increase I/O and test runtime; easy to introduce truncation or copy errors.
  - Formatting is strict; a single hex typo or misplaced separator can break parsing or cause false failures.
  - `FIPSversion` gating can hide regressions outside qualifying builds if coverage isn’t mirrored elsewhere.
  - Since `deterministic:0`, correctness relies on harness controls (`hextest-entropy`) to stabilize expected outputs.

- **Study notes**
  - For understanding behavior, focus on one full case pattern: `PrivateKeyRaw -> Ctrl/FIPS/Extended -> Sign-Message -> Input -> Output`.
  - Verify parser semantics of `message-encoding:0` and `hextest-entropy` in the EVP test framework when tracing failures.
  - This chunk alone is data-only; algorithm logic and validation flow live in the EVP/provider and test harness code, not here.

### Chunk 63: `chunk-9dbf75d2e011-00063-of-00080`

## Chunk Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt` (chunk-9dbf75d2e011-00063-of-00080)

### Purpose
This chunk is a **known-answer test vector block** for SLH-DSA signature generation in OpenSSL EVP tests. It drives `Sign-Message` operations and checks exact signature bytes for specific keys/messages under controlled randomness.

### Important Symbols / Configuration
- `PrivateKeyRaw = <key-id>:<alg-name>:<hex>`  
  Defines raw private keys for parameter sets:
  - `SLH-DSA-SHAKE-192f` (`..._461`)
  - `SLH-DSA-SHAKE-256f` (`..._462`, `..._463`)
- `Sign-Message = <alg>:<key-id>`  
  Binds algorithm + key for each signing test case.
- `Input = <hex>` / `Output = <hex>`  
  Very large message and expected signature KAT values.
- `Ctrl = hextest-entropy:<hex>`  
  Injects deterministic entropy bytes into an otherwise randomized signing path.
- `Ctrl = deterministic:0`  
  Explicitly tests non-deterministic mode (with entropy override to make it reproducible).
- `Ctrl = message-encoding:0`  
  Uses one specific message-encoding mode (raw mode path, by convention in EVP data tests).
- `FIPSversion = >=3.5.0`  
  Gates execution to FIPS module/provider versions that include this support.
- `Extended-Test = 1`  
  Marks heavier cases (likely runtime-expensive) for extended test runs.

### Dependencies
- EVP test data parser (`evp_test` recipe format).
- EVP_PKEY SLH-DSA sign implementation in provider(s), including FIPS provider.
- Control-string handling for `hextest-entropy`, `deterministic`, `message-encoding`.
- Hex parsing and large-buffer handling in the test harness.

### Integration Role
This chunk validates that OpenSSL’s SLH-DSA signing path is stable across:
- parameter sets (`192f`, `256f`),
- controlled randomized signing behavior,
- FIPS-gated execution,
- large input/output handling.

It serves as regression coverage for provider dispatch + algorithm controls + signature byte-for-byte correctness.

### Risks / Fragility
- Extremely long hex blobs are easy to corrupt during edits.
- Any semantic change in control handling (`deterministic`, encoding, entropy injection) can cause widespread KAT failures.
- Version gating drift (`>=3.5.0`) can hide failures or cause unexpected skips/fails across environments.
- Heavy vectors may increase CI runtime/memory pressure.

### Study Notes
- Treat each `PrivateKeyRaw`/`Sign-Message`/`Input`/`Output` cluster as an atomic case; partial edits are unsafe.
- Compare neighboring chunks for matching verify/KAT coverage and whether all SLH-DSA parameter families are represented consistently.
- If failures occur, first check control interpretation before suspecting core math implementation.

### Chunk 64: `chunk-9dbf75d2e011-00064-of-00080`

## Chunk Analysis — `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt` (chunk-9dbf75d2e011-00064-of-00080)

### Purpose
This chunk is a **test-vector segment** for EVP PKEY signature generation, specifically **SLH-DSA SHAKE-256f**. It defines known-answer cases used to verify that signing produces exact expected outputs under configured conditions.

### Key Symbols / Configuration Seen
- `Ctrl = hextest-entropy:<hex>`: injects fixed entropy into the test harness.
- `Ctrl = deterministic:0`: explicitly tests non-deterministic signing path (with controlled entropy for reproducibility).
- `Ctrl = message-encoding:0`: raw message-hex handling mode in this vector format.
- `PrivateKeyRaw = SLH_DSA_SHAKE_256f_<id>:SLH-DSA-SHAKE-256f:<hex>`: raw private key material plus per-case alias.
- `FIPSversion = >=3.5.0`: version gate; vectors apply only when that FIPS/provider capability level is available.
- `Sign-Message = SLH-DSA-SHAKE-256f:<alias>`: operation under test, bound to the alias declared in `PrivateKeyRaw`.
- `Extended-Test = 1`: marks this as heavy/extended coverage data.
- `Input = <hex>` and `Output = <hex>`: message and expected signature KAT pair.

### What This Chunk Contains
- Tail of a previous long hex value (likely prior case output).
- Full visible cases for:
  - `SLH_DSA_SHAKE_256f_464` (with `Input` and `Output`)
  - `SLH_DSA_SHAKE_256f_465` (with `Input` and `Output`)
- Start of case `SLH_DSA_SHAKE_256f_466` with `Input`, but this chunk ends before its `Output` appears.

### Dependencies
- OpenSSL EVP test parser/harness (`evp_test`) that interprets these directives.
- Provider/algorithm implementation for `SLH-DSA-SHAKE-256f`.
- FIPS/provider version logic honoring `FIPSversion` constraints.

### Integration Role
This file feeds recipe `30-test_evp_data`, giving regression/KAT coverage for post-quantum SLH-DSA signing. It helps detect:
- encoding/decoding regressions for raw keys and message hex,
- randomness/entropy plumbing issues,
- provider behavior changes across FIPS-gated versions.

### Risks / Fragility
- Extremely large hex blobs are easy to corrupt with whitespace or truncation.
- Alias mismatches (`Sign-Message` vs `PrivateKeyRaw`) can silently invalidate case intent.
- `deterministic:0` requires harness entropy control; missing/changed entropy semantics can cause false failures.
- Chunk boundaries can hide context (as with `_466`), so partial review may miss case completeness.

### Study Notes
- Treat each block as: controls → key alias → version gate → sign op → input/output pair.
- For debugging failures, first verify alias linkage and `hextest-entropy` parsing before algorithm internals.
- Because `Extended-Test = 1` and huge vectors are present, this section is likely intended for deep PQC conformance/regression rather than quick smoke tests.

### Chunk 65: `chunk-9dbf75d2e011-00065-of-00080`

## Chunk Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt` (chunk-9dbf75d2e011-00065-of-00080)

### Purpose
This chunk is test-vector data for EVP PKEY SLH-DSA signature generation tests (not implementation code).  
It appears to provide known-answer-style cases for `SLH-DSA-SHAKE-256f` with fixed entropy/control settings.

### Important Symbols / Configuration Seen
- `Ctrl = hextest-entropy:<hex>`  
  - Injects fixed entropy bytes for reproducible randomized signing paths.
- `Ctrl = deterministic:0`  
  - Explicitly tests non-deterministic signing mode.
- `Ctrl = message-encoding:0`  
  - Uses one specific message encoding mode (exact semantics defined elsewhere in test framework/docs).
- `PrivateKeyRaw = SLH_DSA_SHAKE_256f_<id>:SLH-DSA-SHAKE-256f:<hex>`
  - Raw private key material tagged by vector id (`467`, `468` in this chunk).
- `FIPSversion = >=3.5.0`
  - Gates these vectors to FIPS provider/runtime versions at or above 3.5.0.
- `Sign-Message = SLH-DSA-SHAKE-256f:<vector-id>`
- `Extended-Test = 1`
  - Marks the case as part of extended/long-running coverage.
- `Input = <hex message>`
- `Output = <hex signature>`

### Dependencies
- OpenSSL EVP test harness that parses `evp_test`-style key/value vector files.
- SLH-DSA algorithm support in the provider under test (including FIPS path where enabled).
- Recipe wiring under `30-test_evp_data` that loads this vector file.

### Integration Role
- Provides regression and conformance coverage for SLH-DSA signature generation in EVP.
- Ensures that, given fixed entropy + key + input, generated signatures match expected output.
- Acts as a data-driven guardrail for provider changes, especially around new FIPS-version-gated behavior.

### Risks / Fragility
- Extremely large hex payloads are easy to corrupt (copy/paste truncation, single-char edits, newline issues).
- Because `deterministic:0`, correctness depends on proper entropy injection; test harness mis-handling can cause false failures.
- Version gating (`FIPSversion >=3.5.0`) can hide failures if environment/version selection is misconfigured.
- Large extended vectors can increase CI runtime and memory pressure.

### Study Notes
- This chunk is a partial view; it starts mid-stream in a large hex block, so full case boundaries before the first shown `Ctrl` are not visible.
- Two complete vector blocks are visible (`..._467`, `..._468`), with drastically different input sizes (`468` uses `Input = 06`).
- Useful follow-up is to inspect adjacent chunks for parser expectations and any comments defining `message-encoding` semantics.

### Chunk 66: `chunk-9dbf75d2e011-00066-of-00080`

## CHUNK: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt` (partial view)

### Purpose
This chunk is a dense block of **SLH-DSA signature-generation test vectors** for OpenSSL EVP tests. It defines private keys, inputs, controls, and expected signatures (`Output`) for multiple parameter sets (mainly `SLH-DSA-SHA2-128s`, then `SLH-DSA-SHA2-192s` appears near the end).

### Important Symbols / Configuration Seen
- `PrivateKeyRaw = <case-id>:<alg-name>:<hex-key>`
- `Sign-Message = <alg-name>:<case-id>`
- `Input = <hex message>`
- `Output = <hex signature>`
- `Ctrl = hextest-entropy:<hex>`: fixed entropy injection for reproducible randomized signing.
- `Ctrl = deterministic:0`: explicitly non-deterministic signing mode.
- `Ctrl = message-encoding:{0|1}`: toggles message encoding behavior.
- `Ctrl = hexcontext-string:<hex or empty>`: optional context string used when encoding is enabled.
- `FIPSversion = >=3.5.0`: version-gated execution.
- `Extended-Test = 1`: marks these as extended vectors.

### Dependencies
- Depends on OpenSSL EVP test recipe parsing and sign operation plumbing (data-driven recipe execution).
- Depends on SLH-DSA implementation availability for named parameter sets.
- Depends on FIPS/provider version gating (`>=3.5.0`) to decide eligibility.
- Depends on test entropy control path (`hextest-entropy`) to stabilize randomized signatures.

### Integration Role
- Provides **golden expected signatures** to validate SLH-DSA sign output under specific controls.
- Exercises combinations of:
  - different key instances/case IDs,
  - short and long messages,
  - encoded vs non-encoded message paths,
  - empty/non-empty context strings,
  - multiple security levels (`128s`, `192s`).

### Risks / Fragility
- Very high-volume hex data is easy to corrupt with minor formatting mistakes.
- Chunk starts/ends mid-stream, so edits here risk breaking adjacent vectors.
- `deterministic:0` requires entropy override to remain reproducible; any entropy-handling change can invalidate outputs.
- Version gating may hide regressions if environments run older FIPS/provider builds.

### Study Notes
- This segment looks like a **conformance-style corpus**, not hand-authored logic.
- To understand failures, trace per-case tuple:
  `PrivateKeyRaw` + `Ctrl` set + `Input` -> expected `Output`.
- Pay attention to transitions where:
  - `message-encoding` flips (`0` vs `1`),
  - `hexcontext-string` is empty vs populated,
  - algorithm family switches from `SLH-DSA-SHA2-128s` to `...-192s`.

### Chunk 67: `chunk-9dbf75d2e011-00067-of-00080`

### CHUNK Notes: `evppkey_slh_dsa_siggen.txt` (partial)

**Purpose**
- This chunk is test-vector data for EVP PKEY SLH-DSA signature generation in OpenSSL’s `evp_test` recipe set.
- It defines many `Sign-Message` cases with fixed keys, controls, inputs, and expected signature outputs.

**Important symbols / configuration observed**
- `PrivateKeyRaw = <case-id>:<alg-name>:<hex-key>`
- `FIPSversion = >=3.5.0` (feature/version gate per case)
- `Sign-Message = <alg-name>:<case-id>`
- `Extended-Test = 1`
- `Input = <hex-message>`
- `Output = <hex-signature>`
- `Ctrl = hextest-entropy:<hex>` (injects deterministic entropy source for reproducible non-deterministic signing)
- `Ctrl = deterministic:0` (explicitly non-deterministic mode)
- `Ctrl = message-encoding:1`
- `Ctrl = hexcontext-string:<hex>` (context-bound signing input option)

**What this chunk specifically covers**
- Multiple `SLH-DSA-SHA2-192s` cases (`..._489` through at least `..._494` visible).
- A visible transition into `SLH-DSA-SHA2-256s` (`..._507` visible), indicating cross-parameter-set coverage in the same file.
- Very large signature outputs and dense case volume, consistent with KAT/regression-style vector testing.

**Dependencies / execution context**
- Consumed by OpenSSL EVP test harness parser (recipe-driven `evp_test` flow).
- Depends on SLH-DSA implementation/provider availability and FIPS/provider version behavior.
- Depends on control-command handling (`Ctrl`) in the signing path.

**Integration role**
- Acts as golden reference data for signature generation correctness, control handling, and provider/FIPS gating.
- Helps ensure behavior stability across algorithm parameter sets and context/encoding options.

**Risks / maintenance concerns**
- Extremely large static vectors are hard to review manually and easy to corrupt with formatting/edit mistakes.
- `FIPSversion` gating can silently skip coverage on older builds.
- Non-deterministic mode with injected entropy is sensitive to parser/control semantics; subtle harness changes can invalidate many vectors at once.
- Because this is a chunked partial view, the opening/closing lines may be mid-record boundaries and should be interpreted with full-file context.

### Chunk 68: `chunk-9dbf75d2e011-00068-of-00080`

## CHUNK Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt` (chunk-9dbf75d2e011-00068-of-00080)

### Purpose
This chunk is part of OpenSSL EVP data-driven **SLH-DSA signature generation** vectors (algorithm `SLH-DSA-SHA2-256s`). It feeds known inputs + key material + controls into the EVP test harness and checks produced signatures against expected hex outputs.

### Important symbols / configuration seen
- `Ctrl = hextest-entropy:<hex>`: injects deterministic test entropy so randomized signing can be replayed.
- `Ctrl = deterministic:0`: marks these vectors as non-deterministic mode (but stabilized by supplied entropy).
- `Ctrl = message-encoding:1`: input message is hex-encoded binary data.
- `Ctrl = hexcontext-string:<hex>`: provides a context string for signing (SLH-DSA context-aware mode).
- `PrivateKeyRaw = <id>:SLH-DSA-SHA2-256s:<hex>`: raw private key fixture.
- `FIPSversion = >=3.5.0`: vector is gated to FIPS provider versions supporting this feature.
- `Sign-Message = SLH-DSA-SHA2-256s:<key-id>`: operation to execute with referenced key.
- `Extended-Test = 1`: marks heavier/extended vector coverage.
- `Input = <hex>` / `Output = <hex>`: message and expected signature bytes.

### What this chunk specifically contains
- It starts/ends inside large hex blocks (partial boundary), then clearly includes complete vector records for:
  - `SLH_DSA_SHA2_256s_508`
  - `SLH_DSA_SHA2_256s_509`
  - `SLH_DSA_SHA2_256s_510`
  - `SLH_DSA_SHA2_256s_511`

### Dependencies and integration role
- Consumed by OpenSSL EVP test framework in recipe `30-test_evp_data`.
- Requires SLH-DSA keymgmt/signature implementations and parser support for `Ctrl` directives.
- FIPS-gated execution means coverage depends on provider/version at test runtime.
- Acts as regression/KAT-like coverage for provider behavior under explicit entropy/context controls.

### Risks / maintenance concerns
- Extremely long hex payloads are fragile; one-byte corruption can invalidate vectors.
- `deterministic:0` plus entropy control is easy to misconfigure, causing flaky/non-reproducible failures.
- FIPS version gating can silently skip these tests in some environments.
- Context/message-encoding fields are critical; parser mismatches can cause misleading failures.

### Study notes
- Treat each stanza as a structured test case (`Ctrl*`, key, gate, op, input, expected output).
- For debugging, first verify parser interpretation of `message-encoding` and `hexcontext-string`.
- If failures appear only in FIPS runs, check version gate satisfaction and provider selection before vector contents.

### Chunk 69: `chunk-9dbf75d2e011-00069-of-00080`

## CHUNK Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt` (partial)

**Purpose**
- This chunk is a dense set of SLH-DSA signature-generation test vectors for OpenSSL’s EVP test framework.
- It validates signing behavior across parameter sets (seen here: `SLH-DSA-SHA2-256s` and `SLH-DSA-SHAKE-128s`) using fixed keys, inputs, and expected outputs.

**Important symbols / configuration fields**
- `PrivateKeyRaw = <label>:<alg-name>:<hex>`: inline raw private-key material bound to an internal test key label.
- `Sign-Message = <alg-name>:<key-label>`: tells EVP tests to sign with that key and algorithm.
- `Input = ...` and `Output = ...`: message bytes and expected signature bytes (very large for SLH-DSA).
- `Ctrl = hextest-entropy:...`: explicit entropy injection for randomized signing tests.
- `Ctrl = deterministic:0`: marks non-deterministic signing mode.
- `Ctrl = message-encoding:1`: test harness encoding mode for message handling.
- `Ctrl = hexcontext-string:...`: context string control (present in some cases, empty in one shown case).
- `FIPSversion = >=3.5.0`: gates these vectors to FIPS-capable versions at/after 3.5.0.
- `Extended-Test = 1`: marks these as extended/long-running vector tests.

**Dependencies**
- Consumed by OpenSSL EVP test runner (recipe `30-test_evp_data` + EVP data parser).
- Depends on SLH-DSA EVP_PKEY/provider implementations being available (default/FIPS provider context depending on run).
- Depends on parser support for `PrivateKeyRaw`, `Ctrl`, and algorithm-specific signing controls.

**Integration role**
- Acts as regression coverage for SLH-DSA signing correctness and provider behavior.
- Serves as a FIPS-aligned conformance layer via version gating and fixed expected signatures under controlled entropy/context inputs.

**Risks / maintenance concerns**
- Extremely large hex blobs are hard to review and easy to corrupt with small edit mistakes.
- Because this is a chunked partial view, boundaries may split vectors; edits near boundaries are high risk.
- `deterministic:0` plus explicit entropy means behavior is tightly coupled to control parsing; parser/provider drift can break many vectors.
- FIPS gate (`>=3.5.0`) may silently skip coverage on older branches/builds.

**Study notes**
- Read this file as a sequence of independent test blocks, each anchored by `PrivateKeyRaw` + `Sign-Message` + `Input` + `Output`.
- The suffixes in key labels (`..._512`, `..._513`, `..._526` etc.) appear to identify distinct vector instances.
- To debug failures, first verify control application order (`entropy`, `deterministic`, `context`) before checking crypto math.

### Chunk 70: `chunk-9dbf75d2e011-00070-of-00080`

## CHUNK: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt` (`chunk-9dbf75d2e011-00070-of-00080`)

### Purpose
This chunk is part of OpenSSL EVP test-vector data for **SLH-DSA signature generation** (`siggen`).  
It encodes known-answer-style signing cases: given key + controls + input message, the produced signature must match `Output`.

### Important symbols / structure seen
Each test case follows a repeated stanza pattern:
- `Ctrl = hextest-entropy:<hex>`
- `Ctrl = deterministic:0`
- `Ctrl = message-encoding:1`
- `Ctrl = hexcontext-string:<hex or empty>`
- `PrivateKeyRaw = <case-id>:<alg-name>:<raw-key-hex>`
- `FIPSversion = >=3.5.0`
- `Sign-Message = <alg-name>:<case-id>`
- `Extended-Test = 1`
- `Input = <hex message>`
- `Output = <hex signature>`

Observed algorithm/case families in this chunk:
- `SLH-DSA-SHAKE-128s` (e.g., `_529`..`_532`)
- `SLH-DSA-SHAKE-192s` (e.g., `_545`..`_548`)

### Configuration and behavior cues
- `FIPSversion >=3.5.0` gates execution to newer FIPS-capable builds.
- `deterministic:0` indicates non-deterministic signing mode, but fixed `hextest-entropy` likely makes results reproducible for tests.
- `hexcontext-string` exercises context-binding paths (including long and empty contexts).
- `Extended-Test = 1` signals heavy/edge-style vector coverage (very large hex inputs/outputs).

### Dependencies
- Consumed by OpenSSL EVP test recipe infrastructure (`30-test_evp_data` suite).
- Depends on EVP_PKEY/provider support for SLH-DSA SHAKE parameter sets.
- Depends on parser support for `Ctrl`, `PrivateKeyRaw`, `Sign-Message`, `Input`, `Output` fields.

### Integration role
- Regression safety net for SLH-DSA sign path correctness in EVP/provider layers.
- Validates algorithm variants (128s, 192s here), context handling, entropy handling, and long-message behavior.
- Enforces FIPS-conditional expectations for supported versions.

### Risks / maintenance concerns
- Data is huge and opaque; manual edits are high-risk (single hex corruption breaks cases).
- Chunk boundaries are mid-stream; this excerpt starts/ends within surrounding records, so local reading can miss full-case context.
- Version gate (`>=3.5.0`) can silently skip on older environments, masking regressions.
- Runtime/perf impact from large vectors may increase CI cost/flakiness if entropy/control handling regresses.

### Study notes
- Treat this file as machine-generated canonical vectors; avoid manual mutation.
- For semantics of each control field, cross-read EVP test parser/runner code.
- Verify corresponding verify-side vectors (`sigver`) when investigating sign/verify mismatches.

### Chunk 71: `chunk-9dbf75d2e011-00071-of-00080`

## CHUNK Notes — `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt` (partial)

### Purpose
This chunk is a large block of **EVP test vectors** for **SLH-DSA signature generation** (SHAKE parameter sets), used by OpenSSL’s `evp_test` recipe machinery to validate signing behavior against fixed expected outputs.

### Important symbols / configuration seen
- `PrivateKeyRaw = <case_id>:<alg_name>:<hex>`
  - Examples include `SLH-DSA-SHAKE-192s` and `SLH-DSA-SHAKE-256s`.
- `FIPSversion = >=3.5.0`
  - Cases are gated to run only when FIPS/provider version meets this threshold.
- `Sign-Message = <alg>:<case_id>`
  - Binds each test to the referenced raw private key and algorithm.
- `Extended-Test = 1`
  - Marks these as extended/large-vector tests.
- `Input = <hex>` and `Output = <hex>`
  - Message and expected signature.
- `Ctrl = ...` directives:
  - `hextest-entropy:<hex>`
  - `deterministic:0`
  - `message-encoding:1`
  - `hexcontext-string:<hex>`

### Dependencies and integration role
- Depends on OpenSSL EVP test parser/executor (`evp_test`) and SLH-DSA provider implementations.
- Integrated into recipe `30-test_evp_data` to provide regression/KAT-style coverage for post-quantum signature generation.
- `Ctrl` fields likely drive per-test signing context/entropy so outputs remain reproducible in the harness even when non-deterministic mode is selected (`deterministic:0`).

### Risks / maintenance concerns
- **High fragility**: extremely long hex blobs are easy to corrupt via truncation or whitespace/edit mistakes.
- **Silent coverage gaps**: `FIPSversion >=3.5.0` can skip these on older configs, reducing effective test coverage.
- **Debug difficulty**: failures are hard to triage due to massive vectors and many near-identical case blocks.
- **Parser sensitivity**: format drift in key/value lines or `Ctrl` ordering can break case loading.

### Study notes
- This segment includes multiple consecutive case IDs (e.g., `..._549` through `..._566`) across `192s` and `256s` SHAKE sets.
- It mixes **very short inputs** (single-byte like `4F`, `2E`) and **very large inputs**, suggesting breadth across message sizes.
- Good review strategy:
  1. Validate per-case field completeness (`PrivateKeyRaw`, `Sign-Message`, `Input`, `Output`, required `Ctrl`).
  2. Check algorithm/case ID consistency between `PrivateKeyRaw` and `Sign-Message`.
  3. Run targeted single-case replay when debugging to avoid scanning full-file failures.

### Chunk 72: `chunk-9dbf75d2e011-00072-of-00080`

### `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt` (CHUNK `00072/00080`)

- **Purpose**
  - This chunk is a large set of **SLH-DSA SHAKE-256s signature-generation test vectors** for OpenSSL EVP data tests.
  - It encodes known inputs and expected signatures to validate signing behavior for non-deterministic SLH-DSA mode under controlled entropy/context.

- **Important symbols / configuration seen**
  - `PrivateKeyRaw = SLH_DSA_SHAKE_256s_<id>:SLH-DSA-SHAKE-256s:<hex...>`
  - `Sign-Message = SLH-DSA-SHAKE-256s:SLH_DSA_SHAKE_256s_<id>`
  - `Input = <hex...>` and `Output = <hex...>` (expected signature bytes)
  - `Ctrl = hextest-entropy:<hex...>` (forces RNG input for reproducible randomized signing)
  - `Ctrl = deterministic:0` (explicitly randomized signature mode)
  - `Ctrl = message-encoding:1`
  - `Ctrl = hexcontext-string:<hex...>` (context/domain-separation style input)
  - `Extended-Test = 1`
  - `FIPSversion = >=3.5.0` (test gating by FIPS/OpenSSL version capability)

- **Dependencies**
  - OpenSSL EVP test recipe parser (`30-test_evp_data` format and `key = value`/`Ctrl` directives).
  - SLH-DSA provider implementation for parameter set `SLH-DSA-SHAKE-256s`.
  - FIPS-capable build/runtime honoring `FIPSversion` constraints.

- **Integration role**
  - Acts as conformance/regression data feeding automated EVP tests.
  - Verifies that signature generation matches fixed vectors when entropy and controls are pinned.
  - Provides coverage across multiple key IDs (`..._567`, `..._568`, `..._569` visible here), indicating many-case sweep.

- **Risks / maintenance concerns**
  - Very high-volume hex payload is fragile: small edit/corruption breaks vectors and is hard to review.
  - Merge conflicts likely in monolithic vector files.
  - Semantics are implicit (minimal inline explanation), increasing onboarding/debug time.
  - Chunk is mid-file; parser correctness depends on strict formatting continuity.

- **Study notes**
  - Treat each block as a test case template: `PrivateKeyRaw` + controls + `Input` => expected `Output`.
  - `deterministic:0` + `hextest-entropy` is key: randomized algorithm made reproducible for CI.
  - When debugging failures, first verify control fields and exact hex lengths before crypto-level analysis.

### Chunk 73: `chunk-9dbf75d2e011-00073-of-00080`

### File: [sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt)

**Purpose (in this chunk)**
- Data-only ACVP-derived SLH-DSA signature-generation vectors for OpenSSL `evp_test`.
- This slice is a dense run of large test vectors, including `SLH-DSA-SHAKE-256s`, `SLH-DSA-SHA2-128s`, and start of `SLH-DSA-SHA2-192s` cases (IDs around `570`–`590`).

**Important symbols / configuration**
- `PrivateKeyRaw = <key-id>:<algorithm>:<hex>`: defines named private key material.
- `FIPSversion = >=3.5.0`: gates vectors to FIPS-capable builds/version.
- `Sign-Message = <algorithm>:<key-id>`: invokes sign operation using a named key.
- `Extended-Test = 1`: marks extended/large vector cases.
- `Input` / `Output`: message bytes and expected signature bytes.
- `Ctrl` options seen here:
  - `deterministic:0` (randomized signing mode vectors),
  - `message-encoding:0|1`,
  - `hexcontext-string:<hex>`,
  - `hextest-entropy:<hex>` (fixed entropy injection for reproducible nondeterministic outputs).

**Dependencies**
- Consumed by OpenSSL’s data-driven EVP test harness (`evp_test` path in `test/recipes/30-test_evp_data` flow).
- Depends on SLH-DSA algorithm support and FIPS gating behavior in OpenSSL 3.5+.

**Integration role**
- Verifies sign-generation correctness across parameter sets and control combinations (encoding mode/context/entropy).
- Acts as regression corpus for provider + EVP_PKEY sign path behavior, especially for long signatures and randomized signing.

**Risks / fragility**
- Chunk starts/ends mid-stream (partial view), so first giant hex line appears to be continuation data; easy to misread as malformed if viewed alone.
- Extremely long single-line hex vectors are prone to accidental truncation/whitespace corruption.
- `message-encoding` and `hexcontext-string` coupling is subtle; parser or control-handling regressions can silently alter expected signatures.
- `deterministic:0` relies on test entropy controls; missing entropy plumbing would cause flaky mismatches.

**Study notes**
- Treat each case as: key declaration -> optional `Ctrl` lines -> `Sign-Message` block -> `Input`/`Output`.
- For debugging failures, first compare control lines (`deterministic`, `message-encoding`, `hexcontext-string`, entropy) before key/message bytes.
- Given the size, line-oriented tooling (`rg`, strict hex-length checks) is essential for safe maintenance.

### Chunk 74: `chunk-9dbf75d2e011-00074-of-00080`

## `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt` (CHUNK `chunk-9dbf75d2e011-00074-of-00080`)

**Purpose**
- This chunk is a dense block of EVP test vectors for **SLH-DSA SHA2-192s** signature generation.
- It encodes expected sign outputs for specific private keys, inputs, and control settings, used by OpenSSL’s EVP data-driven test harness.

**Important symbols / configuration seen**
- `PrivateKeyRaw = SLH_DSA_SHA2_192s_<id>:SLH-DSA-SHA2-192s:<hex>`
- `FIPSversion = >=3.5.0` (gates these cases to newer FIPS-capable versions)
- `Sign-Message = SLH-DSA-SHA2-192s:SLH_DSA_SHA2_192s_<id>`
- `Extended-Test = 1` (marks heavier/extended vectors)
- `Ctrl = hextest-entropy:<hex>` (injects entropy for test reproducibility)
- `Ctrl = deterministic:0` (explicit non-deterministic signing mode)
- `Ctrl = message-encoding:0`
- `Input = <hex message>`
- `Output = <hex expected signature>`

**Dependencies**
- OpenSSL EVP test framework/parser (`evp_test` style key-value vector format).
- Provider-side SLH-DSA implementation supporting `SLH-DSA-SHA2-192s`.
- Test control hooks for entropy injection and algorithm-specific controls.

**Integration role**
- Serves as regression/conformance coverage for SLH-DSA siggen behavior (including randomized signing path) under fixed entropy.
- Helps verify that provider output matches canonical vectors across many key/message combinations (seen IDs around `591`–`596` in this chunk).

**Risks / maintenance concerns**
- Extremely large hex blobs are fragile: one-byte edits can silently invalidate vectors.
- Version gating (`FIPSversion >=3.5.0`) can mask failures on older branches/configs.
- File size and extended vectors can increase CI runtime and make review/debugging difficult.
- Chunk begins/ends mid-stream, so local context boundaries are easy to misread during manual edits.

**Study notes**
- Treat this as machine-generated or NIST-style known-answer data; avoid hand-editing.
- For debugging failures, diff by test case ID (`SLH_DSA_SHA2_192s_<id>`) and check `Ctrl` values first.
- To fully understand semantics, pair this file with the EVP test parser logic and adjacent recipe files for SLH-DSA sign/verify.

### Chunk 75: `chunk-9dbf75d2e011-00075-of-00080`

### `evppkey_slh_dsa_siggen.txt` (CHUNK: `00075/00080`)
This chunk is test-vector data for OpenSSL EVP PKEY **SLH-DSA signature generation** (SHA2-256s variant), not implementation code. It contains large hex fixtures and per-case controls consumed by the EVP test harness.

- **Purpose**
  - Defines known-answer sign-generation cases for `SLH-DSA-SHA2-256s`.
  - Verifies that signing with a provided raw private key and input message yields the expected `Output` signature bytes.

- **Important symbols/configuration seen**
  - `PrivateKeyRaw = <case_id>:SLH-DSA-SHA2-256s:<hex>`: raw private key material for each case.
  - `Sign-Message = SLH-DSA-SHA2-256s:<case_id>`: operation selector binding algorithm + key.
  - `Input = <hex>`: message bytes to sign.
  - `Output = <hex>`: expected signature bytes.
  - `Ctrl = hextest-entropy:<hex>`: fixed entropy input for reproducible runs.
  - `Ctrl = deterministic:0`: non-deterministic signing mode (entropy-dependent).
  - `Ctrl = message-encoding:0`: raw/binary message handling mode in the test harness.
  - `FIPSversion = >=3.5.0`: case gating for FIPS provider/version behavior.
  - `Extended-Test = 1`: marks expensive/extended vectors.

- **Dependencies**
  - EVP test parser/runner for recipe `30-test_evp_data`.
  - SLH-DSA algorithm/provider support compiled and enabled.
  - FIPS provider behavior for cases guarded by `FIPSversion >=3.5.0`.

- **Integration role**
  - Acts as a regression/KAT corpus feeding OpenSSL’s recipe-based CI tests.
  - Ensures algorithm/provider wiring, raw-key handling, entropy controls, and signature formatting remain stable across releases.

- **Risks / maintenance concerns**
  - Extremely large inline hex blobs are hard to diff/review and easy to corrupt with whitespace/line-break edits.
  - Chunk begins/ends mid-stream in places, so accidental boundary edits can silently break parsing.
  - `deterministic:0` cases rely on harness entropy control; entropy plumbing regressions can cause flaky failures.
  - FIPS gating can hide failures when provider/version matrix changes.

- **Study notes**
  - The chunk includes consecutive cases `SLH_DSA_SHA2_256s_597` to `_600` with identical field structure.
  - For deeper analysis, inspect parser expectations for `Ctrl` directives and exact semantics of `message-encoding:0` in EVP test docs/source.

### Chunk 76: `chunk-9dbf75d2e011-00076-of-00080`

### Chunk Notes: `evppkey_slh_dsa_siggen.txt` (partial view)

**Purpose**
- This chunk is a test-vector block for EVP PKEY signature generation of **SLH-DSA** in OpenSSL’s EVP data-driven tests.
- It records expected signatures (`Output`) for fixed inputs and fixed private keys, so the test harness can verify exact byte-for-byte results.

**Key symbols/configuration seen**
- `Ctrl = hextest-entropy:<hex>`: injects deterministic entropy bytes into the test RNG path.
- `Ctrl = deterministic:0`: marks these as randomized/non-deterministic mode signatures (with controlled entropy for reproducibility).
- `Ctrl = message-encoding:0`: raw message encoding mode.
- `PrivateKeyRaw = <label>:<alg-name>:<hex>`: inline raw private key material, labeled (e.g. `SLH_DSA_SHA2_256s_601`).
- `FIPSversion = >=3.5.0`: version gate; vectors only run in FIPS contexts at/after that version.
- `Sign-Message = <alg-name>:<key-label>`: operation under test (sign with selected key/algorithm).
- `Extended-Test = 1`: marks heavier/extended vectors.
- `Input = <hex message>` and `Output = <hex signature>`: expected test pair.

**Algorithms/coverage visible in this chunk**
- `SLH-DSA-SHA2-256s` vectors (`..._601`, `..._602`, `..._603`).
- Transition to `SLH-DSA-SHAKE-128s` vectors (`..._604`, `..._605`).
- Includes both very long and very short message inputs (e.g. single-byte `Input = 89`), which broadens edge-case coverage.

**Dependencies and integration role**
- Consumed by OpenSSL’s EVP test framework (recipe `30-test_evp_data`) via key-value parsing of this vector file format.
- Depends on SLH-DSA provider implementation, RNG control hooks used by `hextest-entropy`, and FIPS feature gating.
- Serves as regression protection for signature generation behavior across algorithm variants and provider/FIPS paths.

**Risks / maintenance concerns**
- Extremely large hex blobs are fragile: a one-byte edit can silently invalidate vectors and be hard to review.
- Format is strict; misplaced separators/labels can cause parse failures or wrong test binding.
- `FIPSversion` gating may hide failures on older/non-FIPS runs if not complemented by non-gated coverage.
- Because `deterministic:0` is used, reproducibility depends on correct entropy-control plumbing; RNG-path regressions can break tests.

**Study notes**
- Treat this as machine-generated or curated vector data, not hand-edited content.
- For debugging failures, first verify label linkage (`PrivateKeyRaw` label ↔ `Sign-Message`) and `Ctrl` settings before checking crypto code.
- This chunk appears to be mid-stream data (starts inside a large hex block), so full-case boundaries may exist outside the provided slice.

### Chunk 77: `chunk-9dbf75d2e011-00077-of-00080`

### `evppkey_slh_dsa_siggen.txt` (chunk `00077/00080`) — research notes

**Purpose**
- This chunk is a large section of **EVP_PKEY signature-generation test vectors** for **SLH-DSA (SHAKE variants)**.
- It defines expected signatures (`Output`) for given messages (`Input`) and raw private keys (`PrivateKeyRaw`) under controlled test settings.

**Important symbols/configuration seen in this chunk**
- `PrivateKeyRaw = <id>:<alg-name>:<hexkey>`
  - Examples include `SLH-DSA-SHAKE-128s` and later `SLH-DSA-SHAKE-192s`.
- `FIPSversion = >=3.5.0`
  - Gates these vectors to FIPS/provider versions that support this functionality.
- `Sign-Message = <alg-name>:<key-id>`
  - Binds signing operation to a named key record.
- `Extended-Test = 1`
  - Marks these as extended/heavier tests.
- `Input = <hex>`
  - Message bytes to sign.
- `Output = <very long hex>`
  - Expected signature bytes (large, consistent with SLH-DSA signature size).
- `Ctrl = hextest-entropy:<hex>`
  - Injects entropy/test randomness for reproducible expected output despite randomized signing.
- `Ctrl = deterministic:0`
  - Explicitly indicates non-deterministic signing mode.
- `Ctrl = message-encoding:0`
  - Harness control for message handling mode (raw/sign-message path).

**Dependencies**
- OpenSSL `evp_test` data parser and test runner (`30-test_evp_data` recipe path).
- EVP_PKEY/provider implementations for `SLH-DSA-SHAKE-*`.
- FIPS/provider version logic honoring `FIPSversion` constraints.

**Integration role**
- Acts as corpus data for regression/conformance tests in the EVP layer.
- Verifies that SLH-DSA signing (including entropy handling path) produces exact expected signatures under controlled entropy.
- The chunk shows continuation of many numbered cases (e.g., `_606` onward), then a parameter-set transition from `SHAKE-128s` to `SHAKE-192s`.

**Risks / maintenance concerns**
- Extremely large hex payloads are fragile: one-byte corruption breaks vectors and is hard to review manually.
- Mismatch between `PrivateKeyRaw` IDs and `Sign-Message` targets would silently invalidate test intent.
- Version-gating (`>=3.5.0`) can cause skips on older environments, reducing coverage if not monitored.
- Runtime/memory pressure from very large signatures and many extended vectors.

**Study notes**
- Treat each block as: configure controls → load key → sign input → compare exact output.
- The `hextest-entropy` + `deterministic:0` combination is key to reproducibility for randomized schemes.
- For future auditing, script checks for:
  - ID consistency (`PrivateKeyRaw` ID vs `Sign-Message` reference),
  - algorithm-name consistency across fields,
  - expected signature length per parameter set,
  - monotonic/vector index continuity across chunks.

### Chunk 78: `chunk-9dbf75d2e011-00078-of-00080`

### Chunk Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt` (chunk-9dbf75d2e011-00078-of-00080)

**Purpose**
- This chunk is a data-driven signature-generation test vector block for SLH-DSA in OpenSSL EVP tests.
- It defines known-answer-style signing cases (private key + input + expected signature output), including very large vectors.

**Important symbols / configuration seen**
- `Ctrl = hextest-entropy:<hex>`: explicit entropy input for randomized signing tests.
- `Ctrl = deterministic:0`: marks non-deterministic signing mode.
- `Ctrl = message-encoding:0`: indicates raw hex message handling mode.
- `PrivateKeyRaw = <label>:<algorithm>:<hex>`: raw private key material with per-case ID (e.g., `..._614` to `..._619`).
- `FIPSversion = >=3.5.0`: case is gated to FIPS provider/version support.
- `Sign-Message = <algorithm>:<key-id>`: operation to run using the named key.
- `Extended-Test = 1`: marks extended/large test vectors.
- `Input = <hex>` and `Output = <hex>`: message and expected signature bytes.

**Algorithms / cases visible in this chunk**
- `SLH-DSA-SHAKE-192s` cases (`..._614` to `..._617`).
- `SLH-DSA-SHAKE-256s` cases (`..._618`, `..._619`).
- Inputs vary from tiny (`ED`, `EB`) to very large hex payloads.

**Dependencies and integration role**
- This file is consumed by OpenSSL’s EVP test harness under recipe `30-test_evp_data`.
- These vectors validate provider-backed SLH-DSA signing behavior, including FIPS-gated behavior and randomness handling via injected entropy.
- The `Sign-Message`/`PrivateKeyRaw` linkage is the key binding mechanism in each stanza.

**Risks / fragility**
- Extremely large hex blobs are error-prone (truncation, accidental edits, whitespace/newline damage).
- Randomized-signing cases are brittle if entropy plumbing or provider RNG behavior changes.
- `FIPSversion` gating can silently skip/fail cases across version/provider differences.
- Chunk starts/ends mid-stream relative to full file context, so stanza boundary mistakes are easy when editing.

**Study notes**
- Treat each stanza as atomic: `Ctrl*` + `PrivateKeyRaw` + `FIPSversion` + `Sign-Message` + `Input/Output`.
- For debugging failures, first verify: key ID match, algorithm tag match, deterministic flag, and entropy value.
- Because `deterministic:0` is used, expected signatures are reproducible only when entropy injection is honored exactly.

### Chunk 79: `chunk-9dbf75d2e011-00079-of-00080`

## `evppkey_slh_dsa_siggen.txt` (chunk `...00079-of-00080`)

### Purpose
This chunk is a large block of **EVP signature-generation test vectors** for **SLH-DSA SHAKE-256s** in OpenSSL’s EVP test-data format.  
It appears to include the tail of one case, then full cases keyed as:
- `SLH_DSA_SHAKE_256s_620`
- `SLH_DSA_SHAKE_256s_621`
- `SLH_DSA_SHAKE_256s_622`

### Important symbols / configuration
- `PrivateKeyRaw = <name>:SLH-DSA-SHAKE-256s:<hex>`
- `Sign-Message = SLH-DSA-SHAKE-256s:<name>`
- `Input = <hex>` (message bytes)
- `Output = <hex>` (expected signature bytes)
- `Ctrl = hextest-entropy:<hex>` (injects deterministic entropy source for reproducible randomized signing tests)
- `Ctrl = deterministic:0` (tests randomized signing mode, not deterministic mode)
- `Ctrl = message-encoding:0` (explicit message handling mode for signer test path)
- `FIPSversion = >=3.5.0` (gates these vectors to newer FIPS/provider behavior)
- `Extended-Test = 1` (marks as extended/large test data)

### Dependencies
- OpenSSL EVP test harness/parser for recipe data files.
- SLH-DSA algorithm support in the provider used by the tests.
- Entropy-control hooks used by `hextest-entropy` control lines.
- FIPS/provider version gating logic honoring `FIPSversion`.

### Integration role
This data validates that EVP signing for SLH-DSA SHAKE-256s produces exact expected outputs under controlled entropy, across many large vectors. It is part of regression/KAT-style coverage for post-quantum signature integration in EVP/provider layers.

### Risks / maintenance concerns
- Extremely large hex payloads are fragile: one-byte edit breaks vector validity.
- Parser-format sensitivity (`key = value`, ordering, control lines) can cause false failures.
- Version gating (`>=3.5.0`) can hide failures on older builds if not noticed.
- Randomized mode (`deterministic:0`) relies on correct entropy injection; if harness behavior changes, expected signatures may drift.

### Study notes
- This file is data-driven, not algorithm logic; debug failures by mapping failing vector name (`..._620`, `_621`, `_622`) to EVP/provider code paths.
- `hextest-entropy` + `deterministic:0` is key to understanding “randomized but reproducible” expectations.
- Because this is chunked content, case boundaries should be rechecked in the full file if editing.

### Chunk 80: `chunk-9dbf75d2e011-00080-of-00080`

## `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt` (chunk `00080/00080`)

### Purpose
This chunk is the tail of a large EVP data-driven signature-generation test vector file for SLH-DSA (`SLH-DSA-SHAKE-256s`). It encodes known-answer style sign tests with fixed inputs/outputs for OpenSSL’s EVP test harness.

### Important symbols/configuration in this chunk
- `PrivateKeyRaw = SLH_DSA_SHAKE_256s_623...` and `_624...`
  - Raw private key fixtures for two test cases.
- `Sign-Message = SLH-DSA-SHAKE-256s:<case-id>`
  - Declares a signature generation operation for the named key fixture.
- `Input = <very large hex>`
  - Message bytes to sign.
- `Output = <very large hex>`
  - Expected signature bytes.
- `Ctrl = hextest-entropy:<hex>`
  - Injected entropy for test reproducibility.
- `Ctrl = deterministic:0`
  - Non-deterministic signing mode is requested; reproducibility is achieved via injected entropy.
- `Ctrl = message-encoding:0`
  - Message encoding mode control (parser/provider-specific meaning in EVP tests).
- `FIPSversion = >=3.5.0`
  - Gates these vectors to FIPS provider versions at or above 3.5.0.
- `Extended-Test = 1`
  - Marks this as extended/heavier coverage.

### Dependencies and integration role
- Consumed by OpenSSL EVP test infrastructure (recipe parser + `evp_test` execution path).
- Depends on SLH-DSA algorithm/provider support (`SLH-DSA-SHAKE-256s`) and control-command handling.
- Integrated into regression coverage for post-quantum signature generation behavior, especially provider/FIPS-path correctness.

### Risks
- Extremely large hex blobs are brittle: truncation, copy/paste damage, or line-format corruption can silently invalidate cases.
- Entropy-control semantics are easy to misread; changing provider RNG/control handling can break expected signatures.
- `FIPSversion` gating can hide regressions on environments below the threshold (tests skipped rather than failed).
- Large extended vectors increase test runtime and maintenance cost.

### Study notes
- This is only the final chunk; full-file structure and case indexing should be validated against earlier chunks before editing.
- If failures appear, first verify:
  1. Control parsing (`hextest-entropy`, `deterministic`, `message-encoding`).
  2. Provider selection/FIPS-version path.
  3. Exact hex length/integrity of `Input` and `Output` fields.
