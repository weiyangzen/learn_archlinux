## Chunk Notes: `xmlconf-20020521.htm` (chunk `chunk-1cfd9ebf24f8-00005-of-00006`)

### Purpose
This chunk is a catalog segment of XML conformance **negative tests** (`not-wf`) in the XML test suite index HTML. It documents what each testcase is intended to violate, mainly around XML 1.0 productions/WFCs for conditional sections, entities, references, declarations, encoding names, and notation declarations.

### Important Symbols / Configuration
- Repeating metadata schema per testcase:
  - `Sections [Rules]`
  - `Test ID`
  - `Entities` (sometimes: `parameter`, `general`, `both`)
  - `Collection` (IBM, James Clark, Sun, OASIS/NIST)
  - Free-text description of the violation
- Key testcase ID families in this chunk:
  - `ibm-not-wf-P62..P85-*`
  - `not-wf-sa-*`, `not-wf-not-sa-*`, `not-wf-ext-sa-*`
  - `o-pXXfailY` (OASIS/NIST)
  - `cond*`, `dtd*`, `encoding*` (Sun)
- Section ranges covered here include `3.4`, `4.1`, `4.2`, `4.2.2`, `4.3.1`, `4.3.2`, `4.3.3`, `4.5`, `4.7`, and Appendix `B.`.

### Dependencies
- Descriptions reference external fixture files (`*.dtd`, `*.ent`) tied to each testcase ID.
- Semantic dependency on XML 1.0 grammar/WFC rules (case sensitivity, delimiter balance, entity declaration/usage order, recursion constraints, encoding name grammar).
- Some notes explicitly depend on parser mode distinctions (e.g., non-validating parser behavior around external parameter entities).

### Integration Role
- Acts as a human-readable manifest/spec for expected failures in the bundled XML conformance corpus under Qt’s `qxmlstream` test assets.
- Supports mapping testcase IDs to expected parser outcomes (well-formedness failure reasons), useful for regression auditing and triage.

### Risks / Quality Concerns
- Legacy HTML and textual normalization artifacts (e.g., `]](greater than)`) can make machine parsing brittle.
- Apparent typos/inconsistencies exist (example pattern: `P71-ibm70n01`), so ID-based automation should validate against actual file presence.
- High repetition (especially Appendix `B.` BaseChar invalid-codepoint cases) can inflate runtime without adding much new logic coverage.
- Some cases encode nuanced spec behavior; misclassifying validating vs non-validating expectations can produce false failures.

### Study Notes
- Major thematic blocks in this chunk:
  - **3.4 conditional sections**: `INCLUDE/IGNORE` keyword case, delimiters, ordering, termination.
  - **4.1 references/entities**: `CharRef`, `EntityRef`, `PEReference` syntax, declaration-before-use, recursion, parsed vs unparsed entity constraints.
  - **4.2 / 4.2.2 declarations**: `EntityDecl`, `PEDecl`, `ExternalID`, `NDATA`, spacing/order/case rules.
  - **4.3.x external parsed entities & encoding**: `TextDecl` placement/fields, mandatory `encoding`, `EncName` character legality.
  - **4.7 notation/public IDs**: `NotationDecl` and `PublicID` syntax/order/required fields.
  - **Appendix B**: exhaustive invalid `BaseChar` leading-character cases for PI targets.
