### FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P12/ibm12n01.xml`

- **Purpose**: Negative XML conformance case (`not-wf`) to ensure parser rejects malformed `PUBLIC` identifier syntax in an internal DTD entity declaration.
- **Important symbols/configuration**:
  - XML declaration: `<?xml version="1.0"?>`
  - Internal subset defines `student` as `(#PCDATA)`.
  - Problematic declaration: `<!ENTITY info PUBLIC "..\info.dtd>` (unterminated quote / malformed literal).
  - Document body references `&info;`.
- **Dependencies**:
  - Mentions external identifier target `..\info.dtd`, but malformed declaration should fail before any valid external entity resolution.
- **Integration role**:
  - Part of Qt `qxmlstream` XML-Test-Suite ingestion; expected outcome is parse failure (not well-formed).
- **Risks / parser edge cases**:
  - Parser might incorrectly continue tokenization and attempt entity resolution.
  - Quote-termination handling in DTD scanner is the main stress point.
- **Study notes**:
  - Useful for validating strict DTD lexical error handling before expansion of `&info;`.

### FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P12/ibm12n02.xml`

- **Purpose**: Negative case targeting invalid `PubidLiteral` construction in `PUBLIC` external ID.
- **Important symbols/configuration**:
  - Same base structure (`student` element, internal subset).
  - Problematic declaration: `<!ENTITY info PUBLIC '..\info'.dtd'>`
    - Broken quoting structure.
    - `\` and quote placement make literal syntactically invalid.
  - `&info;` usage in content.
- **Dependencies**:
  - Nominal `..\info.dtd`-like reference appears, but declaration syntax is invalid, so external dependency should not be consumed.
- **Integration role**:
  - Confirms qxmlstream rejects malformed public identifier forms, not just missing quote terminators.
- **Risks / parser edge cases**:
  - Lenient parsers may mis-split tokens and accept portions incorrectly.
  - Error location/reporting consistency can vary across parsers.
- **Study notes**:
  - Complements other P12 files by testing malformed quoting pattern rather than a simple unclosed literal.

### FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P12/ibm12n03.xml`

- **Purpose**: Negative well-formedness case similar to `ibm12n01`, with malformed `PUBLIC` literal using single-quote form.
- **Important symbols/configuration**:
  - Same `student` DTD/content scaffold.
  - Problematic declaration: `<!ENTITY info PUBLIC '..\info.dtd>` (unterminated single-quoted literal).
  - `&info;` in element text.
- **Dependencies**:
  - References `..\info.dtd` textually; parser should fail before legitimate external entity handling.
- **Integration role**:
  - Verifies quote-style-independent rejection (single-quote malformed literal path).
- **Risks / parser edge cases**:
  - Potential inconsistent behavior between single- and double-quote scanner branches.
  - Duplicate-like tests can hide subtle branch-specific lexer bugs; this file helps guard that.
- **Study notes**:
  - Compare error behavior with `ibm12n01` to confirm consistent diagnostics across quote styles.
