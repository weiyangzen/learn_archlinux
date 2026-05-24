# Research: sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_dsa_siggen.txt

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_dsa_siggen.txt`
Chunk count: 14

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_dsa_siggen.txt/chunk-8fae07154418-00001-of-00014_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_dsa_siggen.txt/chunk-8fae07154418-00002-of-00014_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_dsa_siggen.txt/chunk-8fae07154418-00003-of-00014_research.md` |
| 4 | 786432-1048576 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_dsa_siggen.txt/chunk-8fae07154418-00004-of-00014_research.md` |
| 5 | 1048576-1310720 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_dsa_siggen.txt/chunk-8fae07154418-00005-of-00014_research.md` |
| 6 | 1310720-1572864 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_dsa_siggen.txt/chunk-8fae07154418-00006-of-00014_research.md` |
| 7 | 1572864-1835008 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_dsa_siggen.txt/chunk-8fae07154418-00007-of-00014_research.md` |
| 8 | 1835008-2097152 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_dsa_siggen.txt/chunk-8fae07154418-00008-of-00014_research.md` |
| 9 | 2097152-2359296 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_dsa_siggen.txt/chunk-8fae07154418-00009-of-00014_research.md` |
| 10 | 2359296-2621440 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_dsa_siggen.txt/chunk-8fae07154418-00010-of-00014_research.md` |
| 11 | 2621440-2883584 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_dsa_siggen.txt/chunk-8fae07154418-00011-of-00014_research.md` |
| 12 | 2883584-3145728 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_dsa_siggen.txt/chunk-8fae07154418-00012-of-00014_research.md` |
| 13 | 3145728-3407872 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_dsa_siggen.txt/chunk-8fae07154418-00013-of-00014_research.md` |
| 14 | 3407872-3539644 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_dsa_siggen.txt/chunk-8fae07154418-00014-of-00014_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-8fae07154418-00001-of-00014`

## `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_dsa_siggen.txt` (chunk `00001/00014`)
### Purpose
- ACVP-derived known-answer test vectors for **ML-DSA signature generation** in OpenSSL EVP tests.
- Validates that signing output is exactly reproducible under controlled inputs/controls (deterministic mode, context string, optional `mu`).

### Important symbols / configuration in this chunk
- `PrivateKeyRaw = <id>:ML-DSA-44:<hex...>`  
  - Defines raw private keys (seen: `ML_DSA_44_1` through at least `ML_DSA_44_12` in this partial chunk).
- `FIPSversion = >=3.5.0` and one `>=3.6.0` block  
  - Version-gates vectors/expectations by FIPS provider behavior.
- `Sign-Message = ML-DSA-44:<key-id>`  
  - Binds test op + parameter set + selected key.
- `Input = <hex...>` / `Output = <hex...>`  
  - Message (or encoded message input) and expected signature blob.
- `Ctrl = ...` directives  
  - `message-encoding:1`  
  - `hexcontext-string:<hex...>`  
  - `deterministic:1`  
  - `mu:0` (present in some vectors)  
  - These controls materially affect signing behavior and expected output.
- `Security-Category = 2` appears once (in the `>=3.6.0` section), indicating an explicit security-level parameter path.

### Dependencies and integration role
- Consumed by OpenSSL EVP test harness (the `evp_test` parser/executor used by recipe `30-test_evp_data`).
- Depends on ML-DSA keymgmt/signature implementations in provider/EVP layers and FIPS feature gating.
- Serves as conformance/regression glue between ACVP projection data and OpenSSL runtime behavior.

### Risks / maintenance concerns
- Extremely large hex fixtures are fragile: small formatting/line-edit mistakes can invalidate vectors silently at review time.
- Deterministic vectors strongly test KAT conformance, but do not exercise non-deterministic RNG paths.
- Mixed version-gated blocks (`>=3.5.0`, `>=3.6.0`) can hide behavior drift if coverage per-version is incomplete.
- Control-field combinations (`mu`, context string, security category) are easy to mis-handle in parser or provider dispatch.

### Study notes
- This chunk is only a partial view; it appears to continue a long series of ML-DSA-44 sigGen vectors.
- To understand full coverage, correlate with:
  - adjacent ML-DSA verify/sign files in the same recipe directory,
  - EVP test parser handling of `Ctrl` keys,
  - provider/FIPS changes around the `>=3.6.0` gate and `Security-Category` support.

### Chunk 2: `chunk-8fae07154418-00002-of-00014`

## Chunk Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_dsa_siggen.txt` (chunk-8fae07154418-00002-of-00014)

### Purpose
This chunk is a large block of **EVP_PKEY ML-DSA signature-generation test vectors** for OpenSSL’s `evp_test` framework.  
It validates that signing outputs match fixed expected signatures under specific controls and FIPS-version gates.

### Key Symbols / Configuration in This Chunk
- `PrivateKeyRaw = <case-id>:ML-DSA-<level>:<hex>`
  - Defines raw private keys for test cases (`ML_DSA_44_*`, `ML_DSA_65_*`).
- `Sign-Message = ML-DSA-<level>:<case-id>`
  - Selects signing operation and named key.
- `Input = <hex>`
  - Message bytes to sign (varied lengths, including very short and very large).
- `Output = <hex>`
  - Expected deterministic signature output for that case.
- `Ctrl = message-encoding:1`
  - Per-op control flag for message handling.
- `Ctrl = hexcontext-string:<hex>`
  - Context string (hex-encoded) used in signing domain separation.
- `Ctrl = mu:0` (present in some cases)
  - Additional ML-DSA control parameter toggled explicitly.
- `Ctrl = deterministic:1`
  - Forces deterministic signing path so expected output is stable.
- `FIPSversion = >=3.5.0` and `FIPSversion = >=3.6.0`
  - Version gating for FIPS-provider expectations.
- `Security-Category = 3` (seen with `>=3.6.0`)
  - Extra assertion in newer-gated FIPS tests.

### Dependencies / Execution Context
- Consumed by OpenSSL’s **data-driven EVP test harness** (`evp_test` recipes).
- Depends on provider support for ML-DSA in the targeted build/profile (notably FIPS-gated behavior).
- Depends on parser support for these controls (`message-encoding`, `hexcontext-string`, `mu`, `deterministic`, `Security-Category`).

### Integration Role
- Acts as regression coverage for:
  - ML-DSA-44 and ML-DSA-65 signature generation correctness.
  - Deterministic output reproducibility.
  - Context-string handling.
  - FIPS-version-dependent behavior checks (including newer `Security-Category` validation).

### Risks / Fragility
- Extremely large embedded hex blobs are prone to accidental truncation/edit corruption.
- Deterministic expected outputs can become brittle if implementation details/control semantics change.
- Version-gated tests can silently drift if FIPS version checks or provider behavior evolve.
- This chunk begins/ends mid-stream of a huge vector set, so manual edits are high-risk without tooling.

### Study Notes
- The repeated pattern indicates this file is mostly machine-generated or curated vector data.
- A notable transition appears where a case is duplicated under `>=3.5.0` and `>=3.6.0`, with `Security-Category = 3` added for newer validation.
- For maintainers, safest workflow is scripted vector regeneration + full `evp_test` run, not hand-editing signatures/keys.

### Chunk 3: `chunk-8fae07154418-00003-of-00014`

### CHUNK: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_dsa_siggen.txt` (bytes 524288–786432)

**Purpose**
- This chunk is a large set of ML-DSA signature-generation test vectors (mainly `ML-DSA-65` and `ML-DSA-87`) in OpenSSL EVP test-data format.
- It validates deterministic signature output for fixed inputs, keys, and control parameters, including FIPS-version-gated behavior.

**Important symbols/configuration**
- `PrivateKeyRaw = <id>:ML-DSA-<level>:<hex>`: embeds raw private key material plus an internal vector ID (`ML_DSA_65_40`, `ML_DSA_87_61`, etc.).
- `Sign-Message = ML-DSA-<level>:<key-id>`: operation binding between algorithm level and key fixture.
- `Input` / `Output`: message bytes and expected signature bytes (hex).
- `Ctrl` lines define per-test controls:
  - `message-encoding:1`
  - `hexcontext-string:<hex>` (present in many vectors)
  - `mu:0` (present in some vectors)
  - `deterministic:1`
- `FIPSversion` gates (`>=3.5.0`, one shown as `>=3.6.0`).
- `Security-Category = 5` appears in the `ML-DSA-87` path.

**Dependencies**
- Consumed by OpenSSL EVP test recipe infrastructure (`30-test_evp_data`).
- Depends on ML-DSA implementation/provider behavior and FIPS version gating in test execution.

**Integration role**
- Acts as regression coverage for ML-DSA signing semantics under different control combinations (context vs no context, deterministic mode, optional `mu` control).
- Confirms byte-for-byte signature stability for fixed vectors across provider/FIPS boundaries.

**Risks**
- Very brittle to any encoding/canonicalization changes: deterministic vectors will fail if serialization, context handling, or domain-separation behavior changes.
- Version-gated duplicated vectors can drift over time if one gate is updated and another is not.
- Large monolithic hex blocks are hard to review and easy to corrupt in merges.

**Study notes**
- Chunk begins mid-stream (starts inside a hex blob), so the first visible case is partial.
- The repeating case schema is: `FIPSversion` → `Sign-Message` → `Input` → `Output` (+ `Ctrl` and `PrivateKeyRaw`).
- This section heavily exercises higher security parameter sets (`65`, `87`) with many per-key fixtures (`_40+`, `_61+`).

### Chunk 4: `chunk-8fae07154418-00004-of-00014`

## Chunk Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_dsa_siggen.txt` (bytes 786432–1048576)

### Purpose
This chunk is a **large vector block** for EVP signature-generation tests of **ML-DSA-87**.  
It defines deterministic sign test cases with fixed private keys, messages, and expected signatures.

### Important symbols / configuration seen
- `FIPSversion = >=3.5.0`: cases only apply when running with FIPS-capable OpenSSL versions meeting this floor.
- `Sign-Message = ML-DSA-87:ML_DSA_87_xx`: per-case operation + case ID.
- `PrivateKeyRaw = ML_DSA_87_xx:ML-DSA-87:<hex>`: raw private key material embedded as hex.
- `Input = <hex>` and `Output = <hex>`: message bytes and expected signature bytes.
- `Ctrl = ...` fields driving behavior:
  - `message-encoding:1`
  - `hexcontext-string:<hex>`
  - `deterministic:1`
  - occasional `mu:0`

### Dependencies
- OpenSSL EVP test recipe parser (`evp_test` framework) that understands `Ctrl`, `PrivateKeyRaw`, `Sign-Message`, `Input`, `Output`.
- ML-DSA implementation/provider enabled in the test build.
- FIPS-provider/version gating logic for `FIPSversion`.

### Integration role
These vectors are regression anchors for:
- correctness of ML-DSA-87 signing output,
- deterministic-signing behavior,
- context-string handling (`hexcontext-string`),
- provider/FIPS gating behavior.

### Risks / maintenance concerns
- Extremely long hex payloads are fragile: single-character corruption breaks tests.
- Partial-chunk boundaries can split records, making manual edits risky.
- Raw private keys in test files are intentional but sensitive-looking; accidental reuse outside tests is a process risk.
- Deterministic expected outputs can fail if algorithm/provider semantics change (even intentionally), causing broad test churn.

### Study notes
- Case numbering in this segment is sequential (`ML_DSA_87_64` onward), indicating this is mid-file bulk coverage.
- This chunk is mostly **data vectors**, not logic; behavioral meaning is in field conventions and the harness that consumes them.
- To understand failures, map one failing case to:
  `Ctrl` settings → parsed key → message bytes → exact signature compare path in EVP test runner.

### Chunk 5: `chunk-8fae07154418-00005-of-00014`

### Chunk `evppkey_ml_dsa_siggen.txt` (bytes 1048576–1310720)

**Purpose**
- This chunk is a dense block of **EVP test vectors** for **ML-DSA signature generation** in OpenSSL’s `30-test_evp_data` suite.
- It encodes many sign cases as key/value stanzas (`PrivateKeyRaw`, `Sign-Message`, `Input`, `Output`, `Ctrl`, `FIPSversion`).

**Important symbols / configuration seen**
- `PrivateKeyRaw = <case_id>:<algorithm>:<hex_blob>`  
  - Case IDs in this chunk include families like `ML_DSA_87_*`, `ML_DSA_44_*`, `ML_DSA_65_*`.
- `Sign-Message = <alg>:<key_id>` binds a test operation to a specific raw private key.
- `Input = <hex>` is the message payload for signing.
- `Output = <hex>` is the expected signature.
- `Ctrl = ...` options used repeatedly:
  - `message-encoding:1`
  - `deterministic:1`
  - `hexcontext-string:<hex>` (context binding)
  - `mu:0` / `mu:1` (appears only in some sections)
- `FIPSversion = >=3.5.0` gates execution to suitable FIPS/provider capability.

**Dependencies**
- Depends on OpenSSL EVP test parser format (key/value stanza parsing).
- Depends on ML-DSA implementation availability in the provider under test.
- Depends on FIPS/provider version checks (`>=3.5.0`) for case eligibility.

**Integration role**
- Acts as **golden-answer regression data** for ML-DSA sign behavior:
  - Correct signature bytes for fixed inputs/keys.
  - Correct handling of deterministic mode and context-string controls.
  - Coverage across multiple ML-DSA parameter sets (`44`, `65`, `87` families).

**Risks / fragility**
- Extremely large opaque hex payloads are hard to review manually; a single byte/format error can silently invalidate cases.
- Chunk starts mid-stream (boundary cut), so first stanza is partial in this view; parsing assumptions from this chunk alone can be incomplete.
- Deterministic-only vectors validate reproducibility, but not RNG-path behavior.
- `FIPSversion` gating can hide failures when environments don’t meet the version requirement.

**Study notes**
- This file appears to use a repeated stanza grammar typical of OpenSSL `evp_test` data; useful to script-validate structure before edits.
- `mu` toggling plus `message-encoding`/`hexcontext-string` indicate parameter-surface testing, not just plain sign/verify.
- Best way to reason about failures is by `case_id` (`ML_DSA_*_*`) and control set, not by raw hex content.

### Chunk 6: `chunk-8fae07154418-00006-of-00014`

## `evppkey_ml_dsa_siggen.txt` (chunk `00006/00014`) — research notes

### Purpose
This chunk is a **KAT-style signature-generation dataset** for OpenSSL EVP tests of **ML-DSA** (post-quantum signatures), not executable code.  
It provides fixed private keys/messages and expected signatures to verify deterministic signing behavior.

### Important symbols / configuration seen
- `FIPSversion = >=3.5.0`  
  Gates these vectors to FIPS-capable builds/version paths.
- `Sign-Message = <alg>:<test-id>`  
  Examples: `ML-DSA-65`, `ML-DSA-87`.
- `PrivateKeyRaw = <id>:<alg>:<hex...>`  
  Raw key material used for each case.
- `Input = <hex...>`  
  Message bytes.
- `Output = <hex...>`  
  Expected signature bytes.
- `Ctrl = message-encoding:1`, `Ctrl = mu:1`, `Ctrl = deterministic:1`  
  Per-test controls; `deterministic:1` is central for reproducible expected outputs.

### Dependencies
- Consumed by OpenSSL’s EVP test data parser (recipe-driven test harness).
- Depends on ML-DSA provider/implementation support and FIPS gating logic.
- Requires strict parsing of this text schema (`key = value`, long hex payloads).

### Integration role
- Feeds the repository’s recipe-based crypto regression tests.
- Validates EVP_PKEY signing correctness across ML-DSA parameter sets (`65`, `87`) and many key/message instances.
- Acts as a conformance regression guard for provider behavior and deterministic signing controls.

### Risks / maintenance concerns
- Extremely large hex blobs increase review difficulty and copy/edit error risk.
- Any parser whitespace/line-break sensitivity can silently break case loading.
- FIPS/version conditions may cause accidental test skip drift if version handling changes.
- Deterministic-mode assumptions (`Ctrl` flags) can mismatch future algorithm/provider behavior if defaults evolve.

### Study notes
- This chunk appears to be a mid-file segment; it begins/ends inside long vector blocks.
- Case sequencing here includes many `ML_DSA_65_*` entries then `ML_DSA_87_*` entries.
- For debugging failures, map by `Sign-Message` test-id first, then confirm matching `PrivateKeyRaw`/`Input`/`Ctrl` tuple before comparing `Output`.

### Chunk 7: `chunk-8fae07154418-00007-of-00014`

### CHUNK Notes — `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_dsa_siggen.txt` (partial)

- **Purpose**
  - This chunk is a large set of **ML-DSA signature-generation test vectors** for OpenSSL’s EVP test recipe system.
  - It binds specific private keys, signing controls, inputs, and expected signature outputs to verify deterministic/non-deterministic signing behavior.

- **Important symbols / configuration seen**
  - `PrivateKeyRaw = <id>:<algorithm>:<hex>`  
    - Defines raw private keys and test case IDs (for example `ML_DSA_87_155`, `ML_DSA_44_181`).
  - `Sign-Message = <algorithm>:<key_id>`  
    - Selects key + operation under test.
  - `Input = <hex>` / `Output = <hex>`  
    - Message bytes and expected signature bytes.
  - `FIPSversion = >=3.5.0`  
    - Gates vectors to FIPS-capable builds/version behavior.
  - `Ctrl = ...` directives, especially:
    - `message-encoding`
    - `mu`
    - `deterministic` (`1` and later `0`)
    - `hexcontext-string`
    - `hextest-entropy`
  - The chunk includes both **ML-DSA-87** and **ML-DSA-44** parameter sets.

- **Dependencies**
  - OpenSSL EVP data-driven test harness (`evp_test`-style parser used by `30-test_evp_data` recipes).
  - ML-DSA implementation and provider support (including FIPS-conditioned behavior).
  - Stable parsing of long hex fields and `Ctrl` state transitions.

- **Integration role**
  - Acts as a canonical regression source to ensure EVP signing outputs match expected vectors under specific controls.
  - Verifies algorithm variants and mode differences (deterministic vs entropy/context-influenced signing).

- **Risks / fragility**
  - Extremely large hex payloads: easy to corrupt via whitespace/line-wrap/edit mistakes.
  - `Ctrl` directives are stateful in recipe parsing; misplaced lines can silently alter downstream cases.
  - Version/FIPS gating may cause confusing pass/skip differences across environments.
  - Mixed deterministic/non-deterministic sections increase maintenance complexity.

- **Study notes**
  - Treat each block as: key definition → controls → sign request → expected output.
  - Pay close attention where `deterministic` flips from `1` to `0`; those sections add context/entropy controls and are behaviorally distinct.
  - The chunk starts/ends mid-stream, so full case boundaries and earlier defaults should be confirmed from surrounding chunks before editing.

### Chunk 8: `chunk-8fae07154418-00008-of-00014`

### CHUNK Notes — `evppkey_ml_dsa_siggen.txt` (`chunk-8fae07154418-00008-of-00014`)

- **Purpose:** This chunk is a large block of ML-DSA signature-generation test vectors for OpenSSL EVP tests. It defines per-case private keys, signing inputs, control parameters, and expected signature outputs.
- **Important symbols/configuration:**
  - `PrivateKeyRaw = <case-id>:<alg>:<hex>` appears heavily for `ML_DSA_44_*` and `ML_DSA_65_*` cases (e.g., `_185.._195`, `_211.._213`, continuing beyond).
  - `Sign-Message = <alg>:<case-id>` binds the operation to a specific raw key entry.
  - `FIPSversion = >=3.5.0` gates these vectors to newer FIPS-capable builds.
  - Control lines repeatedly set ML-DSA options: `message-encoding:1`, `hexcontext-string:<hex>`, `mu:0` (in many cases), `deterministic:0`, `hextest-entropy:<hex>`.
  - Each case has `Input = <hex>` and `Output = <hex-signature>`.
- **Dependencies:** This data depends on EVP test harness parsing plus provider-side ML-DSA implementation (notably ML-DSA-44 and ML-DSA-65) and support for the listed signature controls.
- **Integration role:** In the repo test flow, this chunk contributes known-answer style siggen coverage for post-quantum ML-DSA across many key/message/context combinations, including short-input edge behavior (e.g., `Input = 02` in one case).
- **Risks / maintenance concerns:**
  - Very high brittleness: any hex corruption, truncation, or whitespace drift breaks cases.
  - Chunk starts/ends inside long vector streams, so partial review can miss record boundaries.
  - Large inline blobs make human diff review difficult and increase risk of accidental edit errors.
  - `deterministic:0` combined with explicit `hextest-entropy` can be easy to misread without parameter semantics.
- **Study notes:**
  - Treat this as machine-authored vector material; prefer scripted validation/checksums over manual edits.
  - For semantics, map controls to ML-DSA EVP params (`message-encoding`, `mu`, `deterministic`, `test-entropy`/hex form, context string).
  - If auditing coverage, segment by algorithm family (`44` vs `65`) and by control variation rather than by raw hex.

References used for control semantics:
- https://docs.openssl.org/3.5/man7/EVP_SIGNATURE-ML-DSA/
- https://docs.openssl.org/master/man1/openssl-pkeyutl/

### Chunk 9: `chunk-8fae07154418-00009-of-00014`

### Chunk Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_dsa_siggen.txt` (bytes `2097152-2359296`)

**Purpose**
- This chunk is a dense set of **EVP test vectors** for **ML-DSA-65 signature generation**.
- It validates that signing outputs match expected hex signatures under controlled parameters.

**Important symbols / configuration seen**
- `FIPSversion = >=3.5.0`: gates these cases to OpenSSL/FIPS versions that support this path.
- `Sign-Message = ML-DSA-65:ML_DSA_65_<id>`: runs a sign operation using named test key material.
- `PrivateKeyRaw = ML_DSA_65_<id>:ML-DSA-65:<hex...>`: raw private key vectors (IDs observed here include `214` through `225`).
- `Input = <hex...>` / `Output = <hex...>`: message bytes and expected signature bytes.
- `Ctrl` settings repeatedly used:
  - `message-encoding:1`
  - `hexcontext-string:<hex...>` (sometimes empty)
  - `deterministic:0`
  - `hextest-entropy:<hex...>`
  - occasional `mu:0`

**Dependencies / execution context**
- Consumed by OpenSSL’s EVP data-driven test harness (recipe suite under `30-test_evp_data`).
- Depends on ML-DSA implementation and control-path support in the provider/EVP layer.
- Requires parsing of very large hex blobs and control directives in exact test-file syntax.

**Integration role**
- Acts as a conformance/regression corpus for ML-DSA-65 signing behavior, especially randomized-sign flows stabilized by injected test entropy.
- Helps verify EVP control handling (`context-string`, deterministic toggle, message encoding) and output stability across many key/input combinations.

**Risks / fragility**
- Extremely format-sensitive: any whitespace/label typo can invalidate parsing.
- Large static vectors are hard to review manually; accidental corruption is easy.
- `deterministic:0` plus fixed `hextest-entropy` tightly couples expected outputs to RNG plumbing behavior.
- Version gating (`>=3.5.0`) can hide failures on older builds or non-matching provider configs.

**Study notes**
- The chunk starts/ends mid-stream relative to full file boundaries, but internal pattern is clear and repetitive.
- For deeper understanding, compare how `Ctrl` fields map to EVP test parser handling and ML-DSA signer controls in OpenSSL test code.

### Chunk 10: `chunk-8fae07154418-00010-of-00014`

### Chunk Notes: `evppkey_ml_dsa_siggen.txt` (chunk-8fae07154418-00010-of-00014)

**Purpose**
- This chunk is test-vector data for EVP signature-generation tests of ML-DSA in OpenSSL’s `30-test_evp_data` recipe.
- It encodes known-answer cases where `Input` + `PrivateKeyRaw` + controls must produce the exact `Output` signature.

**What this chunk contains**
- Multiple large ML-DSA vector blocks, mostly `ML-DSA-87` (`ML_DSA_87_241` through at least `_248`), plus one visible `ML-DSA-65` case at the top.
- Each block follows the EVP data-file pattern: algorithm line, message, expected signature, controls, then raw private key material.
- The chunk starts and ends mid-record, so it is a partial view of neighboring vectors.

**Important symbols / configuration fields**
- `FIPSversion = >=3.5.0`: gates these vectors to OpenSSL/FIPS versions that support ML-DSA.
- `Sign-Message = <alg>:<test-id>`: selects algorithm instance and vector ID.
- `Input` / `Output`: hex message and expected generated signature bytes.
- `PrivateKeyRaw = <test-id>:ML-DSA-87:<hex>`: embeds raw secret key used for generation.
- `Ctrl = message-encoding:1`: message is treated as message bytes (not digest preformat in this file format).
- `Ctrl = hexcontext-string:<hex>`: context string for domain separation/context-bound signing.
- `Ctrl = deterministic:0`: randomized signing path.
- `Ctrl = hextest-entropy:<hex>`: fixed entropy injection for reproducible randomized signatures.
- `Ctrl = mu:0` appears in some vectors, indicating alternate internal handling mode toggled for those tests.

**Dependencies and integration role**
- Consumed by OpenSSL’s EVP test harness in `test/recipes/30-test_evp_data`.
- Depends on parser support for these directives and on provider-side ML-DSA implementation.
- Acts as regression coverage for correctness, context handling, randomized signing reproducibility, and FIPS-conditioned behavior.

**Risks / fragility**
- Extremely long hex blobs make manual edits error-prone; one nibble error invalidates a case.
- Because this is chunked mid-file, accidental truncation/merge issues are easy when editing.
- `deterministic:0` vectors rely on exact entropy plumbing; provider/test harness drift can cause false failures.
- Context and control-field mismatches (`hexcontext-string`, `mu`, encoding) can produce hard-to-debug signature mismatches.

**Study notes**
- Treat this file as generated/curated vector data, not hand-authored logic.
- Validate changes with parser-aware tooling and full recipe execution; do not “format” or wrap lines.
- For debugging, map failures by `Sign-Message` ID and compare control fields first before key/message blobs.

### Chunk 11: `chunk-8fae07154418-00011-of-00014`

### `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_dsa_siggen.txt` (chunk `chunk-8fae07154418-00011-of-00014`)

**Purpose**
- This chunk is a large block of ML-DSA signature-generation test vectors consumed by OpenSSL EVP test recipes.
- It encodes known-answer style cases for multiple parameter sets, mainly `ML-DSA-87` and later `ML-DSA-44`.

**Important symbols / configuration in this chunk**
- `FIPSversion = >=3.5.0`: gates these vectors to FIPS-capable builds/version paths.
- `PrivateKeyRaw = <case-id>:<alg>:<hex>`: embeds raw private key material per case (e.g., `ML_DSA_87_249`, `ML_DSA_44_271`).
- `Sign-Message = <alg>:<case-id>`: binds the operation to a specific key/vector.
- `Input` / `Output`: message bytes and expected signature bytes.
- `Ctrl` controls:
  - `message-encoding:1` (hex-encoded message handling).
  - `hexcontext-string:<hex>` in many cases (context-aware signing coverage).
  - `mu:0` and `mu:1` both appear (covers both modes in this dataset).
  - `deterministic:0` (non-deterministic signing path).
  - `hextest-entropy:<hex>` (test entropy injection for reproducible randomized signing tests).

**Dependencies**
- OpenSSL EVP test harness/parser for recipe-format vector files.
- ML-DSA implementation/provider paths in OpenSSL.
- FIPS gating logic honoring `FIPSversion`.
- Deterministic test-RNG plumbing that consumes `hextest-entropy`.

**Integration role**
- Supplies regression vectors to validate ML-DSA signature generation behavior across modes and parameter sets.
- Ensures provider/FIPS behavior matches exact expected signatures under controlled entropy/context settings.

**Risks / fragility**
- Extremely large inline hex blobs are hard to diff/review and easy to corrupt with whitespace or truncation.
- This chunk starts mid-stream and includes partial neighboring cases; accidental edits around boundaries are high risk.
- Output sensitivity is strict: any change in entropy handling, context parsing, or algorithm internals breaks vector matches.
- Version gate (`>=3.5.0`) can mask failures if test environments don’t meet the threshold.

**Study notes**
- There is a visible transition from `ML-DSA-87` vectors to `ML-DSA-44` vectors within this chunk.
- Both context-present and context-empty (`Ctrl = hexcontext-string:`) cases are present.
- For auditing, index by `PrivateKeyRaw` case id and verify each has a complete `Sign-Message` + `Input` + `Output` tuple within file scope (some starts/ends here are partial due to chunking).

### Chunk 12: `chunk-8fae07154418-00012-of-00014`

### CHUNK: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_dsa_siggen.txt` (partial)

**Purpose**
- This chunk is a large set of EVP test vectors for **ML-DSA signature generation**.
- It feeds OpenSSL’s `evp_test`-style harness with fixed inputs and expected outputs (known-answer testing).

**Important symbols / configuration in this chunk**
- `FIPSversion = >=3.5.0`: gate; vectors are intended for FIPS-capable builds at/after 3.5.0.
- `Sign-Message = ML-DSA-44:ML_DSA_44_279` (and similar): selects algorithm/parameter set and key label.
- `PrivateKeyRaw = ...`: raw private key material bound to the label.
- `Input = ...`: message bytes (hex) to be signed.
- `Output = ...`: expected signature bytes (hex).
- `Ctrl = message-encoding:1`, `Ctrl = mu:1`, `Ctrl = deterministic:0`, `Ctrl = hextest-entropy:...`:
  - explicitly drives message handling and non-deterministic signing path,
  - but injects fixed entropy so outputs are reproducible.

**Coverage visible in this slice**
- Multiple sequential vectors for **ML-DSA-44** (e.g., IDs around `279` onward).
- Then many vectors for **ML-DSA-65** (e.g., IDs around `301` onward).

**Dependencies / integration role**
- Depends on OpenSSL EVP test parser and ML-DSA implementation/provider behavior.
- Integrates into recipe `30-test_evp_data` as regression/KAT validation for signing.
- Validates algorithm correctness, control-flag handling, and entropy-driven reproducibility.

**Risks / maintenance concerns**
- Extremely long hex payloads are fragile: one-byte edit/line corruption can invalidate vectors.
- Chunk boundary starts mid-hex blob, so this view likely begins inside a prior record; manual editing here is high risk.
- `deterministic:0` + fixed entropy tightly couples expected outputs to RNG/entropy plumbing behavior.
- `FIPSversion` gating can silently skip these tests on older/non-FIPS environments.

**Study notes**
- Treat each vector as a record: `PrivateKeyRaw` + `Sign-Message` + `Input` + `Ctrl` => `Output`.
- Confirm parser semantics for `mu` and `message-encoding` when debugging failures.
- If failures appear only on one parameter set (44 vs 65), compare control fields first before key/message data.

### Chunk 13: `chunk-8fae07154418-00013-of-00014`

## Chunk Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_dsa_siggen.txt` (chunk `00013/00014`)

- **Purpose:** This chunk is a high-volume ML-DSA signature-generation test-vector block for OpenSSL EVP data tests. It looks like deterministic regression data for PQ signatures under controlled entropy.
- **What is in this slice:** Repeating records for `ML-DSA-65` and `ML-DSA-87` (visible IDs include `ML_DSA_65_313+` and `ML_DSA_87_331+`), each with private key material, input, expected signature output, and control flags.
- **Key fields/symbols:**
- `PrivateKeyRaw = <id>:<alg>:<hex...>`: embeds raw private key test material plus an internal label.
- `FIPSversion = >=3.5.0`: version gate for running these vectors.
- `Sign-Message = <alg>:<key-id>`: binds operation to the named key/vector.
- `Input = <hex>`: message (or external-`mu` input mode context, depending on controls).
- `Output = <hex>`: expected signature bytes.
- `Ctrl = message-encoding:1`, `Ctrl = mu:1`, `Ctrl = deterministic:0`, `Ctrl = hextest-entropy:<hex>`: operation parameters; notably non-deterministic signing is made reproducible by injected test entropy.
- **Dependencies:** Requires EVP test harness parsing of these directives, ML-DSA provider support, and support for ML-DSA control parameters (`mu`, message encoding, test entropy).
- **Integration role:** Feeds `30-test_evp_data` style tests with known-answer vectors to catch regressions in ML-DSA sign path behavior (including FIPS-gated behavior).
- **Risks/fragility:**
- Very large hex payloads are hard to review manually and easy to corrupt via truncation/whitespace edits.
- Output values are tightly coupled to exact signing/control semantics; provider/internal behavior shifts can break many vectors at once.
- `FIPSversion` gating can mask failures on older builds by skipping vectors.
- **Study notes:**
- This chunk starts/ends mid-record (boundary artifact), so parse by record markers (`PrivateKeyRaw`, `FIPSversion`, `Sign-Message`, `Input`, `Output`, `Ctrl`) rather than chunk edges.
- IDs are monotonic and suggest generated corpus segments, useful for bisecting failures by vector range.

### Chunk 14: `chunk-8fae07154418-00014-of-00014`

### CHUNK Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_dsa_siggen.txt` (chunk `00014/00014`)

- **Purpose**: This chunk is a large KAT-style data section for EVP PKEY signature generation tests, focused on **ML-DSA** (post-quantum signatures), including standard signing and “external `mu`” signing modes.
- **What appears in this chunk**:
  - Repeated test blocks with fields like `FIPSversion`, `Sign-Message`, `Input`, `Output`, `PrivateKeyRaw`, and `Ctrl` directives.
  - Multiple parameter sets/instances (`ML-DSA-87`, `ML-DSA-44`) and key IDs (`ML_DSA_87_343`, `_344`, `_345`, etc.).
  - Tail comments for specialized cases:
    - external `mu` with no context
    - external `mu` with context
    - HASH-ML-DSA with external `mu`
- **Important symbols/configuration**:
  - `FIPSversion = >=3.5.0` and `>=4.0.0` gate which vectors should run under specific FIPS/provider capabilities.
  - `Ctrl = message-encoding:1`, `Ctrl = mu:1`, `Ctrl = deterministic:{0|1}` toggle signing behavior.
  - `CtrlMu = ...` supplies externally provided `mu` material (including explicit `hexcontext-string` and `digest:SHA3-512` cases).
  - `Ctrl = hextest-entropy:...` seeds entropy for reproducible non-deterministic tests.
  - `PrivateKeyRaw = <id>:<alg>:<hex>` embeds raw private key material directly in vectors.
- **Dependencies / execution context**:
  - Consumed by OpenSSL’s EVP test recipe framework (`30-test_evp_data`), not standalone.
  - Depends on ML-DSA implementation availability in the active provider/FIPS build.
  - Depends on parser support for these control directives and version-gating semantics.
- **Integration role**:
  - Acts as authoritative expected-input/output material for regression coverage of ML-DSA signing paths.
  - Verifies both classic message-sign and externally supplied-`mu` workflows, including deterministic mode and hash-context variants.
- **Risks / maintenance concerns**:
  - Extremely large hex payloads are brittle: minor formatting/whitespace corruption can silently break parsing.
  - Version gates (`>=4.0.0` vs `>=3.5.0`) can cause test-skip confusion across branches/build configs.
  - Embedded private keys are test-only, but still sensitive-looking artifacts that can trigger policy/tooling alarms.
  - Mixed deterministic/non-deterministic cases require strict entropy/control handling; parser or provider behavior drift can produce hard-to-diagnose failures.
- **Study notes**:
  - Treat each block as: **capability gate → operation spec → expected result → controls**.
  - External-`mu` cases are the key conceptual addition in this tail chunk; compare their control lines to regular `Sign-Message` blocks to understand behavior deltas.
  - This final chunk appears to close the file with advanced ML-DSA/FIPS test scenarios rather than introducing new file format mechanics.
