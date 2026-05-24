# Research: sources/desktop/qtbase/tests/auto/corelib/text/qtextboundaryfinder/data/WordBreakTest.html

Source group: `group-016000-2d7b7b4667d0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/text/qtextboundaryfinder/data/WordBreakTest.html`

### Purpose
Reference test artifact for Unicode word-boundary behavior used by Qt’s `qtextboundaryfinder` test data. It visualizes and documents expected break/no-break decisions for Word_Break classes (Unicode **17.0.0**, dated **2025-03-24**), and is explicitly marked **informative, not normative**.

### Important symbols and configuration
- Break markers:
  - `×` = no break
  - `÷` = break
- Rule IDs in cells/tooltips map decisions to numbered rules (`3.0`, `13.1`, `15.0`, `999.0`, etc.).
- Mechanically-defined helper sets:
  - `AHLetter = [ALetter | Hebrew_Letter]`
  - `ExtPict = Extended_Pictographic=True`
  - `MidNumLetQ = [MidNumLet | Single_Quote]`
- Includes mechanically transformed UAX#29-style rules:
  - synthetic boundary rules (`sot ÷`, `÷ eot`, fallback `÷ Any`)
  - decimalized rule numbering (e.g., WB13a -> `13.1`)
  - regex-like rewrite form (e.g., rule `4.0` absorb `Extend|Format|ZWJ`).

### Dependencies
- Linked companion test case list: `WordBreakTest.txt`.
- Relies on Unicode property taxonomy and UAX #29 semantics.
- External assets only for footer/copyright image/link from `unicode.org`.

### Integration role
- Serves as human-auditable ground truth for generated/paired word-break tests in Qt.
- Explains why specific pair/sequence outcomes occur via rule tracing, helping validate parser/segmenter behavior and diagnose regressions.

### Risks
- Because it is informative and mechanically rewritten, direct rule text may not exactly match normative UAX wording.
- Version drift risk: tied to Unicode 17.0.0; engine/property tables at different Unicode versions can produce mismatches.
- HTML is large/manual-reading-heavy, so easy to misinterpret without cross-checking `WordBreakTest.txt` and implementation logic.

### Study notes
- Prioritize rules `3.x`, `4.0`, `5–13`, `15/16`, `999.0` as the core decision path.
- Use sample strings section to understand multi-codepoint edge cases (RI pairing, ZWJ+ExtPict, Hebrew quote rules, Extend/Format absorption).


