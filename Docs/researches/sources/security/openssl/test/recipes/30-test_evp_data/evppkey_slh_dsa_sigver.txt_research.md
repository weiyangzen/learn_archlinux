# Research: sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt`
Chunk count: 78

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt/chunk-be7d2c80cadf-00001-of-00078_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt/chunk-be7d2c80cadf-00002-of-00078_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt/chunk-be7d2c80cadf-00003-of-00078_research.md` |
| 4 | 786432-1048576 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt/chunk-be7d2c80cadf-00004-of-00078_research.md` |
| 5 | 1048576-1310720 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt/chunk-be7d2c80cadf-00005-of-00078_research.md` |
| 6 | 1310720-1572864 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt/chunk-be7d2c80cadf-00006-of-00078_research.md` |
| 7 | 1572864-1835008 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt/chunk-be7d2c80cadf-00007-of-00078_research.md` |
| 8 | 1835008-2097152 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt/chunk-be7d2c80cadf-00008-of-00078_research.md` |
| 9 | 2097152-2359296 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt/chunk-be7d2c80cadf-00009-of-00078_research.md` |
| 10 | 2359296-2621440 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt/chunk-be7d2c80cadf-00010-of-00078_research.md` |
| 11 | 2621440-2883584 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt/chunk-be7d2c80cadf-00011-of-00078_research.md` |
| 12 | 2883584-3145728 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt/chunk-be7d2c80cadf-00012-of-00078_research.md` |
| 13 | 3145728-3407872 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt/chunk-be7d2c80cadf-00013-of-00078_research.md` |
| 14 | 3407872-3670016 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt/chunk-be7d2c80cadf-00014-of-00078_research.md` |
| 15 | 3670016-3932160 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt/chunk-be7d2c80cadf-00015-of-00078_research.md` |
| 16 | 3932160-4194304 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt/chunk-be7d2c80cadf-00016-of-00078_research.md` |
| 17 | 4194304-4456448 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt/chunk-be7d2c80cadf-00017-of-00078_research.md` |
| 18 | 4456448-4718592 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt/chunk-be7d2c80cadf-00018-of-00078_research.md` |
| 19 | 4718592-4980736 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt/chunk-be7d2c80cadf-00019-of-00078_research.md` |
| 20 | 4980736-5242880 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt/chunk-be7d2c80cadf-00020-of-00078_research.md` |
| 21 | 5242880-5505024 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt/chunk-be7d2c80cadf-00021-of-00078_research.md` |
| 22 | 5505024-5767168 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt/chunk-be7d2c80cadf-00022-of-00078_research.md` |
| 23 | 5767168-6029312 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt/chunk-be7d2c80cadf-00023-of-00078_research.md` |
| 24 | 6029312-6291456 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt/chunk-be7d2c80cadf-00024-of-00078_research.md` |
| 25 | 6291456-6553600 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt/chunk-be7d2c80cadf-00025-of-00078_research.md` |
| 26 | 6553600-6815744 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt/chunk-be7d2c80cadf-00026-of-00078_research.md` |
| 27 | 6815744-7077888 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt/chunk-be7d2c80cadf-00027-of-00078_research.md` |
| 28 | 7077888-7340032 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt/chunk-be7d2c80cadf-00028-of-00078_research.md` |
| 29 | 7340032-7602176 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt/chunk-be7d2c80cadf-00029-of-00078_research.md` |
| 30 | 7602176-7864320 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt/chunk-be7d2c80cadf-00030-of-00078_research.md` |
| 31 | 7864320-8126464 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt/chunk-be7d2c80cadf-00031-of-00078_research.md` |
| 32 | 8126464-8388608 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt/chunk-be7d2c80cadf-00032-of-00078_research.md` |
| 33 | 8388608-8650752 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt/chunk-be7d2c80cadf-00033-of-00078_research.md` |
| 34 | 8650752-8912896 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt/chunk-be7d2c80cadf-00034-of-00078_research.md` |
| 35 | 8912896-9175040 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt/chunk-be7d2c80cadf-00035-of-00078_research.md` |
| 36 | 9175040-9437184 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt/chunk-be7d2c80cadf-00036-of-00078_research.md` |
| 37 | 9437184-9699328 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt/chunk-be7d2c80cadf-00037-of-00078_research.md` |
| 38 | 9699328-9961472 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt/chunk-be7d2c80cadf-00038-of-00078_research.md` |
| 39 | 9961472-10223616 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt/chunk-be7d2c80cadf-00039-of-00078_research.md` |
| 40 | 10223616-10485760 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt/chunk-be7d2c80cadf-00040-of-00078_research.md` |
| 41 | 10485760-10747904 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt/chunk-be7d2c80cadf-00041-of-00078_research.md` |
| 42 | 10747904-11010048 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt/chunk-be7d2c80cadf-00042-of-00078_research.md` |
| 43 | 11010048-11272192 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt/chunk-be7d2c80cadf-00043-of-00078_research.md` |
| 44 | 11272192-11534336 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt/chunk-be7d2c80cadf-00044-of-00078_research.md` |
| 45 | 11534336-11796480 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt/chunk-be7d2c80cadf-00045-of-00078_research.md` |
| 46 | 11796480-12058624 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt/chunk-be7d2c80cadf-00046-of-00078_research.md` |
| 47 | 12058624-12320768 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt/chunk-be7d2c80cadf-00047-of-00078_research.md` |
| 48 | 12320768-12582912 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt/chunk-be7d2c80cadf-00048-of-00078_research.md` |
| 49 | 12582912-12845056 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt/chunk-be7d2c80cadf-00049-of-00078_research.md` |
| 50 | 12845056-13107200 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt/chunk-be7d2c80cadf-00050-of-00078_research.md` |
| 51 | 13107200-13369344 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt/chunk-be7d2c80cadf-00051-of-00078_research.md` |
| 52 | 13369344-13631488 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt/chunk-be7d2c80cadf-00052-of-00078_research.md` |
| 53 | 13631488-13893632 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt/chunk-be7d2c80cadf-00053-of-00078_research.md` |
| 54 | 13893632-14155776 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt/chunk-be7d2c80cadf-00054-of-00078_research.md` |
| 55 | 14155776-14417920 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt/chunk-be7d2c80cadf-00055-of-00078_research.md` |
| 56 | 14417920-14680064 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt/chunk-be7d2c80cadf-00056-of-00078_research.md` |
| 57 | 14680064-14942208 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt/chunk-be7d2c80cadf-00057-of-00078_research.md` |
| 58 | 14942208-15204352 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt/chunk-be7d2c80cadf-00058-of-00078_research.md` |
| 59 | 15204352-15466496 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt/chunk-be7d2c80cadf-00059-of-00078_research.md` |
| 60 | 15466496-15728640 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt/chunk-be7d2c80cadf-00060-of-00078_research.md` |
| 61 | 15728640-15990784 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt/chunk-be7d2c80cadf-00061-of-00078_research.md` |
| 62 | 15990784-16252928 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt/chunk-be7d2c80cadf-00062-of-00078_research.md` |
| 63 | 16252928-16515072 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt/chunk-be7d2c80cadf-00063-of-00078_research.md` |
| 64 | 16515072-16777216 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt/chunk-be7d2c80cadf-00064-of-00078_research.md` |
| 65 | 16777216-17039360 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt/chunk-be7d2c80cadf-00065-of-00078_research.md` |
| 66 | 17039360-17301504 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt/chunk-be7d2c80cadf-00066-of-00078_research.md` |
| 67 | 17301504-17563648 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt/chunk-be7d2c80cadf-00067-of-00078_research.md` |
| 68 | 17563648-17825792 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt/chunk-be7d2c80cadf-00068-of-00078_research.md` |
| 69 | 17825792-18087936 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt/chunk-be7d2c80cadf-00069-of-00078_research.md` |
| 70 | 18087936-18350080 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt/chunk-be7d2c80cadf-00070-of-00078_research.md` |
| 71 | 18350080-18612224 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt/chunk-be7d2c80cadf-00071-of-00078_research.md` |
| 72 | 18612224-18874368 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt/chunk-be7d2c80cadf-00072-of-00078_research.md` |
| 73 | 18874368-19136512 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt/chunk-be7d2c80cadf-00073-of-00078_research.md` |
| 74 | 19136512-19398656 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt/chunk-be7d2c80cadf-00074-of-00078_research.md` |
| 75 | 19398656-19660800 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt/chunk-be7d2c80cadf-00075-of-00078_research.md` |
| 76 | 19660800-19922944 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt/chunk-be7d2c80cadf-00076-of-00078_research.md` |
| 77 | 19922944-20185088 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt/chunk-be7d2c80cadf-00077-of-00078_research.md` |
| 78 | 20185088-20344968 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt/chunk-be7d2c80cadf-00078-of-00078_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-be7d2c80cadf-00001-of-00078`

## CHUNK: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt` (bytes 0–262144)

### Purpose
This chunk is data-driven negative test material for OpenSSL EVP PKEY verification of **SLH-DSA-SHA2-128f** (FIPS 205 style vectors), sourced from NIST ACVP projection data (`version 53`).  
It validates that malformed or tampered signatures/messages are rejected (`Result = VERIFY_ERROR`).

### Important symbols / configuration
- `PublicKeyRaw = <alias>:SLH-DSA-SHA2-128f:<hex>` defines named public keys reused by later cases.
- `FIPSversion = >=3.5.0` gates all shown cases to FIPS-capable builds/new enough OpenSSL.
- `Verify-Message-Public = SLH-DSA-SHA2-128f:<alias>` selects algorithm + key for verify op.
- `Input` / `Output` are very large hex blobs from ACVP vectors.
- `Ctrl` directives seen here:
  - `hextest-entropy:<hex>`
  - `message-encoding:1`
  - `hexcontext-string:<hex>`
- `Result = VERIFY_ERROR` is expected for each shown malformed case.
- Comments label mutation classes, including:
  - `invalid signature - too small`
  - `modified message`
  - `invalid signature - too large`
  - `modified signature - SIGFORS`
  - `modified signature - SIGHT` (starts near chunk end)

### Dependencies
- OpenSSL EVP test recipe/parser infrastructure that consumes this key/value format.
- SLH-DSA implementation/provider support for `SLH-DSA-SHA2-128f`.
- FIPS gating logic (version conditional execution).

### Integration role
This file is part of `30-test_evp_data` regression coverage: it checks verify-path robustness against boundary-size and field-level tampering across large ACVP-derived vectors, ensuring failures are deterministic and standards-aligned.

### Risks / fragility
- Extremely large hex payloads are easy to corrupt via wrapping/whitespace/edit mistakes.
- Any parser behavior change for `Ctrl` fields or key names can silently break case semantics.
- Version gating (`>=3.5.0`) can cause perceived coverage gaps on older CI/runtime targets.
- This chunk ends mid-record (`SLH_DSA_SHA2_128f_7` case), so full case completeness cannot be verified from this slice alone.

### Study notes
- Treat this as **structured test vectors**, not algorithm logic.
- Focus review on field semantics and expected failure mode mapping, not hex contents.
- Cross-check with neighboring chunks for full case boundaries and whether any positive-verify cases exist later in file.

### Chunk 2: `chunk-be7d2c80cadf-00002-of-00078`

## `evppkey_slh_dsa_sigver.txt` (chunk `...00002-of-00078`)
### Purpose
This chunk is test-vector data for EVP public-key **signature verification** of **SLH-DSA-SHA2-128f**. It encodes many verification cases (valid and intentionally invalid) for OpenSSL’s data-driven EVP test harness.

### Important symbols / configuration seen
- `FIPSversion = >=3.5.0`: gates these vectors to FIPS-capable builds/version range.
- `Verify-Message-Public = SLH-DSA-SHA2-128f:<key-id>`: test operation + key alias to use.
- `PublicKeyRaw = <alias>:SLH-DSA-SHA2-128f:<hex>`: raw public key material definitions.
- `Input = <hex>` and `Output = <hex>`: very large message/signature payload fields used by the harness for verification inputs.
- `Ctrl = hextest-entropy:<hex>` / `Ctrl = message-encoding:1` / `Ctrl = hexcontext-string:<hex>`: per-case control metadata for deterministic/context-aware verification behavior.
- `Result = VERIFY_ERROR`: expected failure for negative tests.
- Inline comments indicate mutation class, e.g. `# modified signature - R`, `# modified signature - SIGHT`, `# invalid signature - too small`, and one `# valid signature and message...`.

### Dependencies and integration role
- Depends on EVP test parser/executor used by OpenSSL recipe tests in `test/recipes/30-test_evp_data`.
- Depends on SLH-DSA verification support in the loaded provider(s), and on FIPS gating behavior.
- Serves as regression coverage for strict signature validation, malformed-size rejection, and mutation detection.

### Risks / fragility
- Extremely large hex blobs make manual review difficult; copy/paste or truncation errors are easy.
- This chunk starts mid-stream (partial file), so one or more vectors are context-incomplete in isolation.
- Field-format strictness is high; minor syntax/ordering mistakes can silently alter test meaning.
- Negative-case intent relies on comments + `Result`; drift between mutation comment and actual payload is possible.

### Study notes
- Treat this as a declarative DSL: each block is a standalone verification case.
- For triage, first classify by comment (`modified R`, `SIGHT`, `too small`, `valid`) then check expected `Result`.
- Validate whether successful cases omit `Result` intentionally (implicit success) while failures explicitly use `VERIFY_ERROR`.
- If debugging failures, focus on:
  1. key alias linkage (`Verify-Message-Public` ↔ `PublicKeyRaw`)
  2. control fields (`Ctrl`) consistency
  3. payload size/structure assumptions in the verifier.

### Chunk 3: `chunk-be7d2c80cadf-00003-of-00078`

## Chunk Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt` (bytes 524288–786432)

### Purpose
This chunk is data-driven test material for EVP public-key signature verification of **SLH-DSA SHA2 variants** (`128f`, `192f`) in OpenSSL. It mixes positive and negative verification vectors.

### Important symbols / configuration seen
- `Verify-Message-Public = <alg>:<key-id>`: invokes verify using a named public key.
- `PublicKeyRaw = <key-id>:<alg>:<hex>`: defines raw public keys inline.
- `Input = ...`: message bytes (hex).
- `Output = ...`: signature bytes (hex) used for verification.
- `Result = VERIFY_ERROR`: expected failure for negative cases.
- `FIPSversion = >=3.5.0`: gate test execution to FIPS provider version.
- `Ctrl = ...` controls present:
  - `hextest-entropy:<hex>`
  - `message-encoding:1`
  - `hexcontext-string:<hex or empty>`

### Dependencies
- OpenSSL EVP test parser/harness (the `.txt` recipe format).
- SLH-DSA implementation exposed through EVP/provider path.
- FIPS provider behavior/version gating (`>=3.5.0`).

### Integration role
This file acts as a regression/KAT-style vector source for recipe-based EVP tests. It validates that:
- valid message+signature+key pairs verify,
- altered message/signature cases fail with `VERIFY_ERROR`,
- controls/context handling remain stable across provider/FIPS builds.

### Risks / fragility
- Extremely large hex payloads are easy to corrupt with tiny edits.
- Semantics of `Input` vs `Output` are non-obvious without harness context.
- `FIPSversion` gating can silently skip coverage on older setups.
- Chunk starts/ends mid-stream, so stanza boundaries may depend on surrounding data.
- Comment `# modified signature - SIGHT` looks anomalous/typo-like and is worth checking upstream context.

### Study notes
- Naming pattern like `SLH_DSA_SHA2_128f_14` / `...192f_31` suggests ordered vector sets.
- Many vectors explicitly test “modified message” and “modified signature” failure behavior.
- `hexcontext-string` and `message-encoding` are likely important for domain separation/encoding-path correctness in SLH-DSA verification.

### Chunk 4: `chunk-be7d2c80cadf-00004-of-00078`

### Chunk Notes — `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt` (bytes `786432-1048576`)

- **Purpose (in this chunk):** Data-driven EVP verification vectors for `SLH-DSA-SHA2-192f`, mixing expected-failure and expected-success signature verification cases.
- **What’s visible structurally:**
  - Large hex blobs under `Input` and `Output` (message/signature material in test-vector form).
  - Key binding lines like `PublicKeyRaw = SLH_DSA_SHA2_192f_32/..._33/..._34`.
  - Operation selector: `Verify-Message-Public = SLH-DSA-SHA2-192f:<key-id>`.
  - Policy gate: `FIPSversion = >=3.5.0`.
  - Controls: `Ctrl = hextest-entropy:...`, `Ctrl = message-encoding:1`, `Ctrl = hexcontext-string:...`.
  - Expected outcome markers such as `Result = VERIFY_ERROR`.
  - Case comments: `# invalid signature - too small`, `# valid signature and message - signature should verify successfully`, `# modified signature - R`.

- **Important symbols/configuration to track:**
  - `message-encoding:1` and `hexcontext-string` suggest context-aware message formatting is part of verification behavior.
  - `hextest-entropy` indicates deterministic entropy injection for repeatable test behavior.
  - `FIPSversion` gate means these vectors are intended only where SLH-DSA support is present in that version range.

- **Dependencies and integration role:**
  - Depends on OpenSSL’s EVP data-file parser/test harness for recipe `30-test_evp_data`.
  - Exercises SLH-DSA verify path via provider-backed EVP PKEY implementation.
  - Acts as regression coverage for:
    - malformed signature rejection,
    - modified-signature rejection,
    - known-good signature acceptance.

- **Risks / maintenance concerns:**
  - Extremely long hex vectors are brittle; one-byte edits can silently invalidate intent.
  - Chunk starts/ends mid-stream, so some case boundaries or final `Result` lines may be outside view.
  - Version-gated tests can be skipped in unsupported environments, reducing practical coverage.

- **Study notes:**
  - When reviewing full file, confirm per-case delimiter boundaries and explicit expected result for each case.
  - Compare the “valid” case against adjacent “modified signature - R” to identify exactly which field mutation drives failure.
  - Verify how `Ctrl` fields map to SLH-DSA verify internals in the EVP test harness/parser.

### Chunk 5: `chunk-be7d2c80cadf-00005-of-00078`

### [sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt) (chunk `be7d2c80cadf-00005-of-00078`)

- **Purpose:** This slice is test-vector data for EVP-PKEY signature verification of `SLH-DSA-SHA2-192f`, mixing known-good and tampered-signature cases.
- **Important symbols/config:**
  - `FIPSversion = >=3.5.0` gates these vectors to newer/FIPS-capable builds.
  - `Verify-Message-Public = SLH-DSA-SHA2-192f:<key-alias>` defines verify operation and key alias binding.
  - `PublicKeyRaw = <alias>:SLH-DSA-SHA2-192f:<hex>` defines raw public keys (`..._35`, `..._36`, `..._37` in this slice).
  - `Input`, `Output` carry large hex payloads; in this verify recipe they represent message/signature test material.
  - `Ctrl = hextest-entropy`, `Ctrl = message-encoding:1`, `Ctrl = hexcontext-string` add deterministic/context controls for test parsing/execution.
  - `Result = VERIFY_ERROR` appears on negative paths.
- **Observed cases in this chunk:**
  - One explicit `VERIFY_ERROR` block before key `_35`.
  - A commented “valid signature and message” block for key `_35` (result line not visible in this chunk segment).
  - Multiple `# modified signature - SIGFORS` negative cases (`_36`, `_37`) with explicit `VERIFY_ERROR` (at least one shown).
- **Dependencies:** OpenSSL EVP test harness/parser (`30-test_evp_data` recipe), SLH-DSA provider implementation, and FIPS version gating logic.
- **Integration role:** Feeds regression coverage for SLH-DSA verification behavior, especially rejection of structurally valid but cryptographically modified signatures (FORS component tampering).
- **Risks:**
  - Extremely large hex blobs are fragile; one nibble/whitespace change can silently alter test meaning.
  - Chunk starts/ends mid-stream, so block completeness must be validated in full-file context.
  - Alias/result mismatches are easy to introduce and hard to spot manually.
- **Study notes:**
  - Re-check full-file pairing of each `Verify-Message-Public` with expected `Result`.
  - Confirm parser semantics for `Input`/`Output` in this recipe variant and byte-length expectations for `192f`.
  - Prioritize automated lint/format checks for vector integrity rather than manual editing.

### Chunk 6: `chunk-be7d2c80cadf-00006-of-00078`

### `evppkey_slh_dsa_sigver.txt` (chunk `00006/00078`)

**Purpose**
- This chunk is part of OpenSSL EVP test-vector data for **SLH-DSA signature verification** (`SLH-DSA-SHA2-192f`).
- It focuses on **negative verification cases**: signatures that must be rejected (`Result = VERIFY_ERROR`).

**Important symbols / configuration seen**
- `FIPSversion = >=3.5.0`: gates these vectors to newer FIPS-capable builds.
- `Verify-Message-Public = SLH-DSA-SHA2-192f:<key-alias>`: verification operation and key reference.
- `PublicKeyRaw = <alias>:SLH-DSA-SHA2-192f:<hex>`: inline raw public key definition.
- `Input = <hex>` and `Output = <hex>`: message/signature payload fields used by the EVP data harness.
- `Ctrl` controls:
  - `hextest-entropy:<hex>`
  - `message-encoding:1`
  - `hexcontext-string:<hex>`
- Case comments include:
  - `# invalid signature - too large` (seen multiple times)
  - `# modified signature - SIGHT`

**Chunk-local content notes**
- Contains large binary/hex blobs and at least key aliases `SLH_DSA_SHA2_192f_38`, `_39`, `_40`.
- All visible cases in this chunk expect `VERIFY_ERROR`.
- Chunk begins in the middle of a huge hex block, so the first visible data likely continues a prior test record.

**Dependencies / integration role**
- Consumed by OpenSSL’s EVP vector test framework (recipe `30-test_evp_data`).
- Exercises provider-side SLH-DSA verification parameter handling (message encoding, test entropy/context knobs) and failure-path correctness.

**Risks**
- High brittleness/readability cost due to very large hex literals.
- Easy to introduce formatting/field-order errors when editing by hand.
- Version-gated behavior (`FIPSversion`) can cause silent coverage gaps on older/non-FIPS runs.

**Study notes**
- Treat each record as a strict schema-driven test stanza (`PublicKeyRaw` → `Verify-Message-Public` → `Input/Output` → `Ctrl` → `Result`).
- For this file, review failures by category (oversized signature, component mutation) rather than by blob contents.
- If extending coverage, preserve exact control fields and expected error outcome semantics.

### Chunk 7: `chunk-be7d2c80cadf-00007-of-00078`

### CHUNK Notes: [evppkey_slh_dsa_sigver.txt](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt) (bytes `1572864-1835008`)

**Purpose in this chunk**
- This segment is a dense set of SLH-DSA signature-verification test vectors for OpenSSL EVP test recipes, focused on **negative verification** (`Result = VERIFY_ERROR`).
- It includes multiple malformed/invalid signature scenarios (explicit comments include `# invalid signature - too small` and `# modified signature - R`).

**Important symbols / configuration seen**
- `PublicKeyRaw = <id>:<alg>:<hex>` defines named public keys and raw key material.
- `Verify-Message-Public = <alg>:<key-id>` binds algorithm + key for each verify case.
- `Input` is message bytes (hex); `Output` is signature bytes (hex).
- `Ctrl = hextest-entropy:<hex>`, `Ctrl = message-encoding:1`, `Ctrl = hexcontext-string:<hex>` configure deterministic test context / parser behavior.
- `FIPSversion = >=3.5.0` gates these cases to FIPS-capable versions/providers.

**Dependencies / integration role**
- Depends on OpenSSL’s EVP test-file parser and SLH-DSA verify implementation.
- Depends on provider/FIPS runtime behavior for version-gated execution.
- Acts as regression coverage to ensure invalid SLH-DSA signatures are rejected consistently, including structural and modified-component failures.

**Risks / fragility**
- Very high literal-volume hex data is easy to corrupt during edits (single-nibble mistakes can silently change case meaning).
- Because expected outcome is mostly generic `VERIFY_ERROR`, diagnostics may be coarse (harder to pinpoint *why* failure happened without deeper logs).
- FIPS gating can cause environment-dependent skips, masking failures if CI matrix is incomplete.
- As this is a partial chunk, record boundaries must be handled carefully when extracting/editing.

**Study notes**
- Treat each stanza as a mini test case with strict field ordering.
- Pay attention to comment labels (`too small`, `modified signature - R`) since they encode mutation intent not captured by `VERIFY_ERROR`.
- For maintenance, prefer scripted vector validation/checksums before committing large bulk updates.

### Chunk 8: `chunk-be7d2c80cadf-00008-of-00078`

### Chunk Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt` (chunk-be7d2c80cadf-00008-of-00078)

- **Purpose**
  - This chunk is a **negative verification-vector block** for SLH-DSA (`SLH-DSA-SHA2-256f`) in EVP data tests.
  - It defines cases expected to fail (`Result = VERIFY_ERROR`) such as:
    - `# invalid signature - too large`
    - `# modified signature - SIGHT`
    - `# modified message`

- **Important symbols / configuration seen**
  - `FIPSversion = >=3.5.0`: gates these vectors to FIPS-capable runs at/after that version.
  - `Verify-Message-Public = SLH-DSA-SHA2-256f:<key-id>`: selects verify operation + key alias.
  - `PublicKeyRaw = <alias>:SLH-DSA-SHA2-256f:<hex>`: inline public-key registry entries (`..._58`, `..._59`, `..._60`).
  - `Input = <hex>` and `Output = <hex>`: message/signature payload fields used by the verify recipe.
  - `Ctrl = ...` controls:
    - `hextest-entropy:<hex>`
    - `message-encoding:1`
    - `hexcontext-string:<hex>`
  - `Result = VERIFY_ERROR` is the expected assertion per case.

- **Dependencies**
  - Depends on EVP test recipe parsing in OpenSSL test infrastructure (`30-test_evp_data`).
  - Depends on provider-side SLH-DSA verify support for `SLH-DSA-SHA2-256f`.
  - Depends on FIPS-provider/version gating logic honoring `FIPSversion`.

- **Integration role**
  - Acts as robustness/regression coverage for rejection paths in post-quantum signature verification.
  - Confirms verifier correctly rejects malformed/tampered artifacts, not just valid signatures.

- **Risks / pitfalls**
  - Extremely large hex blobs increase risk of truncation, copy/edit mistakes, or accidental line corruption.
  - Chunk begins mid-stream (partial record context), so record-boundary mistakes are easy during manual edits.
  - Control fields (`Ctrl`) must stay paired with the intended case; misassociation can produce misleading failures.

- **Study notes**
  - Treat this file as structured test DSL: comments label intent, then key/value directives define one vector.
  - For debugging failures, first verify field pairing order: `PublicKeyRaw` alias ↔ `Verify-Message-Public` ↔ `Input/Output` ↔ `Result`.
  - In this chunk, all visible fully formed cases are negative tests; no positive `VERIFY_PASS` vectors are shown.

### Chunk 9: `chunk-be7d2c80cadf-00009-of-00078`

### `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt` (chunk `chunk-be7d2c80cadf-00009-of-00078`)

**Purpose**
- This chunk is test-vector data for EVP_PKEY signature verification of `SLH-DSA` (`SLH-DSA-SHA2-256f`) in OpenSSL’s recipe-driven test suite.
- It focuses on **negative verification paths** (`Result = VERIFY_ERROR`), not successful verification.

**Important symbols / configuration seen**
- `FIPSversion = >=3.5.0`: gates these vectors to FIPS-capable builds/versions.
- `Verify-Message-Public = <alg>:<key-id>`: selects verify operation and key fixture.
- `PublicKeyRaw = <key-id>:SLH-DSA-SHA2-256f:<hex>`: inline raw public key fixture.
- `Input = <hex>` / `Output = <hex>`: very large binary payloads (message/signature material, per file convention).
- `Ctrl = hextest-entropy:<hex>`, `Ctrl = message-encoding:1`, `Ctrl = hexcontext-string:<hex>`: per-test control metadata for deterministic processing/context.
- Comments mark intent, e.g. `# invalid signature - too small`, `# modified signature - SIGHT`.
- `Result = VERIFY_ERROR`: expected failure outcome.

**Dependencies**
- Depends on OpenSSL’s EVP test recipe parser (`evp_test` style key-value format).
- Depends on SLH-DSA implementation/provider availability (including FIPS-mode behavior where gated).
- Depends on exact algorithm labels (`SLH-DSA-SHA2-256f`) and key IDs matching other fixtures in the same file.

**Integration role**
- Acts as regression coverage for rejection logic:
  - malformed/undersized signature inputs,
  - modified signature bytes/context mismatch.
- Helps ensure EVP verify behavior is consistent across providers and especially under FIPS gating.

**Risks / maintenance concerns**
- Huge inline hex blobs are hard to review and easy to corrupt with minor edits.
- Case labels and comments can drift from actual mutation intent (e.g., `SIGHT` may be a typo for “slight”).
- Since this chunk starts mid-blob, accidental boundary damage across neighboring cases is a realistic risk.

**Study notes**
- The file is declarative; each test case is assembled from `Ctrl`, key material, operation selector, data blobs, and expected `Result`.
- In this chunk, all visible fully-formed cases are failure-expectation tests for SLH-DSA verify path.

### Chunk 10: `chunk-be7d2c80cadf-00010-of-00078`

### `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt` (chunk `00010/00078`)

**Purpose**
- This chunk is test-vector data for EVP_PKEY SLH-DSA signature verification (`SLH-DSA-SHA2-256f`), mixing negative and positive cases.

**Important symbols / configuration**
- `FIPSversion = >=3.5.0`: gates these cases to newer FIPS-capable builds.
- `Verify-Message-Public = SLH-DSA-SHA2-256f:<key-alias>`: verification operation and key alias binding.
- `PublicKeyRaw = <alias>:SLH-DSA-SHA2-256f:<hex>`: raw public key material fixtures.
- `Ctrl = message-encoding:1`: message/signature data is hex-encoded.
- `Ctrl = hexcontext-string:<hex>`: explicit context string for verification.
- `Ctrl = hextest-entropy:<hex>`: deterministic entropy/control input for the test harness.
- `Result = VERIFY_ERROR`: expected failure for tampered inputs.
- `Input` / `Output`: large hex payloads used as message/signature pair inputs.

**Observed cases in this chunk**
- `SLH_DSA_SHA2_256f_63`: marked “modified message”, expected `VERIFY_ERROR`.
- `SLH_DSA_SHA2_256f_64`: marked “modified signature - SIGFORS”, expected `VERIFY_ERROR`.
- `SLH_DSA_SHA2_256f_65`: marked as valid message/signature intended to verify successfully; entry appears to continue beyond this chunk.

**Dependencies**
- Consumed by OpenSSL’s EVP test recipe framework (`evp_test`-style parser).
- Depends on SLH-DSA algorithm/provider availability and FIPS version gating.

**Integration role**
- Provides regression coverage that verification rejects altered message/signature data and accepts valid vectors.
- Helps validate context-bound verification behavior and provider/FIPS-path correctness.

**Risks**
- Very large hex vectors are fragile: single-byte edit can silently invalidate intent.
- If `FIPSversion` gating skips execution, coverage may be absent on some CI lanes.
- Chunk ends mid-sequence, so full positive-case completion is not visible here.

**Study notes**
- Confirm in adjacent chunks how case `_65` encodes expected success (often implicit via no `Result` error).
- Cross-check parser semantics for `hextest-entropy` and context handling in SLH-DSA verify tests.
- Keep vector metadata comments (`modified message`, `modified signature`) aligned with actual mutation location.

### Chunk 11: `chunk-be7d2c80cadf-00011-of-00078`

### CHUNK Notes — `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt` (chunk `be7d2c80cadf-00011-of-00078`)

**Purpose**
- This chunk is part of OpenSSL EVP data-driven tests for **SLH-DSA signature verification** (`sigver`).
- It contains very large hex test vectors plus negative-case scenarios to confirm verify-time rejection behavior.

**Important symbols / configuration seen**
- `PublicKeyRaw = <label>:SLH-DSA-SHA2-256f:<hex>`: registers raw public keys for reuse by label.
- `Verify-Message-Public = SLH-DSA-SHA2-256f:<label>`: selects message-verify operation with the referenced public key.
- `Input`, `Output`, `Result`: per-test payloads and expected outcome (this chunk explicitly shows `Result = VERIFY_ERROR` for a modified-signature case).
- `Ctrl = message-encoding:1`: explicit verify/sign parameterization for message encoding mode.
- `Ctrl = hexcontext-string:<hex>`: context string supplied to the SLH-DSA operation.
- `Ctrl = hextest-entropy:<hex>`: deterministic test entropy input used by the harness.
- `FIPSversion = >=3.5.0`: gates these vectors to newer FIPS-capable versions.

**Notable cases in this chunk**
- `# modified signature - SIGFORS`: tampered signature component should fail verification (`VERIFY_ERROR`).
- `# invalid signature - too large`: oversized signature negative test begins here (expected failure behavior is implied by comment; full assertion may be outside this chunk boundary).

**Dependencies / integration role**
- Depends on EVP test framework parsing in `30-test_evp_data` recipes and SLH-DSA provider support.
- Exercises algorithm-specific control parameters (`message-encoding`, context handling) in the verify path.
- Acts as regression coverage for malformed/tampered SLH-DSA signatures under FIPS-version constraints.

**Risks / maintenance concerns**
- Massive inline hex vectors are fragile (copy/paste/truncation mistakes are hard to detect by inspection).
- Chunk starts/ends mid-stream, so test-record boundaries can be easy to misread without full-file context.
- Version gating (`FIPSversion >=3.5.0`) can hide failures on older CI targets if not mirrored by separate coverage.

**Study notes**
- Parse by record markers (`PublicKeyRaw`, `Verify-Message-Public`, `Input`, `Output`, `Result`, `Ctrl`) rather than line length.
- Treat comments (`modified signature`, `too large`) as semantic intent for negative testing.
- For review/debug, validate that each negative case ends in explicit failure expectation and does not only rely on comment intent.

### Chunk 12: `chunk-be7d2c80cadf-00012-of-00078`

## Chunk Notes: `chunk-be7d2c80cadf-00012-of-00078`
Source: [evppkey_slh_dsa_sigver.txt](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt)

### Purpose
This chunk is part of OpenSSL EVP data-driven signature-verification tests for SLH-DSA (`SLH-DSA-SHA2-256f`), focused on expected verification failures.

### Important Symbols / Configuration Seen
- `FIPSversion = >=3.5.0`: gates these vectors to newer FIPS-capable behavior.
- `Verify-Message-Public = SLH-DSA-SHA2-256f:<key-id>`: verification operation under test.
- `PublicKeyRaw = <id>:SLH-DSA-SHA2-256f:<hex>`: raw public key fixtures (`..._68`, `..._69` in this chunk).
- `Input = <hex>`: message bytes.
- `Output = <hex>`: signature bytes supplied to verifier.
- `Ctrl = hextest-entropy:<hex>`: deterministic test entropy control.
- `Ctrl = message-encoding:1`: message encoding mode flag (test-harness control).
- `Ctrl = hexcontext-string:<hex>`: explicit context-string input.
- `Result = VERIFY_ERROR`: expected negative outcome.

### What This Chunk Specifically Tests
- `# invalid signature - too small`: signature length/format rejection path.
- `# modified signature - R`: tampered signature component rejection path.
- Large leading hex blob appears to be continuation of a prior test vector payload from earlier chunk boundaries.

### Dependencies / Integration Role
- Depends on OpenSSL EVP test recipe parser and SLH-DSA implementation.
- Integrated into the `30-test_evp_data` recipe suite as regression vectors ensuring verifier rejects malformed/tampered signatures.
- Uses deterministic controls (`hextest-entropy`, context string) so failures are reproducible across runs/platforms.

### Risks / Fragility
- Very long single-line hex fields are easy to corrupt with minor edits.
- Control fields are stateful in data-driven harnesses; missing/reset lines outside this chunk could alter behavior.
- `VERIFY_ERROR` only asserts failure class, not necessarily precise internal reason code.
- FIPS version gating may mask behavior differences on older/non-FIPS configs.

### Study Notes
- Treat this file as machine-validated vector data, not hand-edit-friendly prose.
- For full understanding, cross-check adjacent chunks for matching positive cases (`VERIFY_SUCCESS`) and parser state transitions.
- Validate that each comment label (“too small”, “modified R”) maps to exactly one deliberate mutation in the corresponding `Output` signature bytes.

### Chunk 13: `chunk-be7d2c80cadf-00013-of-00078`

## Chunk Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt` (partial)

### Purpose
This chunk is a large data-vector segment for EVP PKEY SLH-DSA signature verification tests. It defines known-good and known-bad verify cases for post-quantum SLH-DSA parameter sets.

### Important Symbols / Configuration
- `FIPSversion = >=3.5.0`: gates these cases to FIPS-capable builds/version range.
- `PublicKeyRaw = <id>:<alg>:<hex>`: binds a named raw public key to an algorithm.
- `Verify-Message-Public = <alg>:<key_id>`: declares verification operation type and key reference.
- `Input = <hex>`: message bytes.
- `Output = <hex>`: signature bytes.
- `Ctrl = hextest-entropy:<hex>`: deterministic entropy/control input for harness behavior.
- `Ctrl = message-encoding:1`: message handling mode (hex/binary interpretation control).
- `Ctrl = hexcontext-string:<hex or empty>`: optional context string for SLH-DSA variants that support context.
- `Result = VERIFY_ERROR`: expected failure marker for negative tests.

### Observed Case Patterns in This Chunk
- Negative case: modified message, expected `VERIFY_ERROR`.
- Negative case: invalid signature (“too small”), expected `VERIFY_ERROR`.
- Positive case: valid signature/message pair, expected successful verify (commented expectation, no `Result = VERIFY_ERROR`).

Algorithms visible here include:
- `SLH-DSA-SHA2-256f`
- `SLH-DSA-SHAKE-128f`

### Dependencies
- OpenSSL EVP test recipe runner (`30-test_evp_data`) and EVP test-file parser.
- SLH-DSA provider/EVP implementation in OpenSSL.
- FIPS/provider capability checks (due to `FIPSversion` gating).

### Integration Role
This chunk is part of OpenSSL’s data-driven crypto regression suite, specifically validating SLH-DSA verify behavior across:
- algorithm families (`SHA2`/`SHAKE`),
- valid vs invalid signatures,
- message/context handling controls,
- boundary/error handling paths.

### Risks / Maintenance Concerns
- Extremely large inline hex blobs are hard to review and easy to corrupt.
- Parser strictness means small formatting mistakes can silently invalidate intent.
- Case boundary readability is low in partial/mid-file chunks, increasing audit difficulty.
- Large vectors can increase test runtime and memory pressure.

### Study Notes
- Focus on grammar of the test format first (`PublicKeyRaw`, `Verify-Message-Public`, `Input`, `Output`, `Ctrl`, `Result`).
- Treat comments as expected semantics and confirm they match explicit `Result` lines.
- For this file, prioritize semantic checks (algorithm/key binding, expected pass/fail) over manual hex inspection.

### Chunk 14: `chunk-be7d2c80cadf-00014-of-00078`

## CHUNK `evppkey_slh_dsa_sigver.txt` (bytes 3,407,872–3,670,016)

### Purpose
This chunk is a **negative-test vector block** for SLH-DSA signature verification (`SLH-DSA-SHAKE-128f`) in OpenSSL EVP data tests.  
It defines cases where verification must fail (`Result = VERIFY_ERROR`) after message/signature tampering or invalid signature sizing.

### Important symbols / configuration
- `FIPSversion = >=3.5.0`  
  - Gates these vectors to builds/version contexts where this algorithm path is expected.
- `Verify-Message-Public = SLH-DSA-SHAKE-128f:<key-id>`  
  - Selects verify operation and named raw public key.
- `PublicKeyRaw = <id>:SLH-DSA-SHAKE-128f:<hex>`  
  - Declares test public keys (`..._88` through `..._94` visible here).
- `Input = <hex>` / `Output = <hex>`  
  - Message/signature material (per EVP test format convention for verify-message tests).
- `Ctrl = hextest-entropy:...`, `Ctrl = hexcontext-string:...`, `Ctrl = message-encoding:1`  
  - Test controls for deterministic parsing/encoding/context handling.
- Comments label mutation class:
  - `# modified signature - SIGFORS`
  - `# modified message`
  - `# invalid signature - too large`
  - `# invalid signature - too small`
  - `# modified signature - SIGHT`

### Dependencies
- Parsed by OpenSSL’s EVP test harness used by `test/recipes/30-test_evp_data`.
- Depends on provider-side SLH-DSA verify implementation and EVP test directive parser behavior.

### Integration role
- Acts as regression coverage for **rejection paths**:
  - altered signature internals,
  - altered message,
  - boundary-length signature errors.
- Ensures verification does not accidentally accept malformed/tampered inputs for SHAKE-128f parameterization.

### Risks / maintenance concerns
- Extremely large hex payloads are fragile: single-byte edits can silently change case semantics.
- Readability is low; review/debugging failures is expensive.
- Version gating (`>=3.5.0`) can hide issues in other build/test matrices.
- This chunk starts/ends mid-file; first large hex block appears to continue prior data, so local interpretation can be incomplete without neighboring chunks.

### Study notes
- Visible sequence is mostly a repeated template: define key, annotate mutation type, set controls, expect `VERIFY_ERROR`.
- Key IDs increment (`88`→`94`), suggesting broad corpus coverage rather than single-edge-case focus.
- Useful as canonical examples for how OpenSSL encodes post-quantum verify negative vectors in EVP data format.

### Chunk 15: `chunk-be7d2c80cadf-00015-of-00078`

### CHUNK Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt` (bytes `3670016-3932160`)

**Purpose**
- This chunk is part of OpenSSL’s data-driven EVP signature verification tests for SLH-DSA (SHAKE variants), mainly exercising verify behavior with malformed and valid signatures.

**Important symbols / configuration**
- `PublicKeyRaw = <alias>:<algorithm>:<hex>` defines inline public keys used by later verify cases.
- `Verify-Message-Public = <alg>:<key-alias>` binds the verify operation to a named key.
- `Input = <hex>` is the message bytes; `Output = <hex>` is the signature bytes under test.
- `Ctrl = hextest-entropy:<hex>`, `Ctrl = message-encoding:1`, `Ctrl = hexcontext-string:<hex>` provide algorithm/test controls.
- `Result = VERIFY_ERROR` marks expected negative outcomes.
- `FIPSversion = >=3.5.0` gates these vectors to newer FIPS-capable builds.

**What this chunk specifically covers**
- Multiple **negative** SLH-DSA SHAKE-128f cases (`..._95` to `..._97`) with comments like:
  - `# modified signature - R`
  - `# invalid signature - too large`
- One explicit **positive** SHAKE-128f case (`..._98`): “valid signature and message - signature should verify successfully” (no `VERIFY_ERROR` line shown for that case).
- Transition into SHAKE-192f (`..._113`) with another negative case (`# modified signature - SIGHT`) expecting verify failure.
- The chunk starts/ends mid-record boundaries, so neighboring case context is incomplete.

**Dependencies / integration role**
- Consumed by OpenSSL’s EVP test recipe runner (`30-test_evp_data`) via its key/value vector parser.
- Validates provider-level SLH-DSA verify paths (including FIPS-gated behavior) without handwritten test code per case.

**Risks / maintenance concerns**
- Extremely long hex blobs are fragile: a single byte edit can silently invalidate intent.
- Partial-record chunking makes manual review error-prone.
- Mixed positive/negative vectors in one dense block increase risk of misreading expected outcomes.
- Version gating (`>=3.5.0`) can hide regressions on older CI environments by skipping cases.

**Study notes**
- Treat each block as: key material + operation selector + message/signature + controls + expected result.
- For debugging, isolate one case by alias (`SLH_DSA_SHAKE_*_<id>`) and replay with `pkeyutl`/EVP test harness settings matching `Ctrl` values.

### Chunk 16: `chunk-be7d2c80cadf-00016-of-00078`

### CHUNK Research Notes — `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt` (`chunk-be7d2c80cadf-00016-of-00078`)

**Purpose**
- This chunk is part of EVP data-driven signature verification tests for `SLH-DSA-SHAKE-192f`.
- It mixes negative and positive verification vectors, with explicit comments like `# invalid signature - too large` and `# valid signature and message - signature should verify successfully`.

**Important symbols / configuration**
- `Verify-Message-Public = SLH-DSA-SHAKE-192f:<key-id>` selects verify op + algorithm + key reference.
- `PublicKeyRaw = <key-id>:SLH-DSA-SHAKE-192f:<hex>` defines raw public keys (seen: `_114`, `_115`, `_116`).
- `Input = <hex>` and `Output = <hex>` carry large hex payloads for message/signature test material (verify-direction semantics inferred from recipe naming and key).
- `Result = VERIFY_ERROR` is present for invalid cases, indicating expected failure.
- `FIPSversion = >=3.5.0` gates these vectors to newer FIPS-capable builds.
- `Ctrl = hextest-entropy:...`, `Ctrl = message-encoding:1`, `Ctrl = hexcontext-string:...` configure deterministic/encoding/context behavior per case.

**Dependencies**
- OpenSSL EVP test harness/parser for recipe files (`30-test_evp_data` flow).
- Provider implementation supporting `SLH-DSA-SHAKE-192f` verify path.
- FIPS/provider version handling for `>=3.5.0` conditional execution.

**Integration role**
- Validates provider-level SLH-DSA verification behavior in regression/KAT-style coverage.
- Ensures oversized/invalid signatures are rejected (`VERIFY_ERROR`) and valid vectors are accepted.
- Uses per-case key IDs and control metadata to keep vectors reproducible and isolated.

**Risks / fragility**
- Extremely long hex blobs increase parser/line-handling brittleness and make manual review error-prone.
- Chunk starts/ends mid-stream, so case boundaries can be ambiguous without surrounding lines.
- `FIPSversion` gating can hide failures on older or differently configured environments.
- If `Ctrl` field semantics change, reproducibility and expected results may drift.

**Study notes**
- Verify in adjacent chunks whether successful cases omit `Result` (implicit success) or set explicit success status.
- Confirm exact meaning of `message-encoding:1` and `hexcontext-string` in SLH-DSA verify tests.
- Cross-check key ID lifecycle (`_114` onward) to ensure each `Verify-Message-Public` references a defined `PublicKeyRaw` in-scope.

### Chunk 17: `chunk-be7d2c80cadf-00017-of-00078`

## `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt` (chunk `be7d2c80cadf-00017`, bytes `4194304-4456448`)

### Purpose
This chunk is a large block of SLH-DSA (`SLH-DSA-SHAKE-192f`) signature-verification test vectors for OpenSSL’s EVP data-driven test framework. It mixes positive and negative verification scenarios, mainly around tampered signatures/messages and malformed signature lengths.

### Important symbols / configuration seen
- `PublicKeyRaw = <alias>:SLH-DSA-SHAKE-192f:<hex>`: defines raw public key fixtures.
- `Verify-Message-Public = SLH-DSA-SHAKE-192f:<alias>`: runs verify operation using a named public key.
- `Input = <hex>`, `Output = <hex>`: message/signature pair inputs for verify tests (field semantics are harness-defined; this file follows that contract).
- `Result = VERIFY_ERROR`: expected failure for negative vectors.
- `FIPSversion = >=3.5.0`: gates these cases to OpenSSL FIPS version range.
- `Ctrl = hextest-entropy:<hex>`, `Ctrl = message-encoding:1`, `Ctrl = hexcontext-string:<hex>`: per-case controls for deterministic test behavior, binary/hex handling, and context-string input.

### Observed test intent in this chunk
- `# modified signature - R` → expected verification failure (`VERIFY_ERROR`).
- `# valid signature and message - signature should verify successfully` → success path (no error result line shown).
- `# modified message` → expected `VERIFY_ERROR`.
- `# invalid signature - too small` → malformed-length rejection case (tail of case continues beyond this chunk boundary).

### Dependencies / integration role
- Consumed by OpenSSL EVP recipe infrastructure (`30-test_evp_data`) and parsed by the generic EVP test harness.
- Depends on provider-side SLH-DSA verify implementation and FIPS-capable execution path.
- Serves as regression coverage for strict verification behavior, not just happy-path correctness.

### Risks / maintenance concerns
- Extremely long hex payloads are brittle: easy to corrupt via whitespace/line-wrap edits.
- Chunk starts/ends mid-stream; case boundaries can be hard to validate manually.
- Version gating (`>=3.5.0`) can hide failures on older branches/build matrices.
- Negative-test correctness relies on exact parser semantics for `Input`/`Output` fields.

### Study notes
- Cross-check full-file boundaries around this chunk to ensure each case has complete directive sets (`PublicKeyRaw`, `Verify-Message-Public`, `Input`, `Output`, optional `Result`).
- Verify the final “too small signature” case has explicit failure expectation in the next chunk.
- If extending vectors, keep tamper type isolated per case (message vs signature vs size) to preserve diagnostic value.

### Chunk 18: `chunk-be7d2c80cadf-00018-of-00078`

## CHUNK — `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt` (partial)

- **Purpose:** Data-driven EVP_PKEY verification tests for SLH-DSA (SHAKE-192f), with this chunk focused on **negative verification cases** (`Result = VERIFY_ERROR`) using intentionally modified signatures.
- **What appears in this chunk:**
  - Very large hex blobs for `Input` and `Output` (test message/signature material).
  - `PublicKeyRaw` aliases like `SLH_DSA_SHAKE_192f_121/122/123`.
  - Verification operation lines: `Verify-Message-Public = SLH-DSA-SHAKE-192f:<key-id>`.
  - Control parameters:
    - `Ctrl = hextest-entropy:<hex>`
    - `Ctrl = message-encoding:1`
    - `Ctrl = hexcontext-string:<hex>`
  - `FIPSversion = >=3.5.0` gating.
  - Mutation labels in comments (e.g., `# modified signature - SIGFORS`, `# modified signature - R`), indicating which signature component was tampered.
- **Important symbols/configuration role:**
  - `FIPSversion` restricts these vectors to newer FIPS-capable builds.
  - `Ctrl` lines configure signing/verification context inputs (entropy/context/message encoding) and are part of reproducibility/coverage.
  - `Result = VERIFY_ERROR` is the expected oracle for rejection behavior.
- **Dependencies:**
  - OpenSSL `evp_test`-style parser/executor.
  - SLH-DSA implementation and parameter set support (`SLH-DSA-SHAKE-192f`) in loaded providers.
  - FIPS provider/version behavior for gated cases.
- **Integration role in test suite:**
  - Strengthens robustness checks by ensuring malformed/bit-flipped signatures are rejected across multiple keys and modified fields.
  - Contributes to recipe-level regression coverage under `30-test_evp_data`.
- **Risks / maintenance concerns:**
  - Extremely large inline vectors are hard to audit manually and easy to corrupt with whitespace/line-wrap mistakes.
  - Parser fragility: minor formatting errors can invalidate whole records.
  - Version gating can silently reduce exercised coverage on older or non-FIPS configs.
- **Study notes / follow-up:**
  - Confirm record boundaries and exact `Input`/`Output` semantics against other parts of the same file (positive cases likely nearby).
  - Build a mutation coverage map from comment tags (`SIGFORS`, `R`, etc.) to ensure all major SLH-DSA signature components are exercised.
  - Verify whether `message-encoding:1` and `hexcontext-string` are consistently paired across all negative vectors.

### Chunk 19: `chunk-be7d2c80cadf-00019-of-00078`

## CHUNK Notes — `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt` (partial)

**Purpose**
- This chunk is test-vector data for EVP PKEY SLH-DSA signature verification (`sigver`), not implementation code.
- The visible cases are negative-path checks expecting verification failure (`Result = VERIFY_ERROR`) for `SLH-DSA-SHAKE-192f`.

**Important symbols / configuration in this chunk**
- `FIPSversion = >=3.5.0` gates these vectors to OpenSSL versions where SLH-DSA support exists.
- `Verify-Message-Public = SLH-DSA-SHAKE-192f:<key-id>` binds algorithm + named public key record.
- `PublicKeyRaw = <key-id>:SLH-DSA-SHAKE-192f:<hex>` defines raw public keys used by each case.
- `Input = <hex>` and `Output = <hex>` carry large message/signature blobs for verification tests.
- `Ctrl = hextest-entropy:<hex>`, `Ctrl = message-encoding:1`, `Ctrl = hexcontext-string:<hex>` are harness controls affecting test interpretation.
- Comments mark mutation class, e.g.:
  - `# invalid signature - too small`
  - `# modified message`
  - `# modified signature - SIGHT`

**Dependencies**
- Parsed by OpenSSL EVP data-test harness in `test/recipes/30-test_evp_data`.
- Depends on SLH-DSA provider support and EVP verify-message path for `SLH-DSA-SHAKE-192f`.
- Depends on parser semantics for `Ctrl` fields and algorithm/key labels.

**Integration role**
- Supplies regression coverage for malformed/tampered SLH-DSA verify inputs in FIPS-gated runs.
- Confirms verifier rejects:
  - structurally invalid signatures,
  - message/signature tampering,
  - context/encoding-linked mismatches.

**Risks / fragility**
- Extremely large inline hex blobs are hard to review manually and easy to corrupt with minor edits.
- Label coupling is strict (`<key-id>` reuse across `PublicKeyRaw` and `Verify-Message-Public`); mismatch can invalidate cases.
- `Ctrl` fields are non-obvious; accidental removal/reordering can change semantics without obvious diff intent.
- This chunk starts/ends mid-stream, so a full-case boundary check against adjacent chunks is needed before editing.

**Study notes**
- Treat this as declarative test corpus; verify behavior through harness execution rather than visual inspection.
- For maintenance, focus on record structure consistency (labels, key IDs, result expectation, controls) more than hex content itself.
- Given repeated `VERIFY_ERROR` outcomes, this segment is primarily negative verification conformance coverage.

### Chunk 20: `chunk-be7d2c80cadf-00020-of-00078`

## Chunk Notes — `evppkey_slh_dsa_sigver.txt` (partial view)

### Purpose
This chunk is part of OpenSSL EVP-PKEY data-driven tests for **SLH-DSA SHAKE-256f signature verification**.  
It is focused on **negative verification cases** (expected failure), evidenced by repeated `Result = VERIFY_ERROR`.

### Important symbols / configuration seen
- `FIPSversion = >=3.5.0`  
  - Gates these vectors to FIPS-capable builds/version range.
- `Verify-Message-Public = SLH-DSA-SHAKE-256f:<key-id>`  
  - Operation under test: verify signature with a named public key.
- `PublicKeyRaw = <id>:SLH-DSA-SHAKE-256f:<hex>`  
  - Inline raw public keys bound to local IDs (`..._141`, `_142`, `_143`).
- `Input = <hex>` and `Output = <hex>`  
  - Large hex payloads used as message/signature inputs for verify test records.
- `Ctrl = message-encoding:1`  
  - Indicates hex/binary-style encoding handling in the test harness.
- `Ctrl = hexcontext-string:<hex>`  
  - Supplies explicit context string bytes for signature API parameters.
- `Ctrl = hextest-entropy:<hex>`  
  - Deterministic entropy control for reproducibility.
- Inline case labels:
  - `# invalid signature - too small`
  - `# modified message`
  - `# invalid signature - too large`

### Dependencies
- Parsed by OpenSSL’s EVP test-data framework used by recipe `30-test_evp_data`.
- Relies on SLH-DSA provider/EVP implementation supporting:
  - `SLH-DSA-SHAKE-256f`
  - context-string controls
  - deterministic test entropy controls
  - verify error reporting semantics (`VERIFY_ERROR`).

### Integration role
- Acts as regression coverage for signature-verification rejection logic:
  - malformed signature length bounds
  - message tampering mismatch
  - context-aware verification failure paths.
- Helps confirm FIPS-scoped behavior from version `3.5.0` onward.

### Risks / maintenance concerns
- Extremely long hex blobs are fragile (copy/paste, truncation, invisible corruption).
- Small formatting mistakes can silently invalidate intent or cause parse failures.
- Version gating can hide failures on older branches (test appears “skipped” rather than failing).
- Negative tests depend on exact parser and error-class behavior; implementation changes may require coordinated vector updates.

### Study notes
- This chunk is a **partial file view**; it shows a concentrated region of failing-vector records around key IDs `141–143`.
- To reason about full semantics, review the surrounding file grammar and corresponding EVP test parser behavior for `Verify-Message-Public` records and `Ctrl` directives.

### Chunk 21: `chunk-be7d2c80cadf-00021-of-00078`

## File: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt` (chunk `00021/00078`)

### Purpose
This chunk is a **data-driven EVP verification test block** for `SLH-DSA-SHAKE-256f`, focused on **negative verification cases** (expected failure).

### Important symbols / configuration
- `FIPSversion = >=3.5.0`: gates these vectors to FIPS-capable builds at/after 3.5.0.
- `Verify-Message-Public = SLH-DSA-SHAKE-256f:<key-id>`: invokes message verification using a referenced public key.
- `PublicKeyRaw = <key-id>:SLH-DSA-SHAKE-256f:<hex>`: declares raw public keys used by the verify steps.
- `Input` / `Output`: very large hex blobs used as test payload/signature material in verify operations.
- `Ctrl = hextest-entropy:...`, `Ctrl = message-encoding:1`, `Ctrl = hexcontext-string:...`: per-case controls affecting how inputs are interpreted.
- `Result = VERIFY_ERROR`: expected outcome for these cases.
- Case labels in comments:
  - `# modified signature - SIGHT`
  - `# invalid signature - too large`

### Dependencies
- OpenSSL EVP test harness parser/executor (`evp_test`-style recipe processing).
- SLH-DSA implementation in provider layer (likely FIPS/provider-backed path for this gate).
- Correct handling of raw key import and context-string/message-encoding controls.

### Integration role
This chunk acts as regression coverage for **signature rejection behavior**:
- rejects altered signatures,
- rejects structurally invalid/oversized signatures,
- validates behavior under explicit context-string and encoding controls.

### Risks / fragility
- Extremely large inline hex data is hard to review and easy to corrupt with minor edits.
- Formatting sensitivity (line breaks/field boundaries) can silently break parsing.
- Version gating (`>=3.5.0`) can hide failures in other build matrices.
- Large vectors may increase test runtime and failure triage cost.

### Study notes
- Confirm exact semantics of `Input` vs `Output` in `Verify-Message-Public` records in this recipe format.
- Trace how `hextest-entropy` is consumed for verify-only negative vectors.
- Map suffixes like `_144`, `_145` to vector IDs for easier debugging automation.

### Chunk 22: `chunk-be7d2c80cadf-00022-of-00078`

## Chunk Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt` (partial)

### Purpose
This chunk is a large set of **SLH-DSA signature verification test vectors** (specifically `SLH-DSA-SHAKE-256f`) for OpenSSL’s EVP data-driven test suite.  
It mixes **negative** (`Result = VERIFY_ERROR`) and **positive** (“valid signature and message”) verification cases.

### Important symbols / configuration in this chunk
- `FIPSversion = >=3.5.0`: gates these vectors to FIPS-capable builds/version range.
- `Verify-Message-Public = SLH-DSA-SHAKE-256f:<key-id>`: selects verify operation + key alias.
- `PublicKeyRaw = <alias>:SLH-DSA-SHAKE-256f:<hex>`: defines raw public keys.
- `Input = <hex>`: message bytes.
- `Output = <hex>`: signature bytes supplied for verification.
- `Result = VERIFY_ERROR`: expected failure for malformed/modified vectors.
- `Ctrl = hextest-entropy:<hex>`, `Ctrl = message-encoding:1`, `Ctrl = hexcontext-string:<hex-or-empty>`: per-test controls affecting deterministic test context/encoding.
- Comment markers indicate intent, e.g.:
  - `# valid signature and message - signature should verify successfully`
  - `# modified signature - SIGFORS` (explicit corruption case).

### Dependencies
- Depends on OpenSSL’s EVP test-vector parser/executor for recipe `30-test_evp_data`.
- Depends on SLH-DSA SHAKE-256f algorithm support being present (and FIPS gating allowing execution).

### Integration role
This data file contributes regression coverage for:
- correct verify acceptance of valid signature/message pairs,
- rejection of tampered signatures (e.g., SIGFORS-modified),
- handling of context-string and encoding controls in the verify path.

### Risks / fragility
- Very large hex blobs are error-prone to edit/review; single-byte mistakes can invalidate intent.
- Chunk begins/ends mid-stream, so some record boundaries are not fully visible here.
- Empty vs non-empty `hexcontext-string` cases can be subtle and easy to misinterpret.
- FIPS version gating can hide tests in some CI configurations, reducing effective coverage.

### Study notes
- Treat this file as a declarative mini-language: comments + `key=value` records.
- For debugging failures, first map `{PublicKeyRaw alias, Input, Output, Ctrl, expected Result}` as one unit.
- Negative cases here are as important as positive ones; they validate strict rejection behavior, not just happy-path verification.

### Chunk 23: `chunk-be7d2c80cadf-00023-of-00078`

### CHUNK Notes — `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt` (chunk-be7d2c80cadf-00023-of-00078)

**Purpose**
- This chunk is test-vector data for SLH-DSA signature verification in OpenSSL’s EVP data-driven tests.
- It includes very large hex-encoded message/signature/public-key material plus controls and expected verification outcomes.

**Important Symbols / Configuration Seen**
- `PublicKeyRaw = SLH_DSA_SHAKE_256f_149:SLH-DSA-SHAKE-256f:...`
- `PublicKeyRaw = SLH_DSA_SHAKE_256f_150:SLH-DSA-SHAKE-256f:...`
- `Verify-Message-Public = SLH-DSA-SHAKE-256f:<key-id>`
- `Ctrl = hextest-entropy:<hex>` (deterministic test entropy control)
- `Ctrl = message-encoding:1`
- `Ctrl = hexcontext-string:<hex>`
- `FIPSversion = >=3.5.0` (gates these vectors to newer FIPS-capable builds)
- Mutation markers:
  - `# modified message`
  - `# modified signature - SIGFORS`
- Expected failure marker: `Result = VERIFY_ERROR`

**Dependencies / Consumers (inferred from location/format)**
- OpenSSL EVP test harness parsing `evp_test` recipe files.
- SLH-DSA provider implementation (`SLH-DSA-SHAKE-256f`) and signature verify path.
- FIPS-capability/version checks for conditional execution.

**Integration Role**
- Provides regression coverage for SLH-DSA verification behavior, especially negative cases.
- Ensures altered message/signature inputs are rejected (`VERIFY_ERROR`) under controlled deterministic test conditions.
- Serves as corpus-level algorithm conformance data within `30-test_evp_data`.

**Risks / Fragility**
- Extremely large hex blobs are high-risk for accidental corruption (single-char edits can invalidate vectors).
- Field-order/format sensitivity: parser-driven tests can fail from structural mistakes, not crypto logic.
- `FIPSversion >=3.5.0` can silently skip coverage on older environments.
- Chunk boundary likely cuts across full test-case context, so local interpretation is partial.

**Study Notes**
- Treat this as structured records: controls + key + verify op + input/output + expected result.
- Track case IDs (`..._149`, `..._150`) and mutation comments to map baseline vs tampered vectors.
- Validate whether each negative test changes only one variable (message or signature) when reviewing full file.
- When editing, use tooling/checksums and avoid manual hex edits unless strictly necessary.

### Chunk 24: `chunk-be7d2c80cadf-00024-of-00078`

### Chunk Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt` (partial)

**Purpose**
- This chunk is negative verification test data for SLH-DSA (`SLH-DSA-SHAKE-256f`) in OpenSSL EVP test recipes.
- It encodes cases expected to fail signature verification (`Result = VERIFY_ERROR`).

**Important Symbols / Configuration**
- `FIPSversion = >=3.5.0`: gates these vectors to newer FIPS-capable builds.
- `Verify-Message-Public = SLH-DSA-SHAKE-256f:<key-id>`: selects algorithm and referenced public key entry.
- `PublicKeyRaw = <id>:SLH-DSA-SHAKE-256f:<hex>`: inline raw public keys for test linkage.
- `Input`, `Output`: hex payloads used by the EVP test harness for verify operations.
- `Ctrl = hextest-entropy`, `Ctrl = message-encoding:1`, `Ctrl = hexcontext-string`: per-case controls affecting deterministic/context-aware parsing and operation setup.
- Case comments indicate fault class, e.g. `# invalid signature - too small`, `# modified signature - SIGHT`, `# modified signature - R`.

**Dependencies**
- OpenSSL EVP test harness parser (recipe-format consumer).
- SLH-DSA implementation and provider wiring (default/FIPS provider paths).
- FIPS feature/version behavior (because of the explicit version gate).

**Integration Role**
- Acts as regression coverage for reject-path correctness: malformed/truncated/modified signatures must not verify.
- Helps ensure algorithm-specific checks (including structural fields like “R” or “SIGHT” mutations) are enforced under EVP verify flows.

**Risks / Maintenance Concerns**
- Very large hex vectors are hard to review and easy to corrupt by formatting/line edits.
- Semantics are implicit in data; a small accidental hex change can invalidate intent without obvious diff meaning.
- Version gating can silently skip coverage on older test environments.

**Study Notes**
- This chunk is data-heavy and appears to be in the middle of a long vector block; interpretation should be paired with neighboring chunks for full case boundaries.
- For deeper tracing, correlate these recipe entries with the EVP test parser and SLH-DSA verify path to map each mutation label to the exact rejection check.

### Chunk 25: `chunk-be7d2c80cadf-00025-of-00078`

## CHUNK Notes — `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt` (`chunk-be7d2c80cadf-00025-of-00078`)

### Purpose
- This chunk is a data-driven EVP test-vector segment for **SLH-DSA signature verification**.
- It mixes negative and positive verify cases, using very large hex vectors, to validate parser behavior and cryptographic verify outcomes.

### Important Symbols / Configuration Seen
- `PublicKeyRaw = <label>:<algorithm>:<hex>` defines reusable public keys.
- `Verify-Message-Public = <algorithm>:<key_label>` binds a verify operation to a specific key.
- `FIPSversion = >=3.5.0` gates cases to newer/FIPS-capable builds.
- `Input = ...` and `Output = ...` carry large test blobs (message/signature pairing in this EVP recipe format).
- `Result = VERIFY_ERROR` explicitly marks expected verify failure.
- `Ctrl = hextest-entropy:...` provides deterministic test entropy control data.
- `Ctrl = message-encoding:{0|1}` toggles message encoding mode for the test harness.
- `Ctrl = hexcontext-string:...` supplies context-string bytes for context-bound SLH-DSA cases.
- Inline comments identify intent, e.g. `# modified signature - R`, `# valid signature and message`, `# invalid signature - too large`.

### Dependencies and Integration Role
- Depends on OpenSSL EVP test infrastructure that parses recipe stanzas and dispatches `Verify-Message-Public`.
- Depends on SLH-DSA algorithm/provider support (including SHAKE-256f and SHA2-128f parameter sets visible here).
- Serves as regression coverage for both cryptographic correctness and edge-case input handling in `30-test_evp_data`.

### Behavior Coverage in This Chunk
- Negative verify cases with altered signature material expecting `VERIFY_ERROR`.
- A valid signature/message case intended to verify successfully.
- Start of an oversize-signature negative case (`Input = 93`, huge `Output`), indicating boundary/length validation coverage.
- Chunk begins/ends mid-stream, so some stanza context and trailing expected-result lines are outside this excerpt.

### Risks / Fragility
- Extremely large hex literals are brittle to accidental truncation, whitespace edits, or copy errors.
- Mid-file partial visibility makes Input/Output role assumptions easy to misread without full stanza boundaries.
- Version gating (`FIPSversion`) can hide regressions on older build matrices.
- Encoding/context controls are subtle; parser/control-name changes can silently invalidate vectors.

### Study Notes
- Treat this file as a structured mini-language, not plain data blobs.
- Verify each stanza as a unit: key declaration, operation line, controls, payloads, expected result.
- For future debugging, first isolate failures by case type: modified-signature failures vs. valid-path success vs. oversize-input rejection.

### Chunk 26: `chunk-be7d2c80cadf-00026-of-00078`

## Chunk Notes: `evppkey_slh_dsa_sigver.txt` (chunk-be7d2c80cadf-00026-of-00078)

**Purpose**
- This chunk is a negative-test region for SLH-DSA signature verification vectors in OpenSSL EVP data tests.
- It encodes cases where verification must fail (`Result = VERIFY_ERROR`) after tampering with message/signature data or using malformed signatures.

**Important Symbols / Configuration**
- `FIPSversion = >=3.5.0`: gates these vectors to newer FIPS-capable builds.
- `Verify-Message-Public = SLH-DSA-SHA2-128f:<key-id>`: operation under test is public-key message verification for `SLH-DSA-SHA2-128f`.
- `PublicKeyRaw = <id>:SLH-DSA-SHA2-128f:<hex>`: inline raw public keys, with IDs `..._171` through `..._176` visible here.
- `Ctrl = hextest-entropy:<hex>` and `Ctrl = message-encoding:0`: per-case controls for deterministic/vector parsing behavior.
- Commented mutation labels appear explicitly: `# modified message`, `# modified signature - R`, `# modified signature - SIGHT`, `# invalid signature - too small`.
- Very large `Input`/`Output` hex payloads carry the message/signature material for each case.

**Dependencies**
- OpenSSL EVP test data parser/runtime (recipe-driven test harness).
- SLH-DSA algorithm/provider support in OpenSSL (including FIPS-enabled path for gated cases).
- Hex decoding and control-directive handling in EVP test infrastructure.

**Integration Role**
- Feeds recipe `30-test_evp_data` to assert strict rejection behavior for altered or malformed SLH-DSA signatures.
- Complements positive vectors by proving tamper detection and size/format validation.

**Risks / Fragility**
- Extremely long hex blobs are brittle: easy to corrupt accidentally and hard to review manually.
- This chunk is partial; first/last records may be truncated at boundaries, so per-case completeness must be checked in full file context.
- Version gating (`>=3.5.0`) can hide failures on older CI targets by skipping these vectors.
- Comment text (`SIGHT`) may be a typo-like label; harmless functionally, but can confuse maintainers.

**Study Notes**
- Treat each comment marker as a mutation class and verify expected failure mapping.
- Cross-check these failing vectors against nearby known-good vectors to confirm only intended fields changed.
- Record byte lengths of `Input`/`Output` in each mutation class to validate “too small” and other structural-failure intents.
- Keep an index of `PublicKeyRaw` IDs to mutation type for traceability during debugging/regression triage.

### Chunk 27: `chunk-be7d2c80cadf-00027-of-00078`

### `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt` (chunk `...00027/00078`)

This chunk is a **partial slice of SLH-DSA verify vectors** for `SLH-DSA-SHA2-128f`, containing both positive and negative verification cases.

- **Purpose**
  - Feed deterministic EVP verify tests with large fixed hex vectors (message/signature/public key).
  - Validate both acceptance of known-good signatures and rejection of malformed/tampered signatures.

- **Important symbols / configuration**
  - `PublicKeyRaw = <label>:<paramset>:<hexpk>` defines a reusable raw public key fixture.
  - `Verify-Message-Public = <paramset>:<label>` binds verify operation to that key.
  - `Input = ...` and `Output = ...` are message/signature hex payloads used by the verify test.
  - `Ctrl = message-encoding:0` indicates raw-message mode (no pre-hash mode in this case).
  - `Ctrl = hextest-entropy:...` provides fixed entropy input used by the test harness path.
  - `FIPSversion = >=3.5.0` gates execution to newer FIPS-capable builds.
  - `Result = VERIFY_ERROR` marks expected-failure cases.
  - Inline reasons/comments in this chunk include:
    - valid signature (should pass),
    - modified signature (`SIGHT`, `SIGFORS`),
    - invalid signature size (too large / too small).

- **Dependencies**
  - Consumed by OpenSSL EVP data-test machinery (`30-test_evp_data` recipe / `evp_test` parser).
  - Depends on provider-side SLH-DSA verify implementation and control-string handling.

- **Integration role**
  - Regression coverage for:
    - core SLH-DSA verify correctness,
    - signature-structure tamper detection,
    - boundary checks on signature length,
    - stable behavior under raw-message encoding mode.

- **Risks / maintenance concerns**
  - Extremely large inline hex literals are fragile (copy/edit corruption risk, hard diffs/reviews).
  - Partial FIPS-version gating can hide regressions on older build matrices.
  - Dense repetitive blocks make accidental key/label mismatch easy during manual edits.

- **Study notes**
  - For debugging, track failures by test label suffixes (`..._177` to `..._182` in this slice).
  - Negative cases here are valuable for distinguishing parser/size failures vs cryptographic verify failures.
  - This chunk starts mid-stream (first visible data appears to be tail content from a prior block), so full-case context requires adjacent chunks.

Reference used for field semantics:  
- https://sources.debian.org/src/openssl/3.5.5-1/test/slhdsa_parse.py

### Chunk 28: `chunk-be7d2c80cadf-00028-of-00078`

## Chunk Notes — `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt` (chunk-be7d2c80cadf-00028-of-00078)

### Purpose
This chunk is SLH-DSA signature-verification test vector data for OpenSSL EVP_PKEY tests, focused on `SLH-DSA-SHA2-192f` and mainly negative verification behavior plus one positive control.

### Important symbols/configuration
- `FIPSversion = >=3.5.0` gates each case to newer FIPS-capable builds.
- `PublicKeyRaw = <alias>:SLH-DSA-SHA2-192f:<hex>` defines reusable raw public keys.
- `Verify-Message-Public = SLH-DSA-SHA2-192f:<alias>` binds the verify operation to a named key.
- `Input` and `Output` are massive hex blobs used as message/signature operands for the verify test entry.
- `Ctrl = hextest-entropy:<hex>` injects deterministic entropy into the hextest/provider environment.
- `Ctrl = message-encoding:0` fixes message encoding mode.
- `Result = VERIFY_ERROR` marks expected failure cases.

### What this chunk specifically covers
- A `# modified signature - R` case expects `VERIFY_ERROR`.
- A `# invalid signature - too large` case expects `VERIFY_ERROR`.
- A `# valid signature and message` case appears as the success baseline (no failure marker shown in this slice).
- A `# modified message` case begins with new vectors; expected outcome is likely in the next chunk boundary.

### Dependencies and integration role
- Consumed by OpenSSL’s EVP data-driven test harness (`30-test_evp_data` recipe pipeline).
- Depends on provider support for `SLH-DSA-SHA2-192f` raw public key import and verify path.
- Acts as regression coverage for malformed signature handling, size checks, and message/signature mismatch detection in FIPS-gated builds.

### Risks / maintenance concerns
- Extremely long hex vectors are brittle: a single nibble/line-format error can invalidate intent.
- Chunk boundary cuts off at least one case outcome, so local interpretation can be incomplete without adjacent chunks.
- Repeated near-identical stanza structure increases copy/paste drift risk (wrong alias, wrong key, wrong expected result).

### Study notes
- This file uses “known-good + targeted mutation” testing style: baseline valid vector, then mutated signature/message variants expecting failure.
- `PublicKeyRaw` aliasing is central; follow alias-to-operation mapping carefully when debugging failures.
- For future analysis, pair this chunk with neighboring chunks to confirm completion of the `# modified message` test and any additional expected `Result` lines.

### Chunk 29: `chunk-be7d2c80cadf-00029-of-00078`

### `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt` (chunk `be7d2c80...00029`)
**Purpose**
- This chunk is negative-test vector data for SLH-DSA signature verification (parameter set `SLH-DSA-SHA2-192f`), targeting failure paths (`VERIFY_ERROR`) in OpenSSL EVP/FIPS testing.

**Important symbols / configuration seen**
- `PublicKeyRaw = <alias>:SLH-DSA-SHA2-192f:<hex>`: defines named raw public keys.
- `FIPSversion = >=3.5.0`: gates these cases to newer FIPS-capable builds.
- `Verify-Message-Public = SLH-DSA-SHA2-192f:<alias>`: verification operation bound to key alias.
- `Input = <hex>`, `Output = <hex>`: message/signature payload fields used by the harness.
- `Ctrl = hextest-entropy:<hex>`: deterministic entropy/control input for test reproducibility.
- `Ctrl = message-encoding:0`: explicit encoding mode for message handling in this set.
- `Result = VERIFY_ERROR`: expected outcome for each shown case.
- Case labels in comments include:
  - `# invalid signature - too small`
  - `# modified signature - SIGHT`
  - `# modified message`

**Dependencies**
- Parsed and executed by OpenSSL EVP test infrastructure (`30-test_evp_data` recipe flow).
- Depends on SLH-DSA verification support and FIPS/provider behavior matching the vector format and controls.

**Integration role**
- Acts as data-driven regression coverage for rejection behavior:
  - undersized signature input,
  - tampered signature,
  - tampered message.
- Confirms verifier does not accept malformed/modified tuples for `SHA2-192f`.

**Risks / maintenance concerns**
- Extremely large inline hex blocks are fragile: easy to corrupt during edits/rebases.
- Case intent is comment-driven; accidental field swaps (`Input`/`Output`) would be hard to spot.
- FIPS version gating can reduce coverage on older CI environments.
- `SIGHT` tag meaning is not self-explained in-file, which can slow triage.

**Study notes**
- Treat one case as the block from a comment (or `PublicKeyRaw`) through its `Result`.
- In this chunk, all visible scenarios are expected failures; no success baseline is shown here.
- Useful follow-up: compare nearby chunks with different `message-encoding` values to understand encoding-mode impact.

### Chunk 30: `chunk-be7d2c80cadf-00030-of-00078`

### CHUNK Notes — `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt` (partial)

**Purpose**
- This chunk is part of OpenSSL EVP test-vector data for **SLH-DSA signature verification** (ACVP-derived, FIPS 205 context).
- The visible records are **negative verification cases**: mutated signatures are expected to fail with `Result = VERIFY_ERROR`.

**Important symbols / configuration in this chunk**
- `FIPSversion = >=3.5.0`
  - Gates these vectors to OpenSSL versions with SLH-DSA/FIPS support.
- `PublicKeyRaw = <id>:SLH-DSA-SHA2-192f:<hex>`
  - Declares raw public keys and symbolic IDs (`SLH_DSA_SHA2_192f_190`, `_191`, `_192`).
- `Verify-Message-Public = SLH-DSA-SHA2-192f:<key-id>`
  - Binds verify operation to algorithm and key alias.
- `Input = <hex>`
  - Message or message-representation payload for verify path.
- `Output = <hex>`
  - Signature bytes under test.
- `Ctrl = hextest-entropy:<hex>`
  - Extra control metadata for deterministic test harness behavior.
- `Ctrl = message-encoding:0`
  - Uses encoding mode `0` in this section.
- `# modified signature - SIGFORS` / `# modified signature - SIGHT`
  - Mutation category labels for corrupted signature components.
- `Result = VERIFY_ERROR`
  - Required expected outcome for all shown cases.

**Dependencies**
- OpenSSL test harness (`evp_test`) parser/executor for recipe data files.
- SLH-DSA implementation in OpenSSL EVP/PKEY verify path.
- FIPS-conditioned feature availability (`>=3.5.0`).

**Integration role**
- Serves as regression/robustness coverage for SLH-DSA verify-reject behavior.
- Confirms that structurally valid-looking but internally altered signatures (`SIGFORS`, `SIGHT`) are rejected.
- Contributes to FIPS-oriented algorithm validation by proving failure handling, not only success paths.

**Risks / pitfalls**
- Very large hex payloads make manual review brittle; accidental truncation/format drift can silently invalidate vectors.
- Semantics of `Input`/`Output` and mutation labels are harness-defined; misreading field meaning can produce wrong tooling or migration scripts.
- If parser rules for `Ctrl` fields change, these vectors may fail for harness reasons rather than crypto reasons.

**Study notes**
- Treat this file as **data-driven tests**, not executable logic: behavior is encoded by field grammar + expected result.
- In this chunk, `_190`, `_191`, `_192` are all `SLH-DSA-SHA2-192f` + `message-encoding:0` + `VERIFY_ERROR`, differing mainly by key/material and mutation tag.
- For deeper root-cause study, pair these vectors with:
  - `evp_test` format handling code,
  - SLH-DSA verify implementation,
  - documentation for mutation labels (`SIGFORS`, `SIGHT`) in ACVP/NIST context.

### Chunk 31: `chunk-be7d2c80cadf-00031-of-00078`

## Chunk Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt` (chunk `be7d2c80cadf-00031-of-00078`)

- **Purpose**
  - This chunk is part of OpenSSL EVP known-answer verification tests for **SLH-DSA (SHA2-192f)**.
  - It encodes large message/signature/public-key vectors and expected verification outcomes, primarily negative boundary/corruption cases plus at least one positive control case.

- **Important symbols / configuration observed**
  - `FIPSversion = >=3.5.0`: gates these cases to FIPS-capable builds/versions where SLH-DSA verification is expected.
  - `Verify-Message-Public = <alg>:<key-id>`: invokes EVP “verify message with public key” flow for the named algorithm/key.
  - `PublicKeyRaw = <id>:<alg>:<hex>`: registers raw public keys used by subsequent verify operations.
  - `Input = <hex>` and `Output = <hex>`: message bytes and signature bytes (very large, consistent with SLH-DSA signature sizes).
  - `Ctrl = hextest-entropy:<hex>` and `Ctrl = message-encoding:0`: test-harness controls; encoding is raw/hex mode.
  - `Result = VERIFY_ERROR`: explicit expected failure for invalid vectors.

- **Cases visible in this chunk**
  - “invalid signature - too large” expects `VERIFY_ERROR`.
  - “valid signature and message - signature should verify successfully” appears as the positive path (no explicit error result shown in this excerpt, so success is implied by default harness behavior).
  - “modified signature - R” expects `VERIFY_ERROR` (bit/field tamper detection).
  - “invalid signature - too small” starts in this chunk and is also a failure case.

- **Dependencies and integration role**
  - Depends on OpenSSL EVP test parser/runner and SLH-DSA provider implementation.
  - Feeds regression coverage for signature length checks, malformed signature rejection, tamper detection, and valid-path acceptance.
  - Contributes to FIPS/provider conformance checks in CI for post-quantum signature verification behavior.

- **Risks / maintenance concerns**
  - Extremely large inline vectors increase review difficulty and accidental-edit risk.
  - Mislabeling (e.g., comment says valid but vector/result mismatched) could silently weaken test trust.
  - If provider behavior or encoding semantics change, these hardcoded vectors can become brittle and produce noisy failures.

- **Study notes**
  - When auditing failures, first map each `PublicKeyRaw` id to its `Verify-Message-Public` references.
  - For this file format, treat explicit `Result = VERIFY_ERROR` as negative expectation; absence of `Result` in a verify block usually indicates expected success.
  - Focus on boundary logic (`too large`/`too small`) and corruption pattern cases (`modified signature - R`) to understand verifier strictness.

### Chunk 32: `chunk-be7d2c80cadf-00032-of-00078`

### CHUNK: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt` (partial)

**Purpose**
- This chunk is negative-test data for SLH-DSA signature verification in OpenSSL EVP test recipes.
- It encodes cases expected to fail (`Result = VERIFY_ERROR`), including:
  - `# modified signature - SIGHT`
  - `# invalid signature - too small`

**Important Symbols / Configuration**
- `FIPSversion = >=3.5.0`: gates these vectors to FIPS-capable builds/version range.
- `Verify-Message-Public = SLH-DSA-SHA2-256f:<key-id>`: declares verify operation and key alias.
- `PublicKeyRaw = <key-id>:SLH-DSA-SHA2-256f:<hex>`: binds alias to raw public key bytes.
- `Input = <hex>` and `Output = <hex>`: test payload fields used by the EVP data harness.
- `Ctrl = hextest-entropy:<hex>` and `Ctrl = message-encoding:0`: deterministic control metadata for test parsing/encoding behavior.
- `Result = VERIFY_ERROR`: expected outcome for each malformed/tampered signature scenario.

**Dependencies**
- Depends on OpenSSL’s EVP data-driven test parser/executor (`recipes/30-test_evp_data` flow).
- Depends on SLH-DSA algorithm support and provider wiring (notably FIPS-gated here).

**Integration Role**
- Acts as regression protection for signature-verification failure paths.
- Confirms verifier rejects altered/undersized signatures for `SLH-DSA-SHA2-256f` rather than accepting or misclassifying them.

**Risks / Fragility**
- Very large hex blobs are error-prone (copy/paste truncation, nibble corruption, line-wrap issues).
- Since this is a chunked partial view, record boundaries are easy to misread when editing.
- Version gating (`>=3.5.0`) can hide failures in environments not meeting the gate.

**Study Notes**
- Treat each block as a structured record: comment → gating/key binding → input/output → expected result.
- When debugging failures, first validate alias/key consistency (`PublicKeyRaw` key-id vs `Verify-Message-Public` key-id).
- For “too small” cases, distinguish parser-size rejection vs cryptographic verify rejection, since both can surface as verify errors in data-driven tests.

### Chunk 33: `chunk-be7d2c80cadf-00033-of-00078`

## CHUNK Notes — `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt` (partial)

### Purpose
This chunk is test-vector data for EVP public-key **signature verification** of `SLH-DSA-SHA2-256f` in OpenSSL’s `evp_test` framework.  
It focuses on negative-path checks (expected verify failure) and at least one positive-path verify case.

### Important symbols / configuration seen
- `PublicKeyRaw = <alias>:SLH-DSA-SHA2-256f:<hex>`  
  Defines raw public keys and named aliases like `SLH_DSA_SHA2_256f_199/200/201`.
- `Verify-Message-Public = SLH-DSA-SHA2-256f:<alias>`  
  Selects algorithm + key alias for verify operation.
- `Input = <hex>`  
  Message bytes to verify.
- `Output = <hex>`  
  Signature bytes.
- `Ctrl = hextest-entropy:<hex>`  
  Deterministic entropy control for test harness behavior.
- `Ctrl = message-encoding:0`  
  Explicit message encoding mode (raw/defined mode in harness).
- `FIPSversion = >=3.5.0`  
  Gates these vectors to FIPS-capable versions at/after 3.5.0.
- `Result = VERIFY_ERROR`  
  Explicit expected failure for invalid vectors.
- Inline comments mark intent:
  - `# invalid signature - too small`
  - `# valid signature and message - signature should verify successfully`
  - `# modified signature - SIGFORS`

### Dependencies
- OpenSSL EVP test parser/runner (`evp_test`) and the recipe invoking it.
- Provider-side SLH-DSA implementation (`SLH-DSA-SHA2-256f`) available under tested build/FIPS conditions.
- Correct parser handling of very large hex payloads.

### Integration role
This data chunk feeds regression/validation coverage for SLH-DSA verify behavior in the recipe suite:
- Reject malformed/truncated signatures.
- Reject tampered signatures (e.g., “SIGFORS” modification).
- Accept valid `(message, signature, public key)` pairs (positive case block present).

### Risks / maintenance concerns
- Extremely large contiguous hex blobs are fragile: one-character edits can silently invalidate vectors.
- Chunk boundaries can cut through vectors (as seen here), making manual review/error triage harder.
- Version gating (`FIPSversion >=3.5.0`) can mask coverage on older CI targets.
- Alias/key mismatch or copy/paste errors are easy in repetitive blocks.

### Study notes
- The file appears structured as repeated vector blocks with optional `Result` for negative cases.
- The same algorithm is exercised across multiple key aliases to vary fixtures while keeping operation type fixed.
- This chunk is a good reference for expected `evp_test` syntax for post-quantum signature verify vectors in OpenSSL.

### Chunk 34: `chunk-be7d2c80cadf-00034-of-00078`

### Chunk: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt` (partial)

**Purpose**
- This chunk is test-vector data for SLH-DSA signature verification in OpenSSL EVP tests.
- The shown cases are clearly **negative verification** scenarios (`Result = VERIFY_ERROR`) for tampered inputs.

**Important fields/symbols seen**
- `FIPSversion = >=3.5.0`: gates these vectors to FIPS-capable builds/version range.
- `Verify-Message-Public = SLH-DSA-SHA2-256f:<key-alias>`: selects verify operation + algorithm + named public key.
- `PublicKeyRaw = <alias>:SLH-DSA-SHA2-256f:<hex>`: inline raw public-key material tied to alias.
- `Input = <hex>` and `Output = <hex>`: very large payloads used by the EVP test harness for verify vectors (in this context, one is message and one is signature; mapping is harness-defined).
- `Ctrl = hextest-entropy:<hex>` and `Ctrl = message-encoding:0`: control directives to the test runner.
- Inline comments mark mutation intent:
  - `# modified message`
  - `# modified signature - R`

**Dependencies**
- OpenSSL EVP test framework/parser for `evp_test` recipe files.
- SLH-DSA implementation/provider support (specifically `SLH-DSA-SHA2-256f`).
- FIPS/provider version behavior due to `FIPSversion` constraint.

**Integration role**
- Acts as regression coverage ensuring verification fails when message/signature components are altered.
- Complements positive vectors elsewhere in the same file by hardening failure-path correctness.

**Risks / maintenance concerns**
- Extremely large hex blocks are brittle: copy/paste or truncation errors are easy to introduce.
- Semantics are hard to audit manually; mutation intent depends heavily on comments and expected `VERIFY_ERROR`.
- Version gating (`>=3.5.0`) can silently skip coverage on older test environments.

**Study notes**
- To fully interpret `Input`/`Output` semantics, cross-check the `evp_test` field mapping for `Verify-Message-Public`.
- For review, validate that each “modified” case has an unmodified counterpart elsewhere in the file.
- If debugging failures, first verify alias/key linkage (`PublicKeyRaw` alias matches `Verify-Message-Public`).

### Chunk 35: `chunk-be7d2c80cadf-00035-of-00078`

## `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt` (CHUNK `...00035-of-00078`)

- **Purpose**
  - This chunk is part of OpenSSL EVP KAT-style verification data for **SLH-DSA** signature verification.
  - It focuses on **negative verification cases** (`Result = VERIFY_ERROR`) where message/signature data is intentionally modified.

- **Important symbols/configuration seen**
  - `FIPSversion = >=3.5.0`: gates these vectors to FIPS-capable builds/version range.
  - `Verify-Message-Public = SLH-DSA-SHA2-256f:<key-id>`: selects algorithm + named key fixture.
  - `PublicKeyRaw = <key-id>:SLH-DSA-SHA2-256f:<hex>`: embeds raw public key material.
  - `Input = <hex>` and `Output = <hex>`: very large message/signature-related blobs used by the EVP test parser.
  - `Ctrl = hextest-entropy:<hex>` and `Ctrl = message-encoding:0`: harness controls for deterministic hex handling/encoding behavior.
  - Comment markers indicate mutation classes, e.g. `# modified message`, `# modified signature - R`, `# modified signature - SIGHT`.

- **Dependencies**
  - Depends on OpenSSL’s EVP test infrastructure (the `evp_test` parser/executor used by `30-test_evp_data` recipes).
  - Depends on provider support for `SLH-DSA-SHA2-256f` and corresponding EVP_PKEY verify path.
  - Version/FIPS gating implies dependency on runtime/provider configuration matching `FIPSversion`.

- **Integration role**
  - Serves as regression and conformance coverage for **rejecting tampered inputs** in post-quantum signature verification.
  - Helps ensure verify failures are consistent across provider/FIPS paths and key variants (`..._204`, `..._205`, `..._206` in this chunk).

- **Risks / maintenance concerns**
  - Extremely large inline hex vectors are hard to audit manually and easy to damage via whitespace/line-wrap edits.
  - Minor label typos/comments (for example `SIGHT`) can confuse intent during review.
  - Heavy dependence on parser exactness means formatting mistakes may produce misleading failures unrelated to crypto logic.

- **Study notes**
  - Treat this as **data-driven tests**, not algorithm code; value is in mutation intent + expected result.
  - For deeper analysis, map each mutation label to the exact field changed (message vs signature component) and confirm the harness interprets `Input`/`Output` as intended for SLH-DSA verify cases.

### Chunk 36: `chunk-be7d2c80cadf-00036-of-00078`

## `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt` (chunk `be7d2c80cadf-00036-of-00078`)

**Purpose**
- This chunk is test-vector data for SLH-DSA signature verification negative-path testing in OpenSSL EVP tests.
- It encodes cases expected to fail (`Result = VERIFY_ERROR`) rather than pass.

**Important symbols / configuration seen**
- `FIPSversion = >=3.5.0`: gates these vectors to FIPS-capable versions.
- `Verify-Message-Public = SLH-DSA-SHA2-256f:<key-id>`: selects algorithm and referenced public key.
- `PublicKeyRaw = <id>:SLH-DSA-SHA2-256f:<hex>`: defines raw public keys (`..._207`, `..._208`).
- `Ctrl = hextest-entropy:<hex>` and `Ctrl = message-encoding:0`: per-test controls for deterministic parsing/encoding behavior.
- Massive hex fields in `Input`/`Output` and unlabeled leading hex (chunk starts mid-record), consistent with large signature/message payloads.
- Explicit negative cases in comments:
  - `# modified signature - SIGFORS`
  - `# invalid signature - too large`

**Dependencies**
- OpenSSL EVP test harness/parser (the `evp_test` recipe format and control directives).
- SLH-DSA implementation/provider availability for `SLH-DSA-SHA2-256f`.
- FIPS gating behavior for version checks.

**Integration role**
- Feeds `30-test_evp_data` recipe execution for regression/security checks.
- Verifies verifier rejects malformed/modified signatures for SLH-DSA, including structure-specific corruption and size-invalid inputs.

**Risks / fragility**
- Very large opaque hex blobs are hard to audit manually and easy to corrupt with whitespace or truncation edits.
- Chunk boundary starts/ends mid-vector, so local review can miss stanza integrity.
- If parser semantics or algorithm naming change, vectors may fail for non-cryptographic reasons.
- FIPS gating may cause partial coverage in non-matching environments.

**Study notes**
- Treat records as stanza-based key/value blocks plus comments; validate full-record boundaries in adjacent chunks.
- Correlate `Ctrl` keys and `Verify-Message-Public` handling with EVP test parser implementation when debugging failures.
- For maintenance, prefer regenerating vectors via known tooling over hand-editing long hex fields.

### Chunk 37: `chunk-be7d2c80cadf-00037-of-00078`

### Chunk Notes — `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt` (chunk-be7d2c80cadf-00037-of-00078)

**Purpose**
- This chunk is part of OpenSSL’s data-driven `evp_test` vectors for SLH-DSA signature verification (`Verify-Message-Public`).
- It mixes negative and positive verification cases for `SLH-DSA-SHA2-256f`, including explicit malformed-signature checks.

**Important symbols / configuration in this chunk**
- `FIPSversion = >=3.5.0`: gates these tests to FIPS-capable versions/configs.
- `PublicKeyRaw = <name>:<alg>:<hex>`: defines public keys used by later verify operations.
- `Verify-Message-Public = <alg>:<keyname>`: selects verify op + key alias.
- `Input = <hex>` and `Output = <hex>`: message/signature payloads (very large in this area).
- `Ctrl = hextest-entropy:<hex>`: per-test control input for deterministic harness behavior.
- `Ctrl = message-encoding:0`: verify control for message interpretation mode.
- `Result = VERIFY_ERROR`: expected failure marker for negative vectors.

**What this specific chunk shows**
- Tail of a prior verify block ending in `Result = VERIFY_ERROR`.
- Case around `SLH_DSA_SHA2_256f_209` labeled **“invalid signature - too large”**, expecting `VERIFY_ERROR`.
- Next case `SLH_DSA_SHA2_256f_210` labeled **“valid signature and message - signature should verify successfully”** (positive path begins here).

**Dependencies**
- Parsed and executed by OpenSSL `evp_test` framework (`test/evp_test.c`).
- Uses SLH-DSA provider implementation (algorithm string `SLH-DSA-SHA2-256f`).
- Field style matches generator scripts used for PQ signature datasets (`test/slhdsa_parse.py` family).

**Integration role**
- Regression coverage for SLH-DSA verify behavior under FIPS gating.
- Validates both strict rejection rules (oversized signature) and normal acceptance for same parameter set family.

**Risks / maintenance concerns**
- Extremely large hex blobs are brittle: easy to corrupt by truncation/whitespace edits.
- Partial chunks can hide expected-success terminators; context must be checked before editing.
- Conditional `FIPSversion` means failures may be environment/config dependent, not purely algorithmic.

**Study notes**
- Compare `_209` (negative) vs `_210` (positive) to understand boundary conditions.
- If debugging failures, inspect `Verify-Message-Public` handling and `Ctrl` parsing in `evp_test.c`.
- Treat this file as generated-like test data: prefer scripted regeneration over manual byte edits.

### Chunk 38: `chunk-be7d2c80cadf-00038-of-00078`

### CHUNK: `evppkey_slh_dsa_sigver.txt` (partial view)

**Purpose**
- This chunk is part of OpenSSL EVP data-driven tests for **SLH-DSA signature verification** (`SLH-DSA-SHAKE-128f`).
- It encodes long-form positive and negative verify vectors: valid signatures that must pass, and malformed/tampered signatures that must fail.

**Important symbols / configuration**
- `PublicKeyRaw = <alias>:SLH-DSA-SHAKE-128f:<hex>`  
  Defines raw public keys with local aliases (`..._211`, `..._212`, etc.).
- `Verify-Message-Public = SLH-DSA-SHAKE-128f:<alias>`  
  Binds a verify test to algorithm + previously defined public key.
- `Input = <hex>`  
  Message bytes (hex-encoded).
- `Output = <hex>`  
  Signature bytes supplied to verification.
- `Result = VERIFY_ERROR`  
  Explicit expected failure for negative cases.
- `FIPSversion = >=3.5.0`  
  Gating: these tests run only when FIPS provider/version supports this algorithm.
- `Ctrl = hextest-entropy:<hex>` and `Ctrl = message-encoding:0`  
  Per-test control directives; `message-encoding` is explicitly fixed to raw/hex mode.

**What this chunk specifically covers**
- Multiple sequential verify cases for `SLH-DSA-SHAKE-128f`.
- At least one success case (no `Result` failure marker).
- Several failure classes:
  - `# invalid signature - too small`
  - `# invalid signature - too large`
  - `# modified signature - ...` (tamper test)
- Very large vector payloads (messages/signatures/public keys) stressing parser and implementation limits.

**Dependencies and integration role**
- Consumed by OpenSSL EVP test harness (recipe-driven `evp_test` path under `test/recipes/30-test_evp_data`).
- Exercises provider-backed signature verify implementation (default/FIPS paths) through generic EVP APIs, not low-level algorithm-specific test code.
- Acts as regression and conformance coverage for PQ signature verification behavior and error handling.

**Risks / maintenance concerns**
- Extremely large hex blobs are hard to review and easy to corrupt during edits.
- Field semantics (`Input` vs `Output`) are easy to misread without EVP test format context.
- Version-gated behavior (`FIPSversion`) can hide failures in non-matching environments.
- Chunk-only view limits confidence about surrounding setup/teardown assumptions.

**Study notes**
- Treat this as a **table-driven verify corpus**: key alias setup followed by many verify scenarios.
- Negative tests validate boundary checks and signature integrity checks, not just “wrong key/message.”
- The dataset is valuable for PQC robustness testing because it mixes nominal vectors with structural failures under the same algorithm profile.

### Chunk 39: `chunk-be7d2c80cadf-00039-of-00078`

### CHUNK Notes — `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt` (partial)

**Purpose**
- This chunk is a negative-test vector block for SLH-DSA signature verification (`SLH-DSA-SHAKE-128f`) in EVP recipe format.
- The visible cases are intentionally invalid and expect `Result = VERIFY_ERROR`.

**Important symbols / configuration**
- `FIPSversion = >=3.5.0`: gates these vectors to newer FIPS-capable runs.
- `PublicKeyRaw = <id>:SLH-DSA-SHAKE-128f:<hex>`: defines raw public keys by alias.
- `Verify-Message-Public = SLH-DSA-SHAKE-128f:<alias>`: selects verify operation + key.
- `Input = <hex>` and `Output = <hex>`: message/signature payload fields used by the test harness.
- `Ctrl = hextest-entropy:<hex>` and `Ctrl = message-encoding:0`: per-test controls (deterministic entropy/input encoding mode).
- Inline comments classify failure mode:
  - `# modified message`
  - `# modified signature - R`
  - `# invalid signature - too large`
  - `# modified signature - SIGFORS`

**Dependencies**
- OpenSSL EVP test recipe parser/executor (`30-test_evp_data` flow).
- SLH-DSA implementation/provider path (including FIPS behavior).
- Support for control directives like `hextest-entropy` and `message-encoding`.

**Integration role**
- Ensures verification rejects malformed/tampered inputs for SLH-DSA-SHAKE-128f.
- Acts as regression coverage for strict signature-format checks and mutation resistance.

**Risks**
- Extremely large hex blobs are hard to review and easy to corrupt during edits.
- Version gating can silently skip coverage on older test environments.
- Opaque vectors make root-cause debugging harder when one case starts failing unexpectedly.

**Study notes**
- Treat each `PublicKeyRaw` + `Verify-Message-Public` block as one isolated test case.
- The repeated expected `VERIFY_ERROR` indicates this segment is focused on reject-path correctness, not success-path verification.

### Chunk 40: `chunk-be7d2c80cadf-00040-of-00078`

## Chunk Notes: `evppkey_slh_dsa_sigver.txt` (chunk-be7d2c80cadf-00040-of-00078)

**Purpose**
- This chunk is test-vector data for OpenSSL `evp_test` signature verification of SLH-DSA (SPHINCS+-family) keys/signatures.
- It is focused on **negative verification cases** (`Result = VERIFY_ERROR`) plus at least one **positive case** (“valid signature and message - signature should verify successfully”).

**Important Symbols / Configuration**
- `Verify-Message-Public = <alg>:<key-id>` selects verify operation + key alias.
- `PublicKeyRaw = <key-id>:<alg>:<hex>` defines raw public keys used by later verify blocks.
- `Input = <hex>` is message input for verification.
- `Output = <hex>` is signature bytes presented for verification.
- `Result = VERIFY_ERROR` marks expected failure cases.
- `FIPSversion = >=3.5.0` gates these vectors to builds with required FIPS/provider support.
- `Ctrl = message-encoding:0` indicates raw/binary message encoding mode.
- `Ctrl = hextest-entropy:<hex>` appears repeatedly to force deterministic entropy state in the test harness.

**Observed Case Types in This Chunk**
- “modified signature - SIGHT”
- “modified signature - R”
- “invalid signature - too small”
- “valid signature and message - signature should verify successfully” (followed by further vectors)

**Dependencies**
- OpenSSL EVP test harness parser (`evp_test`) and the `30-test_evp_data` recipe runner.
- SLH-DSA implementations in loaded providers (default/FIPS, depending on build config).
- Version/FIPS feature gates for `SLH-DSA-SHAKE-128f` and `SLH-DSA-SHAKE-192f`.

**Integration Role**
- Acts as declarative regression coverage for signature verification behavior across SLH-DSA parameter sets.
- Ensures malformed/tampered signatures are rejected consistently, and known-good vectors verify.

**Risks / Fragility**
- Extremely large inline hex blobs are hard to review and easy to corrupt with small edits.
- Parser format is strict; small label/spacing mistakes can invalidate whole test blocks.
- Failure checks are coarse (`VERIFY_ERROR`), so specific error-path regressions may go unnoticed.
- This is a partial chunk; at least one test block appears cut by chunk boundary, so local interpretation can miss surrounding setup/teardown context.

**Study Notes**
- To trace execution, correlate this data format with `evp_test` field handlers (`PublicKeyRaw`, `Verify-Message-Public`, `Ctrl`, `Result`).
- Useful audit target: how `hextest-entropy` affects SLH-DSA verify paths (if at all) versus only harness determinism.
- For future maintenance, consider scripted vector generation/validation to reduce manual hex handling errors.

### Chunk 41: `chunk-be7d2c80cadf-00041-of-00078`

## Chunk Notes: `evppkey_slh_dsa_sigver.txt` (partial view)

### Purpose
This chunk is negative verification test data for **SLH-DSA-SHAKE-192f** in OpenSSL EVP data tests.  
It encodes cases where signature verification is expected to fail (`Result = VERIFY_ERROR`).

### Important symbols/configuration
- `FIPSversion = >=3.5.0`: gates these vectors to FIPS/provider versions that include this algorithm support.
- `Verify-Message-Public = SLH-DSA-SHAKE-192f:<key-id>`: selects verify operation + key reference.
- `PublicKeyRaw = <id>:SLH-DSA-SHAKE-192f:<hex>`: inline raw public key material.
- `Input = <hex>`: message bytes (hex-encoded).
- `Output = <hex>`: signature bytes (hex-encoded) used for verify.
- `Ctrl = hextest-entropy:<hex>`: deterministic entropy control for harness behavior/reproducibility.
- `Ctrl = message-encoding:0`: explicit message encoding mode.
- `Result = VERIFY_ERROR`: expected outcome for these malformed/tampered cases.

### Observed cases in this chunk
- `# modified message` with key `SLH_DSA_SHAKE_192f_228` → verify must fail.
- `# invalid signature - too large` with key `..._229` → verify must fail.
- `# modified signature - R` with key `..._230` → verify must fail.

### Dependencies / integration role
- Consumed by OpenSSL EVP test harness (recipe `30-test_evp_data`).
- Exercises provider-side SLH-DSA verify path, especially reject-path correctness.
- Helps ensure strict signature validation (size/structure/content checks), not only happy-path acceptance.

### Risks / gotchas
- This is a **mid-file chunk**: it starts with raw hex continuation, so stanza boundaries before this excerpt are missing.
- Very large vectors increase parsing/runtime cost and can make failures hard to localize.
- If `FIPSversion` gating or algorithm naming drifts, tests may silently skip instead of failing.
- Mutation labels (`modified message`, `modified signature - R`) should stay aligned with actual mutated field; mismatches reduce diagnostic value.

### Study notes
- Treat each stanza as: key setup + controls + `Input/Output` + expected `Result`.
- When debugging failures, first confirm parser alignment (hex length, stanza separation, key-id references).
- For deeper understanding, compare these negative stanzas against adjacent valid-signature stanzas in the same file.

### Chunk 42: `chunk-be7d2c80cadf-00042-of-00078`

### Chunk Notes: `evppkey_slh_dsa_sigver.txt` (partial view)
File: [sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt)

- **Purpose:** This segment is test-vector data for EVP public-key signature verification of **SLH-DSA-SHAKE-192f** (stateless hash-based signatures), mixing negative and positive verification cases.
- **What appears in this chunk:**  
  - End of one large vector (starts mid-hex due to chunk boundary).  
  - A case labeled `# invalid signature - too large` with `Result = VERIFY_ERROR`.  
  - A case labeled `# valid signature and message - signature should verify successfully`.  
  - Start of `# modified signature - SIGHT` case (expected behavior likely failure, but outcome line is outside this chunk).
- **Important symbols/config fields:**  
  - `FIPSversion = >=3.5.0` gates these vectors to FIPS-capable versions/providers.  
  - `Verify-Message-Public = SLH-DSA-SHAKE-192f:<key-id>` selects verify operation using a named raw public key.  
  - `PublicKeyRaw = <id>:SLH-DSA-SHAKE-192f:<hex>` defines key material for each case.  
  - `Input = <hex>` is message input.  
  - `Output = <hex>` is signature bytes under test.  
  - `Ctrl = hextest-entropy:<hex>` and `Ctrl = message-encoding:0` are per-test controls for deterministic handling/parsing.  
  - `Result = VERIFY_ERROR` marks expected failure for negative vectors.
- **Dependencies:**  
  - OpenSSL EVP data-driven test harness (`30-test_evp_data` recipe format).  
  - SLH-DSA algorithm implementation/provider availability.  
  - FIPS/provider version behavior aligned with `>=3.5.0`.
- **Integration role:**  
  - Provides regression coverage for verifier correctness on boundary/invalid signatures and known-good signatures.  
  - Ensures parser + EVP verify path handles very large hex payloads and algorithm-specific encodings reliably.
- **Risks / maintenance concerns:**  
  - Extremely large inline hex blobs are brittle; single-byte corruption can silently change test intent.  
  - Chunk starts/ends mid-record, so human review without full-file context can misread case boundaries.  
  - Version gating may reduce exercised coverage in environments not matching FIPS criteria.
- **Study notes:**  
  - Treat each block as a declarative test record keyed by comment headers and `PublicKeyRaw` IDs.  
  - Verify expected outcomes by matching comment intent with explicit `Result` lines; some outcomes may be in adjacent chunks.  
  - If auditing failures, first confirm key ID linkage (`Verify-Message-Public` ↔ `PublicKeyRaw`) and that `Output` length/format matches SLH-DSA parameter set.

### Chunk 43: `chunk-be7d2c80cadf-00043-of-00078`

## CHUNK Notes — `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt` (`chunk-be7d2c80cadf-00043-of-00078`)

- **Scope caveat:** This chunk is a partial slice of one large test-vector file; it starts/ends inside long hex blobs, so some case boundaries are incomplete.

### Purpose
- Encodes **negative verification vectors** for SLH-DSA (`SLH-DSA-SHAKE-192f`) in OpenSSL EVP data-driven tests.
- Confirms verifier behavior for malformed/tampered inputs by expecting `Result = VERIFY_ERROR`.

### Important symbols / configuration
- `PublicKeyRaw = <alias>:SLH-DSA-SHAKE-192f:<hex>` defines raw public keys used by later verify operations.
- `Verify-Message-Public = SLH-DSA-SHAKE-192f:<key_alias>` selects algorithm + key for verification.
- `Input = ...` and `Output = ...` carry message/signature payloads (hex-encoded).
- `Result = VERIFY_ERROR` is the expected outcome for these invalid cases.
- `FIPSversion = >=3.5.0` gates these vectors to FIPS-capable builds/version range.
- `Ctrl = hextest-entropy:<hex>` and `Ctrl = message-encoding:0` set test harness controls (deterministic entropy + raw/binary message encoding mode).

### Cases visible in this chunk
- `# invalid signature - too small`
- `# modified message`
- `# modified signature - SIGFORS`

### Dependencies
- OpenSSL EVP test harness parser/executor for recipe files.
- SLH-DSA implementation and parameter set `SHAKE-192f`.
- FIPS-provider/version gating logic for conditional execution.

### Integration role
- Part of `30-test_evp_data` regression coverage: catches acceptance of malformed signatures or altered messages.
- Provides high-volume fixed vectors to ensure deterministic, reproducible failure expectations across builds.

### Risks / maintenance concerns
- Extremely large inline hex blobs are hard to review and prone to accidental truncation/edit corruption.
- Partial chunk boundaries make manual auditing of record completeness difficult.
- Alias-driven linkage (`PublicKeyRaw` + `Verify-Message-Public`) can fail silently if names drift during edits.

### Study notes
- Treat this file as a **structured vector script** rather than readable code; parser grammar understanding is key.
- For future maintenance, validate edits with strict hex-length/format checks and case-boundary sanity checks before running EVP tests.

### Chunk 44: `chunk-be7d2c80cadf-00044-of-00078`

### Chunk Notes — `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt` (`chunk-be7d2c80cadf-00044-of-00078`)

**Purpose**
- This chunk is a data-only slice of EVP signature-verification vectors for **SLH-DSA** in OpenSSL’s recipe-driven test suite.
- It primarily exercises **negative verification** (expected `VERIFY_ERROR`) for tampered signatures, plus the start of a **positive** “should verify successfully” case.

**Important symbols / configuration**
- `FIPSversion = >=3.5.0`: gates vectors to FIPS-capable builds/providers at or above 3.5.0.
- `Verify-Message-Public = <alg>:<key-id>`: selects algorithm/key pair for verify operation.
- `PublicKeyRaw = <id>:<alg>:<hex>`: in-file raw public key material, keyed by ID.
- `Input = <hex>` and `Output = <hex>`: message/signature payloads (exact interpretation depends on EVP test parser conventions for this recipe).
- `Ctrl = hextest-entropy:<hex>` and `Ctrl = message-encoding:0`: per-test control directives; `message-encoding:0` indicates raw hex-form message handling.
- `Result = VERIFY_ERROR`: explicit expected failure for malformed-signature vectors.
- Inline annotations like `# modified signature - SIGFORS` and `# modified signature - R` document the corruption class being tested.

**Dependencies**
- OpenSSL EVP data-test framework (the recipe parser/runner for `30-test_evp_data` files).
- SLH-DSA implementation and named parameter sets (`SLH-DSA-SHAKE-192f`, `SLH-DSA-SHAKE-256f`).
- FIPS provider/version behavior due to the `FIPSversion` guard.

**Integration role**
- Acts as regression/KAT-style coverage for SLH-DSA verify paths:
  - Rejects signatures with targeted field tampering.
  - Confirms normal accept path for valid vectors (the positive case begins in this chunk).

**Risks**
- Extremely large hex blobs are error-prone to edit/review and can hide accidental truncation/copy mistakes.
- Case readability is low; semantic intent relies on comments and field ordering.
- If parser assumptions (`Input`/`Output` meaning, control semantics) change, vectors may mis-test silently.

**Study notes**
- Track each block by this sequence: `PublicKeyRaw` → `Verify-Message-Public` → `Input`/`Output` → `Ctrl` → `Result`.
- For debugging failures, start with `message-encoding`, then key ID/algorithm match, then expected `Result`.
- The two explicit tamper classes shown here are useful anchors when mapping to SLH-DSA internal verification stages.

### Chunk 45: `chunk-be7d2c80cadf-00045-of-00078`

## File: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt` (chunk `be7d2c80cadf-00045-of-00078`)

### Purpose
This chunk is part of OpenSSL EVP test-vector data for **SLH-DSA SHAKE-256f** signature verification.  
It focuses on **negative verification cases** (`Result = VERIFY_ERROR`) using intentionally modified inputs (message/signature corruption).

### Important symbols and configuration
- `FIPSversion = >=3.5.0`
  - Gates these cases to FIPS-capable builds/version paths.
- `Verify-Message-Public = SLH-DSA-SHAKE-256f:<key-id>`
  - Declares verify operation with a named public key reference.
- `PublicKeyRaw = <key-id>:SLH-DSA-SHAKE-256f:<hex>`
  - Defines raw public keys (`..._240`, `..._241`, `..._242` in this chunk).
- `Input = <hex>`
  - Message bytes (very large payloads).
- `Output = <hex>`
  - Signature bytes.
- `Result = VERIFY_ERROR`
  - Expected failure outcome for tampered cases.
- `Ctrl = hextest-entropy:<hex>`, `Ctrl = message-encoding:0`
  - Test-harness controls for deterministic parsing/encoding behavior.
- Inline comments mark intent:
  - `# modified message`
  - `# modified signature - SIGFORS`

### Dependencies
- OpenSSL EVP test framework/parser (the `evp_test`-style recipe loader).
- Provider support for `SLH-DSA-SHAKE-256f` verify.
- FIPS/provider version gating logic honoring `FIPSversion >=3.5.0`.

### Integration role
- Serves as regression/robustness coverage in `30-test_evp_data` for PQ signature verify paths.
- Ensures verifier rejects:
  - altered message with otherwise paired key/signature context;
  - altered signature components (notably SIGFORS-related tampering).
- Helps catch permissive-acceptance bugs in SLH-DSA verify implementation.

### Risks / maintenance concerns
- Extremely large hex blobs make review and diff auditing difficult.
- Chunk begins/ends mid-stream, so record-boundary mistakes are easy during edits.
- Mis-parsing of `Input`/`Output` semantics or encoding controls could silently invalidate test intent.
- FIPS version gates can drift from actual provider behavior over releases.

### Study notes
- Treat this as a **data-driven conformance block**, not algorithm logic.
- For deeper validation, map each failing case to a specific corruption type and verify only expected failures trigger.
- Confirm parser expectations for `Verify-Message-Public` ordering and field meaning before modifying vectors.

### Chunk 46: `chunk-be7d2c80cadf-00046-of-00078`

### `evppkey_slh_dsa_sigver.txt` (chunk `be7d2c80cadf-00046`)
**Purpose**
- This chunk is raw EVP test-vector data for **SLH-DSA SHAKE-256f signature verification** in OpenSSL’s `30-test_evp_data` suite.
- It encodes long hex `Input`/`Output` pairs plus expected verdicts (`Result = VERIFY_ERROR`), including negative tests and at least one positive test setup.

**Important symbols / configuration seen**
- `PublicKeyRaw = <id>:SLH-DSA-SHAKE-256f:<hex>` defines named raw public keys (e.g., `SLH_DSA_SHAKE_256f_243`, `_244`).
- `Verify-Message-Public = SLH-DSA-SHAKE-256f:<key-id>` selects verify operation + key alias.
- `FIPSversion = >=3.5.0` gates execution to FIPS builds at/after 3.5.0.
- `Ctrl = hextest-entropy:<hex>` and `Ctrl = message-encoding:0` control deterministic parsing/encoding behavior in the EVP test harness.
- `Result = VERIFY_ERROR` marks expected failure for malformed/invalid signatures.
- Inline comments classify intent (e.g., `# invalid signature - too small`).

**Dependencies**
- OpenSSL EVP test parser and recipe runner (`test/recipes/30-test_evp*` flow).
- Provider support for `SLH-DSA-SHAKE-256f` and FIPS-version conditional handling.
- Correct hex decoding/path through EVP_PKEY verify logic for SLH-DSA.

**Integration role**
- Feeds regression coverage for SLH-DSA verify paths: rejects malformed/undersized signatures and validates known-good vectors.
- Helps ensure provider + FIPS behavior stays stable across releases.

**Risks / fragility**
- Extremely large hex blobs are error-prone (copy/paste truncation, single-nybble corruption).
- Chunk boundary cuts semantic units; final “valid signature” case appears to start here but likely completes in another chunk.
- Readability is low; debugging failures requires tooling rather than manual inspection.

**Study notes**
- Treat this as a declarative mini-language: operation line, key binding, message/signature blobs, expected result.
- For review, focus on directive consistency (`Verify-Message-Public`, `PublicKeyRaw`, `Result`) and vector completeness rather than blob contents.
- Useful sanity check pattern: each negative case should end with explicit `VERIFY_ERROR`; positive cases should have an explicit success result (possibly outside this chunk).

### Chunk 47: `chunk-be7d2c80cadf-00047-of-00078`

### Chunk Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt` (chunk-be7d2c80cadf-00047-of-00078)

**Purpose**
- This chunk is part of an EVP data-driven signature-verification test vector file for `SLH-DSA-SHAKE-256f`.
- It focuses on **negative verification cases** (`Result = VERIFY_ERROR`) using deliberately modified signatures (comments: `# modified signature - SIGHT`, `# modified signature - R`).

**Important symbols / configuration seen in this chunk**
- `PublicKeyRaw = <alias>:SLH-DSA-SHAKE-256f:<hex...>`
  - Defines named raw public keys (e.g., `SLH_DSA_SHAKE_256f_245`, `_246`, `_247`).
- `FIPSversion = >=3.5.0`
  - Gates these vectors to FIPS-capable builds/version scope.
- `Verify-Message-Public = SLH-DSA-SHAKE-256f:<alias>`
  - Declares verify operation and key reference.
- `Input = <hex...>` / `Output = <hex...>`
  - Payload fields used by the EVP vector parser for verify test material.
- `Ctrl = hextest-entropy:<hex...>` and `Ctrl = message-encoding:0`
  - Per-test controls; `message-encoding:0` indicates raw/explicit message encoding mode.
- `Result = VERIFY_ERROR`
  - Expected outcome for tampered-signature vectors.

**Dependencies**
- Depends on OpenSSL EVP test-vector parsing infrastructure used by recipe `30-test_evp_data`.
- Depends on SLH-DSA algorithm support (`SLH-DSA-SHAKE-256f`) and matching provider/FIPS availability.
- Depends on strict parser handling of very large hexadecimal blobs.

**Integration role**
- Acts as regression coverage to ensure verification fails for malformed/modified SLH-DSA signatures.
- Serves as conformance guardrail for provider behavior in FIPS-scoped runs (version-gated vectors).

**Risks / maintenance concerns**
- Extremely large inline hex makes manual review/error detection hard (copy/paste and truncation risks).
- Field semantics (`Input` vs `Output`) are format-specific and easy to mis-edit without parser knowledge.
- Version/FIPS gating can silently skip vectors if environment doesn’t match, reducing effective coverage.
- Mid-file chunking means local context (adjacent pass/fail pattern) is not fully visible here.

**Study notes**
- Treat this as declarative test data, not executable logic.
- To fully interpret semantics, cross-check EVP test format rules used by this recipe (especially verify field mapping).
- Compare with nearby non-modified vectors to confirm which bytes were intentionally altered (`SIGHT`, `R`) and expected failure class.

### Chunk 48: `chunk-be7d2c80cadf-00048-of-00078`

### `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt` (chunk `...00048-of-00078`)

**Purpose (from this chunk)**
- This chunk is test-vector data for **SLH-DSA signature verification** in OpenSSL’s EVP data-driven tests.
- It focuses on **negative verification cases** (`Result = VERIFY_ERROR`), including:
  - `# invalid signature - too large`
  - `# modified signature - SIGFORS`

**Important symbols / configuration seen**
- `Ctrl = hextest-entropy:<hex>`: per-test deterministic entropy/control input.
- `Ctrl = message-encoding:0`: explicit message encoding mode.
- `Result = VERIFY_ERROR`: expected failure outcome.
- `PublicKeyRaw = <alias>:SLH-DSA-SHAKE-256f:<hex>`: raw key material registration.
- `FIPSversion = >=3.5.0`: version gate for FIPS-provider execution.
- `Verify-Message-Public = SLH-DSA-SHAKE-256f:<alias>`: operation + key binding.
- `Input = <hex>` and `Output = <hex>`: message and signature bytes under test.

**Dependencies / coupling**
- OpenSSL EVP test recipe parser (`key = value` format and `Ctrl` directives).
- SLH-DSA implementation (`SLH-DSA-SHAKE-256f`) in active providers.
- FIPS test gating logic (`FIPSversion` conditional handling).

**Integration role**
- Feeds `30-test_evp_data` recipe-driven verification runs.
- Acts as regression coverage for rejecting malformed/invalid SLH-DSA signatures under EVP, including FIPS-conditioned behavior.

**Risks / maintenance concerns**
- Extremely large hex payloads are fragile: easy to truncate/corrupt during edits.
- This chunk begins/contains long opaque hex blocks; boundary mistakes can desynchronize test parsing.
- Version-gated cases may be silently skipped on older FIPS versions, reducing effective coverage if not monitored.

**Study notes**
- Treat each block as an independent test case keyed by `Result`.
- Track alias flow: `PublicKeyRaw` defines labels later consumed by `Verify-Message-Public`.
- Negative-case taxonomy is encoded in comments (`too large`, `SIGFORS`); useful anchors when mapping failures to algorithm subcomponents.

### Chunk 49: `chunk-be7d2c80cadf-00049-of-00078`

### CHUNK Notes — `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt` (partial)

**Purpose**
- This chunk is a data-driven EVP test vector segment for **SLH-DSA signature verification**.
- It is focused on **negative verification cases** (`Result = VERIFY_ERROR`), not successful signatures.

**Key Symbols / Configuration Seen**
- `FIPSversion = >=3.5.0`: gates these vectors to FIPS-capable builds/versions.
- `Verify-Message-Public = SLH-DSA-SHAKE-256f:...`: declares verify operation + key alias.
- `PublicKeyRaw = <alias>:SLH-DSA-SHAKE-256f:<hex>`: raw public key material bound to alias.
- `Input = <hex>` and `Output = <hex>`: message/signature payload fields used by EVP test harness.
- `Ctrl = hextest-entropy:<hex>` and `Ctrl = message-encoding:0`: per-test controls affecting data handling.
- Inline case comments indicate failure class, e.g.:
  - `# invalid signature - too small`
  - `# modified signature - R`
  - `# invalid signature - too large`

**Dependencies / Integration Role**
- Consumed by OpenSSL’s EVP recipe-driven test framework (`30-test_evp_data` flow).
- Exercises SLH-DSA verify paths (including FIPS-conditioned behavior) via parser-driven fixtures.
- Acts as regression coverage for malformed signature handling and boundary validation.

**Risks / Observations**
- Extremely large hex fixtures reduce readability and manual auditability.
- Format is strict; minor field/order/parser changes can silently break many cases.
- Heavy blob-driven tests can hide semantic intent unless comments remain precise.

**Study Notes**
- Treat this as a **conformance/robustness corpus** for reject-path behavior.
- To understand failures, map each comment to exact malformed property (size, component mutation).
- Cross-check how `Ctrl` flags alter interpretation in EVP test parsing when debugging unexpected outcomes.

### Chunk 50: `chunk-be7d2c80cadf-00050-of-00078`

### Chunk: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt` (partial)

**Purpose**
- This chunk is a large SLH-DSA signature verification vector set for OpenSSL EVP tests, focused on `SLH-DSA-SHA2-128s`.
- It primarily exercises **negative verification paths** (`Result = VERIFY_ERROR`) plus at least one **positive/valid signature** case.

**Important symbols / configuration**
- `FIPSversion = >=3.5.0`: gates these vectors to newer/FIPS-capable versions.
- `Verify-Message-Public = SLH-DSA-SHA2-128s:<key-id>`: selects algorithm + referenced public key alias.
- `PublicKeyRaw = <alias>:SLH-DSA-SHA2-128s:<hex>`: defines raw key material used by alias.
- `Input = <hex>` and `Output = <hex>`: large message/signature payload fields (EVP test format semantics).
- `Ctrl = hextest-entropy:<hex>`: deterministic control input for test harness behavior.
- `Ctrl = message-encoding:{0|1}` and `Ctrl = hexcontext-string:<hex>`: encoding/context controls for verify input processing.
- `Result = VERIFY_ERROR`: expected failure outcome (present on many modified/invalid cases).

**What this chunk specifically covers**
- Cases labeled:
  - `# modified message`
  - `# modified signature - SIGFORS`
  - `# modified signature - SIGHT`
  - `# invalid signature - too large`
  - `# invalid signature - too small`
  - `# valid signature and message - signature should verify successfully`
- Key aliases in this slice progress through `SLH_DSA_SHA2_128s_253` to at least `_260`.

**Dependencies / integration role**
- Integrated into OpenSSL’s EVP data-driven test recipe suite (`30-test_evp_data`).
- Consumed by EVP test infrastructure that parses stanza fields (`Verify-Message-Public`, `Ctrl`, `Result`, etc.) and checks verifier behavior against expected pass/fail.

**Risks / fragility**
- Extremely large inline hex blobs are error-prone (copy/truncation/line-wrap damage).
- Boundary tests (`too small`/`too large`) depend on exact byte lengths; a single nibble change can invalidate intent.
- Mixed encoding/context controls (`message-encoding`, `hexcontext-string`) can cause subtle false failures if parser/harness expectations drift.
- Because this is a chunked view, the first record starts mid-stream; local interpretation must avoid assuming full-case completeness.

**Study notes**
- This is a good map of SLH-DSA verification hardening: tampering classes (message, internal signature components, size bounds) are explicitly represented.
- The pattern suggests OpenSSL is validating both algorithm correctness and parser/format robustness under FIPS-version constraints.

### Chunk 51: `chunk-be7d2c80cadf-00051-of-00078`

## File: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt` (chunk `be7d2c80cadf-00051-of-00078`)

### Purpose
This chunk is a large set of SLH-DSA verify test vectors for OpenSSL EVP tests, focused on negative verification behavior plus at least one explicit positive case.

### Important symbols / configuration seen
- `PublicKeyRaw = <id>:<alg>:<hex>` defines raw public keys (e.g., `SLH_DSA_SHA2_128s_*`, `SLH_DSA_SHA2_192s_*`).
- `Verify-Message-Public = <alg>:<key-id>` binds a test case to algorithm/key.
- `FIPSversion = >=3.5.0` gates these cases to FIPS-capable builds/version range.
- `Input = <hex>` and `Output = <hex>` carry message/signature material for verify operations.
- `Result = VERIFY_ERROR` marks expected verify failure for mutated/invalid cases.
- `Ctrl = ...` includes:
  - `message-encoding:1`
  - `hexcontext-string:<hex>`
  - `hextest-entropy:<hex>`

### What this chunk covers
- Mutation classes explicitly labeled in comments:
  - `# modified message`
  - `# modified signature - R`
  - `# modified signature - SIGHT`
  - `# invalid signature - too small`
- At least one `# valid signature and message - signature should verify successfully` case (no `VERIFY_ERROR` line immediately following it in the shown region).

### Dependencies / integration role
- Consumed by OpenSSL’s EVP data-driven test harness (the `evp_test` recipe path indicates parser-driven execution).
- Depends on SLH-DSA implementations for SHA2 parameter sets (`128s`, `192s`) and FIPS-provider availability.
- Acts as regression coverage for strict signature verification failure modes and context-bound verification handling.

### Risks / maintenance concerns
- Extremely large hex blobs make manual edits error-prone; small truncation/whitespace changes can silently invalidate vectors.
- Because cases are version-gated (`>=3.5.0`), failures can be skipped on older environments, reducing effective coverage.
- This chunk starts/ends mid-stream, so case boundaries can be hard to audit without adjacent chunks.
- The meaning/order of `Input` vs `Output` must remain consistent with EVP test parser expectations; accidental inversion would produce misleading failures.

### Study notes
- Cross-check parser semantics for `Verify-Message-Public`, `Input`, `Output`, and `Ctrl` handling in the EVP test framework.
- Verify each labeled mutation type maps to the expected `VERIFY_ERROR` outcome.
- Confirm uniqueness and reuse patterns of `PublicKeyRaw` IDs across full file.
- Review neighboring chunks for full case delimiters and any header-level defaults not visible here.

### Chunk 52: `chunk-be7d2c80cadf-00052-of-00078`

### `evppkey_slh_dsa_sigver.txt` (chunk-be7d2c80cadf-00052-of-00078)

- **Purpose**
  - This chunk is part of SLH-DSA signature verification vectors for `SLH-DSA-SHA2-192s` in OpenSSL EVP tests.
  - It is mainly negative testing (tampered signatures) plus one visible positive case marker (`_286`).

- **Important symbols / configuration fields**
  - `PublicKeyRaw = <alias>:SLH-DSA-SHA2-192s:<hex>` defines named public keys.
  - `FIPSversion = >=3.5.0` gates execution to OpenSSL/FIPS versions that include this behavior.
  - `Verify-Message-Public = SLH-DSA-SHA2-192s:<alias>` binds algorithm + key alias for verification.
  - `Input` / `Output` are very large hex payloads (vector bodies).
  - `Ctrl = hextest-entropy`, `Ctrl = message-encoding:1`, `Ctrl = hexcontext-string` provide per-case harness controls.
  - `Result = VERIFY_ERROR` explicitly marks expected verification failure.

- **What this chunk specifically covers**
  - `_284`: `# modified signature - R` → `VERIFY_ERROR`.
  - `_285`: `# modified signature - SIGFORS` → `VERIFY_ERROR`.
  - `_286`: `# valid signature and message - signature should verify successfully` (no explicit `VERIFY_ERROR` line in this block; inferred expected success by pattern/comment).
  - `_287`: `# modified signature - SIGHT` → `VERIFY_ERROR`.
  - `_288`: `# modified signature - SIGFORS` → `VERIFY_ERROR`.
  - `_289`: `# modified signature - R` → `VERIFY_ERROR`.

- **Dependencies and integration role**
  - Consumed by OpenSSL’s `evp_test` recipe pipeline (`test/recipes/30-test_evp_data`).
  - Exercises SLH-DSA verification path under FIPS constraints.
  - Acts as regression coverage for tamper detection across different internal signature subparts (`R`, `SIGFORS`, `SIGHT`).

- **Risks / maintenance concerns**
  - Extremely long hex lines are fragile to manual edits and hard to review diffs.
  - Mixed explicit-fail vs implicit-success style can cause misreads when extending cases.
  - As a chunked view, start/end context is incomplete (starts after prior case tail, ends as `_290` begins).

- **Study notes**
  - Treat this as structured corpus data, not algorithm logic.
  - For deeper understanding, inspect `evp_test` parser semantics for `Verify-Message-Public`, `Ctrl` keys, and default expected-success behavior when `Result` is absent.

### Chunk 53: `chunk-be7d2c80cadf-00053-of-00078`

## CHUNK Notes — `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt` (chunk-be7d2c80cadf-00053-of-00078)

### Purpose
This chunk is a data-driven EVP signature-verification test corpus for SLH-DSA. It focuses mostly on **negative verification cases** (`Result = VERIFY_ERROR`) plus at least one **valid signature/message** case (the `SLH_DSA_SHA2_192s_293` block).

### Important Symbols / Configuration
- `FIPSversion = >=3.5.0`: gates these vectors to FIPS-capable builds/version range.
- `Verify-Message-Public = <alg>:<key-id>`: invokes public-key message verification for a specific algorithm/key record.
- `PublicKeyRaw = <key-id>:<alg>:<hexkey>`: inline raw public key material.
- `Input = <hex...>` and `Output = <hex...>`: large message/signature payloads (format is harness-defined).
- `Ctrl = ...` lines:
  - `hextest-entropy:<hex>`
  - `message-encoding:1`
  - `hexcontext-string:<hex>`
  These are per-test controls for deterministic/parameterized verification behavior.
- Comments classify cases:
  - `# modified message`
  - `# invalid signature - too large`
  - `# invalid signature - too small`
  - `# valid signature and message - signature should verify successfully`

### Dependencies
- OpenSSL EVP test recipe parser/harness (`30-test_evp_data` flow).
- SLH-DSA provider implementation for `SLH-DSA-SHA2-192s` and `SLH-DSA-SHA2-256s`.
- FIPS/provider capability checks (because of explicit `FIPSversion` constraints).

### Integration Role
- Regression coverage for SLH-DSA verification semantics in EVP-level tests.
- Validates failure handling for malformed/boundary signatures and tampered message scenarios.
- Contributes to algorithm onboarding/compliance confidence in OpenSSL’s automated test matrix.

### Risks / Maintenance Concerns
- Extremely large hex blobs are fragile: easy to introduce truncation/whitespace/copy errors.
- Case intent is comment-driven; mismatch between comment and expected result can be hard to spot in review.
- `VERIFY_ERROR` is coarse; it confirms failure but not specific failure class.
- FIPS gating can leave vectors unexecuted in non-FIPS runs, reducing everyday coverage.
- Chunk boundary indicates partial visibility; at least the last 256s case appears incomplete in this excerpt.  

### Study Notes
- This segment transitions from many `192s` vectors (`..._290` onward) into `256s` (`..._309`), indicating broad parameter-set coverage in one file.
- Pattern recognition for parsing:
  1. key registration (`PublicKeyRaw`)
  2. test metadata/comment
  3. verify operation + payload/control lines
  4. expected `Result` (for negative cases).

### Chunk 54: `chunk-be7d2c80cadf-00054-of-00078`

### `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt` (chunk `be7d2c80cadf-00054-of-00078`)

- **Purpose**
  - Provides EVP KAT-style vectors for **SLH-DSA SHA2-256s** signature verification, including both pass and fail cases.
  - This chunk is a **partial view**: it starts/ends inside long hex records.

- **Important symbols / config in this chunk**
  - `Verify-Message-Public = SLH-DSA-SHA2-256s:<key-id>` selects verify operation with a named public key.
  - `PublicKeyRaw = <id>:SLH-DSA-SHA2-256s:<hex>` defines raw public keys (`..._310` to `..._313` shown).
  - `FIPSversion = >=3.5.0` gates these vectors to newer FIPS-capable builds.
  - `Ctrl = hextest-entropy:<hex>` fixes deterministic randomness source for reproducible vectors.
  - `Ctrl = message-encoding:1` indicates hex/binary interpretation mode in EVP test parser.
  - `Ctrl = hexcontext-string:<hex>` exercises SLH-DSA context-string handling.
  - `Result = VERIFY_ERROR` marks expected negative outcomes.
  - Case labels present:
    - `invalid signature - too small`
    - `valid signature and message - signature should verify successfully`
    - `invalid signature - too large`
    - `modified signature - SIGFORS`

- **Dependencies**
  - Consumed by OpenSSL’s EVP test framework (`30-test_evp_data` recipe).
  - Depends on SLH-DSA implementation being available in provider stack (and FIPS gating behavior).
  - Depends on parser correctness for very large hex `Input`/`Output` blobs.

- **Integration role**
  - Regression coverage for verification correctness and strict input validation.
  - Validates not just happy-path verification but size checks and tamper detection (including internal component mutation like `SIGFORS`).

- **Risks / fragility**
  - Extremely large inline hex data is error-prone (truncation, single-nibble corruption, accidental wrapping).
  - Because this chunk is partial, record boundary mistakes are hard to spot without full-file validation.
  - Version gate (`>=3.5.0`) can silently skip vectors on older environments, masking regressions.

- **Study notes**
  - Treat this file as **data-driven security tests**, not algorithm code.
  - Key thing to verify when reading full file: each negative label maps to `Result = VERIFY_ERROR`, and the explicitly valid case has no error expectation.
  - If debugging failures, first check parser interpretation of `message-encoding` and `hexcontext-string`, then key/vector pairing IDs (`..._310`, `..._311`, etc.).

### Chunk 55: `chunk-be7d2c80cadf-00055-of-00078`

## CHUNK Notes — `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt` (chunk-be7d2c80cadf-00055-of-00078)

- **Purpose:** This chunk is part of OpenSSL’s data-driven EVP negative verification tests for **SLH-DSA-SHA2-256s**. It encodes malformed-signature cases that must fail with `Result = VERIFY_ERROR`.
- **Chunk position/context:** It starts mid-vector (tail of `_313`), then shows full cases for `_314` to `_317`, and ends entering `_318`.

### Important symbols/configuration observed
- `PublicKeyRaw = <case_id>:SLH-DSA-SHA2-256s:<hex>`: embeds per-case raw public key material.
- `Verify-Message-Public = SLH-DSA-SHA2-256s:<case_id>`: selects algorithm + key alias for verification.
- `Input = <hex>` and `Output = <hex>`: message/signature blobs used by the EVP test harness for verify flow.
- `FIPSversion = >=3.5.0`: gate; vectors only apply when FIPS version condition is met.
- `Result = VERIFY_ERROR`: expected failure outcome.
- `Ctrl = ...` controls present around cases:
  - `message-encoding:1` (hex-encoded message mode),
  - `hexcontext-string:...`,
  - `hextest-entropy:...` (harness metadata).
- Mutation labels in comments:
  - `# invalid signature - too small`
  - `# modified signature - R`
  - `# modified signature - SIGFORS`

### Dependencies and integration role
- Depends on EVP test recipe parsing/execution (`evp_test` infrastructure) plus SLH-DSA verify implementation in providers.
- Integrates as **regression coverage** for strict reject behavior on malformed signatures, including structural edits (`R`, `SIGFORS`) and undersized signatures.
- `FIPSversion` gating ties these vectors to FIPS-capable builds/version behavior.

### Risks / maintenance concerns
- Very large hex payloads are fragile to copy/truncation/line-damage errors.
- Semantic coupling to parser conventions (`Input`/`Output`, `Ctrl` keys) can break silently if harness behavior changes.
- Version gating can hide failures if test environments do not satisfy `>=3.5.0`.

### Study notes
- Case diversity is intentional: same algorithm family, different corruption modes, all expecting verification failure.
- Notable edge case: extremely short `Input` (e.g., `DE`) with large signature payload still expected to fail due signature corruption, not message length.
- This file is primarily **conformance/reject-path corpus**, not algorithm implementation logic.

### Chunk 56: `chunk-be7d2c80cadf-00056-of-00078`

## Chunk Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt` (chunk `00056/00078`)

### Purpose
This chunk is part of OpenSSL’s data-driven EVP signature verification tests for `SLH-DSA-SHA2-256s`.  
It defines large known-answer vectors for message verification, including both expected-pass and expected-fail cases.

### Important Symbols / Configuration Seen
- `FIPSversion = >=3.5.0`  
  Gates these cases to FIPS-capable versions where this algorithm/path is supported.
- `Verify-Message-Public = SLH-DSA-SHA2-256s:<key-id>`  
  Selects verify-with-public-key operation for a named vector key.
- `PublicKeyRaw = <id>:SLH-DSA-SHA2-256s:<hex>`  
  Inline raw public key material for each case (`..._318` to `..._321` visible here).
- `Input = <hex>` and `Output = <hex>`  
  Hex payloads used by the verify-message test path (message/signature pair in this test format).
- `Ctrl = ...` controls:
  - `hextest-entropy:<hex>`
  - `message-encoding:1`
  - `hexcontext-string:<hex>`
- `Result = VERIFY_ERROR`  
  Explicitly marks negative tests (verification must fail).

### Case Patterns in This Chunk
- Negative-path vectors are labeled with comments like `# modified message` and include `Result = VERIFY_ERROR`.
- A positive-path vector is explicitly labeled `# valid signature and message - signature should verify successfully` and omits `VERIFY_ERROR` for that case.
- A later case is labeled `# modified signature - SIGHT` (likely intended “slight”), indicating signature tampering coverage.

### Dependencies / Integration Role
- Consumed by the EVP test harness under `test/recipes/30-test_evp_data`.
- Exercises provider-backed SLH-DSA verify-message APIs with parameter controls (`message-encoding`, context string, entropy injection).
- Acts as regression coverage for:
  - Correct rejection on modified message/signature.
  - Correct acceptance on valid vector.
  - FIPS-gated behavior for this algorithm family.

### Risks / Maintenance Concerns
- Extremely large inline hex vectors are brittle to manual edits; a single nibble change can silently alter expected behavior.
- Test readability is low; comment quality and exact labels matter for future debugging.
- Potential typo (`SIGHT`) may reduce clarity when diagnosing failures.
- Because vectors are huge, parser/performance/memory edge behavior is part of what this file implicitly stresses.

### Study Notes
- Follow one complete case template (`FIPSversion` → operation line → `Input`/`Output` → `Ctrl` → `Result`) and reuse it to parse others.
- For debugging failures, first verify control-line handling (`message-encoding`, context string) before inspecting full hex blobs.
- Key IDs (`SLH_DSA_SHA2_256s_318` etc.) are the anchor for mapping operation lines to raw key definitions.

### Chunk 57: `chunk-be7d2c80cadf-00057-of-00078`

## Chunk Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt` (chunk-be7d2c80cadf-00057-of-00078)

### Purpose
This chunk is test-vector data for **SLH-DSA signature verification negative tests** in OpenSSL’s EVP data-driven test suite.  
The repeated expected outcome is `Result = VERIFY_ERROR`, so these vectors are intended to ensure bad signatures/messages are rejected.

### Important Symbols / Fields
- `FIPSversion = >=3.5.0`: gate these vectors to newer/FIPS-capable builds.
- `Verify-Message-Public = <alg>:<key-id>`: selects verify operation and key reference.
- `PublicKeyRaw = <id>:<alg>:<hex>`: inline public key material used by the case.
- `Input` / `Output`: very large hex payloads (message/signature material; exact role is format-driven by EVP test parser context).
- `Ctrl = hextest-entropy:<hex>`: deterministic entropy/DRBG control for reproducibility.
- `Ctrl = message-encoding:1`: message encoding mode flag.
- `Ctrl = hexcontext-string:<hex>`: extra context string for domain/context-aware signing modes.
- Comment labels indicate mutation class, e.g.:
  - `modified signature - SIGHT`
  - `modified signature - R`
  - `invalid signature - too small`
  - `invalid signature - too large`
  - `modified message`

### Dependencies
- OpenSSL EVP test harness parsing `evp_test`-style vector files.
- SLH-DSA algorithm implementations (`SLH-DSA-SHA2-256s`, `SLH-DSA-SHAKE-128s` variants).
- FIPS/version gating logic in test runner.

### Integration Role
This data chunk feeds recipe `30-test_evp_data` to validate that verification logic correctly fails across many malformed/tampered inputs and boundary sizes. It helps guard against acceptance of invalid signatures in provider/EVP plumbing.

### Risks / Review Concerns
- Extremely large hex blobs are hard to audit manually; delimiter mistakes can silently corrupt cases.
- Field-order/format sensitivity means minor editing errors can invalidate multiple vectors.
- If gating (`FIPSversion`) or control directives are misinterpreted, tests may pass/skip incorrectly.
- Mutation labels are human-readable only; correctness depends entirely on parser interpretation of fields.

### Study Notes
- This chunk is dominated by **negative verification vectors** for SHA2/SHAKE SLH-DSA parameter sets.
- Consistent `VERIFY_ERROR` expectation across varied mutation types indicates broad rejection-surface testing (size bounds, altered message, altered signature components, context use).
- For deeper understanding, pair this data with the EVP test parser/runner implementation and SLH-DSA verify path to map each field to exact API inputs.

### Chunk 58: `chunk-be7d2c80cadf-00058-of-00078`

## `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt` (chunk-be7d2c80cadf-00058-of-00078)

### Purpose
This chunk is part of OpenSSL EVP test-vector data for **SLH-DSA signature verification** (SHAKE parameter sets). It encodes both negative and positive verify cases to assert strict verifier behavior.

### Important symbols / configuration seen
- `FIPSversion = >=3.5.0`  
  Gates these vectors to FIPS-capable versions that include SLH-DSA support.
- `Verify-Message-Public = <alg>:<key-alias>`  
  Declares verify operation and links algorithm + named public key.
- `PublicKeyRaw = <alias>:<alg>:<hex>`  
  Defines raw public keys used by cases.
- `Input = <hex>` / `Output = <hex>`  
  Large hex payloads used by the operation (message/signature pair per EVP test grammar).
- `Ctrl = hextest-entropy:...`, `Ctrl = message-encoding:1`, `Ctrl = hexcontext-string:...`  
  Per-test controls (determinism/encoding/context binding).
- `Result = VERIFY_ERROR`  
  Explicit expected failure for negative cases.
- Inline case labels include:
  - `# invalid signature - too small`
  - `# invalid signature - too large`
  - `# modified signature - R`
  - `# modified signature - SIGFORS`
  - `# modified signature - SIGHT`
  - `# modified message`
  - `# valid signature and message - signature should verify successfully`

### Dependencies and integration role
- Consumed by OpenSSL’s EVP data-driven test harness (`evp_test` path under `test/recipes/30-test_evp_data`).
- Integrates into regression coverage for SLH-DSA verify semantics, including:
  - boundary-size rejection,
  - tamper detection across signature subcomponents,
  - message/context sensitivity,
  - expected successful verification paths.

### Risks in this chunk
- **High fragility of hex vectors**: tiny edits invalidate case intent.
- **Large single-line blobs**: easy to corrupt during manual edits/rebases.
- **Version gating risk**: if tests are skipped due to `FIPSversion`, coverage may appear green without executing these vectors.
- **Partial-chunk visibility**: this slice starts/ends mid-stream, so some case boundaries are not fully visible here.

### Study notes
- Confirm EVP grammar mapping for `Verify-Message-Public` (`Input` vs `Output` role) against harness docs/code.
- Correlate labels `R`, `SIGFORS`, `SIGHT` with SLH-DSA signature structure to understand mutation coverage depth.
- When reviewing failures, inspect adjacent chunks to reconstruct full case records at boundaries.

### Chunk 59: `chunk-be7d2c80cadf-00059-of-00078`

## Chunk Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt` (chunk-be7d2c80cadf-00059-of-00078)

**Purpose**
- This chunk is test-vector data for SLH-DSA signature verification (`SLH-DSA-SHAKE-192s`) in OpenSSL EVP data tests.
- It focuses on negative verification cases plus at least one positive control (“valid signature and message”).

**Important Symbols / Configuration**
- `FIPSversion = >=3.5.0`: gates these vectors to FIPS-capable builds/version range.
- `Verify-Message-Public = SLH-DSA-SHAKE-192s:<key-id>`: selects verify operation and links to a specific key alias.
- `PublicKeyRaw = <alias>:SLH-DSA-SHAKE-192s:<hex>`: raw public key material per case (`..._367` through `..._373` visible here).
- `Ctrl = message-encoding:1`: message input is hex-encoded binary.
- `Ctrl = hexcontext-string:<hex|empty>`: explicit context binding input (including an empty-context case).
- `Ctrl = hextest-entropy:<hex>`: deterministic entropy control for reproducible vector behavior.
- `Result = VERIFY_ERROR`: expected failure for malformed/tampered cases.
- Comments label mutation type: `modified signature - SIGFORS`, `modified signature - SIGHT`, `modified message`, `invalid signature - too small`.

**Dependencies**
- Parsed by OpenSSL `evp_test` recipe machinery (`30-test_evp_data` suite).
- Depends on SLH-DSA implementation/provider availability and FIPS gating logic.
- Depends on exact parser semantics for `Input`, `Output`, and `Ctrl` fields.

**Integration Role**
- Extends regression/assurance coverage for post-quantum signature verification behavior.
- Validates that tampering in different signature substructures (FORS/SIGHT), message changes, and length/pathology errors are rejected consistently.
- Serves as known-answer style conformance data rather than executable algorithm code.

**Risks / Fragility**
- Extremely large hex blobs are easy to corrupt via truncation, wrapping, or copy/paste edits.
- Negative tests assert broad `VERIFY_ERROR`; they may not detect unintended shifts in specific error-path classification.
- Chunk begins/ends mid-stream, so case boundaries and one positive-case expectation may rely on surrounding file context not shown here.

**Study Notes**
- Case pattern is highly regular: define key, set controls/context, run verify, assert success/failure.
- The mutation taxonomy (SIGFORS vs SIGHT vs message vs size) is useful for mapping coverage to internal SLH-DSA verification stages.
- If extending this file, preserve field ordering/style to avoid parser-level false failures.

### Chunk 60: `chunk-be7d2c80cadf-00060-of-00078`

## Chunk Notes: `evppkey_slh_dsa_sigver.txt` (chunk-be7d2c80cadf-00060-of-00078)

### Purpose
This chunk is part of OpenSSL’s EVP data-driven **SLH-DSA signature verification** vectors. It exercises both reject and accept paths for `SLH-DSA-SHAKE-192s` and begins `SLH-DSA-SHAKE-256s`.

### Important symbols / configuration seen
- `PublicKeyRaw = <alias>:<algorithm>:<hex>` defines a public key fixture.
- `Verify-Message-Public = <algorithm>:<key-alias>` selects verify operation + key.
- `Input = <hex>` and `Output = <hex>` are the test payload pair (message/signature tuple for verify context).
- `Ctrl = message-encoding:1` sets message handling mode.
- `Ctrl = hexcontext-string:<hex>` sets SLH-DSA context string.
- `Ctrl = hextest-entropy:<hex>` injects deterministic entropy/control material for test reproducibility.
- `FIPSversion = >=3.5.0` gates these cases to newer FIPS-capable builds.
- `Result = VERIFY_ERROR` marks expected verification failure.

### Integration role
- Feeds the generic EVP test harness (recipe `30-test_evp_data`) to validate provider-level SLH-DSA verification behavior.
- Covers malformed signatures (`too small`, `too large`, `modified signature - R`) and valid vectors.
- Acts as regression protection for parameter-bound checks and tamper detection.

### Risks / caveats
- Very large hex vectors are fragile to copy/edit corruption.
- Chunk begins/ends mid-stream, so the first/last cases are partial in this view.
- Positive cases often rely on implicit “success” expectations (no explicit `Result`), which can be less obvious during manual review.
- FIPS gating can hide failures on older/non-FIPS runs, reducing effective coverage unless matrixed.

### Study notes
- Pattern is highly regular; scripting checks for field completeness and length sanity would help maintenance.
- Case IDs around `SLH_DSA_SHAKE_192s_374...378` show deliberate negative-boundary/mutation testing before/around valid vectors.

### Chunk 61: `chunk-be7d2c80cadf-00061-of-00078`

## CHUNK Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt` (chunk-be7d2c80cadf-00061-of-00078)

### Purpose
This chunk is a dense set of **EVP test vectors** for `SLH-DSA-SHAKE-256s` signature verification in OpenSSL’s `evp_test` framework.  
It mixes **negative verification cases** (`Result = VERIFY_ERROR`) and a **positive case** (commented as valid signature/message).

### Important symbols / configuration seen here
- `PublicKeyRaw = <label>:SLH-DSA-SHAKE-256s:<hex>`  
  Defines raw public keys for named test instances (`..._394`, `..._395`, `..._396`, `..._397`).
- `Verify-Message-Public = SLH-DSA-SHAKE-256s:<label>`  
  Selects verify operation and binds it to one of the above keys.
- `Input = <hex>` and `Output = <hex>`  
  Large message/signature blobs used for verify tests.
- `FIPSversion = >=3.5.0`  
  Gates these vectors to newer FIPS-capable builds.
- `Ctrl = hextest-entropy:<hex>`, `Ctrl = message-encoding:1`, `Ctrl = hexcontext-string:<hex>`  
  Extra per-test controls for deterministic/encoded test handling in the EVP test harness.
- Comments label intent:
  - `# modified signature - SIGHT`
  - `# modified message`
  - `# valid signature and message - signature should verify successfully`
  - `# modified signature - R`
- `Result = VERIFY_ERROR` explicitly marks expected failure in negative cases.

### Dependencies and integration role
- Consumed by OpenSSL’s EVP test runner (`test/evp_test` via recipe `30-test_evp_data`).
- Depends on provider support for `SLH-DSA-SHAKE-256s` and FIPS policy checks.
- Acts as **regression coverage** for SLH-DSA verification behavior: rejecting tampered inputs and accepting valid vectors.

### Risks / fragility
- Extremely large hex payloads are copy/paste-sensitive; a single nibble error can invalidate intent.
- Partial chunk starts/ends mid-stream, so one case boundary may be outside visible context.
- Version gate (`>=3.5.0`) can hide failures on older branches or misconfigured CI matrices.
- Semantic meaning of tags like `SIGHT`/`R` is not self-documenting here; maintainability relies on external spec/test knowledge.

### Study notes
- Treat this file as **data-driven security regression input**, not algorithm code.
- For deeper analysis, cross-read:
  - EVP test parser handling of `Verify-Message-Public`, `Input`, `Output`, and `Ctrl`.
  - SLH-DSA provider verify implementation and FIPS enablement paths.
- Useful review strategy: map each named key block (`_394`…`_397`) to expected pass/fail and mutation type (signature field vs message).

### Chunk 62: `chunk-be7d2c80cadf-00062-of-00078`

### CHUNK Notes — `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt` (partial)

- **Purpose:** Negative verification vectors for `SLH-DSA-SHAKE-256s` in EVP data-driven tests. This chunk is focused on expected-fail signature verification (`Result = VERIFY_ERROR`) cases.
- **Chunk scope caveat:** The chunk starts mid-record (large hex blob before first control fields), so only part of the surrounding test case is visible.

- **Important symbols/configuration seen:**
  - `PublicKeyRaw = SLH_DSA_SHAKE_256s_<id>:SLH-DSA-SHAKE-256s:<hex>` defines named raw public keys.
  - `Verify-Message-Public = SLH-DSA-SHAKE-256s:SLH_DSA_SHAKE_256s_<id>` binds verifier algorithm + key alias.
  - `FIPSversion = >=3.5.0` gates these vectors to newer FIPS-capable builds.
  - `Input = <hex>` and `Output = <hex>` carry message/signature payloads (very large, fixed vectors).
  - `Ctrl = hextest-entropy:<hex>`, `Ctrl = message-encoding:1`, `Ctrl = hexcontext-string:<hex|empty>` provide per-case EVP control params.
  - Case labels indicate mutation class: `# invalid signature - too small`, `# modified signature - R`, `# modified signature - SIGHT`.

- **Observed case intent in this slice:**
  - `SLH_DSA_SHAKE_256s_398`: “invalid signature - too small” → expected verify failure.
  - `SLH_DSA_SHAKE_256s_399`: “modified signature - R” → expected verify failure.
  - `SLH_DSA_SHAKE_256s_400`: “modified signature - SIGHT” → expected verify failure.
  - All shown cases end with `Result = VERIFY_ERROR`.

- **Dependencies/integration role:**
  - Consumed by OpenSSL EVP recipe runner (`30-test_evp_data`) as declarative test input.
  - Exercises SLH-DSA verification path in provider-backed EVP signature implementation, including FIPS-gated behavior and control-parameter plumbing.
  - Integrates with alias-based key lookup (`PublicKeyRaw` name reuse across records).

- **Risks and maintenance concerns:**
  - Extremely long hex fields are fragile; single-character corruption can silently alter test meaning.
  - Repetitive blocks increase copy/paste risk (wrong key alias, wrong mutation label, mismatched control fields).
  - Version gating (`>=3.5.0`) can hide regressions on older CI matrices.
  - Empty vs non-empty `hexcontext-string` values likely matter for coverage; accidental normalization could reduce path diversity.

- **Study notes:**
  - Treat each record as: metadata/comments → key alias → verify directive → payloads/controls → expected result.
  - Mutation taxonomy (`too small`, `R`, `SIGHT`) is central to understanding what verifier property is being tested.
  - For deeper audit, parse records structurally (rather than manual hex inspection) and validate field consistency across adjacent IDs.

### Chunk 63: `chunk-be7d2c80cadf-00063-of-00078`

### CHUNK Notes: `evppkey_slh_dsa_sigver.txt` (partial)
Source file: [sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt)

**Purpose**
- This chunk is a negative-test vector block for SLH-DSA signature verification in OpenSSL EVP tests.
- It validates that invalid signatures/messages are rejected (`Result = VERIFY_ERROR`), not accidentally accepted.

**Important symbols / configuration seen**
- `FIPSversion = >=3.5.0`: gates these vectors to newer FIPS-capable builds.
- `Verify-Message-Public = SLH-DSA-SHAKE-256s:<key-id>`: verification operation under test.
- `PublicKeyRaw = <id>:SLH-DSA-SHAKE-256s:<hex>`: raw public key registration.
- `Input` / `Output`: very large hex payloads used as message/signature material for verify tests.
- `Ctrl = hextest-entropy:<hex>`, `Ctrl = message-encoding:1`, `Ctrl = hexcontext-string:<hex>`: deterministic test controls/context for parser/operation behavior.
- Inline case comments indicate intent:
  - `# invalid signature - too small`
  - `# invalid signature - too large`
  - `# modified message`

**Dependencies**
- Consumed by OpenSSL’s EVP data-driven test harness (recipe `30-test_evp_data`).
- Depends on parser support for `PublicKeyRaw`, `Verify-Message-Public`, and `Ctrl` directives.
- Depends on SLH-DSA-SHAKE-256s implementation/provider availability in the tested build.

**Integration role**
- Acts as regression coverage for strict signature-length and message-integrity checks.
- Ensures verifier hard-fails malformed boundary cases across multiple key IDs (`...401` to `...404` shown here).

**Risks / maintenance concerns**
- Extremely large hex literals are typo-prone and hard to review.
- Single-character corruption can silently change test meaning.
- Version gating (`>=3.5.0`) can hide failures on older CI lanes.
- If parser behavior changes, failures may be noisy and hard to localize due to blob size.

**Study notes**
- The stanza pattern is reusable: define key → set verify op → provide input/output/context → expected result.
- For debugging failures, first confirm stanza alignment/order and that `Result = VERIFY_ERROR` matches case intent.
- Boundary-focused labels (`too small`, `too large`, `modified message`) are good anchors for quickly mapping failures to validation class.

### Chunk 64: `chunk-be7d2c80cadf-00064-of-00078`

### `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt` (chunk `...00064-of-00078`)

**Purpose**
- This chunk is a large set of **negative SLH-DSA signature verification vectors** for OpenSSL EVP data-driven tests.
- All shown cases expect `Result = VERIFY_ERROR`, so it is focused on rejection behavior (malformed/modified inputs).

**Important symbols / configuration observed**
- `FIPSversion = >=3.5.0` gates these vectors to newer FIPS-capable builds.
- `Verify-Message-Public = <SLH-DSA variant>:<key-id>` binds each case to algorithm + key label.
- `PublicKeyRaw = <key-id>:<algorithm>:<hex>` defines per-case public keys.
- `Input = ...` and `Output = ...` are long hex payloads used by the EVP test harness.
- `Ctrl = hextest-entropy:<hex>` appears repeatedly (test control input).
- `Ctrl = message-encoding:0|1` toggles message handling path.
- `Ctrl = hexcontext-string:<hex>` is present in some cases.
- Mutation labels in comments include:
  - `# modified signature - SIGFORS`
  - `# modified signature - R`
  - `# modified signature - SIGHT`
  - `# modified message`
  - `# invalid signature - too large`
- Algorithm families visible: `SLH-DSA-SHAKE-256s`, `SLH-DSA-SHA2-128s`.

**Dependencies**
- OpenSSL EVP test framework/parser for `30-test_evp_data`.
- Provider-side SLH-DSA verify implementation (including FIPS provider behavior).
- Test controls (`Ctrl = ...`) interpreted by EVP test machinery.

**Integration role**
- Acts as regression/conformance data for `sigver` recipe execution.
- Ensures verifier rejects altered signatures/messages and boundary-invalid signatures (e.g., oversized signature) across SLH-DSA parameter sets.

**Risks / fragility**
- Extremely long hex blobs are error-prone to maintain (silent truncation/copy corruption risk).
- Version gating (`>=3.5.0`) can hide failures if environment/version detection is wrong.
- Dense negative vectors are hard to review manually; accidental malformed test syntax could invalidate intent.

**Study notes**
- This chunk is dominated by reject-path coverage, not acceptance-path examples.
- Useful follow-up is to correlate mutation labels (`SIGFORS`, `R`, `too large`, message changes) with SLH-DSA component-level validation checks in verifier code.
- Also useful: check companion chunks/files for positive `Result = VERIFY_PASS` vectors to confirm balanced coverage.

### Chunk 65: `chunk-be7d2c80cadf-00065-of-00078`

## Chunk `chunk-be7d2c80cadf-00065-of-00078`  
**Source:** `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt` (partial view)

### Purpose
This chunk is test-vector data for **SLH-DSA signature verification** in OpenSSL’s EVP test framework. It mixes positive and negative cases to confirm verifier correctness and strict rejection behavior.

### Important symbols and configuration
- `PublicKeyRaw = <id>:<alg>:<hex>` defines raw public keys and aliases (e.g., `SLH_DSA_SHA2_128s_427` … `_434`, then `SLH_DSA_SHA2_192s_435` …).
- `Verify-Message-Public = <alg>:<key-id>` selects verify operation using a named key.
- `Input = <hex>` is the message payload.
- `Output = <hex>` is the signature bytes being verified.
- `Result = VERIFY_ERROR` marks expected verification failure.
- `FIPSversion = >=3.5.0` gates these vectors to newer FIPS-capable builds.
- `Ctrl = hextest-entropy:...` and `Ctrl = message-encoding:0` set deterministic/control parameters for the test harness.
- Comment labels indicate intent:
  - `invalid signature - too small`
  - `invalid signature - too large`
  - `modified signature - R`
  - `modified signature - SIGHT`
  - `modified signature - SIGFORS`
  - `modified message`
  - `valid signature and message - signature should verify successfully`

### Dependencies
- OpenSSL EVP test parser/executor (`evp_test` style recipe processing).
- SLH-DSA implementation/provider paths (SHA2-128s and SHA2-192s parameter sets).
- FIPS provider/version logic due `FIPSversion` gating.

### Integration role
This file acts as a **data-driven regression suite** for SLH-DSA verify behavior:
- Confirms valid vectors pass.
- Confirms malformed/altered signatures and altered messages fail.
- Exercises multiple internal signature component corruptions (`R`, `SIGHT`, `SIGFORS`) plus size-boundary failures.

### Risks and maintenance concerns
- Extremely long hex blobs are fragile: truncation, copy errors, or line corruption can silently invalidate intent.
- Chunk begins/ends mid-stream; local context for some vectors may be incomplete in this excerpt.
- Reliance on implicit success semantics (no `Result` line on passing cases) can be misread during manual review.
- Version gating may hide regressions on non-FIPS or older-version runs.

### Study notes
- For this recipe format, verify expected-pass behavior around entries labeled “valid signature…” and expected-fail around each `VERIFY_ERROR`.
- Track coverage by mutation type (size, component tamper, message tamper) and by parameter set (`128s`, `192s`).
- If debugging failures, first validate key alias mapping and exact hex lengths before cryptographic root-cause analysis.

### Chunk 66: `chunk-be7d2c80cadf-00066-of-00078`

## `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt` (chunk `be7d2c80cadf-00066`)
- **Purpose:** This chunk is a large set of EVP test vectors for **SLH-DSA SHA2-192s** signature verification, mixing expected-fail and expected-pass cases.
- **Key symbols/fields:** Repeated test-record fields include `FIPSversion = >=3.5.0`, `Verify-Message-Public`, `Input` (message), `Output` (signature), `PublicKeyRaw`, `Ctrl = hextest-entropy`, `Ctrl = message-encoding:0`, and optional `Result = VERIFY_ERROR`.
- **Case patterns present:**  
  - Negative tests tagged by comments like `# modified signature - SIGFORS` and `# modified signature - R`, with `Result = VERIFY_ERROR`.  
  - Positive tests tagged `# valid signature and message - signature should verify successfully` (no error result marker).  
  - Structural negative test appears (`# invalid signature - too small`), aimed at length/bounds handling.
- **Dependencies:** Depends on OpenSSL EVP test harness parsing this recipe format and on provider support for algorithm identifiers like `SLH-DSA-SHA2-192s` / `SLH_DSA_SHA2_192s_*`; FIPS gating indicates behavior is only asserted for versions meeting `>=3.5.0`.
- **Integration role:** Acts as regression coverage for `EVP_PKEY_verify` path for post-quantum SLH-DSA, validating both correctness (accept valid vectors) and robustness (reject mutated or malformed signatures).
- **Risks/maintenance concerns:** Very large hex blobs are fragile to accidental edit/line corruption; algorithm-name/version mismatches can silently skip or misroute tests; large corpus size can make failures hard to localize without tooling.
- **Study notes:** The sequence index (`..._438` to `..._443`) suggests this is a generated/ordered corpus segment; `hextest-entropy` likely enforces deterministic harness behavior, useful when reproducing failures across providers/builds.

### Chunk 67: `chunk-be7d2c80cadf-00067-of-00078`

### `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt` (chunk `00067/00078`)

**Purpose**
- This chunk is a negative-test segment for SLH-DSA signature verification in OpenSSL EVP data tests.
- It encodes malformed or tampered signature cases and expects `Result = VERIFY_ERROR`.

**Important symbols / configuration observed**
- `FIPSversion = >=3.5.0`: gates these vectors to newer FIPS-capable builds.
- `Verify-Message-Public = <alg>:<key-id>`: verify operation using a named public key entry.
- `PublicKeyRaw = <key-id>:<slh-dsa-variant>:<hex key>`: inline raw public key material per test case.
- `Input` / `Output`: large hex payloads (message/signature pair in EVP test format).
- `Ctrl = hextest-entropy:<hex>` and `Ctrl = message-encoding:0`: per-case controls for deterministic parsing/encoding behavior.
- Comments label failure classes, e.g.:
  - `# invalid signature - too large`
  - `# invalid signature - too small`
  - `# modified signature - SIGHT`
  - `# modified signature - R`

**Dependencies**
- Consumed by OpenSSL’s EVP test runner (`30-test_evp_data` recipe path indicates EVP vector-driven tests).
- Depends on SLH-DSA algorithm support (notably `SLH-DSA-SHA2-192s` and one `SLH-DSA-SHA2-256s` case in this chunk).
- Depends on FIPS/version gating logic honoring `FIPSversion`.

**Integration role**
- Acts as regression coverage for strict signature validation boundaries and component-integrity checks.
- Ensures malformed lengths and modified internal signature fields are rejected across SLH-DSA parameter sets.

**Risks / fragility**
- Extremely large inline hex blocks are brittle: easy to corrupt via formatting/wrapping edits.
- Manual review is hard; subtle data drift can be missed.
- Version gating (`>=3.5.0`) can reduce exercised coverage on older CI targets.

**Study notes**
- Treat each block as a record schema: metadata/comments -> key binding -> input/output -> controls -> expected result.
- Focus on how “too large/too small” and component-modification cases are represented for each key id (`..._444` to `..._449` in this slice).
- Verify parser assumptions around `Ctrl` directives and `message-encoding:0` when tracing failures.

### Chunk 68: `chunk-be7d2c80cadf-00068-of-00078`

### Chunk `chunk-be7d2c80cadf-00068-of-00078`  
**Source:** `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt` (partial view)

**Purpose**
- This chunk is a negative-verification vector block for **SLH-DSA SHA2-256s** in OpenSSL EVP data tests.
- It exercises cases where verification must fail (`Result = VERIFY_ERROR`) after tampering.
- The start of the chunk is mid-record (hex blob continues from prior content), so context is partial.

**Important symbols/configuration observed**
- `FIPSversion = >=3.5.0`: these vectors are gated to newer FIPS-capable builds.
- `Verify-Message-Public = SLH-DSA-SHA2-256s:<key-id>`: selects verify operation and key alias.
- `PublicKeyRaw = <alias>:SLH-DSA-SHA2-256s:<hex>`: inline raw public keys for each case.
- `Input = <hex>` and `Output = <hex>`: message/signature payload fields used by EVP test harness.
- `Ctrl = hextest-entropy:<hex>` and `Ctrl = message-encoding:0`: control directives for harness behavior.
- Comments indicate mutation class:
  - `# modified message` (cases around `_450`, `_451`)
  - `# modified signature - SIGFORS` (`_452`)
  - `# invalid signature - too large` (`_453`)
- All shown cases end with `Result = VERIFY_ERROR`.

**Dependencies and integration role**
- Consumed by OpenSSL’s EVP test framework (`evp_test`) via recipe `30-test_evp_data`.
- Depends on:
  - EVP PKEY support for `SLH-DSA-SHA2-256s`
  - parser support for `PublicKeyRaw`, `Ctrl`, and verify directives
  - FIPS/provider version filtering (`>=3.5.0`).
- Integration role: regression guard that malformed or mismatched SLH-DSA signatures/messages are rejected.

**Risks / maintenance concerns**
- Extremely large hex vectors are hard to review and easy to corrupt accidentally.
- Because expected outcome is only `VERIFY_ERROR`, tests may not distinguish *why* failure occurs.
- Version gating can silently skip coverage on older environments.
- Mid-file chunking obscures record boundaries; edits here are error-prone without full-file validation.

**Study notes**
- This file uses a declarative mini-format: key setup + operation + controls + expected result.
- Mutation categories map to distinct failure modes (message mismatch, internal signature component corruption, size invalidity), useful for targeted negative testing.

### Chunk 69: `chunk-be7d2c80cadf-00069-of-00078`

### `evppkey_slh_dsa_sigver.txt` (chunk `be7d2c80cadf-00069-of-00078`)

**Purpose**
- This chunk is test-vector data for EVP signature verification of `SLH-DSA-SHA2-256s`.
- It exercises both negative and positive verification outcomes: malformed/modified signatures must fail, valid signature/message must pass.

**Important symbols / configuration**
- `FIPSversion = >=3.5.0`: gates these vectors to builds where this algorithm/path is expected.
- `PublicKeyRaw = <alias>:SLH-DSA-SHA2-256s:<hex>`: defines named raw public keys (`..._454` to `..._457` in this slice).
- `Verify-Message-Public = SLH-DSA-SHA2-256s:<alias>`: binds verify operation to algorithm + key alias.
- `Input = <hex>` and `Output = <hex>`: message/signature payload fields used by the EVP test harness.
- `Ctrl = message-encoding:0`: explicit binary/hex message handling mode.
- `Ctrl = hextest-entropy:<hex>`: fixed entropy control for reproducible test behavior.
- `Result = VERIFY_ERROR`: expected failure marker for negative cases.
- Inline comments classify failure type (e.g., “too small”, “modified signature - SIGHT”, “modified signature - SIGFORS”).

**Dependencies**
- OpenSSL EVP test recipe parser/runner (`30-test_evp_data` flow).
- Provider implementation of `SLH-DSA-SHA2-256s` (including FIPS-enabled path where applicable).
- Strict parser compliance with this key/value vector format.

**Integration role**
- Acts as conformance/regression coverage for verification robustness:
  - reject truncated signatures,
  - reject bit-level tampering in specific signature substructures,
  - accept a valid signature/message pair.

**Risks / maintenance concerns**
- Extremely large hex blobs are fragile: whitespace, truncation, or copy errors can silently invalidate cases.
- Alias/value mismatches (`PublicKeyRaw` vs `Verify-Message-Public`) can cause misleading failures.
- Version gating may skip coverage on older branches/build configs.

**Study notes**
- This chunk is a mid-file window focused on `SLH_DSA_SHA2_256s_454..457`.
- For debugging, map each comment label to its expected `Result` and confirm harness emits the same classification path (error vs success).

### Chunk 70: `chunk-be7d2c80cadf-00070-of-00078`

## `evppkey_slh_dsa_sigver.txt` (chunk-be7d2c80cadf-00070-of-00078)

**Purpose**
- This chunk is a vector-heavy `EVP` test-data segment for **SLH-DSA signature verification** (`SLH-DSA-SHA2-256s`).
- It exercises negative and positive verify paths using fixed hex inputs/signatures/public keys.

**Key symbols / fields seen**
- `PublicKeyRaw = <id>:SLH-DSA-SHA2-256s:<hex>` defines raw public keys reused by later verify cases.
- `Verify-Message-Public = SLH-DSA-SHA2-256s:<key-id>` selects algorithm + key for verify operation.
- `Input = <hex>` and `Output = <hex>` provide message/signature material for each case.
- `Ctrl = hextest-entropy:<hex>` and `Ctrl = message-encoding:0` configure deterministic test behavior/encoding mode for parser/harness.
- `FIPSversion = >=3.5.0` gates these cases to newer FIPS-capable builds.
- `Result = VERIFY_ERROR` marks expected failure cases.

**Cases visible in this chunk**
- `# modified signature - R` → expected `VERIFY_ERROR` (tampered signature component).
- `# invalid signature - too large` → expected `VERIFY_ERROR` (length/bounds rejection).
- `# invalid signature - too small` → expected `VERIFY_ERROR` (length/bounds rejection).
- `# valid signature and message - signature should verify successfully` → expected success path (positive control).

**Dependencies / integration role**
- Depends on OpenSSL’s `evp_test` recipe parser and the provider-side `EVP_PKEY` SLH-DSA verify implementation.
- Integrated into the `30-test_evp_data` recipe suite as conformance/regression coverage for post-quantum signature verification semantics.
- FIPS gating suggests these vectors also validate behavior in FIPS-approved/provider-constrained runs.

**Risks / maintenance concerns**
- Extremely large inline hex blobs are hard to audit and easy to corrupt during edits.
- Partial corruption (single nibble/byte) can create opaque failures.
- Big vectors increase test I/O/runtime and can mask intent without nearby metadata.

**Study notes**
- Treat this file as declarative test vectors, not algorithm logic.
- For debugging, focus on per-case headers/comments + `Result` first, then key/message/signature mapping.
- Verify failures here are expected for malformed/tampered/signature-size boundary inputs; they are security-relevant regression checks.

### Chunk 71: `chunk-be7d2c80cadf-00071-of-00078`

## Chunk `chunk-be7d2c80cadf-00071-of-00078` — `evppkey_slh_dsa_sigver.txt`

### Purpose
This chunk is a large block of **data-driven SLH-DSA signature verification vectors** for OpenSSL EVP tests, mostly negative cases (`Result = VERIFY_ERROR`) plus at least one explicit positive case comment (“valid signature and message”).

### Important symbols / configuration
- `FIPSversion = >=3.5.0`: gates these cases to newer FIPS-capable builds.
- `Verify-Message-Public = <alg>:<key-id>`: selects verify-with-public-key operation.
- `PublicKeyRaw = <id>:<alg>:<hex>`: defines raw public-key fixtures (IDs `..._462` through `..._469` in this chunk).
- `Input = <hex>` and `Output = <hex>`: message/signature payload fields for the verify operation format.
- `Ctrl = hextest-entropy:<hex>` and `Ctrl = message-encoding:0`: harness control knobs used by the EVP test parser.
- Mutation labels in comments:
  - `# modified message`
  - `# modified signature - R`
  - `# modified signature - SIGHT`
  - `# invalid signature - too small`

### Dependencies
- OpenSSL EVP test harness/parser for `30-test_evp_data`.
- SLH-DSA algorithm/provider support for:
  - `SLH-DSA-SHA2-256s`
  - `SLH-DSA-SHAKE-128s`
- FIPS-capable configuration meeting the version gate.

### Integration role
This chunk extends regression coverage for SLH-DSA verification behavior:
- ensures tampered message/signature variants are rejected,
- checks malformed-size signature rejection,
- includes a known-good pair expected to verify successfully.

### Risks
- Extremely large hex fixtures are brittle: truncation, copy errors, or whitespace damage can silently invalidate intent.
- Negative tests assert generic `VERIFY_ERROR` only, so specific failure-path regressions may go undetected.
- `FIPSversion` gating can skip coverage on older/non-FIPS runs.
- Opaque vectors are hard to audit manually; mutation intent relies heavily on comments.

### Study notes
- The case structure is highly regular; easiest way to add new vectors is to clone an existing block and mutate one dimension at a time (message, signature component, size).
- The comments (“modified signature - R/SIGHT”, etc.) are key metadata; preserve them because the raw hex itself is not human-inspectable.
- The final “valid signature and message” case is the anchor positive control against the surrounding failure-heavy set.

### Chunk 72: `chunk-be7d2c80cadf-00072-of-00078`

## Chunk Analysis: `evppkey_slh_dsa_sigver.txt` (chunk-be7d2c80cadf-00072-of-00078)

### Purpose
This chunk is part of OpenSSL EVP test-vector data for **SLH-DSA signature verification**. It stresses verifier behavior for both rejection and acceptance paths, especially malformed signatures and boundary-size failures.

### Important symbols/configuration in this chunk
- `FIPSversion = >=3.5.0` gates these vectors to FIPS-capable builds/version range.
- `PublicKeyRaw = <id>:<alg>:<hex>` defines named public keys for later reuse.
- `Verify-Message-Public = <alg>:<key-id>` selects algorithm/key for each verify test.
- `Input = <hex>` and `Output = <hex>` carry message/signature payloads (EVP test recipe format).
- `Ctrl = hextest-entropy:<hex>` and `Ctrl = message-encoding:0` configure deterministic test controls and raw message encoding mode.
- `Result = VERIFY_ERROR` marks negative tests expected to fail verification.

### What this chunk is covering
- Multiple `SLH-DSA-SHAKE-128s` cases (`_470`…`_476`) and transition into `SLH-DSA-SHAKE-192s` (`_477`, `_478`).
- Explicit negative classes:
  - “invalid signature - too small”
  - “invalid signature - too large”
  - “modified signature - SIGFORS”
  - “modified signature - SIGHT”
- At least one positive control appears: “valid signature and message - signature should verify successfully” (`_475`), used to ensure verifier isn’t over-rejecting.

### Dependencies and integration role
- Depends on OpenSSL’s EVP test harness parser for recipe directives and expected results.
- Exercises provider-backed SLH-DSA verify paths under EVP_PKEY/EVP_SIGNATURE APIs.
- Acts as regression/KAT-like coverage for parsing, structural checks, and cryptographic reject/accept behavior in the PQC signature implementation.

### Risks / maintenance concerns
- Extremely large inline hex blobs are fragile to manual edits and hard to diff-review.
- Chunk starts/ends mid-stream, so case boundaries must be handled carefully when auditing.
- Mislabeling `Input`/`Output` semantics or key IDs would silently invalidate intent of vectors.
- Version gating (`>=3.5.0`) can hide failures in non-matching CI environments.

### Study notes
- The test design pattern is clear: pair a nearby valid baseline with narrowly mutated signatures to validate specific rejection logic.
- Useful focal points when studying implementation: signature length checks, SIGFORS/SIGHT component validation, and algorithm-parameter binding (`128s` vs `192s`).

### Chunk 73: `chunk-be7d2c80cadf-00073-of-00078`

### Chunk Notes: `evppkey_slh_dsa_sigver.txt` (partial)

- **Purpose:** This chunk is a negative-test segment for SLH-DSA signature verification in OpenSSL EVP data tests, specifically `SLH-DSA-SHAKE-192s`. Every shown case expects `Result = VERIFY_ERROR`.
- **Format/signals observed:** Repeated test records use:
  - `FIPSversion = >=3.5.0` (version gate)
  - `Verify-Message-Public = SLH-DSA-SHAKE-192s:<key-id>`
  - `Input = <hex message>`
  - `Output = <hex signature>`
  - `Ctrl = hextest-entropy:<hex>`, `Ctrl = message-encoding:0`
  - `PublicKeyRaw = <id>:SLH-DSA-SHAKE-192s:<hex>`
  - Comments classify fault type, e.g. `modified signature - SIGHT`, `modified signature - SIGFORS`, `invalid signature - too small`, `modified message`.
- **Important symbols/config:** Key IDs increment (`..._479` to `..._484` in this slice). Fault labels target internal SLH-DSA structures (e.g., `SIGHT`, `SIGFORS`) and message tampering/length violations.
- **Dependencies/integration role:** Parsed by OpenSSL’s EVP test framework in `test/recipes/30-test_evp_data`; validates provider/FIPS-capable SLH-DSA verify behavior and rejection paths in CI/regression runs.
- **Risks in this data region:** Extremely long hex blobs are fragile to truncation/transcription errors; this chunk begins/ends mid-stream, so individual records may be incomplete at boundaries. Version gating can hide failures on older builds.
- **Study notes:** Treat this as a corpus of malformed-signature classes for one parameter set (`SHAKE-192s`), useful for mapping how OpenSSL enforces signature structure checks versus message/key mismatch checks.

### Chunk 74: `chunk-be7d2c80cadf-00074-of-00078`

## CHUNK Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt` (chunk-be7d2c80cadf-00074-of-00078)

**Purpose**
- This chunk is a data-driven EVP signature-verification test corpus for SLH-DSA (post-quantum) using SHAKE parameter sets.
- It focuses on `sigver` behavior for both valid and intentionally malformed signatures.

**Important symbols / configuration**
- `FIPSversion = >=3.5.0`: gates these vectors to FIPS-capable builds/version range.
- `PublicKeyRaw = <label>:<alg>:<hex>`: defines named raw public keys for reuse in later cases.
- `Verify-Message-Public = <alg>:<key_label>`: selects verify operation and key.
- `Input = <hex>` and `Output = <hex>`: message/signature payloads used by the EVP test harness.
- `Ctrl = hextest-entropy:<hex>` and `Ctrl = message-encoding:0`: per-case controls affecting deterministic test behavior and message encoding mode.
- `Result = VERIFY_ERROR`: explicit expected failure for negative tests.
- Comments identify mutation class, e.g. `# modified signature - R`, `# modified signature - SIGHT`, `# invalid signature - too large`, and valid-path comments.

**What this chunk covers**
- SLH-DSA-SHAKE-192s cases with key IDs around `485`–`490`.
- Transition into SLH-DSA-SHAKE-256s (`..._491`) with modified-signature negative tests.
- Mix of failing vectors (`VERIFY_ERROR`) and success-intended vectors (not always accompanied by explicit `Result`, implying default success expectation in this format).

**Dependencies / integration role**
- Intended for OpenSSL’s EVP data-test framework (`test/recipes/30-test_evp_data`).
- Depends on SLH-DSA algorithm/provider availability and FIPS-gated execution.
- Integrates as regression coverage for parser + verify path correctness (accept valid, reject malformed).

**Risks / maintenance concerns**
- Extremely large hex blobs are fragile to copy/edit corruption and hard to review manually.
- Inconsistent explicitness of expected success (`Result` absent in some valid cases) can be misread by new maintainers.
- Mutation labels (`R`, `SIGHT`, “too large”) require knowing SLH-DSA signature structure to interpret precisely.

**Study notes**
- Treat each stanza as an independent vector: key declaration, operation directive, payloads, controls, expected result.
- Negative-test pattern is clear: malformed signature + `Result = VERIFY_ERROR`.
- This chunk begins/ends mid-file, so full case boundaries and any global defaults should be confirmed against adjacent chunks.

### Chunk 75: `chunk-be7d2c80cadf-00075-of-00078`

### Chunk Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt` (bytes `19398656-19660800`)

**Purpose**
- Data-driven EVP test vectors for **SLH-DSA-SHAKE-256s** signature verification.
- This chunk is mostly negative verification coverage (`VERIFY_ERROR`) plus the start of a labeled valid-case block.

**Important symbols/configuration**
- `FIPSversion = >=3.5.0`: gate these vectors to FIPS-capable versions.
- `PublicKeyRaw = <alias>:SLH-DSA-SHAKE-256s:<hex>`: defines raw public keys (e.g., `_492`, `_493`, `_494`).
- `Verify-Message-Public = SLH-DSA-SHAKE-256s:<alias>`: selects algorithm + key alias for verify operation.
- `Input = <hex>` and `Output = <hex>`: message/signature payloads used by the verify test stanza.
- `Ctrl = hextest-entropy:<hex>`: deterministic entropy seed for reproducible behavior.
- `Ctrl = message-encoding:0`: raw message encoding mode.
- Explicit outcomes:
  - `# invalid signature - too large` → `Result = VERIFY_ERROR`
  - `# modified signature - R` → `Result = VERIFY_ERROR`
  - `# valid signature and message - signature should verify successfully` appears, but success/final result line is not visible in this chunk slice.

**Dependencies**
- Consumed by OpenSSL’s EVP test harness (recipe `30-test_evp_data` / `evp_test` parser).
- Depends on SLH-DSA provider support and FIPS-version conditional execution.
- Alias linking (`PublicKeyRaw` ↔ `Verify-Message-Public`) is required for each test block to resolve keys correctly.

**Integration role**
- Verifies verifier-side robustness for SLH-DSA:
  - boundary failure (`too large` signature),
  - tampering failure (`R` component modified),
  - and likely a positive control case (starts in this chunk).

**Risks**
- Extremely large inline hex vectors are fragile; accidental edits are hard to detect by review.
- Chunk starts/ends mid-stream, so case boundaries and final expected result for the “valid” block can be missed.
- FIPS gating can silently reduce coverage on non-matching test environments.

**Study notes**
- Treat each comment-delimited block as a test case unit and track: key alias, controls, expected result.
- For this file, automated linting (hex length/checksum/field presence) is valuable to catch corruption.
- Cross-check neighboring chunks to confirm the valid-case `Result` line and full block completeness.

### Chunk 76: `chunk-be7d2c80cadf-00076-of-00078`

## `evppkey_slh_dsa_sigver.txt` (chunk `...00076-of-00078`)

- **Purpose:** This chunk is a data-driven verification corpus for `SLH-DSA-SHAKE-256s` in OpenSSL EVP tests, focused on signature verification behavior (both pass and fail paths) under FIPS-gated conditions.
- **Key test directives present:**
  - `FIPSversion = >=3.5.0` gates cases to newer/FIPS-capable builds.
  - `PublicKeyRaw = <label>:SLH-DSA-SHAKE-256s:<hex>` defines named raw public keys.
  - `Verify-Message-Public = SLH-DSA-SHAKE-256s:<label>` selects verify operation + key.
  - `Input = <hex>` and `Output = <hex>` carry large message/signature payloads (EVP test harness consumes both for verification scenarios).
  - `Result = VERIFY_ERROR` marks expected failures.
  - `Ctrl = hextest-entropy:<hex>` and `Ctrl = message-encoding:0` set deterministic/format controls for parser behavior.
- **Observed scenario types in this chunk:**
  - Modified-message verification failure (`VERIFY_ERROR`).
  - Invalid signature length (“too small”) failure (`VERIFY_ERROR`).
  - A labeled valid signature/message case expected to verify successfully.
- **Dependencies and integration role:**
  - Consumed by OpenSSL’s EVP data-test framework (`test/recipes/30-test_evp_data` pipeline).
  - Depends on SLH-DSA algorithm availability and FIPS/provider feature set in the tested build.
  - Integrates as regression coverage for PQ signature verification correctness and strict rejection cases.
- **Risks / maintenance concerns:**
  - Extremely large hex vectors are brittle; minor formatting damage can invalidate whole blocks.
  - Negative tests rely on exact `Result` annotations; accidental edits can silently invert intent.
  - FIPS version gating can hide regressions on older CI lanes if coverage is skipped.
- **Study notes:**
  - The structure is repetitive and machine-oriented; safest edits are adding/removing whole case blocks, not hand-editing long hex lines.
  - Case labels (`SLH_DSA_SHAKE_256s_495` etc.) are central for cross-referencing between `PublicKeyRaw` and `Verify-Message-Public`.

### Chunk 77: `chunk-be7d2c80cadf-00077-of-00078`

### Source Chunk Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt` (chunk 77/78)

**Purpose**
- This chunk is part of OpenSSL EVP test vectors for **SLH-DSA signature verification**.
- The visible cases are mostly **negative tests** expecting `Result = VERIFY_ERROR` when message/signature/public-key conditions are invalid or tampered.

**Key Symbols / Config Fields**
- `FIPSversion = >=3.5.0`: gates execution to FIPS-capable builds that include SLH-DSA support.
- `Verify-Message-Public = <alg>:<key-id>`: selects verify operation and referenced key alias.
- `PublicKeyRaw = <alias>:SLH-DSA-SHAKE-256s:<hex>`: defines raw public key material for that alias.
- `Input = <hex>`: appears to hold signature bytes for verify tests in this recipe format.
- `Output = <hex>`: message bytes used for verification input.
- `Ctrl = hextest-entropy:<hex>`: deterministic entropy injection for reproducibility in EVP test harness.
- `Ctrl = message-encoding:0`: raw/binary message mode.
- `Result = VERIFY_ERROR`: expected failure outcome.

**What This Specific Chunk Adds**
- Multiple `SLH-DSA-SHAKE-256s` cases with aliases like `_499`, `_500`, `_501`, `_502`.
- Explicitly labeled tamper scenarios:
  - `# modified message`
  - `# modified signature - SIGFORS`
  - `# modified signature - R`
  - `# invalid signature - too large`
- All visible scenarios assert verification failure, validating rejection paths.

**Dependencies**
- OpenSSL EVP test framework parser (`evp_test`-style key/value recipe files).
- Provider implementation of `SLH-DSA-SHAKE-256s` (default/FIPS depending on build).
- Test recipe driver under `test/recipes/30-test_evp_data*` that consumes this file.

**Integration Role**
- Acts as conformance/regression coverage for SLH-DSA verify error handling.
- Ensures altered components and malformed size conditions are rejected consistently.
- Supports FIPS validation behavior checks via version gating.

**Risks / Maintenance Concerns**
- Very large hex payloads are brittle and hard to review manually.
- `VERIFY_ERROR` checks final status only; they do not assert precise internal failure reason.
- Alias numbering and vector ordering are easy to desynchronize when editing.
- Partial chunk boundary means at least one case starts/ends outside this excerpt.

**Study Notes**
- When debugging failures, trace by alias (`SLH_DSA_SHAKE_256s_499+`) and comment labels first.
- Confirm parser semantics for `Input`/`Output` in this recipe before modifying vectors.
- Keep deterministic controls (`hextest-entropy`, `message-encoding`) intact to avoid flaky behavior.

### Chunk 78: `chunk-be7d2c80cadf-00078-of-00078`

## CHUNK Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt` (chunk 78/78)

**Purpose**
- This chunk is a large **test-vector data block** for EVP public-key signature verification tests.
- It focuses on **SLH-DSA SHAKE-256s** verification **negative cases** where verification is expected to fail (`Result = VERIFY_ERROR`).

**Important symbols / configuration in this chunk**
- `FIPSversion = >=3.5.0`: version gate for these vectors/cases.
- `Verify-Message-Public = SLH-DSA-SHAKE-256s:...`: selects algorithm + key label for verify operation.
- `PublicKeyRaw = <label>:SLH-DSA-SHAKE-256s:<hex>`: raw public key material tied to the test label.
- `Input = <very large hex>`: message/input payload used for verify.
- `Output = <very large hex>`: signature bytes used in verification.
- `Ctrl = hextest-entropy:<hex>` and `Ctrl = message-encoding:0`: control directives for deterministic parsing/execution context.
- Comment markers identify mutation targets:
  - `# modified signature - SIGHT`
  - `# modified signature - SIGFORS`
- Each mutated-signature case ends with `Result = VERIFY_ERROR`.

**Dependencies / integration role**
- This file is declarative test data consumed by OpenSSL’s EVP data-driven test recipe flow (`30-test_evp_data`).
- Integration depends on strict parser contracts for field names and hex formatting; this is not standalone logic.

**Risks / maintenance concerns**
- Extremely large hex blobs are fragile: one-character corruption can silently invalidate intent.
- Readability is low; review/debug of failures is expensive.
- Tight coupling to exact algorithm identifiers and label wiring (`SLH_DSA_SHAKE_256s_503`, `_504`) can break if naming conventions change.
- `FIPSversion` gating can mask behavior differences across build/version matrices.

**Study notes**
- This tail chunk is dominated by **tampered-signature regression vectors** for SLH-DSA.
- The explicit mutation comments (`SIGHT`, `SIGFORS`) indicate targeted corruption of internal signature components, with expected hard-fail verification behavior.
- If investigating failures, first verify field alignment/order and hex integrity before assuming crypto implementation defects.
