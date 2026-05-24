### FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/valid/P36/out/ibm36v01.xml`

**Purpose**  
Provides a minimal “valid” XML sample for qxmlstream/XML conformance testing, specifically exercising an `xml:lang` attribute value (`i-BS-ABCD`) on a single `book` element.

**Important symbols / configuration**  
- Element: `<book>`  
- Attribute under test: `xml:lang="i-BS-ABCD"`  
- Text payload: `It is written in English`  
- No XML declaration, namespaces, DTD, or schema in this fixture (intentionally minimal).

**Dependencies**  
- Relies on XML parser support for the reserved `xml` prefix and `xml:lang` handling.  
- Consumed by QtBase test infrastructure in `qxmlstream` and the embedded XML Test Suite layout.

**Integration role**  
- Acts as a golden “valid output” fixture in the IBM `P36` test bucket (`valid/.../out/`).  
- Used to verify parser acceptance/round-trip behavior for this language-tag form without extra document complexity.

**Risks / edge cases**  
- Language-tag validity rules can vary across implementations/versions; parser behavior may differ if stricter BCP47 validation is applied.  
- Because the file is tiny, failures likely indicate `xml:lang` token validation/parsing logic rather than general XML structure issues.

**Study notes**  
- Compare with sibling `P36` input/expected files to understand exact normalization/assertion semantics in this test family.  
- If this test fails, inspect qxmlstream handling of `xml:lang` lexical validation separately from namespace resolution.
