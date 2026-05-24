### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/xml-1.1/not-wf/P05/ibm05n01.xml`
- **Purpose:** Negative XML 1.1 conformance case; ensures parser rejects a name that includes `U+000B` (VT) in an element name.
- **Key symbols/config:** `<?xml version="1.1" encoding="UTF-8"?>`, internal DTD, `<!ELEMENT BadName<U+000B> EMPTY>`, matching instance tag `<BadName<U+000B>/>`.
- **Dependencies:** XML 1.1 name-token validation in the parser and DTD scanner; test harness expects **not well-formed** result.
- **Integration role:** Part of IBM XML-Test-Suite `not-wf/P05` bucket used by Qt `qxmlstream` auto tests for standards compliance.
- **Risks:** `U+000B` is invisible/control-like and can be stripped or altered by editors/tools, accidentally mutating the test.
- **Study notes:** Confirm failure occurs on invalid `Name` parsing (likely first seen in DTD declaration) rather than later semantic checks.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/xml-1.1/not-wf/P05/ibm05n02.xml`
- **Purpose:** Verifies rejection of element names starting with `U+0300` (combining grave accent).
- **Key symbols/config:** DTD and instance both use `<U+0300>BadName` as the element name start.
- **Dependencies:** Unicode-aware `NameStartChar` rules for XML 1.1; lexer must distinguish combining marks from valid starters.
- **Integration role:** Guards against permissive tokenizer behavior that allows combining marks at name start.
- **Risks:** Glyph may appear detached/ambiguous in many fonts, making manual inspection error-prone.
- **Study notes:** This is specifically a **start-character** boundary test, not a general Unicode acceptance test.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/xml-1.1/not-wf/P05/ibm05n03.xml`
- **Purpose:** Negative case for `U+036F` (combining mark) at the start of an element name.
- **Key symbols/config:** `<!ELEMENT <U+036F>BadName EMPTY>` and `< <U+036F>BadName/>` mirror each other.
- **Dependencies:** Same XML 1.1 `NameStartChar` enforcement path as other P05 files.
- **Integration role:** Boundary coverage near upper end of combining diacritical marks block.
- **Risks:** Unicode normalization/cleanup tooling can silently alter combining characters and invalidate intent.
- **Study notes:** Useful for checking off-by-one/range-end bugs in character-class tables.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/xml-1.1/not-wf/P05/ibm05n04.xml`
- **Purpose:** Ensures parser rejects `U+203F` as the initial character of an element name.
- **Key symbols/config:** Name token begins with undertie (`U+203F`) in both DTD declaration and instance element.
- **Dependencies:** Correct split between characters allowed in `NameChar` vs `NameStartChar`.
- **Integration role:** Prevents accepting connector punctuation in illegal position (start of name).
- **Risks:** Character is visible but uncommon; maintainers may misread it as punctuation noise.
- **Study notes:** Good diagnostic for implementations that reuse one char-class for both start and continuation.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/xml-1.1/not-wf/P05/ibm05n05.xml`
- **Purpose:** Parallel negative test for `U+2040` at name start.
- **Key symbols/config:** DTD and instance tags use `<U+2040>BadName`.
- **Dependencies:** XML 1.1 lexical rules for element/type names; UTF-8 decoding must preserve exact code point.
- **Integration role:** Adjacent-code-point companion to `ibm05n04.xml`, helping catch range-inclusion mistakes.
- **Risks:** Easy to conflate with nearby punctuation code points during editing/review.
- **Study notes:** Pair with `U+203F` case to validate correct inclusive/exclusive boundaries.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/xml-1.1/not-wf/P05/ibm05n06.xml`
- **Purpose:** Rejects element names starting with `U+00B7` (middle dot).
- **Key symbols/config:** Internal DTD plus instance `<·BadName/>`; XML declaration stays 1.1/UTF-8.
- **Dependencies:** Name-start validation for Latin-1 punctuation-like characters.
- **Integration role:** Commonly mishandled character; protects against overly broad acceptance of mid-name chars at position 0.
- **Risks:** Some systems may render/replace middle dot differently, causing accidental character substitution.
- **Study notes:** Another clear `NameStartChar` vs continuation-character test; useful for tokenizer unit-level assertions.
