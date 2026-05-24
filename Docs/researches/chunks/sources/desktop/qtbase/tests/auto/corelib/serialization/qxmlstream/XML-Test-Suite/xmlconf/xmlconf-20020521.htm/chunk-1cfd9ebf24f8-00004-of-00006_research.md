### CHUNK: `xmlconf-20020521.htm` (chunk-1cfd9ebf24f8-00004-of-00006)

- **Purpose**
  - This chunk is a metadata-heavy segment of the XML Conformance report page listing mostly **negative (not-well-formed)** test cases.
  - It maps each case to XML spec sections/rules and brief failure intent (what syntax/grammar rule should be rejected).

- **Important symbols/configuration**
  - Repeating fields: `Sections [Rules]`, `Test ID`, `Collection`, optional `Entities`.
  - Key test-id families:
  - `not-wf-sa-*` (James Clark XMLTEST)
  - `ibm-not-wf-Pxx-*` (IBM production-indexed tests)
  - `o-p*fail*` (OASIS/NIST)
  - `sgml*`, `attlist*`, `element*`, `content*` (Sun XML tests)
  - `Entities` markers (`parameter`, `general`) flag entity-related behavior dependencies.

- **Dependencies**
  - Depends on external corpora content referenced by IDs (James Clark, IBM, OASIS/NIST, Sun suites).
  - Depends on XML parser behavior across:
  - DTD parsing
  - XML declaration / `standalone` handling
  - element/tag/attribute tokenization
  - content-model grammar (`choice`, `seq`, `mixed`)
  - entity constraints (including external references).

- **Integration role**
  - Functions as a conformance index for Qt’s `qxmlstream` test suite: a rule-to-test mapping that defines what invalid constructs must be rejected.
  - Useful for traceability from a parser failure to specific XML 1.0 productions/rules.

- **Risks**
  - Many cases hinge on tiny lexical details (case sensitivity, whitespace, separator chars, quote matching), so permissive tokenization can hide defects.
  - Entity-related tests can be environment-sensitive (resolver behavior, external subsets).
  - Corpus is old and manually described; wording/typos exist, so automation should key off IDs/rules, not prose alone.
  - Chunk is partial (ends mid-section 3.4), so coverage context is incomplete here.

- **Study notes**
  - Coverage in this chunk progresses from `2.8/2.9` (DOCTYPE/XMLDecl/standalone) into `3.x`:
  - `3`, `3.1`: start/end tags, attributes, empty-element syntax, illegal markup in content
  - `3.2`, `3.2.1`, `3.2.2`: element/content-model grammar, connector consistency, quantifier placement, mixed-content constraints (`#PCDATA` rules)
  - `3.3`, `3.3.1`, `3.3.2`: ATTLIST/AttDef, attribute types, NOTATION/enumeration syntax, default declaration keywords (`#REQUIRED`, `#IMPLIED`, `#FIXED`)
  - Strong recurring theme: XML rejects SGML-isms (tag minimization, SGML-only attribute/content model forms).
