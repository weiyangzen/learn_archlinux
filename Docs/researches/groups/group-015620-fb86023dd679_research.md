### `ibm88n01.xml`
- **Purpose:** Negative XML conformance case (`not-wf`, production P88) verifying PI target rejection when second target character is `#x0029` (`)`).
- **Important symbols/config:** Internal subset defines `<!ELEMENT animal ANY>` and includes malformed PI: `<?_) ... ?>`.
- **Dependencies:** XML 1.0 PI/PITarget grammar enforcement in parser (here exercised via Qt `qxmlstream` test corpus).
- **Integration role:** Ensures tokenizer/name-class logic rejects illegal PITarget chars even inside DTD internal subset.
- **Risks:** Parser may misreport this as missing whitespace after PITarget instead of illegal name char, masking root-cause classification.
- **Study notes:** Compare failure position at PI start vs after `_`; confirms whether parser validates target char-by-char.

### `ibm88n02.xml`
- **Purpose:** Same P88 negative pattern, illegal second PITarget char `#x003B` (`;`).
- **Important symbols/config:** `<?_; ... ?>` inside DOCTYPE internal subset.
- **Dependencies:** PI scanning and XML NameChar tables.
- **Integration role:** Companion case broadening ASCII punctuation coverage for PITarget rejection.
- **Risks:** If parser normalizes/recovers incorrectly, malformed PI could leak as pseudo-data.
- **Study notes:** Useful for distinguishing delimiter handling bugs from Unicode-category bugs.

### `ibm88n03.xml`
- **Purpose:** Negative case with illegal second PITarget char `#x066A` (`٪`).
- **Important symbols/config:** `<?_٪ ... ?>` in DTD subset.
- **Dependencies:** Unicode-aware name classification for PI target parsing.
- **Integration role:** Verifies non-ASCII symbol handling does not accidentally pass as name character.
- **Risks:** Locale/Unicode table drift across XML versions can cause inconsistent behavior.
- **Study notes:** Good probe for “looks numeric/symbolic” code points outside XML NameChar set.

### `ibm88n04.xml`
- **Purpose:** Illegal second PITarget char `#x06FA` (`ۺ`) under P88 not-wf.
- **Important symbols/config:** `<?_ۺ ... ?>`.
- **Dependencies:** Parser’s Unicode name-start/name-char policy.
- **Integration role:** Extends Arabic-script range coverage for invalid PITarget chars.
- **Risks:** Different Unicode database versions may classify edge-script chars differently.
- **Study notes:** Track whether failure is deterministic across parser builds/platforms.

### `ibm88n05.xml`
- **Purpose:** Illegal second PITarget char `#x0970` (`॰`).
- **Important symbols/config:** `<?_॰ ... ?>`.
- **Dependencies:** PI target grammar + Devanagari codepoint classification.
- **Integration role:** Regression guard for Indic-range symbol acceptance bugs.
- **Risks:** Over-permissive NameChar tables could admit punctuation-like marks.
- **Study notes:** Pair with valid Indic-name tests to confirm boundary behavior.

### `ibm88n06.xml`
- **Purpose:** Illegal second PITarget char `#x09F2` (`৲`).
- **Important symbols/config:** `<?_৲ ... ?>`.
- **Dependencies:** Unicode char class mapping in XML scanner.
- **Integration role:** Bengali block invalid-char coverage.
- **Risks:** Parser may treat currency/numeric symbols as letters in custom tables.
- **Study notes:** Check consistency with other Bengali block code points in suite.

### `ibm88n08.xml`
- **Purpose:** Illegal second PITarget char `#x0AF0` (`૰`).
- **Important symbols/config:** `<?_૰ ... ?>`.
- **Dependencies:** Gujarati block classification in NameChar checks.
- **Integration role:** Cross-script robustness for PITarget rejection logic.
- **Risks:** Silent acceptance could affect downstream PI processing/security assumptions.
- **Study notes:** Useful for fuzzing around neighboring Gujarati code points.

### `ibm88n09.xml`
- **Purpose:** Illegal second PITarget char `#x0B70` (`୰`).
- **Important symbols/config:** `<?_୰ ... ?>`.
- **Dependencies:** Oriya/Odia block handling in parser.
- **Integration role:** Adds another Indic script boundary test for PI target parsing.
- **Risks:** Inconsistent behavior between DTD-context PI and document-content PI paths.
- **Study notes:** Validate same rejection if equivalent PI is moved outside DOCTYPE.

### `ibm88n10.xml`
- **Purpose:** Illegal second PITarget char `#x0C65` (`౥`).
- **Important symbols/config:** `<?_౥ ... ?>`.
- **Dependencies:** Telugu block classification tables.
- **Integration role:** Ensures parser does not over-accept Telugu numeric/symbol chars in PITarget.
- **Risks:** Table compression/optimization bugs could blur script-specific boundaries.
- **Study notes:** Good for differential testing against other XML engines.

### `ibm88n11.xml`
- **Purpose:** Illegal second PITarget char `#x0CE5` (`೥`).
- **Important symbols/config:** `<?_೥ ... ?>`.
- **Dependencies:** Kannada block NameChar validation.
- **Integration role:** Continues P88 invalid-digit/symbol matrix.
- **Risks:** Accept/reject drift when upgrading Unicode or parser internals.
- **Study notes:** Keep with adjacent Kannada test files to detect partial regressions.

### `ibm88n12.xml`
- **Purpose:** Illegal second PITarget char `#x0CF0` (`೰`).
- **Important symbols/config:** `<?_೰ ... ?>`.
- **Dependencies:** PI target lexical validation in DTD parsing mode.
- **Integration role:** Additional Kannada-range negative case improving granularity.
- **Risks:** Error recovery may consume too much input and misalign subsequent diagnostics.
- **Study notes:** Observe line/column stability for CI baselines.

### `ibm88n13.xml`
- **Purpose:** Illegal second PITarget char `#x0D70` (`൰`).
- **Important symbols/config:** `<?_൰ ... ?>`.
- **Dependencies:** Malayalam block classification.
- **Integration role:** Script-diverse invalid PITarget coverage.
- **Risks:** Parser forks (DOM/SAX/stream) may diverge in this edge case.
- **Study notes:** Confirm identical behavior across Qt XML front-ends if multiple are tested.

### `ibm88n14.xml`
- **Purpose:** Illegal second PITarget char `#x0E5A` (`๚`).
- **Important symbols/config:** `<?_๚ ... ?>`.
- **Dependencies:** Thai block char validity in NameChar checks.
- **Integration role:** Southeast Asian script edge coverage for PI target rules.
- **Risks:** Rare-codepoint handling bugs can hide until internationalized inputs appear.
- **Study notes:** Pair with legal Thai-name tests to verify strict boundary, not blanket rejection.

### `ibm88n15.xml`
- **Purpose:** Illegal second PITarget char `#x0EDA` (`໚`).
- **Important symbols/config:** `<?_໚ ... ?>`.
- **Dependencies:** Lao block Unicode handling in XML lexer.
- **Integration role:** Adds Lao-range negative conformance data point.
- **Risks:** Normalization/preprocessing layers could alter codepoint before parser sees it.
- **Study notes:** Preserve exact encoding during test execution; avoid editor auto-normalization.

### `ibm88n16.xml`
- **Purpose:** Illegal second PITarget char `#x0F2A` (`༪`).
- **Important symbols/config:** `<?_༪ ... ?>`.
- **Dependencies:** Tibetan block classification under XML Name rules.
- **Integration role:** Final visible case in this group, strengthening cross-block invalid-char coverage for P88.
- **Risks:** Engine may emit generic PI syntax error, reducing diagnostic precision.
- **Study notes:** Treat as lexical conformance sentinel: failure should occur before meaningful document content parsing (`<animal/>`).
