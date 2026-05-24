# Research: sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/misc/simpleltinentval.xml

Source group: `group-015624-7b3174370a54`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/misc/432gewf.xml`

- **Purpose:** Negative well-formedness case for internal general entities (GE), targeting XML 1.0 Section 4.3.2 behavior.
- **Important symbols/config:**
- `<!ENTITY gewithElemnetDecl "<!ELEMENT bogus ANY>">` embeds a markup declaration string inside GE replacement text.
- Internal DTD declares `student` element and required attribute `att1`.
- Document instance: `<student att1="ibm">...`.
- Includes PI `<?MyInstruct ...?>`.
- **Dependencies:** Exercises parser support for DOCTYPE internal subset, entity declaration parsing, and GE well-formedness checks (not just element parsing).
- **Integration role in Qt tests:** Fixture input for `qxmlstream` conformance regression; expected to be rejected in a “not-wf” suite.
- **Risks/edge behavior:** `gewithElemnetDecl` is not referenced in document content, so parser implementations that delay/skip strict GE replacement-text checking could behave differently.
- **Study notes:** This case isolates “entity declaration itself can be not-well-formed,” independent of normal element content validity.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/misc/ltinentval.xml`

- **Purpose:** Negative case for `<` appearing in attribute value via **indirect** entity expansion.
- **Important symbols/config:**
- `<!ENTITY gewithlt "abcd&#x26;&#x23;x3c;">` constructs text that becomes `&#x3c;` after expansion steps.
- Attribute usage: `att1="&gewithlt;"`.
- Comment text says test intent explicitly: `<` must not be included in entity used in `AttValue`, even indirectly.
- **Dependencies:** Requires correct entity expansion order in attributes and enforcement of `AttValue`/WFC rules after replacement.
- **Integration role in Qt tests:** Guards against parsers that only check raw attribute literal and miss post-expansion illegal `<`.
- **Risks/edge behavior:** File also contains malformed comment opener (`<--*` instead of `<!--`), which can cause failure before entity-rule path; this may reduce precision of what exact error is being asserted.
- **Study notes:** Good case for checking whether test harness verifies specific error class/message vs generic “not well-formed.”

## FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/misc/simpleltinentval.xml`

- **Purpose:** Negative case for `<` in attribute-referenced entity via a **direct** character reference in GE replacement text.
- **Important symbols/config:**
- `<!ENTITY gewithlt "abcd&#x3c;">` directly includes `<` through char ref expansion.
- Same attribute path: `att1="&gewithlt;"`.
- Comment notes dual intent: illegal in `AttValue`, and entity itself should already violate well-formedness constraints.
- **Dependencies:** Tests entity replacement-text construction plus attribute normalization/validation path.
- **Integration role in Qt tests:** Baseline “simple” variant of previous indirect case; helps differentiate parser handling of direct vs layered expansion.
- **Risks/edge behavior:** Same malformed comment opener (`<--*`) may short-circuit parsing before target rule evaluation.
- **Study notes:** Pairing this with `ltinentval.xml` is useful for differential diagnosis: if one passes and one fails, expansion-phase handling is likely inconsistent.

