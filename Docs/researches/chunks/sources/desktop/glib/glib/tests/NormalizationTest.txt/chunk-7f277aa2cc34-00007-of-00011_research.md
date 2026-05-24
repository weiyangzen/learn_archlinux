### `sources/desktop/glib/glib/tests/NormalizationTest.txt` (chunk `00007/00011`)

**Purpose**
- This chunk is a large conformance corpus for Unicode normalization behavior, not executable code.
- It validates decomposition/composition and canonical ordering across many compatibility blocks and combining-mark edge cases.

**Important symbols / structure**
- Record format is `field1;field2;field3;field4;field5; # comment`.
- In this file family, the 5 fields are the expected normalization-equivalent forms used by test harnesses (source + normalized targets).
- `@Part2 # Canonical Order Test` marks a section switch from compatibility mappings to combining-mark reordering stress tests.
- This chunk heavily covers:
  - Arabic presentation/ligature forms (`FDxx`, `FExx`).
  - Fullwidth/halfwidth compatibility chars (`FFxx`, `FFE*`).
  - Math alphanumeric symbols (`1D400+` ranges).
  - Arabic Mathematical Alphabetic Symbols (`1EE00+`).
  - Enclosed/squared symbols (`1F100+`, `1F200+`).
  - CJK compatibility ideographs (`2F800+`).
  - Canonical-order permutations with dense combining-mark stacks after `@Part2`.

**Dependencies**
- Depends on Unicode normalization data/model (canonical decomposition, compatibility decomposition, combining classes).
- Consumed by GLib’s normalization test runner/parser (must handle comments, section markers, BMP + supplementary code points).

**Integration role**
- Acts as a golden oracle for GLib text normalization regressions.
- Ensures `NFC/NFD/NFKC/NFKD`-equivalent outputs remain correct across scripts and symbol families, including non-Latin and astral planes.

**Risks**
- Very sensitive to Unicode-version drift; updates can legitimately change expected rows.
- Parser fragility risk: very long lines, huge code point values, and dense combining sequences.
- High risk of false failures if UTF-8 decoding, code-point tokenization, or combining-class sorting is off by one rule.
- Chunk is truncated mid-record at the end (`0061 059A 0316 1DFA ...`), so this view is incomplete by design.

**Study notes**
- Treat this as data-driven spec input, not hand-authored logic.
- For debugging failures, map failing row to:
  1. decomposition rule,
  2. canonical combining class ordering,
  3. recomposition eligibility.
- The `@Part2` cases are especially useful for diagnosing canonical-order bugs that pass simpler Latin-only tests.
