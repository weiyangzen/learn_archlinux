### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P09/ibm09n01.xml`
- **Purpose**: Negative XML conformance case for **invalid internal entity value** in DTD.
- **Important symbols/config**:
  - `<!ENTITY FullName "Snow%Man">`
  - Root element: `<student>` with `#PCDATA`.
- **Why invalid**: Raw `%` inside `EntityValue` is not legal unless part of a valid parameter-entity/reference form.
- **Dependencies**: XML 1.0 DTD parsing rules (`EntityValue`, entity/reference tokenization).
- **Integration role**: Ensures `qxmlstream` rejects malformed DTD entity declarations in the IBM `not-wf/P09` suite.
- **Risks**: If parser runs with DTD/entity processing relaxed/disabled, this case may not fail where expected.
- **Study notes**: Failure should occur while reading DOCTYPE internal subset, before normal content parsing.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P09/ibm09n02.xml`
- **Purpose**: Negative test for invalid `&` usage inside entity declaration value.
- **Important symbols/config**:
  - `<!ENTITY FullName "Snow&Man">`
- **Why invalid**: `&` in `EntityValue` must begin a valid `Reference` (e.g., `&name;`); `&Man"` is malformed.
- **Dependencies**: XML reference grammar and DTD scanner correctness.
- **Integration role**: Verifies strict entity-literal validation in `qxmlstream` test corpus.
- **Risks**: Lenient recovery implementations might accept or mis-tokenize this.
- **Study notes**: Good discriminator for parser behavior around partial/unterminated references inside DTD literals.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P09/ibm09n03.xml`
- **Purpose**: Negative test for broken quoting in entity value.
- **Important symbols/config**:
  - `<!ENTITY FullName "Snow"Man">`
- **Why invalid**: The second `"` closes the literal early; trailing `Man">` makes declaration syntactically invalid.
- **Dependencies**: DTD declaration parsing, quote-delimited literal handling.
- **Integration role**: Checks parser does not tolerate unescaped quote injection in entity values.
- **Risks**: Error position/reporting can vary by parser implementation.
- **Study notes**: Useful for validating lexical boundary handling in DTD tokenizer.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P09/ibm09n04.xml`
- **Purpose**: Negative test for unterminated entity literal in DTD.
- **Important symbols/config**:
  - `<!ENTITY FullName "SnowMan>` (missing closing quote)
- **Why invalid**: Entity value string is not closed before declaration terminator.
- **Dependencies**: DTD lexical state machine for quoted literals and declaration end.
- **Integration role**: Confirms parser raises well-formedness error on incomplete entity declarations.
- **Risks**: Some parsers may cascade into secondary errors after this primary syntax break.
- **Study notes**: Helps distinguish robust “first-fault” handling vs noisy follow-on parse failures.
