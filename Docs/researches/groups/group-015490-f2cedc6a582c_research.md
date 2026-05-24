### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P14/ibm14n01.xml`

- **Purpose**: Negative XML conformance case for **not-well-formed** character data (folder `not-wf/P14` suggests XML production 14: `CharData`).
- **Important symbols/config**:
  - Internal DTD defines `student` as `(#PCDATA)`.
  - Attribute list: `first` is `CDATA #REQUIRED`, `last` is `CDATA #IMPLIED`.
  - Payload contains `]]>` inside normal text: `My name is Snow ]]> Man`.
- **Dependencies**: Any XML parser/tokenizer used by Qt’s `qxmlstream` test harness; DTD support is present but error is lexical/well-formedness-level.
- **Integration role**: Should be rejected by parser as malformed character data; validates detection of forbidden `]]>` in character data.
- **Risks**:
  - Parser might incorrectly allow `]]>` outside CDATA sections.
  - Test failures may be misread as DTD issues, but core issue is character data tokenization.
- **Study notes**: Compare behavior with true CDATA sections (`<![CDATA[...]]>`) vs plain text where `]]>` is illegal.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P14/ibm14n02.xml`

- **Purpose**: Negative case for illegal `<` in character data.
- **Important symbols/config**:
  - Same `student` DTD/attributes as above.
  - Text contains raw markup start: `My name is Snow <Man `, then closing `</student>`.
- **Dependencies**: XML lexer/parser state machine in `qxmlstream`; DTD is incidental.
- **Integration role**: Ensures parser rejects unescaped `<` in text nodes (must be `&lt;` if literal text intended).
- **Risks**:
  - Parser may attempt recovery and treat `<Man` as malformed element start instead of hard WF error.
  - Ambiguous diagnostics if test framework only checks pass/fail and not error category.
- **Study notes**: Useful for verifying strictness of token boundary handling between text and element markup.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P14/ibm14n03.xml`

- **Purpose**: Negative case for illegal unescaped `&` in character data.
- **Important symbols/config**:
  - Same DTD/attributes.
  - Text contains `Snow&Man` where `&` does not begin a valid entity reference.
- **Dependencies**: Entity-reference parsing in XML tokenizer (`&...;` rules).
- **Integration role**: Confirms parser rejects bare ampersand in text; enforces escaping (`&amp;`) or proper entity syntax.
- **Risks**:
  - Non-strict parsers may accept or normalize invalid ampersands.
  - If external entity handling is disabled, this test still must fail at syntax level.
- **Study notes**: Pair with positive cases using `&amp;` and valid entity refs to confirm expected distinction.
