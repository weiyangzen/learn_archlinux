## CHUNK: `xmlconf-20031030.htm` (bytes `1048576-1310720`)

### Purpose
This chunk is a catalog segment of XML conformance **negative/well-formedness tests**. It documents test metadata and short human-readable failure intent, not parser implementation.

### Important symbols / structure
- Repeating HTML table schema per test:
  - `Sections [Rules]` (spec anchor, e.g. `2.3 [3]`, `2.8 [23]`, `3.1`)
  - `Test ID` (e.g. `not-wf-sa-...`, `o-p...fail...`, `ibm-not-wf-...`, `rmt-...`)
  - `RECOMMENDATION` (`XML1.0` and some `XML1.1`)
  - Optional `Entities` scope (`parameter`, `general`, `both`)
  - `Collection` source suite
  - Free-text expectation/violation description
- Dominant test families in this chunk:
  - Name/public ID legality (`2.3`)
  - Entity value/reference syntax (`2.3 [9]`)
  - CharData/comment/PI/CDATA syntax (`2.4`–`2.7`)
  - Prolog/XML declaration/DTD grammar and ordering (`2.8`)
  - Standalone declaration constraints (`2.9`)
  - Element/tag/attribute WF constraints (`3`, `3.1`)
  - Namespace QName invalid forms (`rmt-ns10-*`)
  - XML 1.1 version-interaction tests (`rmt-001`..`rmt-005`)

### Dependencies
- Content is sourced from multiple external suites (James Clark, OASIS/NIST, IBM, Sun, Richard Tobin).
- Test IDs imply linkage to external XML test files/DTD/entity assets elsewhere in `xmlconf` tree.

### Integration role
- Serves as an index/manifest-like reference for Qt’s XML test suite packaging (`qxmlstream` conformance data).
- Enables mapping from spec rule → concrete failing test case for regression coverage and traceability.

### Risks / caveats
- This is a **partial chunk** (starts/ends mid-record), so completeness/order cannot be assumed.
- HTML is legacy and repetitive; fragile if any tooling scrapes by strict formatting.
- Minor text quality issues/typos exist (e.g., “roor”), so descriptions should not be treated as normative spec text.
- Mixed XML1.0/XML1.1 entries in one stream can confuse runners if recommendation filtering is missing.

### Study notes
- Treat `Sections [Rules]` + `Test ID` as primary keys; descriptions are secondary hints.
- Useful grouping for deeper study:
  1. Lexical/name/token constraints (`2.3`)
  2. Markup forms (comment/PI/CDATA) (`2.5`–`2.7`)
  3. Prolog/XMLDecl/DTD ordering and legality (`2.8`, `2.9`)
  4. Element/attribute well-formedness (`3.1`)
- For parser behavior verification, prioritize tests with explicit entity scope labels (`Entities:`), since they often trigger distinct code paths.
