### FILE: `ibm46n01.xml`
- **Purpose:** Negative XML test case for DTD `<!ELEMENT ...>` content-spec keyword handling.
- **Important symbols/configuration:** Internal subset declares `<!ELEMENT aElement empty>` (lowercase `empty`).
- **Dependencies:** XML 1.0 DTD parser behavior (case-sensitive reserved keywords), Qt `qxmlstream` conformance harness.
- **Integration role:** In `not-wf/P46`, it should be rejected while parsing the DOCTYPE subset, validating strict keyword recognition.
- **Risks:** A permissive parser might incorrectly accept lowercase keyword forms, masking standards non-conformance.
- **Study notes:** Valid keyword is `EMPTY` (exact case); this file isolates case error only.

### FILE: `ibm46n02.xml`
- **Purpose:** Companion negative case for mixed-case reserved keyword rejection.
- **Important symbols/configuration:** `<!ELEMENT aElement Empty >` uses `Empty` instead of `EMPTY`.
- **Dependencies:** Same DTD tokenization/case-sensitivity path in XML parser.
- **Integration role:** Ensures parser does not normalize keyword case in DTD declarations.
- **Risks:** If parser uppercases tokens implicitly, this malformed declaration may slip through.
- **Study notes:** Useful to distinguish strict lexical matching from forgiving/HTML-like behavior.

### FILE: `ibm46n03.xml`
- **Purpose:** Negative test for wrong-case `ANY` keyword in element declaration.
- **Important symbols/configuration:** `<!ELEMENT aElement Any>` uses `Any`.
- **Dependencies:** XML DTD grammar for `contentspec` (`EMPTY | ANY | Mixed | children`).
- **Integration role:** Verifies failure path for invalid reserved-word casing in the `ANY` branch.
- **Risks:** Non-strict parser could accept mixed-case and break interoperability expectations.
- **Study notes:** Mirrors `EMPTY` tests but targets the second legal keyword in this grammar slot.

### FILE: `ibm46n04.xml`
- **Purpose:** Negative test for lowercase `any` in content spec.
- **Important symbols/configuration:** `<!ELEMENT aElement any >`.
- **Dependencies:** Same DOCTYPE/internal-subset parsing logic as other P46 files.
- **Integration role:** Redundant-by-design coverage for lowercase variant to catch case-folding bugs.
- **Risks:** Locale/case-folding or relaxed lexer implementations may incorrectly accept it.
- **Study notes:** Together with `ibm46n03.xml`, checks both mixed and full lowercase misuse of `ANY`.

### FILE: `ibm46n05.xml`
- **Purpose:** Negative test for illegal token in element content spec (bogus type).
- **Important symbols/configuration:** `<!ELEMENT aElement #CDATA>`; `#CDATA` is not legal in `<!ELEMENT ...>`.
- **Dependencies:** XML DTD grammar distinction between element declarations and attribute-list type system.
- **Integration role:** Confirms parser rejects cross-context token misuse (`#CDATA` belongs to attribute typing concepts, not element contentspec).
- **Risks:** Grammar confusion between `<!ELEMENT>` and `<!ATTLIST>` parsing could produce false acceptance or misleading errors.
- **Study notes:** Strong discriminator test for parser state/production correctness, not just keyword casing.
