## Chunk Notes: `xmlconf-20010315.htm` (bytes 524288–786432)

### Purpose
- This chunk is a large catalog segment of **XML conformance negative tests** (`not-wf`/`fail`) grouped by XML spec productions (for example `2.3`, `2.4`, `2.8`, `3.1`, `3.2`, `3.3.1`).
- It appears to act as **metadata/index documentation**: each entry maps rule section(s) to a test case ID and a short failure rationale.

### Important Symbols / Configuration
- Repeating metadata fields:
  - `Sections [Rules]` (spec location + production number like `[23]`, `[51]`)
  - `Test ID` (e.g., `not-wf-sa-...`, `o-p...fail...`, `ibm-not-wf-P..-...xml`)
  - `Collection` (test source suite)
  - optional `Entities` qualifier (`general`, `both`)
- Major source collections represented in this chunk:
  - James Clark XMLTEST cases (18-Nov-1998)
  - OASIS/NIST tests (1-Nov-1998)
  - IBM XML Conformance Test Suite (production-numbered files)
  - Sun Microsystems XML tests
- The coverage here is heavily around:
  - illegal name chars/start chars
  - malformed entity/reference syntax
  - char data/comment/PI/CDATA syntax
  - prolog/XMLDecl/DOCTYPE ordering and grammar
  - element/attribute/tag well-formedness
  - DTD content models (`choice`, `seq`, `mixed`, `AttlistDecl`, `AttType`, `NotationType`, `Enumeration`)

### Dependencies
- Depends on external test assets referenced by `Test ID` naming (mostly `.xml`, sometimes external `.dtd` mentioned in descriptions).
- Depends on XML 1.0 production numbering and WFC constraints; this HTML is meaningful only alongside the spec and actual test files.

### Integration Role
- In the Qt `qxmlstream` test suite tree, this file likely serves as a **reference manifest** for selecting/understanding expected parser failures.
- It provides cross-suite normalization: multiple vendors’/projects’ tests are aligned under shared XML rule numbers.

### Risks / Caveats
- This is a **partial chunk**; entries are cut mid-stream (`ibm-not-wf-P59-...`), so no completeness guarantees.
- Some descriptions include typos/inconsistencies (`roor`, `Entiry`, malformed phrasing), so automation should rely on IDs/sections more than prose.
- Repetitive HTML table structure with minimal semantic markup may make machine parsing brittle.
- Historical datasets (1998/2001 era) may not cover later XML errata nuances.

### Study Notes
- Best way to use this chunk is as a **rule-to-test map**:
  - Start from failing parser behavior.
  - Locate matching production/WFC in `Sections [Rules]`.
  - Pull concrete case by `Test ID` from referenced suite files.
- The chunk is especially valuable for building regression matrices across:
  - tokenization edge cases (`<`, `&`, `]]>`)
  - declaration grammar/order constraints
  - DTD model grammar strictness versus SGML-like permissiveness.
