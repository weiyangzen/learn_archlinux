## CHUNK Notes — `sources/desktop/qtbase/tests/auto/corelib/text/qtextboundaryfinder/data/LineBreakTest.txt` (`chunk-df8b681bdd70-00006-of-00013`)

**Purpose**
- This chunk is conformance test data for Unicode line breaking behavior used by Qt’s `qtextboundaryfinder` tests.
- It encodes expected break opportunities between code points using `×` (no break) and `÷` (break), with inline rule/class annotations.

**Important symbols / configuration in this chunk**
- `×` / `÷`: expected boundary decisions.
- Hex code points (e.g., `1FFFD`, `2600`, `FE19`, `2024`, `002C`, `1100`, `11A8`) are test operands.
- Comment metadata includes:
  - Rule tags like `[7.01]`, `[9.0]`, `[13.02]`, `[18.0]`, `[21.04]`, `[26.01]`, `[29.0]`, `[999.0]`.
  - Unicode names and effective line-break classes (e.g., `SP`, `CM`, `ID`, `IN`, `IS`, `JL/JT/JV`, `H2/H3`, `OP/CL/CP`, `PR/PO`, `WJ/ZW/ZWJ`, `RI`, `EB/EM`, `SA_*`, etc.).
- Pattern structure is highly systematic: base pair tests plus variants inserting combining mark `0308` and/or space `0020` between tokens.

**What this partial chunk is exercising**
- A large cross-product around anchors including:
  - Unassigned/ext-pict-ish ID-like code points (`1FFFD`), symbol-like ID (`2600`), East Asian punctuation (`FE19`, `2024`, `002C`), and Hangul Jamo (`1100`, `11A8`).
- Interactions with many target classes: punctuation, numbers, quotes, brackets, controls (`CR/LF/NL/BK`), spaces (`SP/BA/GL/WJ/ZW`), emoji-related (`EB/EM/ZWJ`), and script-specific classes (Thai/Myanmar/Hebrew/Hangul/Balinese/Batak).
- Rule-sensitive transitions where adding `SP` or `CM` changes expected break decisions.

**Dependencies / integration role**
- Depends on Unicode Line Breaking Algorithm semantics (UAX #14-style class/rule behavior) and the test parser that reads this file format.
- Serves as a golden oracle consumed by Qt auto tests under `corelib/text/qtextboundaryfinder`, validating boundary logic against a fixed dataset.

**Risks**
- Unicode-version drift: expected results for reserved/unassigned and emoji-related code points can change across Unicode updates.
- High-volume generated matrix is hard to review manually; accidental edits are easy to miss.
- Control/whitespace code points in data (`0000`, `000A`, `000D`, `0085`, spaces) are vulnerable to editor normalization or tooling corruption.
- This is a partial chunk; completeness of surrounding pair coverage cannot be assessed from this slice alone.

**Study notes**
- Read each line as: `expected boundary sequence` + `explanatory derivation`.
- Track where the same anchor flips between `×` and `÷` as class/rule changes; those are the highest-value cases for debugging regressions.
- The repeated `+CM`, `+SP`, `+CM+SP` variants are especially useful for diagnosing LB9/LB18-style behavior interactions in implementations.
