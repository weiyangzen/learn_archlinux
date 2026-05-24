### FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P05/ibm05n01.xml`
- **Purpose**: Negative well-formedness test for XML Name syntax (production `P05` / `Name` rules).
- **Important symbols/config**: DTD declares and uses element name `.A_name_starts_with.`; root element is `<.A_name_starts_with./>`.
- **Dependencies**: XML parser must enforce XML name-token grammar for both `DOCTYPE` and element tags.
- **Integration role**: Ensures `QXmlStreamReader` rejects names starting with `.` (dot is not a valid `NameStartChar`).
- **Risks**: Accepting this input would indicate spec non-compliance and could mask malformed XML in upstream tooling.
- **Study notes**: Good case to verify parser errors are raised at both DTD declaration and instance element usage.

### FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P05/ibm05n02.xml`
- **Purpose**: Negative test for invalid leading hyphen in XML names.
- **Important symbols/config**: Name `-A_name_starts_With-` used in `DOCTYPE`, `ELEMENT`, and root tag.
- **Dependencies**: Strict `NameStartChar` validation in tokenizer/parser.
- **Integration role**: Confirms parser rejects names starting with `-` even if rest of token would be otherwise name-like.
- **Risks**: Lenient acceptance can cause cross-parser incompatibility and invalid documents passing validation layers.
- **Study notes**: Complements `ibm05n01` by isolating another disallowed leading character class.

### FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P05/ibm05n03.xml`
- **Purpose**: Negative test for names beginning with a digit.
- **Important symbols/config**: Element name `5A_name_starts_with_digit` appears in DTD and root element.
- **Dependencies**: XML lexical rules where digits are allowed in `NameChar` but not at start.
- **Integration role**: Verifies `QXmlStreamReader` distinguishes `NameStartChar` vs `NameChar` correctly.
- **Risks**: Misclassification here is a classic parser bug and can cascade into broken namespace/name handling.
- **Study notes**: Useful regression guard against simplified regex-based name parsing.

### FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P05/ibm05n04.xml`
- **Purpose**: Negative test for illegal non-ASCII character inside a name.
- **Important symbols/config**: Name `illegalChar0f7÷InTheMiddle` includes `÷` (`U+00F7`) in the middle.
- **Dependencies**: Unicode-aware XML name validation (not just ASCII checks).
- **Integration role**: Ensures parser rejects disallowed Unicode code points even when placement is non-leading.
- **Risks**: If accepted, parser may diverge from XML spec and introduce interoperability issues with strict processors.
- **Study notes**: Important for validating full code-point tables used by name scanner logic.

### FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P05/ibm05n05.xml`
- **Purpose**: Negative test for illegal trailing character in a name.
- **Important symbols/config**: Name `illegalNameChar÷` ends with `÷` (`U+00F7`) in DTD and root tag.
- **Dependencies**: Correct enforcement of valid `NameChar` set across entire token, including final position.
- **Integration role**: Guards against parsers that validate only prefix/partial spans of name tokens.
- **Risks**: Partial validation bugs may allow malformed identifiers that later fail in downstream XML tooling.
- **Study notes**: Pairs with `ibm05n04` to cover both mid-token and end-token illegal character placement.
