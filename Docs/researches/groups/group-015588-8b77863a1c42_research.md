### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P71/ibm70n01.xml`
- **Purpose:** Negative XML conformance case (`not-wf`) for malformed DTD internal subset content.
- **Important symbols/config:** `<!DOCTYPE root [...]>`, valid `<!ELEMENT>`/`<!ATTLIST>`, then illegal `<root/>` placed inside DTD declarations, plus `<!ENTITY aaa "aString">` and `%` entity declaration.
- **Dependencies:** XML parser must enforce DTD grammar (markup declarations only inside internal subset).
- **Integration role:** Verifies `QXmlStream` rejects structural corruption in prolog before document element parsing.
- **Risks:** Parser implementations that loosely tokenize may accidentally accept embedded element markup in DTD.
- **Study notes:** Good case for checking error location accuracy (should fail at `<root/>` inside subset, not later).

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P71/ibm71n01.xml`
- **Purpose:** Tests missing required whitespace after `ENTITY` keyword.
- **Important symbols/config:** Invalid declaration `<!ENTITYaaa "aString">`; later use `&aaa;`.
- **Dependencies:** Lexer/parser must distinguish declaration keyword token boundaries.
- **Integration role:** Ensures strict parsing of entity declaration syntax in DTD.
- **Risks:** Lenient parsers may interpret this as recoverable and continue.
- **Study notes:** Failure should occur at declaration parsing, before entity reference expansion.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P71/ibm71n02.xml`
- **Purpose:** Tests missing whitespace between entity name and replacement text.
- **Important symbols/config:** Invalid `<!ENTITY aaa"aString">`; `&aaa;` appears in content.
- **Dependencies:** Correct enforcement of `Name S EntityDef` structure.
- **Integration role:** Guards tokenizer/state machine around DTD declaration separators.
- **Risks:** If parser mis-splits tokens, it could misreport as undefined entity instead of declaration error.
- **Study notes:** Useful for validating precise diagnostics for declaration format violations.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P71/ibm71n03.xml`
- **Purpose:** Tests missing `EntityDef` (replacement text/system literal) in entity declaration.
- **Important symbols/config:** Invalid `<!ENTITY aaa>`; `&aaa;` later referenced.
- **Dependencies:** DTD parser must require value part after entity name.
- **Integration role:** Confirms no acceptance of incomplete declarations.
- **Risks:** Error recovery paths might continue and later fail at unresolved reference, masking primary issue.
- **Study notes:** Expected primary failure is malformed declaration, not runtime entity expansion.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P71/ibm71n04.xml`
- **Purpose:** Tests missing entity name in declaration.
- **Important symbols/config:** Invalid `<!ENTITY "aString">`; `&aaa;` appears but never validly declared.
- **Dependencies:** Name parsing and declaration production checks.
- **Integration role:** Ensures parser rejects declaration missing mandatory `Name`.
- **Risks:** Parser may emit secondary undefined-entity errors if declaration error handling is weak.
- **Study notes:** Good for validating parser does not infer names from literals.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P71/ibm71n05.xml`
- **Purpose:** Tests wrong token ordering inside entity declaration.
- **Important symbols/config:** Invalid `<!ENTITY "aString" aaa>` (value before name).
- **Dependencies:** Strict grammar order for entity declarations.
- **Integration role:** Confirms parser is grammar-driven, not heuristic.
- **Risks:** Overly permissive parsers could reorder mentally and accept.
- **Study notes:** Useful to detect “best-effort” DTD parsers that violate XML well-formedness rules.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P71/ibm71n06.xml`
- **Purpose:** Tests case sensitivity of declaration keyword.
- **Important symbols/config:** Invalid lowercase `<!entity aaa "aString">`; XML keywords are case-sensitive.
- **Dependencies:** Lexer must enforce exact uppercase `ENTITY`.
- **Integration role:** Verifies standards-compliant case handling in DTD declarations.
- **Risks:** Case-insensitive tokenization (common bug in non-XML parsers) could incorrectly pass.
- **Study notes:** Clear signal for spec adherence vs. permissive SGML-like behavior.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P71/ibm71n07.xml`
- **Purpose:** Tests missing closing `>` for entity declaration.
- **Important symbols/config:** Unterminated `<!ENTITY aaa "aString"` followed by `]>`.
- **Dependencies:** Parser must detect unterminated markup declarations in DTD.
- **Integration role:** Exercises delimiter handling and prolog state transitions.
- **Risks:** Poor recovery may cascade many downstream errors.
- **Study notes:** Good case for ensuring single, early fatal error reporting.

### `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P71/ibm71n08.xml`
- **Purpose:** Tests missing `!` in declaration opener.
- **Important symbols/config:** Invalid `<ENTITY aaa "aString">` instead of `<!ENTITY ...>`.
- **Dependencies:** Correct distinction between declarations and normal markup in DTD subset.
- **Integration role:** Ensures parser rejects non-declaration markup where declaration required.
- **Risks:** Token confusion could misclassify as element-like markup and defer failure.
- **Study notes:** Complements `ibm70n01.xml` by testing malformed declaration introducer rather than illegal element insertion.
