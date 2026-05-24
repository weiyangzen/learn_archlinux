### `ibm63v01.xml`
- **Purpose:** Canonical expected-output XML for IBM XML Test Suite `valid/P63` case 1 in Qt’s `qxmlstream` conformance tests.
- **Important symbols/config:** Root element `<animal>` with attribute `a="tiger"`; character reference `&#10;` before and after text encodes line-feed boundaries.
- **Dependencies:** XML 1.0 entity/reference handling; test harness that loads expected files under `.../out/`.
- **Integration role:** Acts as a golden file to verify parser output after processing an IGNORE-pattern input variant.
- **Risks:** Whitespace/newline normalization differences (`&#10;` vs literal LF, platform line endings) can cause false mismatches.
- **Study notes:** Structure is minimal and stable; only semantic payload is the sentence indicating “pattern 1”.

### `ibm63v02.xml`
- **Purpose:** Expected output for `valid/P63` case 2.
- **Important symbols/config:** Same `<animal a="tiger">` envelope; `&#10;`-delimited text; message string differs only by “pattern 2”.
- **Dependencies:** Same parser/entity-decoding path as other P63 outputs.
- **Integration role:** Confirms a second IGNORE-pattern variant resolves to valid normalized content.
- **Risks:** Test fragility from exact text/whitespace comparison; accidental editing of message numeral breaks mapping to case id.
- **Study notes:** Near-duplicate of v01 by design, likely validating different input grammar paths with identical output shape.

### `ibm63v03.xml`
- **Purpose:** Expected output for `valid/P63` case 3.
- **Important symbols/config:** Identical schema footprint; text says “pattern 3”; LF references preserved as `&#10;`.
- **Dependencies:** Conformance harness and XML character-reference decoding.
- **Integration role:** Golden result for third IGNORE test pattern.
- **Risks:** Entity handling or serializer normalization changes may alter byte-for-byte output despite equivalent XML meaning.
- **Study notes:** Confirms consistency across multiple IGNORE pattern forms.

### `ibm63v04.xml`
- **Purpose:** Expected output for `valid/P63` case 4.
- **Important symbols/config:** `<animal>` element + `a="tiger"` attribute + line-feed references around message “pattern 4”.
- **Dependencies:** Same as sibling files; no extra namespaces/DTD content present in output.
- **Integration role:** Reference artifact for parser correctness in fourth variant.
- **Risks:** Because file is tiny, even trivial whitespace edits are high-impact to strict regression checks.
- **Study notes:** Output simplicity suggests complexity resides in unseen input-side conditional-section syntax, not here.

### `ibm63v05.xml`
- **Purpose:** Expected output for `valid/P63` case 5.
- **Important symbols/config:** Same single-element document; message changes to “pattern 5”; uses `&#10;` for explicit LF.
- **Dependencies:** XML tokenizer/parser + test comparison framework in Qt auto tests.
- **Integration role:** Final golden output in this P63 IGNORE-pattern subset, enabling multi-case coverage.
- **Risks:** Repetitive fixtures can drift if bulk-edited; maintaining case-number/text alignment is essential.
- **Study notes:** Together with v01–v04, forms a controlled set demonstrating equivalent output across distinct valid IGNORE patterns.
