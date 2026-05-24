### Chunk Research Notes: `xmlconf-20031030.htm` (bytes 0–262144)

**Purpose**
- This file is a human-readable index/report for the W3C XML Conformance Test Suite (dated **30 October 2003**), documenting what each test case is intended to validate.
- It defines expected parser behavior (accept/reject) via a binary test matrix and describes many individual test cases, mostly from the **Valid Documents** section in this chunk.

**Important symbols/configuration in this chunk**
- Document metadata and navigation anchors: `#intro`, `#matrix`, `#binary`, `#output`, `#listings`, `#valid`, etc.
- Core per-test metadata fields in repeated tables:
  - `Sections [Rules]`
  - `Test ID`
  - `RECOMMENDATION` (e.g., `XML1.0`, `XML1.1`, `NS1.1`)
  - `Collection` (IBM, James Clark, OASIS/NIST, Sun, Richard Tobin suites)
- Behavioral matrix distinguishes:
  - Valid / Invalid / Non-WF / optional-error documents
  - Validating vs nonvalidating parsers
  - External entity handling impact
- Frequent marker: “There is an output test associated with this input file.” (indicates paired canonical output checks).

**Dependencies**
- Depends on external standards and references (W3C XML 1.0/1.1, Namespaces 1.1 URLs).
- Depends on packaged test assets referenced by archive links (`xmlts20031030.zip`, `.tar`) and test IDs that correspond to actual XML test files/output files elsewhere in the suite.
- Uses XHTML/HTML table markup and static CSS classes (presentation only).

**Integration role (in repo context)**
- Acts as the authoritative descriptive manifest for the XML test corpus under `qxmlstream/XML-Test-Suite`.
- Likely supports maintainers and test triage by mapping test IDs to spec clauses and expected outcomes; runtime tests likely consume the XML files directly, while this file provides semantic context.

**Risks / caveats**
- Historical snapshot (2003): semantics and links may be stale, and some guidance reflects then-current spec drafts/errata discussions.
- Contains visible inconsistencies/typos and occasional questionable notes (e.g., explicit “This test is questionable”), so descriptions should not outrank actual normative specs or expected-output files.
- Mixed recommendation sets (`XML1.0`, `XML1.1`, `NS1.1`) can cause false failures if parser mode/version isn’t aligned per test.
- This is only chunk 1/9: invalid/not-well-formed/optional-error sections are incomplete here.

**Study notes**
- Treat each `Test ID` as the stable join key between this report and actual test artifacts.
- Prioritize tests with output companions when validating parser normalization/entity-expansion behavior.
- For debugging regressions, first classify by matrix category (valid/invalid/non-WF + entity handling), then by `Sections [Rules]` to map quickly back to spec clauses.
