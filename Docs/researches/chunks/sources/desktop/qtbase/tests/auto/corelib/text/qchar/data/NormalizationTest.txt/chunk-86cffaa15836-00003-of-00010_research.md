## Chunk Notes: `NormalizationTest.txt` (bytes `524288-786432`)

### Purpose
This chunk is part of Unicode normalization conformance test data used by Qt’s `qchar` tests. It provides expected normalization outputs for a large contiguous block of **Hangul syllables**.

### Important Symbols / Data Shape
- Each record follows the standard `NormalizationTest.txt` 5-field format:
  - `c1;c2;c3;c4;c5; # ...`
- In this Hangul-heavy region, patterns are mostly:
  - `c1 == c2 == c4` (precomposed Hangul syllable)
  - `c3 == c5` (decomposed Jamo sequence like `110x 116x [11xx]`)
- Comments label codepoint and name, e.g. `HANGUL SYLLABLE ...`.
- Coverage in this slice advances through many syllable series (e.g. `DD*`, `R*`, `M*`, `B*`, `BB*`), showing algorithmic enumeration of Hangul combinations.

### Dependencies
- Depends on Unicode normalization definitions (UAX #15) and canonical Hangul decomposition/composition rules.
- Consumed by Qt normalization test logic that parses semicolon-separated codepoint sequences.

### Integration Role
- Acts as a golden-reference corpus for regression testing `QChar`/Unicode normalization behavior.
- Validates that Qt normalization matches Unicode reference outputs for NFC/NFD/NFKC/NFKD-equivalent columns.

### Risks / Quality Concerns
- Extremely high risk of human-edit mistakes; this data should be treated as generated/reference, not manually curated.
- Chunk begins/ends mid-stream and appears to include boundary artifacts:
  - Starts with `LABLE DDOLB` (likely partial/cut text).
  - Ends with a truncated final line (`BF7E...`), indicating this is not a complete logical segment.
- A few visible comment glyph mismatches in the snippet may be copy/extraction artifacts; verify against source file bytes before concluding file corruption.
- Any editor auto-normalization or encoding conversion could silently break test intent.

### Study Notes
- This chunk is a good example of Hangul normalization invariants:
  - Precomposed syllables remain stable under composed forms.
  - Decomposed forms are deterministic `L + V (+ T)` Jamo sequences.
- For parser validation, check:
  - Exactly 5 semicolon fields per logical line.
  - Hex-token parsing with optional multi-codepoint sequences.
  - Comment stripping after `#` without affecting field parsing.
