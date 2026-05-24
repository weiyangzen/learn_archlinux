### `ibm04n01.xml`
- **Purpose:** Negative XML 1.1 well-formedness case for `NameStartChar` (P04), expected to fail.
- **Important symbols/config:** XML decl `version="1.1"`, `encoding="UTF-8"`; leading name char is `U+0300` (combining grave accent) in DOCTYPE name, element decl, and root tag.
- **Dependencies/integration role:** Consumed by Qt `qxmlstream` XML conformance tests under `not-wf/P04`; validates lexer/name rules.
- **Risks/study notes:** Combining marks are easy to normalize away in editors; parser should reject consistently at all name positions.

### `ibm04n02.xml`
- **Purpose:** Not-well-formed test for illegal leading name char.
- **Important symbols/config:** Uses `U+0333` as first character of the name token.
- **Dependencies/integration role:** Same P04 negative-path coverage in XML-Test-Suite for Qt parsing.
- **Risks/study notes:** Invisible/low-line combining char can be misread; ensure failure occurs before DTD processing continues.

### `ibm04n03.xml`
- **Purpose:** Reject illegal `NameStartChar` in XML 1.1.
- **Important symbols/config:** Name starts with `U+0369`.
- **Dependencies/integration role:** Regression guard for Unicode range boundaries in name-start validation.
- **Risks/study notes:** Similar to other combining-mark cases; useful for checking table-driven classifier accuracy.

### `ibm04n04.xml`
- **Purpose:** Negative case for disallowed punctuation at name start.
- **Important symbols/config:** Uses `U+037E` at the start of DOCTYPE/element/root names.
- **Dependencies/integration role:** Confirms parser does not accept punctuation-like code points as first name char.
- **Risks/study notes:** Glyph resembles semicolon in some fonts; visual ambiguity can hide failures.

### `ibm04n05.xml`
- **Purpose:** Reject space-separator code point as first name char.
- **Important symbols/config:** Leading `U+2000` (EN QUAD-like spacing character).
- **Dependencies/integration role:** Whitespace-family edge case in name tokenizer.
- **Risks/study notes:** Hard to see in diffs; preserve raw bytes when editing.

### `ibm04n06.xml`
- **Purpose:** Not-wf check for illegal spacing character at name start.
- **Important symbols/config:** Leading `U+2001`.
- **Dependencies/integration role:** Part of contiguous Unicode-space rejection matrix.
- **Risks/study notes:** Font/editor substitution can conceal the actual code point.

### `ibm04n07.xml`
- **Purpose:** Negative coverage for another Unicode space.
- **Important symbols/config:** Leading `U+2002`.
- **Dependencies/integration role:** Ensures parser applies `NameStartChar` filter, not generic “non-ASCII allowed” logic.
- **Risks/study notes:** Good for catching permissive regex implementations.

### `ibm04n08.xml`
- **Purpose:** Reject `U+2005` as initial name character.
- **Important symbols/config:** Same structure (`DOCTYPE`, `ELEMENT`, root) with illegal first code point.
- **Dependencies/integration role:** Reinforces behavior consistency across grammar sites.
- **Risks/study notes:** Tiny spacing characters can disappear in tooling and reviews.

### `ibm04n09.xml`
- **Purpose:** Not-wf test for zero-width character as name start.
- **Important symbols/config:** Leading `U+200B` (zero-width space).
- **Dependencies/integration role:** Security-relevant parser hardening (hidden characters in identifiers).
- **Risks/study notes:** Critical for spoof/injection resistance; confirm diagnostic points to invalid name start.

### `ibm04n10.xml`
- **Purpose:** Reject bidi-format mark as first name char.
- **Important symbols/config:** Leading `U+200E` (LRM).
- **Dependencies/integration role:** Prevents acceptance of directional-format chars in XML names.
- **Risks/study notes:** Bidi controls are visually silent; keep byte-level inspection tools handy.

### `ibm04n11.xml`
- **Purpose:** Same class as above for opposite-direction mark.
- **Important symbols/config:** Leading `U+200F` (RLM).
- **Dependencies/integration role:** Complements `U+200E` coverage in parser conformance.
- **Risks/study notes:** Important for bidi text security and deterministic tokenization.

### `ibm04n12.xml`
- **Purpose:** Negative case for isolate control character at name start.
- **Important symbols/config:** Leading `U+2069` (pop directional isolate).
- **Dependencies/integration role:** Tests modern directional-control rejection in legacy grammar.
- **Risks/study notes:** Control chars can destabilize display order in logs; parser should fail early.

### `ibm04n13.xml`
- **Purpose:** Reject symbol/arrow code point as initial name char.
- **Important symbols/config:** Leading `U+2190` (leftwards arrow).
- **Dependencies/integration role:** Non-letter symbol range rejection test.
- **Risks/study notes:** Visually obvious case, good sanity check for broad symbol blocks.

### `ibm04n14.xml`
- **Purpose:** Not-wf test for high symbol code point.
- **Important symbols/config:** Leading `U+23FF`.
- **Dependencies/integration role:** Boundary-ish symbol-range negative test.
- **Risks/study notes:** Helps detect accidental inclusion of large symbol intervals in allowed sets.

### `ibm04n15.xml`
- **Purpose:** Reject Braille block character as name start.
- **Important symbols/config:** Leading `U+280F`.
- **Dependencies/integration role:** Cross-block robustness test (non-letter, non-mark symbol).
- **Risks/study notes:** Catches overbroad Unicode class assumptions.

### `ibm04n16.xml`
- **Purpose:** Negative case for math/operator symbol at start.
- **Important symbols/config:** Leading `U+2A00`.
- **Dependencies/integration role:** Ensures symbol-heavy ranges remain excluded from `NameStartChar`.
- **Risks/study notes:** Useful against parser implementations based on loose “printable char” checks.

### `ibm04n17.xml`
- **Purpose:** Reject arrow symbol block entry at name start.
- **Important symbols/config:** Leading `U+2B00`.
- **Dependencies/integration role:** Start of another contiguous block rejection series.
- **Risks/study notes:** Verifies parser does not whitelist by block proximity to valid ranges.

### `ibm04n18.xml`
- **Purpose:** Negative case near upper end of `U+2Bxx`.
- **Important symbols/config:** Leading `U+2BFF`.
- **Dependencies/integration role:** Upper-bound test within misc symbols/arrows.
- **Risks/study notes:** Comment text looks slightly inconsistent (`x2BFF` formatting); rely on actual code point, not comment spelling.

### `ibm04n19.xml`
- **Purpose:** Reject ideographic-description range endpoint usage as first char.
- **Important symbols/config:** Leading `U+2FFF`.
- **Dependencies/integration role:** High BMP boundary test before CJK punctuation/space areas.
- **Risks/study notes:** Endpoint tests are valuable for off-by-one bugs in char-class tables.

### `ibm04n20.xml`
- **Purpose:** Negative case for ideographic space as name start.
- **Important symbols/config:** Leading `U+3000`.
- **Dependencies/integration role:** Another whitespace-like rejection check in East Asian text contexts.
- **Risks/study notes:** Full-width spaces are hard to spot; common source of hidden parse errors.

### `ibm04n21.xml`
- **Purpose:** Reject surrogate-range code point in name start.
- **Important symbols/config:** Comment indicates `U+D800`; displayed glyphs appear as replacement chars (`���`) in this view.
- **Dependencies/integration role:** Validates XML 1.1 prohibition of surrogate code points in names/chars.
- **Risks/study notes:** Encoding/display corruption risk is high; verify raw bytes and expected error path.

### `ibm04n22.xml`
- **Purpose:** Same surrogate-range negative test.
- **Important symbols/config:** Intended `U+D801` as illegal leading char.
- **Dependencies/integration role:** Adjacent surrogate value coverage for classifier robustness.
- **Risks/study notes:** Replacement-character rendering can mask true input; keep canonical fixture unchanged.

### `ibm04n23.xml`
- **Purpose:** Surrogate-range endpoint-near test (high-surrogate band).
- **Important symbols/config:** Intended `U+DAFF`.
- **Dependencies/integration role:** Confirms rejection across range interior/edge, not just first entries.
- **Risks/study notes:** Good for catching partial-range validation bugs.

### `ibm04n24.xml`
- **Purpose:** Negative test at surrogate range upper end.
- **Important symbols/config:** Intended `U+DFFF`.
- **Dependencies/integration role:** Upper-bound surrogate rejection case.
- **Risks/study notes:** Classic off-by-one sentinel for Unicode scalar validation.

### `ibm04n25.xml`
- **Purpose:** Reject private-use-area character as name start.
- **Important symbols/config:** Leading `U+EFFF`.
- **Dependencies/integration role:** Confirms PUA code points are not accepted as XML name starts in this suite rule set.
- **Risks/study notes:** PUA glyph availability varies by font; semantics are intentionally undefined.

### `ibm04n26.xml`
- **Purpose:** Another PUA-range negative case.
- **Important symbols/config:** Leading `U+F1FF`.
- **Dependencies/integration role:** Mid-range PUA coverage.
- **Risks/study notes:** Prevents parser behavior from drifting based on platform font mappings.

### `ibm04n27.xml`
- **Purpose:** PUA high-end rejection case.
- **Important symbols/config:** Leading `U+F8FF`.
- **Dependencies/integration role:** Near top of BMP PUA; useful boundary validation.
- **Risks/study notes:** Often rendered with vendor-specific glyphs (e.g., Apple logo), so display may mislead reviewers.

### `ibm04n28.xml`
- **Purpose:** Negative case for noncharacter at name start.
- **Important symbols/config:** Leading glyph appears as `U+FFFF` (`￿`) in source; comment says `#0xFFFFF` (possible typo/mismatch).
- **Dependencies/integration role:** Noncharacter rejection guard in XML name parsing.
- **Risks/study notes:** Comment/codepoint inconsistency should be treated carefully in triage; parser expectation should follow actual bytes, not comment text.
