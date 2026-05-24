## FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P25/ibm25n01.xml`

**Purpose**
- Negative XML conformance test: ensures parser rejects a malformed XML declaration in the `version` pseudo-attribute comparison operator.

**Important symbols/configuration**
- XML declaration: `<?xml version=='1.0' ?>`
- Root DTD setup:
  - `<!DOCTYPE doc [ <!ELEMENT doc EMPTY> ]>`
- Document element: `<doc/>`
- Fault trigger: `==` used instead of required `=` after `version`.

**Dependencies**
- Depends on XML parser behavior for XML declaration tokenization and well-formedness checks (no code dependency in file itself).
- Used by Qt `qxmlstream` XML-Test-Suite harness via repository path conventions (`not-wf/P25`).

**Integration role**
- Acts as a fixture in the “not well-formed” set; expected outcome is parse failure before/at declaration processing.

**Risks**
- Low maintenance risk; tiny fixture.
- Main risk is harness misclassification (if expected-fail metadata is wrong, test signal becomes noisy).

**Study notes**
- This case isolates operator syntax error in declaration (`==`) while keeping rest of document structurally minimal/valid.

---

## FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P25/ibm25n02.xml`

**Purpose**
- Negative XML conformance test: validates rejection when declaration uses an invalid keyword/operator form (`eq`) in `version` assignment.

**Important symbols/configuration**
- XML declaration: `<?xml version eq '1.0' ?>`
- Root DTD setup:
  - `<!DOCTYPE doc [ <!ELEMENT doc EMPTY> ]>`
- Document element: `<doc/>`
- Fault trigger: `eq` token used where `=` is required.

**Dependencies**
- Same parser-level dependency: correct lexical/syntactic enforcement for XML declaration grammar.
- Consumed by XML conformance test harness under `not-wf/P25`.

**Integration role**
- Companion to `ibm25n01.xml`; broadens malformed declaration coverage with a different invalid token class.

**Risks**
- Low direct risk; deterministic malformed input.
- Potential overlap/redundancy risk is acceptable in conformance suites to catch parser edge handling differences.

**Study notes**
- Useful contrast test: `ibm25n01` checks symbolic misuse (`==`), this file checks textual token misuse (`eq`).
