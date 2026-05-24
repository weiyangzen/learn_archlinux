## FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/valid/P33/ibm33v01.xml`

**Purpose**
- Valid XML conformance sample for `xml:lang` handling.
- Specifically tests a language tag with **language + region subcode** (`en-US`) on an element.

**Important symbols / configuration**
- Internal DTD:
  - `<!ELEMENT book ANY>`: `book` may contain arbitrary content.
  - `<!ATTLIST book xml:lang CDATA #REQUIRED>`: `book` must include `xml:lang`.
- Document instance:
  - `<book xml:lang="en-US">It is written in English</book>`
- Embedded test intent comment: “Tests LanguageID with Langcode - Subcode”.

**Dependencies**
- Depends on XML parser support for:
  - DTD parsing (internal subset),
  - required attribute validation,
  - namespaced attribute name `xml:lang`.
- In Qt context, this is consumed by XML test harnesses under `qxmlstream` conformance runs.

**Integration role**
- Acts as a **known-valid fixture** in the XML Test Suite subtree (`ibm/valid/P33`).
- Helps verify parser acceptance of legal `xml:lang` values with hyphenated subtags and required-attribute enforcement.

**Risks / edge considerations**
- `xml:lang` is declared as `CDATA`, so strict BCP47 token validation is not enforced by DTD typing; parser acceptance here may not imply semantic language-tag validation.
- Test is narrow (single value, single element), so it does not cover inheritance, empty tags, or malformed subtags.

**Study notes**
- Useful baseline when comparing behavior of validating vs non-validating parse modes.
- Pair with nearby invalid fixtures (if present in `ibm/*/P33`) to understand rejection boundaries for `xml:lang`-related cases.
