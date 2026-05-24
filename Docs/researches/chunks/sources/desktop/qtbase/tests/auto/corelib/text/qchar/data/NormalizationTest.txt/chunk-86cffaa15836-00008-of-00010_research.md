## CHUNK `chunk-86cffaa15836-00008-of-00010` — `sources/desktop/qtbase/tests/auto/corelib/text/qchar/data/NormalizationTest.txt`

### Purpose
This chunk is dense **normalization conformance data** for Qt’s text core tests.  
It stresses canonical/compatibility normalization behavior on long combining-mark sequences, especially tricky **reordering by combining class** and interactions across many scripts.

### Important symbols / structure
- Each test line uses the standard 5-field normalization test pattern:
  `source; field2; field3; field4; field5; # comment`
  (used to verify NFC/NFD/NFKC/NFKD invariants).
- Repeated motifs:
  - Base letters around combining stacks (`0061 ... 0062` = `a...b`).
  - Frequent anchors: `0315`, `0300`, `05AE`, `059A`, `0316`, `302A`.
  - Precomposed checks (e.g., `00E0`, `00E1`, `00E4`) validate compose/decompose correctness.
- This slice heavily covers combining marks from:
  - Hebrew (`0591..05C7`, `FB1E`)
  - Arabic and Arabic Extended (`0610..08FF`)
  - Syriac (`0711..074A`)
  - Samaritan (`0816..082D`)
  - Mandaic (`0859..085B`)
  - Devanagari/Bengali/Gurmukhi/Gujarati/Oriya/Kannada/Malayalam/Tamil virama/nukta sets
  - Tibetan (`0F18..0FC6`)
  - Thai/Lao tone/vowel marks
  - Myanmar (`1037`, `1039`, `103A`, `108D`)
  - Ethiopic combining marks (`135D..135F`)
  - Musical symbol combining mark (`1D16D`, non-BMP)

### Dependencies
- Depends on Unicode normalization semantics:
  - decomposition mappings
  - canonical combining class (CCC) ordering
  - composition exclusions/compatibility mappings
- Consumed by Qt normalization test code in the `qchar` autotest pipeline (parser + normalization implementation).

### Integration role
- Serves as a **reference oracle**: expected normalized outputs for pathological sequences.
- Protects against regressions when updating:
  - Unicode data tables
  - normalization code paths in QtCore (`QChar`/`QString` normalization behavior).

### Risks / failure modes
- **Unicode-version drift**: stale tables vs test data can cause widespread failures.
- **Incorrect CCC reordering** across mixed scripts (many examples intentionally cross script boundaries).
- **Non-BMP handling risk** (`1D16D`) if code incorrectly iterates UTF-16 code units.
- Parser robustness: huge file/very long repetitive data; fragile split/comment handling would misread cases.
- False assumptions that marks are script-local; this corpus explicitly tests global canonical ordering.

### Study notes
- Treat this as generated/spec-derived data, not hand-maintained logic.
- For debugging failures:
  1. isolate failing line’s code points,
  2. inspect CCC values + decomposition mappings,
  3. compare each normalization form output stepwise.
- This chunk is a partial window; conclusions are limited to this region’s emphasis on combining-mark reorder/composition stress tests.
