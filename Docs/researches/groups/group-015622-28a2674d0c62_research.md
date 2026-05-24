### `ibm89n01.xml`
- **Purpose:** Negative XML conformance case (`not-wf`, P89) to ensure parser rejects PI target names containing illegal extender `U+00B6` (`¶`).
- **Important symbols/configuration:** PI `<?_¶ ... ?>`; minimal internal DTD (`<!ELEMENT animal ANY>`); single `<animal/>` element.
- **Dependencies:** XML tokenizer and Name/PITarget character-class validation (Unicode-aware), PI parsing path.
- **Integration role:** Input fixture for `qxmlstream` XML-Test-Suite runs; expected outcome is a well-formedness error.
- **Risks:** If parser uses permissive/incorrect NameChar tables, this may be accepted incorrectly.
- **Study notes:** Isolates PITarget validation with otherwise simple document structure.

### `ibm89n02.xml`
- **Purpose:** Same negative PITarget test pattern, illegal extender `U+00B8` (`¸`).
- **Important symbols/configuration:** PI `<?_¸ ... ?>`, same tiny DTD and `<animal/>`.
- **Dependencies:** PI target lexical validation and Unicode classification.
- **Integration role:** Regression guard for boundary characters near Latin-1 extender-like symbols.
- **Risks:** Locale/encoding mishandling could misclassify the byte/char and hide parser bug.
- **Study notes:** Variant of `n01` with a different code point to probe table correctness.

### `ibm89n03.xml`
- **Purpose:** Reject PITarget containing illegal extender `U+02D2` (`˒`).
- **Important symbols/configuration:** PI `<?_˒ ... ?>`; same internal DTD and root element.
- **Dependencies:** Unicode range checks used by Name production handling.
- **Integration role:** Expands negative coverage beyond Latin-1 into modifier-letter ranges.
- **Risks:** Incomplete Unicode range implementation may pass this incorrectly.
- **Study notes:** Good probe for code paths that special-case only common ASCII/Latin ranges.

### `ibm89n04.xml`
- **Purpose:** Negative PITarget case for illegal extender `U+03FE` (`Ͼ`).
- **Important symbols/configuration:** PI target includes `_Ͼ`.
- **Dependencies:** XML PI parsing + Greek-range character validation.
- **Integration role:** Cross-script conformance check in xmlconf batch.
- **Risks:** Parsers with outdated XML char tables may diverge on this boundary.
- **Study notes:** Keeps document otherwise minimal to attribute failure to PITarget char legality.

### `ibm89n05.xml`
- **Purpose:** Ensure illegal extender `U+065F` (`ٟ`) in PITarget is rejected.
- **Important symbols/configuration:** PI `<?_ٟ ... ?>`, internal DTD, `<animal/>`.
- **Dependencies:** Unicode-aware NameChar policy for Arabic block characters.
- **Integration role:** Script-diverse negative fixture for `qxmlstream` conformance.
- **Risks:** Over-broad acceptance of non-Latin letters in PI targets can cause false passes.
- **Study notes:** Useful for verifying parser behavior is spec-table driven, not script-heuristic.

### `ibm89n06.xml`
- **Purpose:** Negative test using illegal extender `U+0EC7` (`໇`) in PITarget; also mirrors char use in an element name.
- **Important symbols/configuration:** PI `<?_໇ ... ?>`; extra `<IllegalExtender໇/>` after `<animal/>`.
- **Dependencies:** PI target validator, element-name validator, and document well-formedness checks.
- **Integration role:** Stress fixture in not-wf set for multiple parser checks.
- **Risks:** Contains multiple independent WF problems (invalid name char and multiple top-level elements), which can mask which error is reported first.
- **Study notes:** Diagnostic-order-sensitive; best used to assert “error occurs,” not exact first-error identity unless harness defines it.

### `ibm89n07.xml`
- **Purpose:** Reject illegal extender `U+3006` (`〆`) in PITarget (and reused in element name).
- **Important symbols/configuration:** PI with `_〆`; trailing `<IllegalExtender〆/>`.
- **Dependencies:** CJK punctuation/range handling in Name/PITarget logic; single-root enforcement.
- **Integration role:** East Asian code-point negative coverage in suite.
- **Risks:** Same multi-error ambiguity as `n06`.
- **Study notes:** Good for catching implementations that over-accept CJK symbols in names.

### `ibm89n08.xml`
- **Purpose:** Negative PITarget test for illegal extender `U+3030` (`〰`), plus mirrored element-name usage.
- **Important symbols/configuration:** `<?_〰 ... ?>` and `<IllegalExtender〰/>`.
- **Dependencies:** Unicode class tables for wave-dash-like punctuation; WF root structure checks.
- **Integration role:** Additional CJK-symbol boundary case.
- **Risks:** Character normalization or font confusability can obscure debugging if logs are not code-point explicit.
- **Study notes:** Prefer asserting by code point (`U+3030`) in diagnostics.

### `ibm89n09.xml`
- **Purpose:** Reject PITarget containing illegal extender `U+3036` (`〶`), also used in element name.
- **Important symbols/configuration:** PI `_〶`; extra `<IllegalExtender〶/>`.
- **Dependencies:** Unicode punctuation handling in XML name validation, top-level element count enforcement.
- **Integration role:** Neighboring code-point coverage within same Unicode block.
- **Risks:** Multi-failure input may reduce precision of regression triage.
- **Study notes:** Complements `n08` by checking nearby range behavior, not just one representative char.

### `ibm89n10.xml`
- **Purpose:** Negative case for illegal extender `U+309C` (`゜`) in PITarget and element name.
- **Important symbols/configuration:** PI `_゜`; trailing `<IllegalExtender゜/>`.
- **Dependencies:** Kana mark handling in Name tables; XML document-structure WF checks.
- **Integration role:** Japanese-script-focused not-wf fixture.
- **Risks:** Implementations may incorrectly treat combining/iteration-like marks as name-legal.
- **Study notes:** Valuable for parsers that do ad-hoc script allowances instead of exact spec ranges.

### `ibm89n11.xml`
- **Purpose:** Reject illegal extender `U+309F` (`ゟ`) in PITarget; mirrored invalid element name present.
- **Important symbols/configuration:** `<?_ゟ ... ?>`; `<IllegalExtenderゟ/>`.
- **Dependencies:** NameChar legality across Hiragana block; root-element singularity checks.
- **Integration role:** Continuation of Japanese boundary-character negative tests.
- **Risks:** Same dual-error masking behavior as `n06`-`n10`.
- **Study notes:** Useful for checking off-by-one mistakes around allowed/disallowed block endpoints.

### `ibm89n12.xml`
- **Purpose:** Negative PITarget test for illegal extender `U+30FF` (`ヿ`), plus invalid element-name reuse.
- **Important symbols/configuration:** PI `_ヿ`; trailing `<IllegalExtenderヿ/>`.
- **Dependencies:** Katakana block boundary handling in parser name-validation logic.
- **Integration role:** End-of-range style probe in P89 not-wf set for `qxmlstream`.
- **Risks:** Parsers with stale or simplified Unicode tables may pass this unexpectedly; multi-error file can affect deterministic error text.
- **Study notes:** Good final boundary sample in this batch; pair with code-point-aware assertions.
