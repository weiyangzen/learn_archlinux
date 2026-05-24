### CHUNK Notes: `xmlconf-20020521.htm` (chunk `00002/00006`)

**Purpose**
- This chunk is a large catalog segment of XML conformance tests, not executable code.
- It documents test metadata in repeated table records: `Sections [Rules]`, `Test ID`, `Collection`, and a short behavior description.
- It spans multiple conformance classes: valid documents, invalid (VC violations), and not-well-formed (fatal WFC/grammar errors).

**Important Symbols / Structure**
- Repeated schema-like fields: `Test ID`, `Collection`, `Sections [Rules]`.
- Named anchors mark major transitions: `name="invalid"` and later `name="not-wf"`.
- Rule references map to XML 1.0 productions/constraints (examples: `P61`, `[56]`, `[62]`, `VC: ...`).
- Frequent marker: “There is an output test associated with this input file.”

**Key Coverage in This Chunk**
- DTD attribute declaration semantics: `IDREFS`, `ENTITY`, `ENTITIES`, `CDATA`, `#IMPLIED`, `#FIXED`.
- Conditional sections and PE behavior: `INCLUDE`/`IGNORE`, whitespace sensitivity, nesting constraints.
- Entity/reference behavior: `CharRef`, `EntityRef`, external/internal entities, PE expansion timing, replacement text legality.
- Encoding and text-declaration coverage: UTF-8/UTF-16, endian-specific tests, non-ASCII/Japanese character handling.
- Notation and external IDs: `NOTATION`, `NDataDecl`, declared-notation constraints.
- Invalid and not-well-formed suites: root element type, attribute tokenized types, duplicate declarations, improper PE/group nesting, prolog/document-structure errors, illegal chars.

**Dependencies / External Inputs**
- Depends on external test corpora referenced by name:
  - James Clark XMLTEST
  - IBM XML Conformance Test Suite
  - OASIS/NIST tests
  - Sun Microsystems XML tests
  - Fuji Xerox Japanese text tests
- Depends conceptually on XML 1.0 spec numbering and errata tags.

**Integration Role (in repo context)**
- Located under Qt’s `qxmlstream` test suite assets; acts as a conformance manifest/documentation layer for parser behavior expectations.
- Useful for traceability: mapping concrete test files to XML spec clauses and expected error class (valid/invalid/not-wf).

**Risks / Quality Observations**
- This is static legacy HTML (dated suite), so modern XML version/errata drift is possible.
- Contains visible typos/inconsistencies in descriptions (e.g., misspellings like `invludeSect`, `ignireSect`), so text should not be treated as normative over the actual test files.
- Chunk is partial (starts/ends mid-record), so full interpretation requires adjacent chunks.

**Study Notes**
- Treat this file as an index, not as oracle for parser semantics; validate against actual XML inputs/expected outputs.
- For parser debugging, use `Test ID + Sections [Rules]` as the fastest lookup key.
- Separate failures by class early: VC failures vs WFC/grammar fatal errors; this chunk explicitly mixes both categories after anchor transitions.
