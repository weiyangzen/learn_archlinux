# Research: sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/xml-1.1/valid/P04a/ibm04av01.xml

Source group: `group-015934-53be8ca07ca2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/xml-1.1/valid/P04a/ibm04av01.xml`

**Purpose**
- XML 1.1 *valid* conformance sample focused on `NameChar` legality at selected boundary/codepoint cases.
- Verifies that element names containing these characters are accepted by a compliant parser (here, Qt’s `qxmlstream` test corpus via XML-Test-Suite import).

**Important symbols / configuration**
- XML declaration: `version="1.1"` and `encoding="UTF-8"` are essential; this case is specifically for XML 1.1 name rules.
- Internal DTD defines a container element `LegalNameChar` plus many element declarations whose names embed target characters (e.g., `À`, `˾`, `Ͱ`, `‌`, `‍`, `‿`, `⁀`, `-`, `.`, `0`).
- Comment enumerates tested codepoints, acting as an oracle for intended coverage.
- Instance document creates one empty element per declared test-name under `<LegalNameChar>`.

**Dependencies**
- Depends on XML 1.1 parser behavior (not XML 1.0 rules).
- Depends on correct UTF-8 decoding and Unicode handling in both tokenizer and name validator.
- DTD processing must be enabled enough to parse internal subset declarations used by the test.

**Integration role**
- Acts as a regression/conformance fixture in QtBase XML stream tests.
- Complements other XML-Test-Suite files by targeting legal-name boundary characters rather than general well-formedness/content semantics.

**Risks / edge cases**
- Presence of replacement glyph `�` in `<!ELEMENT LegalNameChar� ANY>` / `<LegalNameChar�/>` is sensitive: if that is U+FFFD literal, parser acceptance differs from “unknown-byte replaced during file corruption”; provenance matters.
- Invisible characters (`U+200C`, `U+200D`) are hard to inspect and can be accidentally altered by editors/normalizers.
- XML 1.0-mode parsing would misclassify some names; harness must ensure XML 1.1 path is actually exercised.
- Toolchains that normalize or re-encode source files may silently break this fixture.

**Study notes**
- Treat this file as a character-class boundary map for `NameChar` acceptance.
- When debugging failures, compare parser-reported offending codepoint against the comment list and verify file bytes (not just rendered glyphs).
- Useful for validating lexer/name-state transitions around combining marks, connector punctuation, and supplementary script ranges.

