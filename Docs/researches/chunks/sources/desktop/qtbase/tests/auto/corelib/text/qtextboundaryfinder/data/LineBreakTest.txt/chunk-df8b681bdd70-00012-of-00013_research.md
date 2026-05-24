### Chunk Notes: `LineBreakTest.txt` (chunk-df8b681bdd70-00012-of-00013)

**Purpose**
- This chunk is a large expected-results corpus for Unicode line-break behavior, used by Qt text boundary tests.
- It encodes where line breaks are allowed or forbidden across many script/punctuation combinations, including emoji, CJK, Hangul, Indic, Mongolian, and mixed-language prose.

**Important symbols / configuration in this chunk**
- `×` = no break opportunity between adjacent code points.
- `÷` = break opportunity.
- Hex code points (e.g., `1F3FB`, `200D`, `3041`) are annotated with Unicode names and line-break classes.
- Bracketed values like `[7.01]`, `[8.1]`, `[30.11]`, `[999.0]` appear to tag the governing line-break rule/path used for that boundary decision.
- This segment heavily exercises:
  - Emoji modifier + surrounding classes (`1F3FB` / `EM`)
  - Zero-width joiner behavior (`200D` / `ZWJ`)
  - Combining mark handling (`0308`, other `CM`)
  - East Asian punctuation/quotes/brackets (`OP/CL/CP`, fullwidth variants)
  - Regional-indicator flag behavior (`RI`, including pairing progression)
  - Hard separators (`CR/LF/NL/BK`, `U+2028`, `U+2029`)

**Dependencies / assumptions**
- Depends on Unicode line-break class assignments and rule ordering.
- Depends on the test harness correctly parsing this text format (`×`, `÷`, comments, rule tags).
- Depends on Qt’s `QTextBoundaryFinder` implementation matching the Unicode behavior encoded here.

**Integration role**
- Acts as golden test data for regression detection in line-break logic.
- Covers both synthetic edge cases and realistic multilingual sentences, helping catch bugs that only appear in mixed-script, punctuation-heavy, or emoji-rich text.

**Risks / maintenance concerns**
- Very high fragility: a small parser or rule-order change can invalidate many expectations.
- Unicode-version drift risk: class/property updates (especially emoji/ext pictographic/reserved code points) can desync expectations.
- Complex sequences (ZWJ + combining marks + spaces + punctuation) are easy to mishandle and produce subtle false positives/negatives.
- Includes rare controls and separators that can be normalized/filtered unintentionally by tools.

**Study notes**
- Read each test as a boundary graph: `÷ A × B ÷ C ...`.
- Focus first on repeated templates in this chunk:
  - `EM`/`ZWJ` prefixed permutations across many target classes.
  - Rule families `21.x`, `22.0`, `23.x`, `24.x`, `28.x`, `30.x`.
- The long multilingual examples near the end are especially useful for validating real-world punctuation and quotation behavior beyond isolated code-point pairs.
