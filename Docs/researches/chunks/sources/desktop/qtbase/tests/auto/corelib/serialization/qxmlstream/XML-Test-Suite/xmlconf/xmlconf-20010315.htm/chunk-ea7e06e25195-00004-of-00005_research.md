## CHUNK Notes: `xmlconf-20010315.htm` (chunk-ea7e06e25195-00004-of-00005)

Source file: [xmlconf-20010315.htm](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/xmlconf-20010315.htm)

- **Purpose**
  - This chunk is a large catalog segment of XML conformance *negative* cases (mostly “not well-formed” / grammar violations), mapping each case to XML spec sections and rule numbers.
  - It acts as metadata/index content for test suites from James Clark, OASIS/NIST, IBM, and Sun.

- **Important symbols / structure**
  - Repeating table records with fields: `Sections [Rules]`, `Test ID`, `Collection`, optional `Entities`, and a short failure description.
  - Dominant `Test ID` families:
    - `not-wf-*` (James Clark)
    - `o-p*fail*` (OASIS/NIST production-rule failures)
    - `ibm-not-wf-P*` (IBM production-focused failures)
    - `sgml*`, `dtd*`, `encoding*`, `decl*` (Sun/targeted grammar cases)
  - Rule areas covered heavily in this chunk: `3.3.x` (ATTLIST/DefaultDecl), `3.4` (conditional sections), `4.1` (entity/char refs), `4.2/4.2.2` (entity declarations, external IDs, NDATA), `4.3.x` (TextDecl/encoding), `4.5`, `4.7`, and appendix `B` character-class cases.

- **Dependencies and integration role**
  - Depends on external XML test collections and their case IDs staying consistent with referenced files.
  - In Qt’s `qxmlstream` test tree, this HTML appears to be reference/index material for conformance coverage and traceability rather than executable logic.
  - Integrates conceptually with parser validation behavior (especially DTD/entity handling), helping map failures back to specific productions.

- **Risk points**
  - Very large, repetitive, non-normalized HTML makes automated parsing brittle.
  - Contains legacy/typo-prone prose (`requried`, `coditionalSect`, mixed capitalization); tools must not rely on description text exactness.
  - Historical XML 1.0-era assumptions may diverge from newer parser modes/configurations.
  - This is a partial chunk; boundaries cut context (starts/ends mid-series), so counts/completeness cannot be inferred here.

- **Study notes**
  - Useful thematic clusters in this chunk:
    - ATTLIST grammar strictness vs SGML-isms
    - Conditional section delimiters/keywords (`INCLUDE`/`IGNORE`)
    - CharRef / EntityRef / PEReference syntax and recursion constraints
    - ExternalID/PublicID/NDATA ordering + whitespace requirements
    - TextDecl/EncodingDecl ordering and `EncName` validity
    - Notation declaration syntax and keyword case sensitivity
  - The long IBM `P85` run is effectively a boundary test matrix for disallowed `BaseChar` code points in PI targets.
