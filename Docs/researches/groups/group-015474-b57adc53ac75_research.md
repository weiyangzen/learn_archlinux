### FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P03/ibm03n01.xml`

**Purpose**
- Negative XML conformance fixture: verifies parser rejection of a *not well-formed* document.
- Specifically targets illegal character handling in markup syntax (end tag).

**Important symbols / configuration**
- `<!DOCTYPE book [ <!ELEMENT book ANY> ]>`: minimal DTD setup so structure is otherwise valid.
- Comment notes `IllegalChar #x3000` (Unicode IDEOGRAPHIC SPACE).
- Fault injection is in closing tag: `</book 　>` where `U+3000` appears before `>`.

**Dependencies**
- Consumed by Qt `qxmlstream` auto tests under XML Test Suite harness.
- Relies on XML 1.0 well-formedness rules for valid name/tag delimiter characters.

**Integration role**
- Acts as a regression/conformance sample in the `ibm/not-wf/P03` bucket (invalid documents).
- Expected outcome in test harness: parsing failure/error, not successful document parse.

**Risks / edge cases**
- Invisible Unicode whitespace (`U+3000`) can be missed in editors/diffs, causing false assumptions.
- If input normalization/sanitization is incorrectly applied before tokenization, parser may wrongly accept this file.
- Encoding/display differences may obscure the exact invalid byte sequence during debugging.

**Study notes**
- Good case for testing tokenizer strictness around end-tag grammar, not content text.
- Compare behavior against similar illegal-char cases to ensure consistent error classification/location reporting.
