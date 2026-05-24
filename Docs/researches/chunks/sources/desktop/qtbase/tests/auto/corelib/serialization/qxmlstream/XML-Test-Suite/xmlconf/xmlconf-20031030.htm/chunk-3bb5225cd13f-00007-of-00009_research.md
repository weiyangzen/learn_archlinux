## CHUNK Notes: `xmlconf-20031030.htm` (chunk-3bb5225cd13f-00007-of-00009)

### Purpose
This chunk is a catalog segment of XML conformance test cases (mostly **negative / not-well-formed**), used to document expected parser failures across XML grammar areas: conditional sections, entity/char references, declarations, external IDs, encoding declarations, text declarations, and notation declarations.

### Important Symbols / Configuration
- Repeating metadata schema per case:
  - `Sections [Rules]` (spec section + production/rule index)
  - `Test ID` (e.g., `ibm-not-wf-P66-ibm66n12.xml`, `not-wf-sa-093`, `o-p75fail6`)
  - `RECOMMENDATION` (`XML1.0` or `XML1.1`)
  - `Entities` (`general`, `parameter`, `both`) when relevant
  - `Collection` (IBM, James Clark, Sun, OASIS/NIST, Richard Tobin suites)
  - Free-text assertion/expected failure reason
- Naming families encode provenance and intent:
  - `ibm-not-wf-Pxx-*`: IBM production-specific malformed cases
  - `not-wf-sa-*` / `not-wf-not-sa-*`: James Clark well-formedness/standalone related failures
  - `o-pXXfail*`: OASIS/NIST production-failure probes
  - `rmt-*`: Richard Tobin namespace/XML1.1-focused cases

### Dependencies
- Depends on many external test assets referenced by ID/descriptions:
  - `.xml` primary cases
  - linked DTD/entity files (`.dtd`, `.ent`) for PE/GE recursion, TextDecl, ExternalID, NDATA, notation checks
- Semantically depends on XML 1.0/1.1 spec productions in sections `3.4`, `4.1`, `4.2`, `4.2.2`, `4.3.1`, `4.3.2`, `4.3.3`, `4.3.4`, `4.5`, `4.7`.

### Integration Role
- Serves as a human-readable manifest/index for the XML-Test-Suite included under Qt’s `qxmlstream` tests.
- Likely used for traceability and mapping expected parser behavior (fail/pass reason) rather than as executable test logic itself.

### Risks / Quality Concerns
- This is a **partial chunk** (starts/ends mid-entry), so full case continuity is not visible.
- Mixed XML1.0/XML1.1 cases with similarly named IDs can cause expectation mismatches if harness version handling is wrong.
- Some descriptions have typos/inconsistent phrasing (`STage`, `texlDecl`, capitalization variants), so tooling should not rely on prose strings.
- A few entries appear terse or truncated (e.g., lone “Tests”), indicating potential doc incompleteness in source.

### Study Notes
- Dominant failure themes in this chunk:
  - delimiter balance/termination (`]]>`, `;`, required whitespace)
  - entity declaration/use ordering and recursion bans
  - illegal character references and invalid code points
  - strict keyword case (`INCLUDE`, `IGNORE`, `PUBLIC`, `SYSTEM`, `NDATA`)
  - XML1.0 vs XML1.1 character legality and external-entity version interactions
- Best way to use this chunk in research is to group cases by `Sections [Rules]` and then compare parser behavior by suite/family (`ibm`, `not-wf-sa`, `o-p*`, `rmt`).
