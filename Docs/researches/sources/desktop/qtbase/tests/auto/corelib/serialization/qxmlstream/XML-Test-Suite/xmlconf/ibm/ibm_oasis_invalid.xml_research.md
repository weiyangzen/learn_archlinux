# Research: sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/ibm_oasis_invalid.xml

Source group: `group-015405-f2e55ce87912`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/ibm_oasis_invalid.xml`

**Purpose**
- Manifest of IBM XML Conformance Suite cases expected to be *invalid* (mostly validity-constraint violations) for XML 1.0.
- Organizes tests by XML production (`P28`, `P32`, … `P76`) under nested `<TESTCASES>` groups.

**Important symbols/configuration**
- Root/grouping: `<TESTCASES PROFILE="...">`
- Case entry: `<TEST ...>description</TEST>`
- Key attributes:
  - `URI`: relative test input path (`invalid/Pxx/...xml`)
  - `TYPE`: usually `invalid`, sometimes `error` (notably P68/P69)
  - `ID`: stable case identifier
  - `ENTITIES`: `none|parameter|both`
  - `SECTIONS`: XML spec section references
  - `OUTPUT`: expected output file path
- Semantics are description-driven (human text explains exact VC/WFC target per case).

**Dependencies**
- Depends on companion XML/DTD/entity files referenced by `URI`.
- Depends on expected outputs under `invalid/.../out/...`.
- Depends on harness logic that interprets `TYPE` and entity-handling mode.

**Integration role**
- Acts as a data manifest consumed by Qt `qxmlstream` XML conformance tests.
- Provides negative-validity coverage for DTD/content-model/attribute/entity rules not covered by pure well-formedness checks.

**Risks**
- `TYPE="error"` vs `TYPE="invalid"` ambiguity may require harness-specific mapping.
- Old XML 1.0-era assumptions/errata expectations may differ from parser defaults.
- Metadata is hand-authored and contains typos/inconsistencies; brittle if tooling expects strict prose or uniform tags.

**Study notes**
- Treat this as declarative test inventory, not executable logic.
- For debugging failures: start from `ID` -> open `URI` -> compare parser behavior against described VC and expected classification.


## `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/ibm_oasis_not-wf.xml`

**Purpose**
- Manifest for IBM cases expected to be *not well-formed* (syntax/WFC failures), spanning many XML productions (`P01`–`P89`) and appendix character-class edge cases.
- It is the largest negative corpus, including lexical, markup-structure, DTD syntax, entity/PE recursion, and Unicode name-char boundary tests.

**Important symbols/configuration**
- Same schema pattern as invalid manifest: nested `<TESTCASES PROFILE>` with `<TEST ...>`.
- Key attributes:
  - `URI`: relative path under `not-wf/...`
  - `TYPE`: mostly `not-wf`, occasional `error`
  - `ID`, `ENTITIES`, `SECTIONS` as classification metadata
- `ENTITIES` values include `none|parameter|general`, indicating required resolver context.
- Descriptions often encode exact malformed token/sequence (missing delimiters, bad keyword casing, illegal code points, etc.).

**Dependencies**
- Massive dependency fan-out to many `not-wf/Pxx/*.xml` inputs plus related external DTD/ENT files.
- Harness must support external subset/entity expansion modes for entity-sensitive cases.

**Integration role**
- Core parser robustness gate in Qt’s XML stream tests: verifies rejection paths and error reporting for malformed documents.
- Complements `invalid` suite by testing parser front-end/tokenizer/grammar compliance rather than DTD validity only.

**Risks**
- Very large, manually curated manifest: high chance of minor metadata defects (typos, duplicated wording, occasional odd IDs/filenames).
- Some entries are tied to historical XML errata interpretations; parser behavior may vary by conformance mode.
- Maintenance/readability burden is high; failures can be noisy without good `ID`-based triage tooling.

**Study notes**
- Analyze by production buckets (e.g., P40–P44 tags/attributes, P66–P69 refs/entities, P85–P89 Unicode classes) instead of per-test linear reading.
- For flaky/locale-sensitive issues, prioritize character-class blocks (`P85`–`P89`) and entity-mode-dependent cases.


## `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/ibm_oasis_readme.txt`

**Purpose**
- Human documentation for the IBM-contributed XML 1.0 conformance suite: origin, counts, directory layout, naming convention, and coverage intent.

**Important symbols/configuration**
- Declares corpus sizes: `149 valid`, `51 invalid`, `746 not-well-formed`.
- Names the three manifest files: `ibm_oasis_valid.xml`, `ibm_oasis_invalid.xml`, `ibm_oasis_not-wf.xml`.
- Naming rule: `ibmXXYZZ.xml`
  - `XX`: XML production number
  - `Y`: `v|i|n`
  - `ZZ`: sequence index within production

**Dependencies**
- Ties documentation to `ibm/valid`, `ibm/invalid`, `ibm/not-wf` directory trees and production-based subfolders.

**Integration role**
- Serves as the authoritative map for understanding manifest organization and test-ID semantics in the Qt test suite context.
- Useful for writing tooling that groups/filters failures by production and test type.

**Risks**
- Documentation may drift from actual manifests over time (counts or paths can become stale).
- It describes structure but not harness-specific pass/fail classification nuances (`invalid` vs `error`).

**Study notes**
- Use this file first when onboarding or automating report generation.
- Combine naming convention with manifest `SECTIONS` to build spec-traceable failure dashboards.

