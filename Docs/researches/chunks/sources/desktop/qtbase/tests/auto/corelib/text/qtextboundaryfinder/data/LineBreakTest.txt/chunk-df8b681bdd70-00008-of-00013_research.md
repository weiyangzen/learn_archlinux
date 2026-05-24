### CHUNK Notes — `sources/desktop/qtbase/tests/auto/corelib/text/qtextboundaryfinder/data/LineBreakTest.txt` (bytes `1835008-2097152`)

**Purpose**
- This chunk is test-vector data for Unicode line-breaking behavior used by Qt’s `qtextboundaryfinder` tests.
- It encodes expected break/no-break decisions between code point pairs (and small variants) using `×` (no break) and `÷` (break).

**Important symbols/configuration in this chunk**
- Record format: `×|÷ HEX ... ×|÷  # comments`, where comments include rule IDs like `[7.01]`, `[18.0]`, `[24.02]`, `[25.xx]`, `[27.02]`, `[13.xx]`, `[6.0]`, etc.
- Strong recurring pattern: same base pair is repeated with:
  - inserted combining mark `0308` (`CM...`)
  - inserted space `0020` (`SP`)
  - both (`0308` + `0020`)
- This chunk heavily exercises East Asian and punctuation/currency classes:
  - starters like `NU` (`0030`), `OP` (`2329`), `OPm` (`0028`), `PO` (`FE6A`,`0025`), `PR` (`20A9`,`0024`)
  - followers across many classes (`AI`, `AL`, `AP`, `AS`, `B2`, `BA`, `BK`, `CB`, `CL`, `CP`, `EX`, `GL`, `H2/H3`, `HL/HH`, `HY`, `ID`, `IN`, `IS`, `JL/JT/JV`, `NS`, `RI`, `SA_*`, `SY`, `VF/VI`, `WJ`, `ZW`, `ZWJ`, etc.)
- Includes reserved/unassigned/ext-pict test code points (e.g., `<reserved-1F8FF>`, `<reserved-EFFFD>`) to pin fallback behavior.

**Dependencies**
- Depends on Unicode line break property/class taxonomy and rule numbering reflected in comments.
- Consumed by Qt auto-test parsing logic for `QTextBoundaryFinder` line-break tests (format-sensitive plain text corpus).

**Integration role**
- Acts as a regression oracle: verifies Qt’s line-break engine against a broad combinatorial matrix, especially around punctuation/currency + East Asian + combining/spacing edge cases.
- Helps catch behavior drift when Unicode data tables or boundary logic are updated.

**Risks**
- High fragility to manual edits: tiny token changes (`×/÷`, hex, class tags) silently invalidate expectations.
- Rule IDs/class tags appear version-coupled; Unicode version bumps can require bulk corpus refresh.
- Large, repetitive corpus makes human review difficult; accidental truncation/order damage is easy.

**Study notes**
- Treat as generated/spec-derived data, not hand-authored logic.
- When debugging failures, map failing lines by rule ID and class pair first; the `CM`/`SP` variants usually indicate context-sensitivity around combining marks and spaces.
- For upgrades, compare diffs by rule-family (`13.*`, `24.*`, `25.*`, `27.*`) rather than by raw line count.
