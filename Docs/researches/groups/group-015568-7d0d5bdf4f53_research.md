### `ibm59n01.xml`
- **Purpose**: Negative XML conformance case for XML Production 59 (enumerated attribute type in `ATTLIST`), marked under `not-wf`.
- **Key symbols/config**:
  - Internal DTD subset defines `<!ATTLIST one attr () #IMPLIED>`.
  - The enumeration is empty `()`, which is syntactically invalid.
- **Dependencies**:
  - XML parser path that validates DTD attribute-list grammar (internal subset parsing).
- **Integration role**:
  - Used by Qt `qxmlstream` XML-Test-Suite import to confirm parser rejects malformed `ATTLIST` declarations.
- **Risks**:
  - If DTD grammar checks are skipped/relaxed, parser could incorrectly accept invalid enumerations.
- **Study notes**:
  - This targets the “required content inside enumeration parentheses” rule.

### `ibm59n02.xml`
- **Purpose**: Negative syntax case for Production 59.
- **Key symbols/config**:
  - `<!ATTLIST one attr (enum #IMPLIED>` is missing the closing `)` for enumeration.
- **Dependencies**:
  - DTD tokenizer/parser handling parenthesis balance in attribute type declarations.
- **Integration role**:
  - Regression guard for bracket/parenthesis matching errors in DTD parsing.
- **Risks**:
  - Unterminated groups may cascade into misleading downstream parse state if error recovery is weak.
- **Study notes**:
  - Focuses on delimiter closure correctness before `#IMPLIED`.

### `ibm59n03.xml`
- **Purpose**: Negative case for incorrect separator inside enumerated attribute values.
- **Key symbols/config**:
  - `<!ATTLIST one attr (enum,two) #IMPLIED>` uses `,` instead of required `|`.
- **Dependencies**:
  - Parser support for exact grammar of XML enumerations (`Nmtoken ('|' Nmtoken)*` pattern).
- **Integration role**:
  - Ensures parser enforces exact token separator rules, not “close enough” list parsing.
- **Risks**:
  - Accepting comma-separated lists would violate XML conformance and hide invalid producer output.
- **Study notes**:
  - Good example of “near-valid” syntax that must still fail.

### `ibm59n04.xml`
- **Purpose**: Negative case for illegal quoting in enumeration declaration.
- **Key symbols/config**:
  - `<!ATTLIST one attr ("enum") #IMPLIED>` places quotes around enumeration token.
- **Dependencies**:
  - DTD grammar checks for valid `Nmtoken` values inside enumeration.
- **Integration role**:
  - Verifies parser rejects string-literal style tokens where name tokens are required.
- **Risks**:
  - Lenient parsing here can blur distinction between attribute defaults and attribute type declarations.
- **Study notes**:
  - Distinguishes lexical form of enumeration members from quoted literals.

### `ibm59n05.xml`
- **Purpose**: Negative case for missing opening delimiter in enumerated attribute type.
- **Key symbols/config**:
  - `<!ATTLIST one attr enum) #IMPLIED>` lacks opening `(` before value list.
- **Dependencies**:
  - DTD parser’s structural validation for enumeration start/end markers.
- **Integration role**:
  - Confirms parser catches malformed attribute type framing early.
- **Risks**:
  - Parser may misclassify tokens (`enum` as another type/symbol) if grammar branch logic is weak.
- **Study notes**:
  - Tests strict requirement that enumeration must be parenthesized.

### `ibm59n06.xml`
- **Purpose**: Another negative delimiter-structure case for Production 59.
- **Key symbols/config**:
  - Same malformed declaration form as `ibm59n05.xml`: `attr enum) #IMPLIED` (no opening `(`).
- **Dependencies**:
  - Same DTD enumeration grammar path as above; likely intended as variant/duplicate in upstream suite labeling.
- **Integration role**:
  - Reinforces rejection behavior consistency across similar malformed inputs.
- **Risks**:
  - Duplicate-style cases can hide if harness deduplicates by content instead of file identity; each case should still be executed.
- **Study notes**:
  - Treat as separate corpus item even if structurally similar; test harness coverage may be filename-driven.
