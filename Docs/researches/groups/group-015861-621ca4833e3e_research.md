### FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/valid/P67/ibm67v01.xml`

**Purpose**
- Valid XML conformance sample (tagged “valid test for P67”) to verify correct handling of:
  - Internal general entity references (`&ge1;`)
  - Decimal character references (`&#65;`, `&#66;`)
  - Their use both in an attribute value and element character data.

**Important symbols / configuration**
- XML declaration: `<?xml version="1.0"?>`
- Internal DTD subset:
  - `<!ELEMENT root (#PCDATA)>`
  - `<!ATTLIST root attr CDATA #REQUIRED>`
  - `<!ENTITY ge1 "xyz">`
- Instance:
  - `<root attr="&ge1;&#65;">` → attribute combines entity + char ref.
  - Body text includes `&ge1; &#66;`.

**Dependencies**
- Depends on XML 1.0 parser support for DTD internal subset parsing.
- Requires general entity and character reference expansion rules.
- In test harness context, depends on Qt XML stream/conformance test loader wiring this file as a **valid** case.

**Integration role**
- Acts as a positive conformance fixture under QtBase XML test suite (`qxmlstream` path).
- Helps ensure parser behavior is correct in both attribute normalization/expansion and element text expansion paths.

**Risks / edge considerations**
- Entity expansion in attributes vs element content can differ in buggy parsers; this case checks both.
- Whitespace/newline around body text may affect exact text-node comparisons if tests assert verbatim text.
- If DTD processing is disabled in runtime parser configuration, expected behavior may diverge from this fixture’s intent.

**Study notes**
- Expected expanded attribute logical value: `xyzA`.
- Expected body logical text contains `xyz B` (with surrounding newline/indentation from source).
- Useful as a minimal fixture when debugging entity/reference handling regressions.
