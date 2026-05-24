### ibm87n01.xml
- **Purpose/config:** Not-well-formed XML fixture for PI target validation; uses `<?_U+02FF ...?>` (`#x2ff`) inside an internal subset (`<!ELEMENT animal ANY>`), then `<animal/>`. **Dependencies/integration:** consumed by Qt `qxmlstream` XML-Test-Suite `ibm/not-wf/P87` negative cases. **Risk/study:** catches Name/PITarget Unicode table bugs that wrongly accept this code point.

### ibm87n02.xml
- Uses illegal PI target char `U+0346` (`#x346`) after `_` in `<? ... ?>`; same minimal DTD/root scaffold. Integrated as a `P87` negative conformance sample for `qxmlstream`; risk is parser over-accepting combining marks in PITarget classification.

### ibm87n03.xml
- Same pattern with illegal PITarget char `U+0362` (`#x362`), testing well-formedness failure path. Depends on XML-Test-Suite harness ingestion; integration role is regression coverage for character-class boundaries in PI target lexing.

### ibm87n04.xml
- Injects `U+0487` (`#x487`) in PITarget (`<?_...?>`) under internal DOCTYPE + `<animal/>`. Used by Qt XML conformance automation; risk/study focus is Unicode-range off-by-one logic in NameChar handling.

### ibm87n05.xml
- Negative PI-target case using `U+05A2` (`#x5a2`). Important symbols: internal subset, PI, trivial element instance. Integration: `ibm/not-wf/P87` corpus for `QXmlStreamReader`; detects false positives for Hebrew combining code points.

### ibm87n06.xml
- Same structure, illegal PITarget char `U+05BA` (`#x5ba`). Dependency is the XML-Test-Suite loader in Qt tests; role is ensuring parser rejects non-allowed code points in PI target tokenization.

### ibm87n07.xml
- Invalid PITarget char `U+05BE` (`#x5be`) after `_`. Integrated negative fixture in `P87`; risk is tokenizer accepting punctuation-like script characters as valid name continuations.

### ibm87n08.xml
- Tests illegal PITarget char `U+05C0` (`#x5c0`) with otherwise minimal valid document shell. Used for conformance regression; study note: useful for separating PI-name validation from general character validity.

### ibm87n09.xml
- Uses `U+05C3` (`#x5c3`) in PITarget where Name/PITarget rules should reject. Dependency: same Qt XML suite path. Risk: implementation that conflates legal text chars with legal name chars.

### ibm87n10.xml
- Injects illegal PITarget char `U+0653` (`#x653`) in PI declaration context. Integration role is Arabic-block edge coverage for `qxmlstream` not-wf behavior.

### ibm87n11.xml
- Negative case with `U+06B8` (`#x6b8`) in PITarget. Same DTD/root scaffold. Risk/study: ensures parser does not accept nearby-but-excluded base-letter ranges.

### ibm87n12.xml
- Same fixture form, illegal PITarget char `U+06B9` (`#x6b9`). Consumed by `P87` harness; catches boundary errors around accepted Arabic ranges.

### ibm87n13.xml
- Tests PITarget rejection for `U+06E9` (`#x6e9`) under standard internal subset wrapper. Integration: Unicode conformance regression in Qt XML stream parser.

### ibm87n14.xml
- Uses disallowed PITarget character `U+06EE` (`#x6ee`). Dependency/integration identical to other `P87` files; risk: wrong inclusion of script-specific symbols in NameChar tables.

### ibm87n15.xml
- Invalid PI target char `U+0904` (`#x0904`) after `_`. Purpose is not-wf validation in Indic range transitions; study note: probes lower bound before accepted Devanagari letters.

### ibm87n16.xml
- Same pattern with illegal `U+093B` (`#x093b`) in PITarget. Integration: parser conformance case for name-character exclusion rules.

### ibm87n17.xml
- Uses `U+094E` (`#x094e`) as disallowed PITarget char. Role is regression for combining/sign code points that may be miscategorized.

### ibm87n18.xml
- Negative fixture with `U+0955` (`#x0955`) in PI target. Dependency is Qt XML test harness; risk is over-permissive handling of combining marks.

### ibm87n19.xml
- Tests disallowed `U+0964` (`#x0964`) in PITarget, with minimal DOCTYPE + root wrapper. Integration role: punctuation boundary checking for Name production.

### ibm87n20.xml
- Illegal PITarget character `U+0984` (`#x0984`) in same template. Used by `ibm/not-wf/P87`; catches Bengali-range inclusion mistakes.

### ibm87n21.xml
- Not-wf case for PITarget char `U+09C5` (`#x09c5`). Dependency: XML conformance runner in Qt; study: verifies excluded vowel sign points remain rejected.

### ibm87n22.xml
- Same negative pattern using `U+09C9` (`#x09c9`). Integration role is script-range boundary robustness in PI name parsing.

### ibm87n23.xml
- Tests illegal PITarget code point `U+09CE` (`#x09ce`). Risk/study: prevents accidental acceptance of script-specific sign characters as name chars.

### ibm87n24.xml
- Injects `U+09D8` (`#x09d8`) into PI target. Consumed as a not-wf corpus item; useful for pinpointing exact failing Unicode slot.

### ibm87n25.xml
- Uses illegal PITarget char `U+09E4` (`#x09e4`) in standard minimal XML shell. Integration: conformance negative for `qxmlstream` PI target validator.

### ibm87n26.xml
- Negative PI target with `U+0A03` (`#x0a03`). Dependencies unchanged; risk is misclassification of Gurmukhi sign characters in name tables.

### ibm87n27.xml
- Disallowed PITarget char `U+0A3D` (`#x0a3d`). Integration role: range-edge coverage in `P87` NameChar exclusion testing.

### ibm87n28.xml
- Illegal PI target code point `U+0A46` (`#x0a46`) with same DTD/root scaffold. Study note: stresses excluded vowel-sign positions.

### ibm87n29.xml
- Uses `U+0A49` (`#x0a49`) in PITarget, expected not well formed. Helps verify `qxmlstream` rejects excluded Gujarati/Punjabi-range marks.

### ibm87n30.xml
- Negative case with PITarget char `U+0A4E` (`#x0a4e`). Integration: regression for explicit disallow list coverage.

### ibm87n31.xml
- Illegal PITarget character `U+0A80` (`#x0a80`) in otherwise minimal XML. Role is ensuring low-bound Gujarati range exclusions are enforced.

### ibm87n32.xml
- Tests disallowed `U+0A84` (`#x0a84`) in PI target. Dependency/integration same as other `P87` fixtures; risk is boundary inclusion bug.

### ibm87n33.xml
- Uses illegal `U+0ABB` (`#x0abb`) in PITarget. Study focus: excluded sign in Gujarati block should not parse as NameChar.

### ibm87n34.xml
- Negative PI target sample with `U+0AC6` (`#x0ac6`). Integration role: parser conformance around Indic combining mark ranges.

### ibm87n35.xml
- Injects `U+0ACA` (`#x0aca`) into PITarget. Risk/study: catches permissive lexer behavior for script-dependent vowel signs.

### ibm87n36.xml
- Same template, illegal PITarget char `U+0ACE` (`#x0ace`). Used to validate strict not-wf rejection in Qt XML stream parsing.

### ibm87n37.xml
- Not-wf fixture with `U+0B04` (`#x0b04`) inside PI target. Integration: Odia-range lower-bound exclusion test in `P87`.

### ibm87n38.xml
- Illegal PITarget char `U+0B3B` (`#x0b3b`) after `_`. Dependency is conformance harness; risk is script-specific table drift.

### ibm87n39.xml
- Uses disallowed `U+0B44` (`#x0b44`) in PITarget. Study note: validates exclusion of particular Odia vowel signs from NameChar.

### ibm87n40.xml
- Negative case with PITarget `U+0B4A` (`#x0b4a`). Integration role is range-boundary checking for not-wf PI declarations.

### ibm87n41.xml
- Injects illegal `U+0B4E` (`#x0b4e`) in PI target. Purpose/dependency same as suite peers; risk is permissive sign handling.

### ibm87n42.xml
- Tests PITarget rejection for `U+0B58` (`#x0b58`). Helps detect off-by-one around Odia extended slots.

### ibm87n43.xml
- Disallowed PI target char `U+0B84` (`#x0b84`) in minimal XML wrapper. Integration: Tamil-range exclusion coverage.

### ibm87n44.xml
- Negative PITarget sample using `U+0BC3` (`#x0bc3`). Role: conformance guard against accepting excluded Tamil signs.

### ibm87n45.xml
- Uses illegal `U+0BC9` (`#x0bc9`) in PITarget. Dependency/integration unchanged; study: verifies NameChar filtering remains spec-accurate.

### ibm87n46.xml
- Injects `U+0BD6` (`#x0bd6`) in PI target, expecting not-wf. Risk: parser that maps script symbols too broadly into identifiers.

### ibm87n47.xml
- Tests illegal PITarget char `U+0C0D` (`#x0c0d`). Integration role: Telugu-block exclusion and boundary regression.

### ibm87n48.xml
- Same negative structure with `U+0C45` (`#x0c45`) in PITarget. Used for strict PI target lexing conformance.

### ibm87n49.xml
- Disallowed PITarget code point `U+0C49` (`#x0c49`). Risk/study: ensures excluded Telugu vowel-sign slot is rejected.

### ibm87n50.xml
- Uses illegal `U+0C54` (`#x0c54`) in PI target. Integration: Unicode edge-case coverage for Qt stream reader.

### ibm87n51.xml
- Not-wf PI case for `U+0C81` (`#x0c81`). Purpose is Kannada lower-range exclusion testing.

### ibm87n52.xml
- Injects disallowed PITarget char `U+0C84` (`#x0c84`). Dependency: same XML suite harness; catches range transition mistakes.

### ibm87n53.xml
- Illegal PI target char `U+0CC5` (`#x0cc5`) in standard template. Integration role: excluded Kannada sign validation.

### ibm87n54.xml
- Uses `U+0CC9` (`#x0cc9`) in PITarget, expected rejection. Study note: verifies exact exclusion points, not just broad script blocks.

### ibm87n55.xml
- Negative fixture with `U+0CD4` (`#x0cd4`) in PITarget. Risk: tokenizer mistakenly permitting decorative/mark characters in names.

### ibm87n56.xml
- Tests disallowed `U+0CD7` (`#x0cd7`) in PI target. Integration: protects against loosening of NameChar rules.

### ibm87n57.xml
- Illegal PITarget char `U+0D04` (`#x0d04`) under internal subset + `<animal/>`. Role: Malayalam boundary conformance test.

### ibm87n58.xml
- Injects `U+0D45` (`#x0d45`) into PITarget. Dependency: Qt XML conformance harness; risk is over-accepting vowel signs.

### ibm87n59.xml
- Same negative pattern with `U+0D49` (`#x0d49`). Study focus: script-specific exclusion accuracy in parser tables.

### ibm87n60.xml
- Uses illegal `U+0D4E` (`#x0d4e`) in PI target. Integration role: not-wf regression for Malayalam symbol ranges.

### ibm87n61.xml
- Tests PITarget rejection for `U+0D58` (`#x0d58`). Useful for edge coverage near Malayalam extension points.

### ibm87n62.xml
- Negative case with `U+0E3F` (`#x0e3f`) in PITarget. Dependency: XML-Test-Suite ingestion by `qxmlstream`; risk: currency symbols misclassified as name chars.

### ibm87n63.xml
- Disallowed PI target char `U+0E3B` (`#x0e3b`) in same wrapper. Integration: Thai/Lao block exclusion regression.

### ibm87n64.xml
- Uses illegal `U+0E4F` (`#x0e4f`) in PITarget. Study note: punctuation-like code points can expose lexer table simplification bugs.

### ibm87n66.xml
- Not-wf fixture with `U+0EBA` (`#x0eba`) in PI target. Integration role: Lao-range exclusion conformance (manifest intentionally skips `ibm87n65.xml`).

### ibm87n67.xml
- Tests illegal PITarget char `U+0EBE` (`#x0ebe`) with identical DTD/root shell. Risk is incorrect inclusion of dependent vowel forms.

### ibm87n68.xml
- Injects `U+0ECE` (`#x0ece`) as disallowed PITarget character. Dependency/integration same; catches Unicode table drift in Lao block.

### ibm87n69.xml
- Negative PI target sample for `U+0F1A` (`#x0f1a`). Role: Tibetan punctuation exclusion validation.

### ibm87n70.xml
- Uses illegal `U+0F36` (`#x0f36`) in PITarget. Integration: Tibetan sign boundary test in `P87` not-wf corpus.

### ibm87n71.xml
- Disallowed PITarget code point `U+0F38` (`#x0f38`) under standard minimal shell. Risk: parser accepting ornamental marks as identifier chars.

### ibm87n72.xml
- Tests `U+0F3B` (`#x0f3b`) in PITarget; expected non-well-formed failure. Integration role: bracket/symbol exclusion in Tibetan range.

### ibm87n73.xml
- Same with illegal `U+0F3A` (`#x0f3a`) in PI target. Study note: paired punctuation values are good false-accept probes.

### ibm87n74.xml
- Negative case using `U+0F70` (`#x0f70`) in PITarget. Dependency: Qt XML suite runner; verifies excluded vowel/mark handling.

### ibm87n75.xml
- Uses disallowed `U+0F85` (`#x0f85`) in PI target. Integration: Tibetan special-sign exclusion regression.

### ibm87n76.xml
- Injects illegal PITarget char `U+0F8C` (`#x0f8c`) with same DOCTYPE/root scaffold. Risk: accidental acceptance from broad combining-mark rules.

### ibm87n77.xml
- Tests `U+0F96` (`#x0f96`) in PITarget, expecting rejection. Role: exact-code-point negative coverage for Tibetan extended signs.

### ibm87n78.xml
- Negative PI target fixture with `U+0F98` (`#x0f98`). Dependency/integration unchanged; catches boundary misclassification.

### ibm87n79.xml
- Uses illegal `U+0FB0` (`#x0fb0`) in PITarget. Study note: tests non-letter subjoined forms that parsers may over-accept.

### ibm87n80.xml
- Disallowed PITarget character `U+0FB8` (`#x0fb8`) in standard template. Integration: strict NameChar exclusion enforcement.

### ibm87n81.xml
- Negative sample with `U+0FBA` (`#x0fba`) in PI target. Risk: table compression bugs around contiguous Tibetan ranges.

### ibm87n82.xml
- Tests illegal PITarget char `U+20DD` (`#x20dd`) (combining enclosing mark). Integration role: cross-script combining-mark rejection in PI names.

### ibm87n83.xml
- Uses disallowed `U+20E2` (`#x20e2`) in PITarget. Dependency: XML-Test-Suite runner; study: verifies enclosing-symbol marks are not treated as NameChar here.

### ibm87n84.xml
- Negative case with `U+3030` (`#x3030`) in PI target. Risk/study: ensures CJK punctuation/extender-like glyphs don’t bypass PITarget restrictions.

### ibm87n85.xml
- Final fixture in this batch, illegal PITarget char `U+309B` (`#x309b`) after `_`, with same internal subset and `<animal/>`. Integration: closes `P87` invalid-name coverage; key risk is accepting script-specific voicing marks as legal PI target characters.
