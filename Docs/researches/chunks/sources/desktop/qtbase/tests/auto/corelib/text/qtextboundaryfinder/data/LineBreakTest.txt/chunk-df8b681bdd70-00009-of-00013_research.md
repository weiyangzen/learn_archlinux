## CHUNK Research Notes: `sources/desktop/qtbase/tests/auto/corelib/text/qtextboundaryfinder/data/LineBreakTest.txt` (bytes `2097152-2359296`)

### Purpose
This chunk is test-vector data for Unicode line breaking behavior used by Qt’s `qtextboundaryfinder` tests.  
It encodes expected break/non-break boundaries for many code point pairs/sequences.

### Important Symbols / Configuration
- `×` means **no line break** at that boundary.
- `÷` means **line break allowed** at that boundary.
- Hex code points (`0024`, `00AB`, `0E31`, etc.) define test sequences.
- Comments include:
  - Character names and line-break class tags (e.g., `PRmEastAsian`, `QU_Pi`, `SA_Mn`, `CJ`, `RI`, `ZWJ`).
  - Rule identifiers like `[7.01]`, `[18.0]`, `[19.12]`, `[24.03]`, `[28.0]`, `[999.0]`.
- Repeated patterning with:
  - optional combining mark `0308`,
  - optional `0020` SPACE,
  - then a target code point/class.
- This slice heavily exercises sequences starting with `0024`, `00AB`, `00BB`, `0022`, `0E31`, `102C`, `0E01`.

### Dependencies
- Depends on Unicode line-break class taxonomy and rule numbering conventions.
- Consumed by Qt auto-tests for `QTextBoundaryFinder` line boundary logic.
- Likely generated from Unicode conformance test sources (format strongly matches UAX #14 test style).

### Integration Role
- Serves as a ground-truth corpus: test harness parses lines and verifies Qt’s computed boundaries match `×/÷` expectations.
- Validates behavior across punctuation, East Asian classes, combining marks, emoji-related classes, Indic/SEA script marks, controls, and reserved code points.

### Risks
- **Version drift risk:** if Qt line-break tables and this dataset are from different Unicode versions, failures can be noisy or misleading.
- **Parser fragility risk:** harness must correctly ignore comments and parse dense sequences; any format assumption break can invalidate many tests.
- **Coverage interpretation risk:** rule IDs like `[999.0]` appear frequently; exact semantic meaning should be confirmed from generator/spec docs before changing logic.
- **Maintenance cost:** huge combinatorial expansions make manual review difficult and regressions hard to triage without tooling.

### Study Notes
- Treat each line as: expected boundaries + sequence + explanatory annotation.
- For debugging failures, inspect:
  1. leading class (e.g., `QU_Pf`, `SA_Mn`),
  2. inserted modifiers (`0308`, `0020`),
  3. target class,
  4. cited rule number.
- This chunk is especially useful for edge behavior around:
  - quote/currency punctuation interactions,
  - SE Asian combining/vowel marks (`SA_Mn`/`SA_Mc`),
  - control/space/zero-width handling (`SP`, `ZW`, `WJ`, `ZWJ`),
  - reserved/ext pictographic-adjacent code points.
