## CHUNK Notes: `sources/desktop/qtbase/tests/auto/corelib/text/qchar/data/NormalizationTest.txt` (chunk `86cffaa15836-00010-of-00010`)

- **Purpose**
  - This tail chunk is a Unicode normalization conformance dataset segment, not executable code.
  - It stress-tests normalization with dense multi-mark sequences, especially rare combining marks and cross-script combinations.
  - It includes the `@Part3 # PRI #29 Test` section and reaches `# EOF`, so this is the file-ending portion.

- **Important symbols / configuration in this chunk**
  - Each test row uses **5 semicolon-separated fields** (`c1..c5` pattern used by NormalizationTest files), followed by a descriptive `# (...)` comment.
  - Frequent pattern: reordered combining marks around `0061` (`a`) and `0062` (`b`) to validate canonical ordering/composition stability.
  - Visible section marker: `@Part3 # PRI #29 Test` (historical normalization edge-case block).
  - Representative codepoint families exercised here:
    - Grantha combining signs (`11366..11374`)
    - Tirhuta/Siddham/Modi/Takri/Ahom virama/nukta marks
    - Bassa Vah tones (`16AF0..16AF4`)
    - Pahawh Hmong combining marks (`16B30..16B36`)
    - Musical combining marks (`1D165..1D1AD`) and Greek musical combining signs (`1D242..1D244`)
    - Mende Kikakui combining numbers (`1E8D0..1E8D6`)
    - Large Hangul coverage (precomposed syllables vs decomposed Jamo with `0334`)

- **Dependencies**
  - Depends on correct Unicode normalization tables/algorithms in the consumer:
    - Canonical combining class ordering
    - Canonical decomposition/composition
    - Compatibility mappings (for KC/KD columns)
  - Requires parser support for comments, directives (`@Part3`), and non-BMP code points.

- **Integration role**
  - Serves as golden input data for Qt Core text normalization tests (qchar test data path indicates fixture role).
  - This final chunk contributes high-entropy edge cases that catch regressions in combining-mark reorder/composition logic across scripts.

- **Risks**
  - **Unicode version drift**: if runtime tables differ from file version, false failures are likely.
  - **Non-BMP handling bugs**: many marks are outside BMP; UTF-16 surrogate handling must be correct.
  - **Ordering corner cases**: many rows rely on subtle combining-class reorder behavior.
  - **Chunk-boundary caveat**: this chunk starts mid-context (first token appears clipped), so standalone interpretation of very first line is incomplete.

- **Study notes**
  - Many adjacent line pairs are “same marks, different initial order” to verify identical normalized outcomes.
  - Rows with precomposed Latin (`00E0`) confirm expected composition in NFC/NFKC versus decomposed forms in NFD/NFKD.
  - Part3 entries heavily use `0334` (COMBINING TILDE OVERLAY) with script-specific vowel signs/Jamo to probe historically tricky composition boundaries.
