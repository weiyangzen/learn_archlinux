### CHUNK: `sources/desktop/qtbase/tests/auto/corelib/text/qtextboundaryfinder/data/LineBreakTest.txt` (bytes 262144–524288)

- **Purpose**: This chunk is test-vector data for Unicode line-breaking conformance, used by Qt’s `QTextBoundaryFinder` auto tests. It encodes expected break/no-break positions between code points.
- **Format/Symbols**:
  - `×` = no line break at that boundary.
  - `÷` = line break allowed/required at that boundary.
  - Hex code points are followed by comments (`# ...`) with Unicode names, line-break classes, and rule IDs like `[7.01]`, `[9.0]`, `[18.0]`, `[21.04]`, `[999.0]`.
- **What this chunk focuses on**: Dense pairwise matrices around classes/code points such as `AP` (e.g., `11003`), `AS` (`1B50`), `B2` (`2014`), `BA` (`3000`), `BAm` (`0009`), `BB` (`00B4`), and `BK` (`000B`), plus many targets (`AI`, `AL`, `CJ`, `RI`, `EB/EM`, `GL`, Hangul classes, etc.).
- **Notable configuration pattern**: Repeated 4-case variants per pair:
  - base `X ? Y`
  - `X 0020 ? Y` (space insertion)
  - `X 0308 ? Y` (combining mark insertion)
  - `X 0308 0020 ? Y`
  This stresses rules for spaces and combining marks across class boundaries.
- **Dependencies**:
  - Depends on Unicode line-break class assignments and rule numbering.
  - Consumed by Qt test harness that parses this exact textual format (markers, hex tokens, comments).
- **Integration role**: Acts as canonical expected-output data to validate Qt line-break behavior against Unicode rules, including East Asian and emoji-related edge classifications (including unassigned/reserved ext-pict code points).
- **Risks**:
  - **Version drift**: Unicode class/rule updates can invalidate expectations.
  - **Format fragility**: parser likely sensitive to delimiters/order; manual edits can silently corrupt tests.
  - **Coverage complexity**: very repetitive matrix is hard to review manually; accidental truncation/merge issues are easy to miss.
- **Study notes**:
  - Treat this as generated conformance data, not hand-maintained logic.
  - Rule IDs in comments are key for debugging regressions: they indicate which Unicode LB rule produced each expected boundary.
  - `BK` rows in this chunk visibly enforce hard-break behavior compared with many soft-break contexts elsewhere.
