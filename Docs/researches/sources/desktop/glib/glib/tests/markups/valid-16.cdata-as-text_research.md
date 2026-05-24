# Research: sources/desktop/glib/glib/tests/markups/valid-16.cdata-as-text

Source group: `group-009893-7f08f88f0b8b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/glib/glib/tests/markups/fail-1.expected`
- Purpose/integration: Golden diagnostic for an empty-or-whitespace document; validates parser rejects missing root element at start.
- Key/risk/study: Exact `ERROR` text with `line 1 char 1` is contract-like; fragile to wording/position changes.

### `sources/desktop/glib/glib/tests/markups/fail-1.gmarkup`
- Purpose/integration: Empty input fixture that triggers `fail-1.expected`.
- Key/risk/study: No symbols beyond EOF; confirms whitespace-only/empty path is handled before normal tokenization.

### `sources/desktop/glib/glib/tests/markups/fail-10.expected`
- Purpose/integration: Golden trace for mismatched close tag token `</|foo>`.
- Key/risk/study: Captures partial parse (`ELEMENT 'foo'`, newline `TEXT`) then structural close-name mismatch error.

### `sources/desktop/glib/glib/tests/markups/fail-10.gmarkup`
- Purpose/integration: Malformed close-tag fixture (`|` in close name) for tag-stack validation.
- Key/risk/study: Exercises name validation and “currently open element” reporting.

### `sources/desktop/glib/glib/tests/markups/fail-11.expected`
- Purpose/integration: Expected output for crossing close order (`foo` closed while `bar` open).
- Key/risk/study: Verifies stack discipline and precise reporting of expected open element.

### `sources/desktop/glib/glib/tests/markups/fail-11.gmarkup`
- Purpose/integration: Nested elements with wrong close order.
- Key/risk/study: Exercises parser’s open-element stack unwind safeguards.

### `sources/desktop/glib/glib/tests/markups/fail-12.expected`
- Purpose/integration: Golden error for closing tag when no element is open.
- Key/risk/study: Validates unopened-close detection and name echo in message.

### `sources/desktop/glib/glib/tests/markups/fail-12.gmarkup`
- Purpose/integration: Fixture with lone close tag `</foo>`.
- Key/risk/study: Direct unopened-close edge case.

### `sources/desktop/glib/glib/tests/markups/fail-13.expected`
- Purpose/integration: Golden error for unopened close with invalid close name `foo|`.
- Key/risk/study: Ensures close-token is still surfaced in diagnostic despite invalid char.

### `sources/desktop/glib/glib/tests/markups/fail-13.gmarkup`
- Purpose/integration: Lone close tag containing invalid name character.
- Key/risk/study: Tests interaction of name lexing and unopened-element handling.

### `sources/desktop/glib/glib/tests/markups/fail-14.expected`
- Purpose/integration: Expected EOF-after-`<` diagnostic within open document.
- Key/risk/study: Confirms parser distinguishes abrupt EOF at raw angle bracket state.

### `sources/desktop/glib/glib/tests/markups/fail-14.gmarkup`
- Purpose/integration: Valid open element followed by dangling `<`.
- Key/risk/study: Exercises state transition into tag-start then unexpected EOF.

### `sources/desktop/glib/glib/tests/markups/fail-15.expected`
- Purpose/integration: Golden EOF-with-open-elements diagnostic (`foo` left open).
- Key/risk/study: Includes parsed `bar` close before final error; validates “last opened” reporting.

### `sources/desktop/glib/glib/tests/markups/fail-15.gmarkup`
- Purpose/integration: Missing close for outer `foo`.
- Key/risk/study: Classic unclosed-root scenario.

### `sources/desktop/glib/glib/tests/markups/fail-16.expected`
- Purpose/integration: Expected EOF in empty-element syntax (`<foo/` missing `>`).
- Key/risk/study: Tests explicit expectation text for `close angle bracket`.

### `sources/desktop/glib/glib/tests/markups/fail-16.gmarkup`
- Purpose/integration: Truncated empty-element tag fixture.
- Key/risk/study: Parses element start then fails at terminator.

### `sources/desktop/glib/glib/tests/markups/fail-17.expected`
- Purpose/integration: Golden error for EOF inside element name.
- Key/risk/study: Validates lexer-state-specific message at short tag prefix.

### `sources/desktop/glib/glib/tests/markups/fail-17.gmarkup`
- Purpose/integration: Partial opening tag `<fo`.
- Key/risk/study: Minimal name-lex EOF path.

### `sources/desktop/glib/glib/tests/markups/fail-18.expected`
- Purpose/integration: Expected EOF inside attribute name.
- Key/risk/study: Distinguishes attribute-name state from element-name/open-tag state.

### `sources/desktop/glib/glib/tests/markups/fail-18.gmarkup`
- Purpose/integration: Tag start with incomplete attribute token.
- Key/risk/study: Exercises attr-name scanning cutoff.

### `sources/desktop/glib/glib/tests/markups/fail-19.expected`
- Purpose/integration: EOF inside element-opening tag after trailing whitespace.
- Key/risk/study: Confirms separate diagnostic from attr-name or name EOF cases.

### `sources/desktop/glib/glib/tests/markups/fail-19.gmarkup`
- Purpose/integration: `<foo ` with no closure.
- Key/risk/study: Open-tag incomplete state boundary.

### `sources/desktop/glib/glib/tests/markups/fail-2.expected`
- Purpose/integration: Golden rejection of non-markup document start.
- Key/risk/study: Verifies root must begin with element, not free text/non-tag bytes.

### `sources/desktop/glib/glib/tests/markups/fail-2.gmarkup`
- Purpose/integration: Non-tag Unicode text at top-level.
- Key/risk/study: Confirms tokenizer does not accept plain text before root element.

### `sources/desktop/glib/glib/tests/markups/fail-20.expected`
- Purpose/integration: Expected EOF immediately after `=` in attribute assignment.
- Key/risk/study: Validates missing-value diagnostic path.

### `sources/desktop/glib/glib/tests/markups/fail-20.gmarkup`
- Purpose/integration: Incomplete attribute assignment fixture (`bar=`).
- Key/risk/study: Attribute value quoting/start checks.

### `sources/desktop/glib/glib/tests/markups/fail-21.expected`
- Purpose/integration: Golden EOF while inside quoted attribute value.
- Key/risk/study: Tests unterminated quote handling.

### `sources/desktop/glib/glib/tests/markups/fail-21.gmarkup`
- Purpose/integration: Attribute value starts but never closes.
- Key/risk/study: Ensures robust EOF recovery in quoted text.

### `sources/desktop/glib/glib/tests/markups/fail-22.expected`
- Purpose/integration: Expected unclosed-element-at-EOF with single `<foo>`.
- Key/risk/study: Minimal open-root no-close case.

### `sources/desktop/glib/glib/tests/markups/fail-22.gmarkup`
- Purpose/integration: Open tag only.
- Key/risk/study: Root closure enforcement.

### `sources/desktop/glib/glib/tests/markups/fail-23.expected`
- Purpose/integration: EOF inside nested element name after newline.
- Key/risk/study: Includes prior parsed root/text context; checks line/char accounting across lines.

### `sources/desktop/glib/glib/tests/markups/fail-23.gmarkup`
- Purpose/integration: `<foo>` followed by partial `<fo`.
- Key/risk/study: Multi-line position tracking path.

### `sources/desktop/glib/glib/tests/markups/fail-24.expected`
- Purpose/integration: Expected EOF inside comment/PI block.
- Key/risk/study: Verifies unterminated `<!-- ...` detection.

### `sources/desktop/glib/glib/tests/markups/fail-24.gmarkup`
- Purpose/integration: Comment start without terminator.
- Key/risk/study: Lexer must remain in comment state until EOF error.

### `sources/desktop/glib/glib/tests/markups/fail-25.expected`
- Purpose/integration: Expected EOF inside processing instruction-like block.
- Key/risk/study: Unterminated `<? ...` path.

### `sources/desktop/glib/glib/tests/markups/fail-25.gmarkup`
- Purpose/integration: PI opener without `?>`.
- Key/risk/study: Processing-instruction termination checks.

### `sources/desktop/glib/glib/tests/markups/fail-26.expected`
- Purpose/integration: Golden error for empty entity `&;`.
- Key/risk/study: Also enumerates allowed predefined entities; message stability is test-sensitive.

### `sources/desktop/glib/glib/tests/markups/fail-26.gmarkup`
- Purpose/integration: Entity edge-case inside element text.
- Key/risk/study: Exercises entity parser before close-tag consumption.

### `sources/desktop/glib/glib/tests/markups/fail-27.expected`
- Purpose/integration: Expected unknown entity for invalid single-char name `|`.
- Key/risk/study: Confirms entity-name token acceptance/rejection logic.

### `sources/desktop/glib/glib/tests/markups/fail-27.gmarkup`
- Purpose/integration: `&|;` fixture.
- Key/risk/study: Non-name char in entity name path.

### `sources/desktop/glib/glib/tests/markups/fail-28.expected`
- Purpose/integration: Unknown entity error for partial known prefix `am|`.
- Key/risk/study: Ensures no fuzzy acceptance of near-`amp`.

### `sources/desktop/glib/glib/tests/markups/fail-28.gmarkup`
- Purpose/integration: `&am|;` fixture.
- Key/risk/study: Entity-name character validation.

### `sources/desktop/glib/glib/tests/markups/fail-29.expected`
- Purpose/integration: Unknown named entity `bar`.
- Key/risk/study: Validates only supported named entities are recognized.

### `sources/desktop/glib/glib/tests/markups/fail-29.gmarkup`
- Purpose/integration: Unsupported entity in text.
- Key/risk/study: Negative entity lookup path.

### `sources/desktop/glib/glib/tests/markups/fail-3.expected`
- Purpose/integration: Golden failure for invalid UTF-8 in element name within large multilingual document.
- Key/risk/study: Stresses Unicode handling, line/char tracking deep in content, and robust error context formatting.

### `sources/desktop/glib/glib/tests/markups/fail-3.gmarkup`
- Purpose/integration: Large multilingual sample with corrupted character in Hindi text causing name validation failure at close.
- Key/risk/study: Regression guard for UTF-8 validation over long buffers.

### `sources/desktop/glib/glib/tests/markups/fail-30.expected`
- Purpose/integration: Expected error for entity missing semicolon.
- Key/risk/study: Message hints escaping ampersand as `&amp;`; important usability contract.

### `sources/desktop/glib/glib/tests/markups/fail-30.gmarkup`
- Purpose/integration: Long pseudo-entity without trailing `;`.
- Key/risk/study: Distinguishes from unknown-entity-with-semicolon case.

### `sources/desktop/glib/glib/tests/markups/fail-31.expected`
- Purpose/integration: Golden failure for oversized numeric character reference parsing.
- Key/risk/study: Tests overflow/limit handling in numeric conversion.

### `sources/desktop/glib/glib/tests/markups/fail-31.gmarkup`
- Purpose/integration: Huge decimal character reference.
- Key/risk/study: Numeric bounds safety.

### `sources/desktop/glib/glib/tests/markups/fail-32.expected`
- Purpose/integration: Expected rejection of forbidden character reference value `0`.
- Key/risk/study: Enforces XML character validity rules.

### `sources/desktop/glib/glib/tests/markups/fail-32.gmarkup`
- Purpose/integration: Hex character reference to NUL.
- Key/risk/study: Control-char exclusion path.

### `sources/desktop/glib/glib/tests/markups/fail-33.expected`
- Purpose/integration: Golden parse failure for empty numeric reference `&#;`.
- Key/risk/study: Validates non-empty digit requirement.

### `sources/desktop/glib/glib/tests/markups/fail-33.gmarkup`
- Purpose/integration: Empty numeric char-ref fixture.
- Key/risk/study: Edge parsing around immediate semicolon.

### `sources/desktop/glib/glib/tests/markups/fail-34.expected`
- Purpose/integration: Expected missing-semicolon error for numeric reference.
- Key/risk/study: Distinct message from generic entity case.

### `sources/desktop/glib/glib/tests/markups/fail-34.gmarkup`
- Purpose/integration: Numeric char-ref not terminated by `;`.
- Key/risk/study: Token boundary validation.

### `sources/desktop/glib/glib/tests/markups/fail-35.expected`
- Purpose/integration: Golden missing-semicolon entity error for trailing `&`.
- Key/risk/study: Common user mistake path.

### `sources/desktop/glib/glib/tests/markups/fail-35.gmarkup`
- Purpose/integration: Text ending with raw ampersand.
- Key/risk/study: Confirms unescaped `&` detection.

### `sources/desktop/glib/glib/tests/markups/fail-36.expected`
- Purpose/integration: Expected invalid-name failure after a valid element containing replacement char text.
- Key/risk/study: Shows parser can continue until next malformed tag name.

### `sources/desktop/glib/glib/tests/markups/fail-36.gmarkup`
- Purpose/integration: Valid `<foo>` then invalid element name `^$...|`.
- Key/risk/study: Name grammar rejection and continuation behavior.

### `sources/desktop/glib/glib/tests/markups/fail-37.expected`
- Purpose/integration: Golden error for whitespace immediately after `<`.
- Key/risk/study: Verifies strict element-name start rules.

### `sources/desktop/glib/glib/tests/markups/fail-37.gmarkup`
- Purpose/integration: `< foo>` fixture.
- Key/risk/study: Tag-start lexical constraint.

### `sources/desktop/glib/glib/tests/markups/fail-38.expected`
- Purpose/integration: Expected invalid char-after-`<` error in close-tag-like context `< /foo>`.
- Key/risk/study: Confirms parser doesn’t treat space as allowable there.

### `sources/desktop/glib/glib/tests/markups/fail-38.gmarkup`
- Purpose/integration: Valid text then malformed close syntax with space after `<`.
- Key/risk/study: Close-tag tokenization edge case.

### `sources/desktop/glib/glib/tests/markups/fail-39.expected`
- Purpose/integration: Golden error for whitespace after `</`.
- Key/risk/study: Distinct diagnostic variant naming preceding chars `</`.

### `sources/desktop/glib/glib/tests/markups/fail-39.gmarkup`
- Purpose/integration: `</ foo>` fixture.
- Key/risk/study: Close-name start validation.

### `sources/desktop/glib/glib/tests/markups/fail-4.expected`
- Purpose/integration: Expected top-level non-element rejection.
- Key/risk/study: Baseline for plain ASCII text input.

### `sources/desktop/glib/glib/tests/markups/fail-4.gmarkup`
- Purpose/integration: Bare text `foo`.
- Key/risk/study: Root-element requirement guard.

### `sources/desktop/glib/glib/tests/markups/fail-40.expected`
- Purpose/integration: Unknown long entity name diagnostic.
- Key/risk/study: Regression guard for entity dictionary lookup.

### `sources/desktop/glib/glib/tests/markups/fail-40.gmarkup`
- Purpose/integration: Unsupported named entity in simple element.
- Key/risk/study: Same class as fail-29 with longer token.

### `sources/desktop/glib/glib/tests/markups/fail-41.expected`
- Purpose/integration: Golden invalid UTF-8 in element name at line 2/char 1.
- Key/risk/study: Tests malformed multibyte sequences in tag names.

### `sources/desktop/glib/glib/tests/markups/fail-41.gmarkup`
- Purpose/integration: Element name includes replacement characters.
- Key/risk/study: UTF-8 validation path in names (not text).

### `sources/desktop/glib/glib/tests/markups/fail-42.expected`
- Purpose/integration: Expected missing-semicolon entity error occurring inside multiline attribute value.
- Key/risk/study: Confirms entity parsing within attributes and line tracking.

### `sources/desktop/glib/glib/tests/markups/fail-42.gmarkup`
- Purpose/integration: Attribute value spans lines and includes `&lt` without semicolon.
- Key/risk/study: Attribute normalization/scan robustness.

### `sources/desktop/glib/glib/tests/markups/fail-43.expected`
- Purpose/integration: Golden odd-character error where `=` expected after attr name.
- Key/risk/study: Non-ASCII odd token `≈` in syntax error reporting.

### `sources/desktop/glib/glib/tests/markups/fail-43.gmarkup`
- Purpose/integration: Invalid separator between attribute name/value.
- Key/risk/study: Ensures exact grammar expectations around attribute assignment.

### `sources/desktop/glib/glib/tests/markups/fail-44.expected`
- Purpose/integration: Expected odd-character error where `>` expected in empty-element close.
- Key/risk/study: Symbol `≻` stress-tests UTF-8 odd-char reporting.

### `sources/desktop/glib/glib/tests/markups/fail-44.gmarkup`
- Purpose/integration: `<foo/≻` malformed empty element.
- Key/risk/study: End-of-tag delimiter strictness.

### `sources/desktop/glib/glib/tests/markups/fail-45.expected`
- Purpose/integration: Golden error for extra odd char after close tag name.
- Key/risk/study: Requires parser to parse `</foo` then reject non-`>` suffix.

### `sources/desktop/glib/glib/tests/markups/fail-45.gmarkup`
- Purpose/integration: Close tag with trailing `≻`.
- Key/risk/study: Close-tag terminator validation.

### `sources/desktop/glib/glib/tests/markups/fail-46.expected`
- Purpose/integration: EOF with unclosed `foo` across multiline text.
- Key/risk/study: Validates line counting with text payload before EOF.

### `sources/desktop/glib/glib/tests/markups/fail-46.gmarkup`
- Purpose/integration: Open `foo` then plain text, no close.
- Key/risk/study: Unclosed-root in content-bearing document.

### `sources/desktop/glib/glib/tests/markups/fail-47.expected`
- Purpose/integration: Expected numeric-char-ref parse failure for non-digit (`𝐀`) after `&#`.
- Key/risk/study: Unicode confusable/non-ASCII digit rejection.

### `sources/desktop/glib/glib/tests/markups/fail-47.gmarkup`
- Purpose/integration: Attribute contains malformed numeric reference.
- Key/risk/study: Parser must not accept non-ASCII numeral letters as digits.

### `sources/desktop/glib/glib/tests/markups/fail-48.expected`
- Purpose/integration: Golden error for newline-continued attribute list where `=` was expected but `>` found.
- Key/risk/study: Confirms incomplete attribute declaration detection across lines.

### `sources/desktop/glib/glib/tests/markups/fail-48.gmarkup`
- Purpose/integration: Starts `<fail ... bar` then closes line with `>`.
- Key/risk/study: Mixed malformed opening/closing tag sequence.

### `sources/desktop/glib/glib/tests/markups/fail-49.expected`
- Purpose/integration: Expected EOF inside close tag (`</foo `).
- Key/risk/study: Distinct from unopened-close and wrong-name paths.

### `sources/desktop/glib/glib/tests/markups/fail-49.gmarkup`
- Purpose/integration: Truncated close tag after whitespace.
- Key/risk/study: Close-tag completion enforcement.

### `sources/desktop/glib/glib/tests/markups/fail-5.expected`
- Purpose/integration: Golden invalid name error for `|foo`.
- Key/risk/study: Early name-start character validation.

### `sources/desktop/glib/glib/tests/markups/fail-5.gmarkup`
- Purpose/integration: Invalid element name in both open/close tags.
- Key/risk/study: Rejects illegal leading `|`.

### `sources/desktop/glib/glib/tests/markups/fail-50.expected`
- Purpose/integration: Expected odd-byte (`\xfc`) where attribute value quote expected.
- Key/risk/study: Byte-level invalid UTF-8/extended-byte handling in attribute parse state.

### `sources/desktop/glib/glib/tests/markups/fail-50.gmarkup`
- Purpose/integration: Malformed tag with tab, attr assign, invalid byte char.
- Key/risk/study: Parser behavior on raw invalid byte in stream.

### `sources/desktop/glib/glib/tests/markups/fail-51.expected`
- Purpose/integration: Golden EOF inside close tag for unopened element.
- Key/risk/study: Hybrid malformed-close + premature EOF branch.

### `sources/desktop/glib/glib/tests/markups/fail-51.gmarkup`
- Purpose/integration: `</0<` malformed close sequence.
- Key/risk/study: Close-tag lexer robustness against nested `<`.

### `sources/desktop/glib/glib/tests/markups/fail-52.expected`
- Purpose/integration: Expected odd-byte where `=` after attribute name should appear.
- Key/risk/study: Byte-level syntax error path in attr-name state.

### `sources/desktop/glib/glib/tests/markups/fail-52.gmarkup`
- Purpose/integration: Tag with attr name then invalid byte instead of `=`.
- Key/risk/study: Invalid-byte diagnostics in grammar transitions.

### `sources/desktop/glib/glib/tests/markups/fail-53.expected`
- Purpose/integration: Golden odd-byte where `>` expected to end empty-element tag.
- Key/risk/study: Same invalid-byte family at empty-element closure point.

### `sources/desktop/glib/glib/tests/markups/fail-53.gmarkup`
- Purpose/integration: `<r/�` truncated/invalid empty-element close.
- Key/risk/study: End delimiter validation under bad bytes.

### `sources/desktop/glib/glib/tests/markups/fail-54.expected`
- Purpose/integration: Expected hard limit error: too many attributes in element `r`.
- Key/risk/study: Tests parser/resource guardrails; diagnostic includes large char offset.

### `sources/desktop/glib/glib/tests/markups/fail-54.gmarkup`
- Purpose/integration: Stress fixture with `a0`..`a1001` attributes.
- Key/risk/study: Memory/DoS protection regression check.

### `sources/desktop/glib/glib/tests/markups/fail-55.expected`
- Purpose/integration: Golden invalid BOM error at very early position.
- Key/risk/study: BOM validation path for malformed/partial BOM prefix.

### `sources/desktop/glib/glib/tests/markups/fail-55.gmarkup`
- Purpose/integration: Starts with malformed BOM-like byte before `<svg>`.
- Key/risk/study: Startup decoder robustness.

### `sources/desktop/glib/glib/tests/markups/fail-56.expected`
- Purpose/integration: Another invalid BOM diagnostic variant at char 3.
- Key/risk/study: Differing byte pattern/location coverage for BOM handling.

### `sources/desktop/glib/glib/tests/markups/fail-56.gmarkup`
- Purpose/integration: Malformed BOM-like prefix variant before `<svg>`.
- Key/risk/study: Complements fail-55 for alternate partial BOM path.

### `sources/desktop/glib/glib/tests/markups/fail-6.expected`
- Purpose/integration: Golden invalid-name diagnostic for trailing `|` in element name.
- Key/risk/study: Message includes offending char detail (`“|”`).

### `sources/desktop/glib/glib/tests/markups/fail-6.gmarkup`
- Purpose/integration: `<foo|>` then mismatched close.
- Key/risk/study: Name grammar rejection with embedded invalid char.

### `sources/desktop/glib/glib/tests/markups/fail-7.expected`
- Purpose/integration: Expected invalid name for malformed attribute token `bar}"baz"`.
- Key/risk/study: Ensures parser interprets malformed attribute syntax as bad name where applicable.

### `sources/desktop/glib/glib/tests/markups/fail-7.gmarkup`
- Purpose/integration: Broken attribute declaration containing `}`.
- Key/risk/study: Attribute name lexer strictness.

### `sources/desktop/glib/glib/tests/markups/fail-8.expected`
- Purpose/integration: Golden odd-character (`}`) where `>` expected in empty-element close.
- Key/risk/study: Empty-element delimiter error branch.

### `sources/desktop/glib/glib/tests/markups/fail-8.gmarkup`
- Purpose/integration: `<foo/}>` malformed slash-close sequence.
- Key/risk/study: Parser must reject extra token after `/`.

### `sources/desktop/glib/glib/tests/markups/fail-9.expected`
- Purpose/integration: Expected odd-char (`{`) where opening quote should follow `=`.
- Key/risk/study: Attribute value quote enforcement path.

### `sources/desktop/glib/glib/tests/markups/fail-9.gmarkup`
- Purpose/integration: Attribute value starts with `{` instead of quote.
- Key/risk/study: Quote requirement regression guard.

### `sources/desktop/glib/glib/tests/markups/valid-1.expected`
- Purpose/integration: Comprehensive golden “happy path” parse trace including comments, PI, nested tags, attributes, entities.
- Key/risk/study: Canonical behavior contract for token callbacks (`PASS`, `ELEMENT`, `TEXT`, `END`) and entity decoding.

### `sources/desktop/glib/glib/tests/markups/valid-1.gmarkup`
- Purpose/integration: Rich valid fixture spanning comments/PI/entities/self-closing tags.
- Key/risk/study: Broad functional coverage; useful baseline before failure-case triage.

### `sources/desktop/glib/glib/tests/markups/valid-10.expected`
- Purpose/integration: Golden parse for multiline/whitespace-varied attributes.
- Key/risk/study: Confirms permissive spacing around names, `=`, and line breaks.

### `sources/desktop/glib/glib/tests/markups/valid-10.gmarkup`
- Purpose/integration: Same logical tag with varied formatting.
- Key/risk/study: Grammar whitespace normalization coverage.

### `sources/desktop/glib/glib/tests/markups/valid-11.expected`
- Purpose/integration: Valid output where newline appears before closing `>` of start tag.
- Key/risk/study: Ensures line break is allowed in opening tag syntax.

### `sources/desktop/glib/glib/tests/markups/valid-11.gmarkup`
- Purpose/integration: `<foo` newline `>` pattern.
- Key/risk/study: Tag termination across lines.

### `sources/desktop/glib/glib/tests/markups/valid-12.expected`
- Purpose/integration: Golden parse of non-ASCII element name/content (`abcäöü`).
- Key/risk/study: Positive UTF-8 name acceptance counterpart to fail-41/fail-3.

### `sources/desktop/glib/glib/tests/markups/valid-12.gmarkup`
- Purpose/integration: UTF-8 element-name fixture.
- Key/risk/study: Internationalized tag name support.

### `sources/desktop/glib/glib/tests/markups/valid-13.expected`
- Purpose/integration: Expected parse for multiline attribute value with tabs/newlines and astral char.
- Key/risk/study: Validates attribute value character acceptance and preservation.

### `sources/desktop/glib/glib/tests/markups/valid-13.gmarkup`
- Purpose/integration: Quoted attribute containing whitespace/newlines/`𝐀`.
- Key/risk/study: Unicode + whitespace tolerance in attribute values.

### `sources/desktop/glib/glib/tests/markups/valid-14.expected`
- Purpose/integration: Golden parse of large text payload containing escaped `<...>` sequences.
- Key/risk/study: Ensures text retention and entity unescape inside nested element.

### `sources/desktop/glib/glib/tests/markups/valid-14.gmarkup`
- Purpose/integration: Embeds `gmarkup.c` comment text in markup with escaped angle brackets.
- Key/risk/study: Realistic long-text handling.

### `sources/desktop/glib/glib/tests/markups/valid-15.expected`
- Purpose/integration: Expected text with decoded `&lt;` followed by literal `>`.
- Key/risk/study: Confirms mixed escaped/plain delimiter handling in text node.

### `sources/desktop/glib/glib/tests/markups/valid-15.gmarkup`
- Purpose/integration: Minimal entity-decoding fixture.
- Key/risk/study: Useful sanity case for text/entity boundary.

### `sources/desktop/glib/glib/tests/markups/valid-16.cdata-as-text`
- Purpose/integration: Alternate expected output mode where CDATA is emitted as plain text callbacks.
- Key/risk/study: Indicates configurable test harness behavior (`CDATA as text` mode).

### `sources/desktop/glib/glib/tests/markups/valid-16.expected`
- Purpose/integration: Default expected output where CDATA appears as `PASS '<![CDATA[...] ]>'`.
- Key/risk/study: Paired with `.cdata-as-text` to verify both callback policies.

### `sources/desktop/glib/glib/tests/markups/valid-16.gmarkup`
- Purpose/integration: Nested tree fixture including one CDATA section.
- Key/risk/study: Integration check for structure + CDATA semantics.

### `sources/desktop/glib/glib/tests/markups/valid-17.expected`
- Purpose/integration: Golden parse for tab attribute literal vs `&#9;` character reference equivalence.
- Key/risk/study: Confirms normalization/decoding consistency for tab values.

### `sources/desktop/glib/glib/tests/markups/valid-17.gmarkup`
- Purpose/integration: Two empty elements comparing direct tab and referenced tab.
- Key/risk/study: Attribute entity-decoding behavior.

### `sources/desktop/glib/glib/tests/markups/valid-18.expected`
- Purpose/integration: Expected acceptance of valid BOM at start plus comment parsing.
- Key/risk/study: Positive counterpart to invalid BOM fail cases.

### `sources/desktop/glib/glib/tests/markups/valid-18.gmarkup`
- Purpose/integration: File begins with BOM then `<svg>`.
- Key/risk/study: Startup decoding path for proper BOM.

### `sources/desktop/glib/glib/tests/markups/valid-2.expected`
- Purpose/integration: Golden parse of large multilingual text block as single text node within `foobar`.
- Key/risk/study: High-coverage Unicode/text throughput baseline.

### `sources/desktop/glib/glib/tests/markups/valid-2.gmarkup`
- Purpose/integration: Long multilingual content fixture.
- Key/risk/study: Regression guard against text corruption and newline handling.

### `sources/desktop/glib/glib/tests/markups/valid-3.expected`
- Purpose/integration: Expected parse for repeated self-closing tags with varying attribute counts.
- Key/risk/study: Attribute collection and ordering correctness.

### `sources/desktop/glib/glib/tests/markups/valid-3.gmarkup`
- Purpose/integration: Compact attribute-count progression fixture.
- Key/risk/study: Useful for parser loop stability across repeated similar nodes.

### `sources/desktop/glib/glib/tests/markups/valid-4.expected`
- Purpose/integration: Golden output for single-quoted/double-quoted/mixed quote characters in attribute values.
- Key/risk/study: Quote-style flexibility and proper value capture.

### `sources/desktop/glib/glib/tests/markups/valid-4.gmarkup`
- Purpose/integration: Attribute quoting variants fixture.
- Key/risk/study: Ensures quote delimiter rules are implemented correctly.

### `sources/desktop/glib/glib/tests/markups/valid-5.expected`
- Purpose/integration: Expected parse where XML declaration is passed through then normal root parsing.
- Key/risk/study: PI/declaration support in pre-root region.

### `sources/desktop/glib/glib/tests/markups/valid-5.gmarkup`
- Purpose/integration: XML declaration + empty element pair.
- Key/risk/study: Valid preamble handling.

### `sources/desktop/glib/glib/tests/markups/valid-6.expected`
- Purpose/integration: Golden acceptance of DOCTYPE chunk as `PASS`, then root parse.
- Key/risk/study: Non-validating parser still tokenizes/forwards doctype block.

### `sources/desktop/glib/glib/tests/markups/valid-6.gmarkup`
- Purpose/integration: DOCTYPE preamble with internal subset.
- Key/risk/study: Parser preamble coverage beyond simple XML declaration.

### `sources/desktop/glib/glib/tests/markups/valid-7.expected`
- Purpose/integration: Expected comment passthrough before root element.
- Key/risk/study: Comment handling in pre-root context.

### `sources/desktop/glib/glib/tests/markups/valid-7.gmarkup`
- Purpose/integration: Simple comment + empty root fixture.
- Key/risk/study: Minimal pre-root comment sanity case.

### `sources/desktop/glib/glib/tests/markups/valid-8.cdata-as-text`
- Purpose/integration: CDATA alternate mode output where CDATA content arrives as text nodes.
- Key/risk/study: Paired-mode compatibility testing.

### `sources/desktop/glib/glib/tests/markups/valid-8.expected`
- Purpose/integration: Default mode output treating CDATA block as `PASS` event.
- Key/risk/study: Confirms non-text callback path for CDATA.

### `sources/desktop/glib/glib/tests/markups/valid-8.gmarkup`
- Purpose/integration: Minimal CDATA-in-element fixture.
- Key/risk/study: CDATA lexer boundary around `]]>`.

### `sources/desktop/glib/glib/tests/markups/valid-9.expected`
- Purpose/integration: Golden parse where close tag name and `>` are split by newline.
- Key/risk/study: Accepts line break before final `>` in close tag.

### `sources/desktop/glib/glib/tests/markups/valid-9.gmarkup`
- Purpose/integration: `<foo>data</foo` newline `>`.
- Key/risk/study: Close-tag formatting tolerance test.

**Cross-file study notes**
- Purpose of this set: a dense contract suite for GLib’s lightweight XML-like parser diagnostics and callback stream behavior.
- Key dependencies: test harness compares `.gmarkup` parser output to `.expected` text exactly; `.cdata-as-text` captures alternate callback configuration.
- Main risk: high brittleness to diagnostic wording, Unicode normalization, BOM decoding behavior, and line/char accounting changes.
- Best reading path: `valid-1`, `valid-16`(+`.cdata-as-text`), then failure families (name syntax, tag stack/EOF, entities/char refs, UTF-8/BOM, resource limits).

