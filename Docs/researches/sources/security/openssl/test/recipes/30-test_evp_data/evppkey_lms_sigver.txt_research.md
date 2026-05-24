# Research: sources/security/openssl/test/recipes/30-test_evp_data/evppkey_lms_sigver.txt

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_lms_sigver.txt`
Chunk count: 10

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_lms_sigver.txt/chunk-416a4c1b2600-00001-of-00010_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_lms_sigver.txt/chunk-416a4c1b2600-00002-of-00010_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_lms_sigver.txt/chunk-416a4c1b2600-00003-of-00010_research.md` |
| 4 | 786432-1048576 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_lms_sigver.txt/chunk-416a4c1b2600-00004-of-00010_research.md` |
| 5 | 1048576-1310720 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_lms_sigver.txt/chunk-416a4c1b2600-00005-of-00010_research.md` |
| 6 | 1310720-1572864 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_lms_sigver.txt/chunk-416a4c1b2600-00006-of-00010_research.md` |
| 7 | 1572864-1835008 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_lms_sigver.txt/chunk-416a4c1b2600-00007-of-00010_research.md` |
| 8 | 1835008-2097152 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_lms_sigver.txt/chunk-416a4c1b2600-00008-of-00010_research.md` |
| 9 | 2097152-2359296 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_lms_sigver.txt/chunk-416a4c1b2600-00009-of-00010_research.md` |
| 10 | 2359296-2436267 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_lms_sigver.txt/chunk-416a4c1b2600-00010-of-00010_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-416a4c1b2600-00001-of-00010`

## CHUNK Research Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_lms_sigver.txt` (bytes 0–262144)

- **Purpose**
  - Test-vector corpus for LMS signature verification in OpenSSL’s EVP test framework.
  - Uses ACVP-derived data (noted in header) to validate both successful verification and expected failure paths.

- **Structure / Important Symbols**
  - `Title`: selects LMS/LMOTS parameter pair (e.g., `LMS_SHA256_M24_H5` with `LMOTS_SHA256_N24_W{1,2,4,8}`, then `H10`, `H15`, etc.).
  - `PublicKeyRaw`: named raw public key blob bound to a parameter set.
  - `FIPSversion = >=3.6.0`: gates test execution to FIPS-capable versions supporting these LMS vectors.
  - `Verify-Message-Public = LMS:<key_name>`: operation directive for EVP test parser.
  - `Input`: message bytes (hex).
  - `Output`: LMS signature bytes (hex).
  - `Result = VERIFY_ERROR`: expected failure case (used when message/signature/header is intentionally modified).
  - When `Result` is omitted, the case is an expected successful verify.

- **Behavioral Coverage in This Chunk**
  - Positive and negative verification for multiple LMOTS Winternitz parameters (`W1/W2/W4/W8`) across multiple LMS tree heights (`H5/H10/H15`).
  - Negative classes explicitly included:
    - modified message,
    - modified signature,
    - modified signature header.
  - Reuses key aliases within each title block to test many signatures per key profile.

- **Dependencies / Assumptions**
  - Depends on OpenSSL EVP test recipe parser semantics (`Title`, operation directives, expected result handling).
  - Depends on LMS algorithm/provider availability in the build/runtime used by tests.
  - Assumes hex parsing and large blob handling are stable (many very long signatures).

- **Integration Role**
  - Acts as data input for the `30-test_evp_data` recipe suite, providing regression and conformance checks for LMS verification behavior, including strict rejection of tampered artifacts.
  - Supports FIPS-conditional validation paths without changing test code logic.

- **Risks / Fragility**
  - Very large hex payloads are copy/edit-fragile; small corruption can invalidate many tests.
  - Mixed pass/fail cases rely on exact parser interpretation; accidental removal/addition of `Result` can invert expected outcome.
  - Chunk ends mid-record (partial view), so full-file consistency (block boundaries/completeness) cannot be confirmed from this slice alone.

- **Study Notes**
  - Read vectors as `(Input message, Output signature, key alias)` tuples under one `Title`.
  - Treat “modify *” comments as mutation categories for negative testing.
  - For troubleshooting failures, first verify key alias match and whether the case is expected success or `VERIFY_ERROR`.

### Chunk 2: `chunk-416a4c1b2600-00002-of-00010`

## CHUNK Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_lms_sigver.txt` (bytes 262144–524288)

### Purpose
This chunk is a data-vector segment for LMS signature verification tests in OpenSSL’s EVP test framework.  
It heavily exercises **negative verification paths** (`Result = VERIFY_ERROR`) using altered signatures/messages/header fields across multiple LMS/LMOTS parameter sets.

### Important symbols / configuration
- `FIPSversion = >=3.6.0`  
  Gates these vectors to FIPS builds/version ranges.
- `Verify-Message-Public = LMS:<key-id>`  
  Declares verify operation using LMS and a previously declared raw key alias.
- `PublicKeyRaw = <alias>:LMS:<hex>`  
  Registers raw LMS public keys used by later verify cases.
- `Input = <hex>`  
  Message bytes to verify.
- `Output = <hex>`  
  Signature bytes (large LMS signatures).
- `Result = VERIFY_ERROR`  
  Expected failure outcome.
- `Title = ...`  
  Groups vectors by LMS/LMOTS parameter families, e.g.:
  - `LMS_SHA256_M24_H20` with `LMOTS_SHA256_N24_W{1,2,4,8}`
  - `LMS_SHA256_M24_H25` with `LMOTS_SHA256_N24_W{1,2,4,8}`
  - start of `LMS_SHA256_M32_H5` with `LMOTS_SHA256_N32_W1`

### Dependencies
- OpenSSL EVP test parser (`evp_test` format directives above).
- LMS/LMOTS EVP_PKEY implementation (verify path).
- FIPS provider/version logic (because of `FIPSversion` constraints).

### Integration role
This chunk acts as regression coverage for:
- tampered signature body,
- tampered signature header,
- tampered message,
- parameter-set diversity (different `M/H/N/W` combinations),
ensuring verify rejects malformed or mismatched LMS artifacts consistently.

### Risks / maintenance concerns
- Extremely large hex blobs are error-prone to edit and hard to review.
- Any whitespace/formatting drift can break parser interpretation.
- Partial-view ambiguity: some `# no modification` blocks in this slice may rely on lines outside the chunk for final expected status context.

### Study notes
- Treat this as **test DSL data**, not algorithm code.
- The real behavior lives in EVP/LMS verify implementations; this file asserts expected outcomes.
- Best way to reason about failures is by test intent comments (`# modify message/signature/header`) plus `Result` lines, not by manually diffing full hex payloads.

### Chunk 3: `chunk-416a4c1b2600-00003-of-00010`

## Chunk `chunk-416a4c1b2600-00003-of-00010` (`sources/security/openssl/test/recipes/30-test_evp_data/evppkey_lms_sigver.txt`)

### Purpose
This chunk is a data-driven LMS signature verification test corpus for OpenSSL EVP tests, focused on **negative verification behavior** (many `Result = VERIFY_ERROR` expectations) across multiple LMS/LMOTS parameter sets.

### Important symbols / configuration
- `Title = LMS_SHA256_M32_H* LMOTS_SHA256_N32_W*`  
  Defines the LMS tree height and LMOTS Winternitz variant under test (`H5/H10/H15`, `W1/W2/W4/W8` in this chunk).
- `PublicKeyRaw = <alias>:LMS:<hex>`  
  Registers/imports raw LMS public keys keyed by aliases like `LMS_SHA256_M32_H5_22`.
- `FIPSversion = >=3.6.0`  
  Gates these vectors to FIPS-capable runs at/after 3.6.0.
- `Verify-Message-Public = LMS:<alias>`  
  Selects LMS verify operation using the named public key.
- `Input = <hex>`  
  Message bytes.
- `Output = <hex>`  
  Signature blob supplied to verify routine.
- `Result = VERIFY_ERROR`  
  Expected verification failure for that vector.
- Comment labels (`# modify signature header`, `# modify message`, `# modify signature`, `# no modification`) describe mutation intent.

### Dependencies and integration role
- Consumed by OpenSSL’s EVP recipe/data harness (`30-test_evp_data` flow).
- Depends on LMS verify support in provider/EVP path and FIPS version gating.
- Integrates as regression coverage for tamper detection and malformed-signature handling across LMS/LMOTS parameter combinations.

### Risks / quality concerns
- Very large hex payloads: high risk of silent transcription/copy errors.
- Chunk starts/ends mid-stream, so some vectors are incomplete in this view; interpretation must avoid assumptions outside visible records.
- “`# no modification` + `VERIFY_ERROR`” appears in places, suggesting either intentionally bad baselines or context outside this chunk.

### Study notes
- Treat each `Title` block as a parameter-context section, then track alias usage via `PublicKeyRaw` → `Verify-Message-Public`.
- Compare mutation groups within the same alias to isolate what failure mode each vector is targeting.
- For debugging parser/executor issues, first validate field ordering and hex completeness before analyzing crypto behavior.

### Chunk 4: `chunk-416a4c1b2600-00004-of-00010`

### Chunk Research Notes — `evppkey_lms_sigver.txt` (chunk-416a4c1b2600-00004-of-00010)

**Scope/Purpose**
- This chunk is a **negative test-vector section** for LMS signature verification in OpenSSL EVP data tests.
- It exercises multiple LMS/LMOTS parameter sets (notably `H15` and `H20` with `W1/W2/W4/W8`) and expects failures (`Result = VERIFY_ERROR`).

**Key Symbols and Data Conventions**
- `FIPSversion = >=3.6.0`: gates execution to newer FIPS-capable builds.
- `Verify-Message-Public = LMS:<key-id>`: selects a named LMS public key.
- `PublicKeyRaw = <name>:LMS:<hex>`: defines raw LMS public keys used by later cases.
- `Input` and `Output`: message and signature blobs (hex).
- `Result = VERIFY_ERROR`: expected verification failure.
- `Title = LMS_... LMOTS_...`: labels the LMS/LMOTS parameter combination.
- Inline comments (`# modify signature header`, `# modify message`, `# modify signature`, `# no modification`) indicate mutation category.

**Dependencies / Integration Role**
- Consumed by OpenSSL’s EVP test recipe parser (`30-test_evp_data` flow).
- Depends on LMS verify support in EVP/provider path and FIPS gating logic.
- Integrates as a regression guard: corrupted/mismatched LMS signatures must be rejected consistently across parameter variants.

**Observed Patterns in This Chunk**
- Repeated groups per key family (`..._30`, `..._31`, `..._32`, `..._33`, `..._34`, `..._35`, `..._36`).
- For each family, several mutation types are tested.
- Even some `# no modification` entries still expect `VERIFY_ERROR`, suggesting the baseline tuple is intentionally invalid in this negative suite.

**Risks / Maintenance Concerns**
- Very large inline hex vectors are error-prone for manual edits (copy/truncation/misalignment risk).
- Because this is a **partial chunk**, beginning/ending records are cut; local correctness can depend on surrounding file context.
- Failure expectation is broad (`VERIFY_ERROR`), so a test may pass for an unintended reason unless diagnostic checks are added elsewhere.
- `FIPSversion` gating can silently skip coverage on older/non-matching environments.

### Chunk 5: `chunk-416a4c1b2600-00005-of-00010`

## Chunk Research Notes — `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_lms_sigver.txt` (partial)

### Purpose
This chunk is a **negative test-vector block** for LMS/LM-OTS signature verification in OpenSSL EVP tests.  
Nearly every case ends with `Result = VERIFY_ERROR`, confirming that modified or inconsistent inputs are rejected.

### Important Symbols / Configuration
- `FIPSversion = >=3.6.0`  
  Gates these vectors to FIPS-capable builds/version conditions.
- `Verify-Message-Public = LMS:<type>`  
  Selects LMS verification with specific parameter sets (SHA256 and SHAKE families, multiple tree heights / LMOTS widths).
- `Input = <hex>`  
  Message bytes to verify.
- `Output = <hex>`  
  Signature blob under test.
- `PublicKeyRaw = <name>:LMS:<hex>`  
  Raw LMS public key material for the case group.
- `Title = ...`  
  Labels parameter-set groups (e.g., LMOTS `W1/W2/W4/W8`).
- Scenario comments:
  - `# no modification`
  - `# modify message`
  - `# modify signature header`
  - `# modify signature`

### Dependencies
- OpenSSL EVP test-data parser format (`evp_test` recipe style).
- LMS/LM-OTS verification implementation in OpenSSL/provider path.
- FIPS/version gating logic in the test runner.

### Integration Role
This data feeds the `30-test_evp_data` recipe suite to validate that EVP-based LMS verification:
- rejects tampered messages,
- rejects tampered signature bodies,
- rejects tampered signature headers/metadata,
- enforces algorithm/parameter consistency between public key and signature.

### Risks / Gaps
- Extremely large hex vectors make manual review difficult and error-prone.
- Dense repetitive blocks can hide copy/paste mistakes.
- This chunk is mostly failure-path coverage; success-path balance likely exists elsewhere in file/suite (not visible in this partial chunk).

### Study Notes
- Treat each block as a tuple: `(algorithm id, public key, message, signature, expected result)`.
- The key semantic signal is the **mutation type comment** plus expected `VERIFY_ERROR`.
- Parameter-set progression shows broad coverage:  
  `LMS_SHA256_*` and `LMS_SHAKE_*`, multiple LMOTS widths and LMS heights, with FIPS-conditioned execution.

### Chunk 6: `chunk-416a4c1b2600-00006-of-00010`

## CHUNK Research Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_lms_sigver.txt` (chunk-416a4c1b2600-00006-of-00010)

- **Purpose in this chunk**
  - Defines EVP test vectors for **LMS/LM-OTS signature verification** using SHAKE-based parameter sets.
  - This slice is dominated by **negative verification cases** (`Result = VERIFY_ERROR`) across many large hex-encoded signatures/messages/keys.

- **Key fields and symbols**
  - `FIPSversion = >=3.6.0`: gates these vectors to newer FIPS-capable builds.
  - `Verify-Message-Public = LMS:<param>`: instructs EVP test harness to verify message with a named LMS public key.
  - `PublicKeyRaw = <label>:LMS:<hex>`: binds label to raw LMS public key bytes.
  - `Input = <hex>`: message bytes.
  - `Output = <hex>`: signature blob provided to verifier.
  - `Result = VERIFY_ERROR`: expected failure outcome.
  - `Title = ...`: groups vectors by LMS/LMOTS parameter family.
  - Inline comments like `# modify signature`, `# modify message`, `# modify signature header`, `# no modification` indicate mutation intent.

- **Parameter/config coverage visible here**
  - LMS families shown include `LMS_SHAKE_M24_H10`, `H15`, `H20`.
  - LMOTS variants shown include `LMOTS_SHAKE_N24_W1/W2/W4/W8`.
  - Multiple key labels (`..._45`, `..._46`, etc.) suggest broad per-parameter key coverage.

- **Dependencies and integration role**
  - Consumed by OpenSSL’s EVP data-driven test harness (`30-test_evp_data` recipe flow).
  - Exercises LMS verify logic in provider-backed crypto paths (including FIPS-conditioned execution).
  - Acts as regression protection for malformed/altered signature rejection behavior.

- **Risks / maintenance concerns**
  - Extremely long hex blobs are error-prone for manual edits (copy/paste, truncation, accidental mismatch).
  - Because this chunk is mostly failure expectations, accidental parser or vector corruption can be hard to spot without strong positive controls elsewhere.
  - `FIPSversion` gating can silently skip coverage on older configs, reducing effective test depth.

- **Study notes**
  - This chunk starts/ends mid-stream relative to full file; interpret as partial dataset, not complete scenario inventory.
  - Even `# no modification` entries in this slice still expect failure; likely due to intentional cross-mismatch or prior context outside this chunk.
  - For deeper analysis, trace how each labeled `PublicKeyRaw` is paired with nearby `Input/Output` blocks in adjacent chunks to confirm whether failures stem from mutation type vs key/signature pairing.

### Chunk 7: `chunk-416a4c1b2600-00007-of-00010`

### Chunk Notes — `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_lms_sigver.txt` (chunk-416a4c1b2600-00007-of-00010)

**Purpose**
- This chunk is LMS signature-verification test vector data for OpenSSL EVP tests.
- It focuses heavily on **negative verification** behavior (tampered data expected to fail).

**Key Symbols / Configuration**
- `FIPSversion = >=3.6.0`: gates these vectors to newer FIPS-capable builds.
- `Verify-Message-Public = LMS:<key-id>`: tells the harness to verify a message/signature using a named LMS public key.
- `PublicKeyRaw = <name>:LMS:<hex>`: declares raw LMS public keys used by subsequent cases.
- `Title = LMS_SHAKE_* ... LMOTS_SHAKE_*`: groups vectors by LMS/LMOTS parameter set.
- `Input`, `Output`, `Result`: message bytes, signature bytes, expected verdict.
- Mutation markers in comments: `# modify signature`, `# modify signature header`, `# modify message`, `# no modification`.

**Parameter Coverage Seen in This Chunk**
- LMS SHAKE families with multiple tree heights and LMOTS widths, including:
  - `LMS_SHAKE_M24_H25` + `LMOTS_SHAKE_N24_W{1,2,4,8}`
  - `LMS_SHAKE_M32_H5` + `LMOTS_SHAKE_N32_W{1,2,4,8}`
  - beginning of `LMS_SHAKE_M32_H10` + `LMOTS_SHAKE_N32_W1`

**Dependencies**
- OpenSSL EVP test harness/parser for `evp_test`-style recipe files.
- LMS verify implementation in providers (default/FIPS path).
- Recipe runner in `30-test_evp_data` suite that consumes these vectors.

**Integration Role**
- Ensures LMS verification rejects tampered signatures/messages across many parameter combinations.
- Exercises parsing/dispatch of different LMS and LMOTS type IDs and signature header fields.
- Reinforces FIPS-gated behavior for LMS verification support.

**Risks / Maintenance Concerns**
- Extremely large hex fixtures are easy to corrupt with small edit mistakes.
- Case boundaries are dense; accidental reorder or truncation can silently invalidate intent.
- Version gate can reduce effective coverage on older environments.
- This partial chunk is failure-heavy (`Result = VERIFY_ERROR`); confirm positive-control coverage in adjacent chunks/files.

**Study Notes**
- Each `Title` block appears to follow a pattern: define key, then run mutation scenarios.
- Signature-header mutation tests likely target LMS/LMOTS typecode/index fields at the start of `Output`.
- Because this is a mid-file chunk, some case context may be split across neighboring chunks; validate before making behavioral conclusions.

### Chunk 8: `chunk-416a4c1b2600-00008-of-00010`

### `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_lms_sigver.txt` (chunk `00008/00010`)

**Purpose**
- This chunk is a large set of **negative LMS signature-verification vectors**.
- Each case is tagged with mutation intent (`# modify message`, `# modify signature header`, `# modify signature`, sometimes `# no modification`) and expects `Result = VERIFY_ERROR`.

**Important symbols / configuration**
- `FIPSversion = >=3.6.0`: these cases are gated to newer FIPS-capable builds.
- `Verify-Message-Public = LMS:<key-id>`: verify operation using a named LMS public key.
- `Input = <hex>`: message bytes.
- `Output = <hex>`: signature blob under test.
- `PublicKeyRaw = <name>:LMS:<hex>`: in-file raw public key definitions.
- `Title = LMS_SHAKE_M32_H{10|15} LMOTS_SHAKE_N32_W{1|2|4|8}`: parameter-set coverage metadata.

**Coverage seen in this chunk**
- LMS SHAKE parameter sets with multiple tree heights (`H10`, `H15`) and LMOTS Winternitz values (`W1/W2/W4/W8`).
- Multiple key instances (`..._65` through `..._71` visible) and many malformed/corrupted signatures.

**Dependencies / integration role**
- Depends on OpenSSL LMS + LMOTS SHAKE verification support and test recipe parsing for EVP data files.
- Integrates into recipe-driven EVP tests (data-file-driven verification behavior checks), specifically validating rejection paths.

**Risks / fragility**
- Extremely long hex payloads are error-prone to review and maintain manually.
- `VERIFY_ERROR` even in some `# no modification` blocks suggests these vectors may be intentionally mismatched; intent can be unclear without adjacent context.
- Heavy `FIPSversion` gating can reduce effective coverage on older/non-FIPS test runs.

**Study notes**
- Cross-check this chunk with neighboring chunks for corresponding **positive** (`Result = VERIFY_PASS`) controls.
- Validate whether each mutation label actually matches the changed field versus a baseline vector.
- Consider tooling to generate/verify these mutation cases automatically to reduce manual vector drift.

### Chunk 9: `chunk-416a4c1b2600-00009-of-00010`

## CHUNK Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_lms_sigver.txt` (bytes `2097152-2359296`)

### Purpose
This chunk is a **data-driven LMS signature verification corpus** for OpenSSL EVP tests, focused heavily on **negative verification cases** (tampered data should fail).

### Important symbols / configuration
- `FIPSversion = >=3.6.0`: gates these vectors to newer/FIPS-capable builds.
- `Verify-Message-Public = LMS:<alias>`: verification command using an LMS public key alias.
- `PublicKeyRaw = <alias>:LMS:<hex>`: raw LMS public key material bound to alias.
- `Input = <hex>`: message bytes.
- `Output = <hex>`: signature bytes used for verification.
- `Result = VERIFY_ERROR`: expected failure outcome for mutated cases.
- `Title = LMS_SHAKE_M32_H{15|20|25} LMOTS_SHAKE_N32_W{1|2|4|8}`: parameter-set labeling.

### Dependencies
- OpenSSL EVP data-test recipe parser (`30-test_evp_data` format fields).
- LMS/LM-OTS verification implementation for SHAKE-based parameter sets.
- FIPS/version gating logic in the test harness.

### Integration role
- Acts as regression/conformance coverage for LMS verify paths.
- Validates that verifier rejects:
  - modified signature bytes,
  - modified signature headers/type metadata,
  - modified message bytes.
- Spans multiple LMS tree heights (`H15`, `H20`, `H25`) and LMOTS Winternitz settings (`W1/2/4/8`).

### Risks / caveats
- Extremely large inline hex blobs are fragile to manual edits (easy to corrupt vectors).
- This chunk is a partial view (starts/ends mid-stream), so some control-case expectations may be outside the visible range.
- “No modification” blocks appear as controls, but in this slice some explicit pass markers are not consistently visible.

### Study notes
- Repeating structure per key alias: tamper variants + control (“no modification”).
- Alias progression (`..._72`, `..._73`, etc.) tracks different parameter combinations.
- The chunk is predominantly **negative-test heavy**, emphasizing rejection behavior and parser/metadata robustness.

### Chunk 10: `chunk-416a4c1b2600-00010-of-00010`

## CHUNK: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_lms_sigver.txt` (chunk-416a4c1b2600-00010-of-00010)

### Purpose
This chunk is the tail of an EVP data-driven test file for LMS signature verification. It focuses on **negative verification cases** (`Result = VERIFY_ERROR`) for SHAKE-based LMS parameter sets, mostly by mutating message bytes, signature body, or signature header.

### Important Symbols / Configuration
- `FIPSversion = >=3.6.0`  
  Gates these vectors to FIPS-capable builds/version range.
- `Verify-Message-Public = LMS:LMS_SHAKE_M32_H25_78|79|80`  
  Selects LMS verify operation and parameter set.
- `Input = <hex>`  
  Message bytes.
- `Output = <hex>`  
  Signature blob supplied to verifier.
- `Result = VERIFY_ERROR`  
  Expected failure outcome.
- `Title = LMS_SHAKE_M32_H25 LMOTS_SHAKE_N32_W4|W8`  
  Labels LMOTS width families in this section.
- `PublicKeyRaw = <name>:LMS:<hex>`  
  Raw public key material for subsequent verify cases.
- Inline comments mark tamper intent: `# modify message`, `# modify signature`, `# modify signature header`, `# no modification`.

### Dependencies
- OpenSSL EVP test harness parsing key/value recipe blocks.
- LMS signature verification implementation (provider path used by EVP).
- FIPS/provider capability and version gating due to `FIPSversion`.

### Integration Role
- Regression coverage for rejection behavior across multiple LMS/LMOTS SHAKE parameter sets.
- Validates that verifier detects corruption in different signature components, not just one field.
- Extends cross-parameter consistency checks (`_78`, `_79`, `_80`) in the same recipe style.

### Risks / Fragility
- Very large hex vectors are copy/paste-fragile; one nibble error can silently change test meaning.
- Heavy use of expected failures can mask “always-fail” regressions unless complemented by known-good success vectors elsewhere.
- `FIPSversion` gating can reduce coverage on non-matching CI configurations.
- Chunk starts mid-stream and is partial context; some setup/positive counterparts may be outside this chunk.

### Study Notes
- Record structure is repetitive and machine-oriented; safest review method is field-diff per case (`Input`, `Output`, `Result`).
- The “no modification” entries still expecting `VERIFY_ERROR` suggest intentionally invalid baseline vectors in this segment (or vectors tied to different context not shown here).
- `PublicKeyRaw` transitions mark boundaries between LMS parameter groups and should be tracked when mapping cases to key material.
