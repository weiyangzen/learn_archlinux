### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/valid/P18/ibm18v01.xml`

**Purpose**
- Valid XML conformance fixture to verify correct handling of a CDATA section inside element character content.

**Important symbols / configuration**
- XML declaration: `<?xml version="1.0"?>`.
- Internal DTD subset defines:
  - `<!ELEMENT student (#PCDATA)>`
- Document body:
  - `<student>My Name is SnowMan. <![CDATA[This is <normal> text]]> </student>`
- Inline comment states intent: test `CDStart CData CDEnd` tokenization.

**Dependencies**
- Depends on XML 1.0 parsing rules for:
  - DOCTYPE internal subset processing.
  - CDATA section recognition and text emission.
  - `#PCDATA` content model semantics.

**Integration role**
- Part of Qt `qxmlstream` auto-test corpus (XML-Test-Suite import).
- Serves as a **valid** sample ensuring parser emits one logical text stream where CDATA content is treated as literal text, not markup.

**Risks / edge cases**
- Parsers may incorrectly interpret `<normal>` inside CDATA as an element.
- Whitespace before/after CDATA (`...SnowMan. ` and trailing ` </student>`) can affect exact text comparison expectations.
- DTD-aware vs non-validating parser behavior should still keep this document well-formed and acceptable.

**Study notes**
- Expected effective character data for `student` is equivalent to:
  - `My Name is SnowMan. This is <normal> text `
- Good minimal case for verifying lexical boundary handling (normal text + CDATA + trailing space) without nested elements.
