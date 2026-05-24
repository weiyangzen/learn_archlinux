# Research: sources/desktop/qtbase/tests/auto/corelib/serialization/qxmlstream/XML-Test-Suite/xmlconf/ibm/xml-1.1/not-wf/P04a/ibm04an26.xml

Source group: `group-015919-e7e3cfdcf26d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `ibm04an01.xml`
- **Purpose:** Not-well-formed XML 1.1 test using illegal name char `#x00B8` in element/type name (`IllegalNameChar¸`).
- **Key symbols/config:** `<?xml version="1.1" encoding="UTF-8"?>`, inline DTD `<!ELEMENT ... ANY>`, root tag repeats same illegal name.
- **Integration/deps/risk:** Consumed by Qt `qxmlstream` XML-Test-Suite `not-wf/P04a`; depends on XML 1.1 name-token validation across DTD + instance tags. Risk: parser/editor normalization of non-ASCII punctuation can hide failures.

### `ibm04an02.xml`
- **Purpose:** Negative name-char case for `#x00A1` (`¡`) in markup name.
- **Key symbols/config:** Illegal char appears in `DOCTYPE`, `ELEMENT`, and document element.
- **Integration/deps/risk:** Exercises consistent rejection path in tokenizer and DTD parser. Risk: locale/font issues can make glyph identity ambiguous.

### `ibm04an03.xml`
- **Purpose:** Invalid-name test for `#x00AF` (`¯`) embedded in name.
- **Key symbols/config:** XML 1.1 + UTF-8; structurally minimal doc to isolate name validation.
- **Integration/deps/risk:** Validates that failure is from name grammar, not content model. Risk: visually subtle diacritic-like glyph.

### `ibm04an04.xml`
- **Purpose:** Invalid-name test for `#x037E` (`;`) in element/type name.
- **Key symbols/config:** Same illegal code point reused across declaration and element tag.
- **Integration/deps/risk:** Ensures parser rejects before meaningful tree build. Risk: Greek punctuation may be confused with ASCII `;`.

### `ibm04an05.xml`
- **Purpose:** Invalid-name case for `#x2000` (Unicode space separator) inside name.
- **Key symbols/config:** Uses `IllegalNameChar ` with invisible spacing char.
- **Integration/deps/risk:** Tests whitespace-class Unicode handling in name scanner. High risk of accidental stripping/normalization by tools.

### `ibm04an06.xml`
- **Purpose:** Invalid-name case for `#x2001` (space separator).
- **Key symbols/config:** Illegal char appears identically in DTD and root tag.
- **Integration/deps/risk:** Confirms rejection of non-visible separator code points in names. Risk: diff/review tools may not show the exact character.

### `ibm04an07.xml`
- **Purpose:** Invalid-name case for `#x2002`.
- **Key symbols/config:** Same minimalist DTD + root element pattern.
- **Integration/deps/risk:** Useful for boundary testing across nearby Unicode separator values. Risk: copy/paste may collapse to normal space.

### `ibm04an08.xml`
- **Purpose:** Invalid-name case for `#x2005`.
- **Key symbols/config:** `IllegalNameChar ` uses thin/invisible spacing-like glyph.
- **Integration/deps/risk:** Checks parser’s code-point exactness (not category guessing). Risk: hard to debug by eye.

### `ibm04an09.xml`
- **Purpose:** Invalid-name case for `#x200B` (zero-width space) in name.
- **Key symbols/config:** Name appears normal unless zero-width rendering is exposed.
- **Integration/deps/risk:** Critical anti-spoofing-style parser test. Risk: hidden characters survive edits and create confusing failures.

### `ibm04an10.xml`
- **Purpose:** Invalid-name case for `#x200E` (left-to-right mark) in name.
- **Key symbols/config:** Directional formatting character placed in token name.
- **Integration/deps/risk:** Verifies bidi control handling in XML name lexer. Risk: bidi controls can alter displayed order and obscure root cause.

### `ibm04an11.xml`
- **Purpose:** Invalid-name test for `#x2038`.
- **Key symbols/config:** Illegal punctuation-like symbol embedded in element/type identifier.
- **Integration/deps/risk:** Guards against over-permissive Unicode punctuation acceptance. Risk: uncommon symbol may render inconsistently.

### `ibm04an12.xml`
- **Purpose:** Invalid-name test for `#x2041`.
- **Key symbols/config:** Same P04a template with one targeted code-point variation.
- **Integration/deps/risk:** Part of systematic coverage of disallowed punctuation ranges. Risk: hard to visually distinguish from nearby symbols.

### `ibm04an13.xml`
- **Purpose:** Invalid-name test for `#x2190` (`←`) in name.
- **Key symbols/config:** Arrow character inserted into DTD/type and element name.
- **Integration/deps/risk:** Ensures symbols from arrows block are rejected in XML names here. Risk: symbol-friendly tokenizers may accidentally allow it.

### `ibm04an14.xml`
- **Purpose:** Invalid-name test for `#x23FF`.
- **Key symbols/config:** Rare technical symbol in `IllegalNameChar⏿`.
- **Integration/deps/risk:** Expands coverage into higher symbol planes within BMP. Risk: font fallback can hide exact code point.

### `ibm04an15.xml`
- **Purpose:** Invalid-name test for `#x280F` (Braille block char) in name.
- **Key symbols/config:** Braille-pattern glyph inserted in all name occurrences.
- **Integration/deps/risk:** Catches engines that mistakenly allow broad “letter-like” symbols. Risk: accessibility tooling may transform display.

### `ibm04an16.xml`
- **Purpose:** Invalid-name test for `#x2A00`.
- **Key symbols/config:** Mathematical symbol in identifier token.
- **Integration/deps/risk:** Verifies strict Unicode range checks for names. Risk: math-symbol handling sometimes diverges across libraries.

### `ibm04an17.xml`
- **Purpose:** Invalid-name test for `#xFDD0` (noncharacter range indicator in comment).
- **Key symbols/config:** Uses `IllegalNameChar﷐`.
- **Integration/deps/risk:** Important for rejecting noncharacter code points in markup names. Risk: some Unicode libraries treat noncharacters inconsistently.

### `ibm04an18.xml`
- **Purpose:** Invalid-name test for `#xFDEF` (end of noncharacter subrange).
- **Key symbols/config:** `IllegalNameChar﷯` in DTD and element.
- **Integration/deps/risk:** Boundary companion to previous case (`FDD0..FDEF`). Risk: off-by-one bugs in range checks.

### `ibm04an19.xml`
- **Purpose:** Invalid-name test for `#x2FFF`.
- **Key symbols/config:** Name includes `⿿` and otherwise minimal structure.
- **Integration/deps/risk:** Another boundary-like symbol-range check for name grammar. Risk: confusable with CJK-related symbols.

### `ibm04an20.xml`
- **Purpose:** Invalid-name test for `#x3000` (ideographic space) in name.
- **Key symbols/config:** `IllegalNameChar　` contains full-width space-like character.
- **Integration/deps/risk:** Validates rejection of East Asian spacing chars in names. Risk: editors may silently convert/trim.

### `ibm04an21.xml`
- **Purpose:** Invalid-name test targeting `#xD800` (comment says this code point).
- **Key symbols/config:** Snippet renders `���` in the name, indicating display/encoding substitution for the intended character.
- **Integration/deps/risk:** Tests surrogate-range handling in parser name validation. Risk: representation corruption can make the fixture appear different from intent.

### `ibm04an22.xml`
- **Purpose:** Invalid-name test targeting `#xD801`.
- **Key symbols/config:** Same surrogate-target pattern; visible glyphs are replacement chars in this view.
- **Integration/deps/risk:** Boundary-adjacent surrogate rejection case. Risk: toolchains may not preserve raw intended bytes/code units.

### `ibm04an23.xml`
- **Purpose:** Invalid-name test targeting `#xDAFF`.
- **Key symbols/config:** Uses replacement-looking glyphs, comment carries intended code point.
- **Integration/deps/risk:** Mid/high surrogate-range coverage for negative parsing. Risk: fixture integrity depends on exact encoding preservation.

### `ibm04an24.xml`
- **Purpose:** Invalid-name test targeting `#xDFFF`.
- **Key symbols/config:** End-of-surrogate-range boundary case (per comment).
- **Integration/deps/risk:** Detects upper-bound off-by-one errors in surrogate filtering. Risk: displayed text may not faithfully represent source byte content.

### `ibm04an25.xml`
- **Purpose:** Invalid-name test for `#xEFFF`.
- **Key symbols/config:** `IllegalNameChar` in both DTD declaration and root tag.
- **Integration/deps/risk:** Continues high-BMP exclusion coverage for name chars. Risk: private/special-use-looking glyph can be renderer-dependent.

### `ibm04an26.xml`
- **Purpose:** Invalid-name test for `#xF1FF`.
- **Key symbols/config:** Symbol `` embedded in identifier.
- **Integration/deps/risk:** Verifies parser does not over-accept high private/symbol ranges. Risk: font mapping may mask actual code point.

### `ibm04an27.xml`
- **Purpose:** Invalid-name test for `#xF8FF` (commonly Apple logo code point).
- **Key symbols/config:** `IllegalNameChar` used as illegal token constituent.
- **Integration/deps/risk:** Strong compatibility case across platforms with differing PUA rendering. Risk: platform-specific glyph substitution.

### `ibm04an28.xml`
- **Purpose:** Invalid-name test using `IllegalNameChar￿` (glyph appears like `U+FFFF`-style noncharacter).
- **Key symbols/config:** Comment states `#0xFFFFF`, which appears inconsistent with displayed glyph/range expectation.
- **Integration/deps/risk:** Useful as a robustness check for noncharacter handling and metadata trust. Study note: verify original file bytes/comment correctness before relying on this as an exact code-point fixture.

