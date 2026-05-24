### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/invalid/P60/ibm60i01.xml`
- **Purpose**: Invalidity case for XML DTD default declaration rules (Production 60), specifically `#REQUIRED` attributes.
- **Key symbols/config**:
  - `<!ATTLIST one chapter CDATA #REQUIRED>`
  - `<!ATTLIST two chapter CDATA #REQUIRED>`
  - Instance has `<two></two>` with missing required `chapter`.
- **Dependencies**: Requires DTD-aware validity checking (not just well-formedness).
- **Integration role**: Negative conformance input in IBM XML test suite used by Qt’s XML stream test corpus.
- **Risks**:
  - A non-validating parser may accept this, causing false “pass” if harness expectations are not mode-aware.
  - Error reporting may differ by parser (missing required attribute location/message).
- **Study notes**: Good probe for per-element required-attribute enforcement where sibling element satisfies requirement but another does not.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/invalid/P60/ibm60i02.xml`
- **Purpose**: Invalidity case for `#FIXED` default constraints.
- **Key symbols/config**:
  - `<!ATTLIST one chapter CDATA #FIXED "Introduction">`
  - Instance sets `<one chapter="JavaBeans">`, conflicting with fixed value.
- **Dependencies**: DTD validity enforcement of fixed attribute values.
- **Integration role**: Regression check that validators reject explicit values differing from `#FIXED` declaration.
- **Risks**:
  - Parsers that normalize but do not validate may not flag this.
  - Some tools may phrase this as attribute value constraint violation vs default-decl violation.
- **Study notes**: Distinguishes “attribute present” from “attribute value constrained”; both must be checked.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/invalid/P60/ibm60i03.xml`
- **Purpose**: Invalid DTD declaration where an attribute default value violates declared enumerated type.
- **Key symbols/config**:
  - `<!ATTLIST attr value (a|b) "c">`
  - Enumerated allowed values are `a` or `b`; default is `"c"` (illegal).
- **Dependencies**: Validator must parse and validate DTD internal subset declarations themselves.
- **Integration role**: Ensures failure can occur at declaration-validation stage even without instance use of that attribute.
- **Risks**:
  - Implementations that defer/skip DTD declaration validation may miss this.
  - Harness must treat DTD schema-level invalidity as test failure condition.
- **Study notes**: Important example that invalidity is in the declaration, not document element instances.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/invalid/P60/ibm60i04.xml`
- **Purpose**: Invalid DTD default where lexical form violates `NMTOKEN` constraints.
- **Key symbols/config**:
  - `<!ATTLIST nametoken namevalue NMTOKEN "@#$">`
  - Default value includes characters invalid for `NMTOKEN`.
- **Dependencies**: Correct XML Name/Nmtoken lexical checker during DTD attribute-default processing.
- **Integration role**: Negative lexical-validation case for typed attribute defaults in conformance suite.
- **Risks**:
  - Tokenization/character-class bugs can cause false acceptance.
  - Unicode/classification differences across implementations may affect edge-case behavior (less likely here due to obvious ASCII symbols).
- **Study notes**: Complements `ibm60i03.xml` by testing lexical type validity rather than enumerated membership.
