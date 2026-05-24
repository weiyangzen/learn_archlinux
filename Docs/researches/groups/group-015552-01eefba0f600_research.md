### FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P51/ibm51n01.xml`
- **Purpose**: Negative XML conformance case for DTD mixed-content syntax (XML production 51). Verifies parser rejects invalid token case in `#PCDATA`.
- **Important symbols/config**:
  - Internal subset in `<!DOCTYPE root [...]>`.
  - Invalid declaration: `<!ELEMENT aElement (#pcdata)* >` (`#pcdata` should be uppercase `#PCDATA`).
- **Dependencies**: XML parser with DTD grammar validation enabled; test harness expecting **not well-formed/invalid DTD content model** handling.
- **Integration role**: Guards case-sensitivity correctness in content model keywords.
- **Risks**: Parsers that normalize/ignore case in DTD keywords may falsely accept.
- **Study notes**: Mixed-content grammar is strict; keyword spelling/case is part of conformance.

### FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P51/ibm51n02.xml`
- **Purpose**: Negative case for ordering rule in mixed content.
- **Important symbols/config**:
  - Invalid mixed model: `<!ELEMENT aElement ( a | b|#PCDATA)* >`.
  - `#PCDATA` appears last; in mixed-content form it must appear first.
- **Dependencies**: DTD parser implementing production 51 constraints, not just tokenization.
- **Integration role**: Ensures semantic rule checks beyond superficial syntax.
- **Risks**: Lenient validators may accept any alternation order.
- **Study notes**: Mixed-content form is constrained pattern, not arbitrary choice group.

### FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P51/ibm51n03.xml`
- **Purpose**: Negative case for missing separator in mixed-content list.
- **Important symbols/config**:
  - Invalid model: `<!ELEMENT aElement ( #PCDATA a )* >`.
  - Missing `|` between `#PCDATA` and `a`.
- **Dependencies**: Grammar-level parsing of DTD content particles.
- **Integration role**: Detects malformed alternation constructs.
- **Risks**: Error recovery code could mask grammar violation in strict mode.
- **Study notes**: Useful for testing precise syntax diagnostics near token boundaries.

### FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P51/ibm51n04.xml`
- **Purpose**: Negative case for wrong reserved keyword in mixed content.
- **Important symbols/config**:
  - Invalid declaration: `<!ELEMENT aElement (#CDATA) >`.
  - `#CDATA` is not valid in element content model declarations.
- **Dependencies**: DTD keyword validation table / grammar.
- **Integration role**: Confirms parser distinguishes attribute-type terms vs content-model terms.
- **Risks**: Implementations that conflate DTD contexts may mis-handle.
- **Study notes**: Good cross-check of context-sensitive DTD vocabulary handling.

### FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P51/ibm51n05.xml`
- **Purpose**: Negative case for missing required repetition operator in mixed content.
- **Important symbols/config**:
  - Invalid model: `<!ELEMENT aElement ( #PCDATA | a ) >`.
  - Mixed-content pattern requires trailing `*` after `)`.
- **Dependencies**: Parser enforcing exact mixed-content production form.
- **Integration role**: Ensures strict rule that mixed content is repeatable (`*`) form.
- **Risks**: Parser might incorrectly accept as regular choice content model.
- **Study notes**: Highlights distinction between mixed and children content models.

### FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P51/ibm51n06.xml`
- **Purpose**: Negative syntax case for delimiter misuse in mixed-content declaration.
- **Important symbols/config**:
  - Invalid fragment: `<!ELEMENT aElement ( #PCDATA | a ]* >`.
  - `]` used where `)` is expected.
- **Dependencies**: Low-level tokenizer + parser state machine for DTD declarations.
- **Integration role**: Tests bracket matching and robust DTD syntax rejection.
- **Risks**: Poor delimiter checking can cascade into misleading downstream parse states.
- **Study notes**: Useful for validating clean fatal-error behavior on structural delimiter faults.

### FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P51/ibm51n07.xml`
- **Purpose**: Negative case for incomplete mixed-content construct.
- **Important symbols/config**:
  - Invalid declaration: `<!ELEMENT aElement ( #PCDATA *>`.
  - Missing closing `)` and malformed placement of `*`.
- **Dependencies**: DTD parser that handles premature termination/incomplete groups.
- **Integration role**: Ensures malformed, truncated mixed-content models are rejected deterministically.
- **Risks**: Error recovery may produce inconsistent error location/classification.
- **Study notes**: Good boundary case for parser robustness against unbalanced group syntax.
