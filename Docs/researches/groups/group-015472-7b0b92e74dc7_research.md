## sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P02/ibm02n01.xml
- Purpose: Negative well-formedness fixture for illegal XML char `#x00` in a comment.
- Important symbols/configuration: Minimal internal DTD (`book` element), then raw illegal code point inside `<!-- ... -->`, then `<book/>`.
- Dependencies: XML 1.0 `Char` validity rules; Qt `qxmlstream` XML conformance harness.
- Integration role: Parser must fail this input as `not-wf` before normal document processing.
- Risks: `#x00` is easy to strip/corrupt in editors, VCS filters, or tooling.
- Study notes: Part of a range-coverage set for forbidden control characters.

## sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P02/ibm02n02.xml
- Purpose: Negative well-formedness fixture for illegal char `#x01`.
- Important symbols/configuration: Same minimal DTD/root pattern; illegal byte appears in comment payload.
- Dependencies: XML 1.0 character-class enforcement in parser.
- Integration role: Confirms rejection of C0 control char in lexical scanning.
- Risks: Control byte may be rewritten by text encoders.
- Study notes: Mirrors `ibm02n01.xml` with only code point changed.

## sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P02/ibm02n03.xml
- Purpose: Negative fixture for illegal `#x02`.
- Important symbols/configuration: Internal subset + illegal char in comment + `<book/>`.
- Dependencies: XML parser must validate raw Unicode scalar legality.
- Integration role: Guards against permissive control-char acceptance.
- Risks: Non-printable content can be lost in copy/paste workflows.
- Study notes: One of sequential C0 invalid-char probes.

## sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P02/ibm02n04.xml
- Purpose: Negative fixture for illegal `#x03`.
- Important symbols/configuration: Same structure; illegal char inserted in comment text.
- Dependencies: XML 1.0 forbidden-control handling.
- Integration role: Ensures tokenizer emits well-formedness error.
- Risks: Binary/UTF conversion may alter embedded control bytes.
- Study notes: Pattern-equivalent to neighboring files.

## sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P02/ibm02n05.xml
- Purpose: Negative fixture for illegal `#x04`.
- Important symbols/configuration: DTD `<!ELEMENT book ANY>` plus comment with forbidden char.
- Dependencies: Character validation in `QXmlStreamReader`.
- Integration role: Rejects invalid C0 control point in comment context.
- Risks: Hidden-byte fixtures are brittle under normalization.
- Study notes: Continues exhaustive C0 coverage.

## sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P02/ibm02n06.xml
- Purpose: Negative fixture for illegal `#x05`.
- Important symbols/configuration: Minimal XML doc with illegal comment character.
- Dependencies: XML 1.0 character legality checks.
- Integration role: Verifies parser fails even when structure is otherwise valid.
- Risks: Tooling may silently sanitize byte.
- Study notes: Same harness behavior expected across this set.

## sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P02/ibm02n07.xml
- Purpose: Negative fixture for illegal `#x06`.
- Important symbols/configuration: Internal subset, comment injection, self-closing root.
- Dependencies: Conformance suite runner and XML lexer.
- Integration role: Confirms strict disallow of C0 controls.
- Risks: Invisible char complicates manual inspection/debug.
- Study notes: Compare failures with sibling IDs for consistency.

## sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P02/ibm02n08.xml
- Purpose: Negative fixture for illegal `#x07`.
- Important symbols/configuration: Same template; illegal character only variable.
- Dependencies: Parser Unicode validity path.
- Integration role: Regression guard against accidental relaxed parsing.
- Risks: `BEL` may trigger terminal artifacts during raw viewing.
- Study notes: Should fail identically to other C0 cases.

## sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P02/ibm02n09.xml
- Purpose: Negative fixture for illegal `#x08`.
- Important symbols/configuration: Illegal code point in comment; valid DTD/root otherwise.
- Dependencies: XML 1.0 char production enforcement.
- Integration role: Ensures forbidden backspace char is rejected.
- Risks: Some editors may remove it on save.
- Study notes: Last contiguous case before skipped allowed whitespace code points.

## sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P02/ibm02n10.xml
- Purpose: Negative fixture for illegal `#x0B`.
- Important symbols/configuration: Minimal doc; vertical-tab embedded in comment.
- Dependencies: XML 1.0 forbids `#x0B`.
- Integration role: Checks parser does not treat VT as legal whitespace.
- Risks: Display/rendering often hides VT.
- Study notes: `#x09/#x0A/#x0D` are intentionally absent (allowed), highlighting boundary.

## sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P02/ibm02n11.xml
- Purpose: Negative fixture for illegal `#x0C`.
- Important symbols/configuration: Same DTD/root skeleton with form-feed in comment.
- Dependencies: XML scanner control-char rejection.
- Integration role: Ensures FF is rejected.
- Risks: Some text processors normalize FF.
- Study notes: Boundary test near allowed newline class.

## sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P02/ibm02n12.xml
- Purpose: Negative fixture for illegal `#x0E`.
- Important symbols/configuration: Internal subset and illegal char marker in comment.
- Dependencies: Parser char classification logic.
- Integration role: Confirms C0 continuation range remains forbidden.
- Risks: Hidden byte may disappear in non-binary-safe paths.
- Study notes: Start of `#x0E..#x1F` sweep.

## sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P02/ibm02n13.xml
- Purpose: Negative fixture for illegal `#x0F`.
- Important symbols/configuration: Same minimal document form.
- Dependencies: XML 1.0 not-wf rule for C0 controls.
- Integration role: Expected hard parse failure.
- Risks: Non-printable char handling differs in editors.
- Study notes: Mechanically generated variant likely.

## sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P02/ibm02n14.xml
- Purpose: Negative fixture for illegal `#x10`.
- Important symbols/configuration: Illegal char in comment only.
- Dependencies: `QXmlStreamReader` conformance behavior.
- Integration role: Prevents acceptance of invalid control bytes.
- Risks: Fixture corruption through sanitization.
- Study notes: Same semantics as neighboring IDs.

## sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P02/ibm02n15.xml
- Purpose: Negative fixture for illegal `#x11`.
- Important symbols/configuration: DTD+root valid, comment content invalid.
- Dependencies: XML character-range validator.
- Integration role: Negative-path parser assertion.
- Risks: Hard to visually verify without hex view.
- Study notes: Should map to identical error class as other C0 cases.

## sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P02/ibm02n16.xml
- Purpose: Negative fixture for illegal `#x12`.
- Important symbols/configuration: Standard template with injected control char.
- Dependencies: XML lexer rejects forbidden scalar.
- Integration role: Ensures error handling path remains covered.
- Risks: Encoding transforms may invalidate test intent.
- Study notes: Part of exhaustive invalid-char matrix.

## sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P02/ibm02n17.xml
- Purpose: Negative fixture for illegal `#x13`.
- Important symbols/configuration: Internal DTD and comment-based injection.
- Dependencies: XML 1.0 parsing constraints.
- Integration role: Confirms strict control-char blocking.
- Risks: Hidden control bytes are maintenance-sensitive.
- Study notes: No structural variation from sibling files.

## sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P02/ibm02n18.xml
- Purpose: Negative fixture for illegal `#x14`.
- Important symbols/configuration: Minimal valid shell around one invalid code point.
- Dependencies: Character legality check in parsing pipeline.
- Integration role: Dedicated regression sentinel for this code point.
- Risks: Byte-preservation required in repository tooling.
- Study notes: Equivalent expected outcome: not-well-formed error.

## sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P02/ibm02n19.xml
- Purpose: Negative fixture for illegal `#x15`.
- Important symbols/configuration: Same scaffold; control char in comment.
- Dependencies: XML Test Suite runner and parser conformance.
- Integration role: Ensures forbidden char does not pass comment parsing.
- Risks: May be altered by text cleanup utilities.
- Study notes: One of late C0 probes.

## sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P02/ibm02n20.xml
- Purpose: Negative fixture for illegal `#x16`.
- Important symbols/configuration: DTD declaration and invalid comment byte.
- Dependencies: XML 1.0 char-rule implementation.
- Integration role: Confirms parser rejects invalid control char despite valid element syntax.
- Risks: In-band control chars can be hard to diff.
- Study notes: Same role as neighboring files, different scalar.

## sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P02/ibm02n21.xml
- Purpose: Negative fixture for illegal `#x17`.
- Important symbols/configuration: Minimal XML with illegal comment char.
- Dependencies: Lexer/tokenizer character validation.
- Integration role: Negative conformance coverage.
- Risks: Potential accidental normalization in IDE.
- Study notes: Maintains one-file-per-codepoint granularity.

## sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P02/ibm02n22.xml
- Purpose: Negative fixture for illegal `#x18`.
- Important symbols/configuration: Same internal subset and root pattern.
- Dependencies: XML forbidden-control policy.
- Integration role: Ensures consistent rejection across C0 range.
- Risks: Parsing errors may vary by backend; fixture validates strictness, not message text.
- Study notes: Useful for cross-parser behavior comparison.

## sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P02/ibm02n23.xml
- Purpose: Negative fixture for illegal `#x19`.
- Important symbols/configuration: Illegal code point appears only in comment.
- Dependencies: Conformance harness loading raw test bytes.
- Integration role: Exercises invalid-char branch independent of element grammar.
- Risks: Hidden char can be dropped by copy/edit.
- Study notes: Reinforces char-class boundary coverage.

## sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P02/ibm02n24.xml
- Purpose: Negative fixture for illegal `#x1A`.
- Important symbols/configuration: DTD + injected control char + `<book/>`.
- Dependencies: XML 1.0 C0 exclusions.
- Integration role: Expected not-wf failure case.
- Risks: Control-Z historically treated specially on some platforms.
- Study notes: Platform-specific text-mode handling is a potential pitfall.

## sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P02/ibm02n25.xml
- Purpose: Negative fixture for illegal `#x1B`.
- Important symbols/configuration: Escape char embedded in comment.
- Dependencies: Parser must not accept ESC in XML 1.0 char set.
- Integration role: Guards against terminal/control-sequence tolerant tokenization.
- Risks: ESC may produce misleading terminal output during inspection.
- Study notes: Keep binary-safe viewing tools handy (`xxd`/hex dump) when debugging.

## sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P02/ibm02n26.xml
- Purpose: Negative fixture for illegal `#x1C`.
- Important symbols/configuration: Same test skeleton; illegal char in comment body.
- Dependencies: XML lexical validation.
- Integration role: Additional per-codepoint assertion in invalid range.
- Risks: Non-printable fixture fragility.
- Study notes: Should trigger same category of parse error as peers.

## sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P02/ibm02n27.xml
- Purpose: Negative fixture for illegal `#x1D`.
- Important symbols/configuration: Internal DTD + invalid control char.
- Dependencies: Character-range checker.
- Integration role: Maintains exhaustive invalid-char regression net.
- Risks: Hard to review in plain-text UIs.
- Study notes: No special structural differences.

## sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P02/ibm02n28.xml
- Purpose: Negative fixture for illegal `#x1E`.
- Important symbols/configuration: Comment contains forbidden RS control char.
- Dependencies: XML 1.0 parser conformance.
- Integration role: Ensures lexer rejects this specific control code.
- Risks: Potential char loss through text normalization.
- Study notes: Near upper edge of forbidden C0 run.

## sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P02/ibm02n29.xml
- Purpose: Negative fixture for illegal `#x1F`.
- Important symbols/configuration: Same document skeleton with US control char injected.
- Dependencies: XML char production excludes `#x1F`.
- Integration role: Upper-bound C0 invalid-char test.
- Risks: Final C0 case; if this passes unexpectedly, range check may be off-by-one.
- Study notes: Completes control-char exclusions except allowed whitespace chars.

## sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P02/ibm02n30.xml
- Purpose: Negative fixture for illegal `#xD800` (high surrogate).
- Important symbols/configuration: Surrogate appears in comment text; replacement glyphs in rendered view indicate non-scalar encoding issues.
- Dependencies: XML requires legal Unicode scalar values; isolated surrogates are invalid.
- Integration role: Tests parser’s surrogate rejection, not just C0 handling.
- Risks: Encoding/decoding path may substitute `U+FFFD`, masking original byte sequence.
- Study notes: Verify raw bytes/encoding when investigating failures.

## sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P02/ibm02n31.xml
- Purpose: Negative fixture for illegal `#xDFFF` (low surrogate).
- Important symbols/configuration: Same minimal XML; lone low surrogate in comment.
- Dependencies: Unicode scalar validity enforcement in XML parser.
- Integration role: Complements `#xD800` to cover surrogate endpoints.
- Risks: Toolchains may not preserve lone surrogates faithfully.
- Study notes: Expected failure even if surrounding markup is valid.

## sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P02/ibm02n32.xml
- Purpose: Negative fixture for illegal noncharacter `#xFFFE`.
- Important symbols/configuration: Noncharacter embedded in comment payload.
- Dependencies: XML 1.0 disallows this code point.
- Integration role: Extends coverage from controls/surrogates to noncharacters.
- Risks: Some Unicode libraries treat noncharacters inconsistently in I/O paths.
- Study notes: Useful for catching parsers that only validate UTF well-formedness, not XML char legality.

## sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/not-wf/P02/ibm02n33.xml
- Purpose: Negative fixture for illegal noncharacter `#xFFFF`.
- Important symbols/configuration: Minimal DTD/root; forbidden noncharacter in comment.
- Dependencies: XML character-set conformance checks.
- Integration role: Final case in this subset, asserting rejection of top BMP noncharacter.
- Risks: Noncharacter may be rewritten or dropped by serializers/editors.
- Study notes: Pairs with `ibm02n32.xml` as noncharacter boundary tests.
