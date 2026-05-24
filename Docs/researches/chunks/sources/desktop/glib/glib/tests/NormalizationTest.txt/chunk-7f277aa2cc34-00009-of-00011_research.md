## `sources/desktop/glib/glib/tests/NormalizationTest.txt` (chunk `00009/00011`)

**Purpose**
- This chunk is dense Unicode normalization test data: semicolon-separated normalization forms plus a trailing human-readable comment.
- It stress-tests canonical ordering and normalization stability for long sequences of combining marks across many scripts.

**Important symbols / configuration in this chunk**
- Repeated 5-field line shape: `src; col2; col3; col4; col5; # (...)`.
- The data appears to follow the standard normalization-test pattern (canonical/compatibility forms), with permutations that should normalize to identical results.
- Heavy use of combining classes and edge marks, e.g.:
  - Accent/ordering anchors: `0315`, `0300`, `0316`, `1DFA`.
  - Cross-script marks: Hebrew (`05AE`, `059A`), Devanagari (`093C`, `094D`), Katakana voiced mark (`3099`), Vedic/Tibetan/Lao/Thai/Myanmar/Cyrillic combining ranges, newer combining marks (`1ABx`, `1ACx`, `1DEx`, `20Dx`, `2DEx`), and non-BMP marks like `16FF0`.
- Many paired lines swap combining-mark order to verify canonical reordering behavior.

**Dependencies**
- Depends on Unicode normalization rules and combining-class tables for the Unicode version used by GLib.
- Depends on the test harness/parser correctly splitting semicolon columns and ignoring/parsing comments safely.

**Integration role**
- Serves as a large golden corpus for GLib normalization tests.
- Validates that normalization implementation handles:
  - cross-script combining sequences,
  - high/rare code points,
  - reorder-equivalent inputs producing stable normalized outputs.

**Risks / failure modes**
- Unicode-version drift: new/changed combining properties can invalidate expected outputs.
- Parser fragility due to huge file size and very long lines.
- Subtle regressions if implementation mishandles non-BMP code points or combining-class sorting.
- False confidence if tests only check equality but miss malformed parsing or truncation.

**Study notes**
- For analysis, treat this chunk as “stress vectors for canonical ordering,” not language semantics.
- Focus on repeated motifs:
  - same code points in different orders,
  - identical expected normalized columns across permutations,
  - script-mixing designed to force strict combining-class behavior.
- If debugging failures, first inspect combining class ordering and Unicode data version alignment.
