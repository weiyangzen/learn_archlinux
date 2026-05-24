## FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/valid/P59/ibm59v01.xml`

### Purpose
Positive syntax/validity fixture for XML 1.0 DTD **Production 59** (enumerated attribute type grammar). It stresses legal whitespace/token formatting in enumeration declarations.

### Important symbols / configuration
- `<!DOCTYPE test [...]>` internal subset defines:
  - Elements: `test`, `one`, `two`, `enum`
  - Multiple `ATTLIST` declarations targeting `attr` with enumeration forms, e.g.:
    - `(one)`
    - `(one|two)`
    - `(one| two)`
    - `(enum )`
    - `( one | two | enum)`
- Marked as positive by comment: `syntax test for Production 59`.
- Document body only contains text under `<test>`; declared attrs/elements are mostly for DTD grammar coverage.

### Dependencies
- XML parser must process internal DTD subsets and attribute-list declarations.
- Depends on XML 1.0 enumeration-token parsing rules, especially whitespace handling around `|` and tokens.

### Integration role
- Acts as a conformance input in Qt’s `qxmlstream` XML test suite (`xmlconf/ibm/valid/P59`), validating acceptance of legal enumeration declaration syntax variants.

### Risks / edge cases
- Duplicate `ATTLIST two attr ...` declarations may trigger parser-specific behavior if duplicate attribute declarations are treated strictly.
- If a parser has non-compliant whitespace normalization in DTD enum parsing, this file can expose false rejects.

### Study notes
- Focus on lexical grammar acceptance, not runtime attribute-value checking (no `two` element instance using `attr` appears).
- Useful to compare with negative P59 cases to isolate which whitespace/token patterns are disallowed.

---

## FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/valid/P59/ibm59v02.xml`

### Purpose
Positive validity test for Production 59 showing that an attribute declared as an enumeration accepts a matching token value in instance data.

### Important symbols / configuration
- DTD:
  - `<!ELEMENT num EMPTY>`
  - `<!ATTLIST num value (one|two) #IMPLIED>`
- Instance:
  - `<num value = "one"></num>` uses declared token `one`.
- Embedded explanatory text confirms intent: value matches one of declared Nmtoken alternatives.

### Dependencies
- XML parser + DTD validator behavior for enumeration-typed attributes.
- Requires comparison of literal attribute value against declared enumeration set.

### Integration role
- Conformance check in Qt XML stream test corpus ensuring parser/validator accepts valid enumerated attribute values.

### Risks / edge cases
- If test harness runs in non-validating mode, this may only test well-formedness, not full validity semantics.
- Minimal coverage: only one accepted token (`one`), no boundary cases like invalid token, case mismatch, or whitespace-padded values.

### Study notes
- Good baseline “known-good” for enum attribute matching.
- Pair with invalid-value tests to verify rejection path and error reporting quality.
