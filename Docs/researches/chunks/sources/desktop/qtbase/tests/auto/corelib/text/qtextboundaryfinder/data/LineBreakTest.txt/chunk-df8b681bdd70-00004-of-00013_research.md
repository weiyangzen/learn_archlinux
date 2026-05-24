## Chunk Notes: `sources/desktop/qtbase/tests/auto/corelib/text/qtextboundaryfinder/data/LineBreakTest.txt` (chunk-df8b681bdd70-00004-of-00013)

### Purpose
This chunk is part of Qt’s golden test data for Unicode line-breaking behavior (`QTextBoundaryFinder` line mode).  
It encodes expected break/no-break decisions for many codepoint pairs (and small context variants) using UAX #14-style classes/rules.

### Important symbols/configuration in this chunk
- `×` = no line break allowed, `÷` = break allowed.
- Bracketed numbers like `[5.02]`, `[13.01]`, `[18.0]`, `[999.0]` appear to be applied rule IDs or generator tags.
- Rows are annotated with Unicode names and line break classes, e.g.:
  - `CR`, `LF`, `BK`, `SP`, `CM`, `ZWJ`, `GL`, `EX`, `CL`, `CP`, `OP`, `NU`, `IS`, `PR`, `PO`, `RI`, `EM`, `EB`, `ID`, `H2/H3/JL/JT/JV`, etc.
- Patterned context expansion is visible:
  - base pair
  - with `SPACE (0020)`
  - with combining mark `0308`
  - with both (`0308 + 0020`)
- The chunk begins/ends mid-line, confirming it is a partial view, not a standalone logical unit.

### Dependencies
- Depends on Unicode line break property taxonomy and rule semantics (UAX #14 data model).
- Consumed by Qt autotest code that parses this text format and compares actual boundary results.
- Likely generated from Unicode reference test data, then vendored into Qt test assets.

### Integration role
- Serves as authoritative expected-output corpus in `qtbase` text boundary tests.
- Validates regression-sensitive behavior across scripts and symbol classes (Latin, CJK, Hangul, Hebrew, Thai/Myanmar marks, emoji-related classes, control chars).

### Risks / maintenance concerns
- Highly version-sensitive: Unicode property/rule changes can invalidate many lines at once.
- Parser fragility risk if formatting deviates (mixed comments, long lines, class aliases).
- Large Cartesian expansions increase noise; hard to manually review failures without tooling.
- Mid-chunk artifacts (truncated tokens) can mislead manual inspection if taken out of full-file context.

### Study notes
- Read failures by class/rule family rather than codepoint-by-codepoint.
- In this segment, prioritize rules around:
  - hard breaks (`CR/LF/BK`),
  - spacing (`SP`, `GL`),
  - combining behavior (`CM`, `ZWJ`),
  - East Asian punctuation (`EX/CL/CP/OP`),
  - emoji/extended pictographic-adjacent classes (`RI/EB/EM/ID_ExtPictUnassigned`).
- The repeated 4-line context motif is intentional and useful for debugging context-sensitive break logic.
