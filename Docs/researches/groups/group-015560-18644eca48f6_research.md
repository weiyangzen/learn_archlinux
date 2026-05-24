### `ibm55n01.xml` (`.../not-wf/P55/ibm55n01.xml`)

- **Purpose**: Negative XML conformance case for XML 1.0 Production 55 (`AttType`), verifying parser rejection of invalid `<!ATTLIST>` attribute type spelling.
- **Important symbols/configuration**:
  - Internal DTD subset defines:
    - `<!ELEMENT AttrType (#PCDATA)>`
    - `<!ELEMENT a EMPTY>`
    - `<!ATTLIST a att cdata #IMPLIED>`
  - Fault is `cdata` (lowercase) instead of required keyword `CDATA`.
- **Dependencies**: XML parser must parse internal DTD subset and enforce XML keyword case-sensitivity in DTD grammar.
- **Integration role**: Part of IBM XML Test Suite `not-wf/P55`; used by Qt `qxmlstream` auto tests as a must-fail syntax input.
- **Risks**:
  - If DTD parsing is disabled/relaxed, this may not be flagged correctly.
  - Misclassification risk between “well-formedness” and “validity” handling in parser implementation/reporting.
- **Study notes**: XML DTD tokens like `CDATA` are case-sensitive grammar terminals; lowercase form is syntactically illegal.

---

### `ibm55n02.xml` (`.../not-wf/P55/ibm55n02.xml`)

- **Purpose**: Negative case for invalid character sequence in attribute type declaration for Production 55.
- **Important symbols/configuration**:
  - Same structure as above, but ATTLIST uses:
    - `<!ATTLIST a att #CDATA #IMPLIED>`
  - Fault is leading `#` before `CDATA`; `#` is only valid for default declarations (`#IMPLIED`, `#REQUIRED`, `#FIXED`), not attribute type tokens.
- **Dependencies**: DTD tokenizer/parser that distinguishes `AttType` tokens from default-declaration tokens.
- **Integration role**: Ensures parser rejects malformed DTD attribute-type syntax, not just unknown names.
- **Risks**:
  - Weak tokenization could mis-handle `#CDATA` as recoverable text.
  - Error location/message may vary across parser backends, causing brittle assertions if tests over-specify diagnostics.
- **Study notes**: Good example of grammar-position sensitivity: valid lexeme prefix (`#`) becomes invalid in wrong production slot.

---

### `ibm55n03.xml` (`.../not-wf/P55/ibm55n03.xml`)

- **Purpose**: Negative case for wrong keyword casing/shape in `StringType` of Production 55.
- **Important symbols/configuration**:
  - ATTLIST uses:
    - `<!ATTLIST a att CData #IMPLIED>`
  - Fault is mixed-case `CData` instead of exact `CDATA`.
- **Dependencies**: Strict DTD grammar enforcement and case-sensitive keyword matching.
- **Integration role**: Complements `ibm55n01.xml` by testing another incorrect casing variant to prevent permissive matching.
- **Risks**:
  - Parsers with non-standard case-folding could incorrectly accept this.
  - Duplicate-pattern negatives can be under-valued unless harness confirms distinct failure paths.
- **Study notes**: Together with 55n01/55n02, this file forms a focused matrix of `AttType` lexical errors: lowercase, illegal prefix, mixed-case keyword.
