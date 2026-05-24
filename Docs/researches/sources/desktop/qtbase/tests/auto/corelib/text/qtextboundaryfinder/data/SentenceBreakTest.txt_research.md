# Research: sources/desktop/qtbase/tests/auto/corelib/text/qtextboundaryfinder/data/SentenceBreakTest.txt

Source group: `group-015999-b7e410430bb8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/auto/corelib/text/qtextboundaryfinder/data/GraphemeBreakTest.txt`

- **Purpose:** Canonical Unicode 17.0.0 grapheme-cluster break conformance data (`Date: 2025-03-24`) used as golden input/output for Qt text-boundary tests.
- **Important symbols/configuration:**  
  `÷` = break allowed, `×` = no break; hex code points; comments include sample names, Grapheme_Cluster_Break classes, and rule IDs (for example `[3.0]`, `[9.0]`, `[9.3]`, `[11.0]`, `[12.0]`, `[13.0]`, `[999.0]`).  
  Coverage includes CR/LF/control, Extend/ZWJ, RI pairs, Hangul L/V/T/LV/LVT, Prepend, SpacingMark, ExtPict, and conjunct-linking scripts.
- **Dependencies:** Unicode UCD/UAX #29 test format (`GraphemeBreakTest.html`, TR44 metadata in header); parser in Qt tests must understand marker syntax and comments.
- **Integration role:** Provides exhaustive regression vectors for `QTextBoundaryFinder` grapheme mode; validates boundary logic across emoji, Indic conjuncts, Hangul, and mixed-script edge cases.
- **Risks:**  
  Unicode version drift can invalidate expected splits.  
  Test parser can break if Unicode changes comment format (explicitly allowed by header).  
  Large static matrix (766 lines) can hide update diffs and increase test maintenance cost.
- **Study notes:** Focus on newer rule families (RI parity, ZWJ + ExtPict, conjunct linker rule `[9.3]`) and fallback markers like `[999.0]` to understand “default/no-special-rule” transitions.

## `sources/desktop/qtbase/tests/auto/corelib/text/qtextboundaryfinder/data/REUSE.toml`

- **Purpose:** REUSE licensing metadata for data files in this folder.
- **Important symbols/configuration:**  
  `version = 1`; annotation applies to `["*.txt"]` with `precedence = "closest"`; sets `SPDX-License-Identifier = "Unicode-3.0"` and copyright text.
- **Dependencies:** REUSE/SPDX tooling in CI or release checks.
- **Integration role:** Ensures Unicode-derived test vectors are license-attributed uniformly without per-file SPDX headers.
- **Risks:** Potential metadata staleness: file-level headers show © 2025 Unicode, but REUSE annotation says © 2023; this may trigger compliance review questions.
- **Study notes:** Confirm project policy on year ranges vs single-year SPDX copyright text.

## `sources/desktop/qtbase/tests/auto/corelib/text/qtextboundaryfinder/data/SentenceBreakTest.txt`

- **Purpose:** Canonical Unicode 17.0.0 sentence-break conformance data (`Date: 2025-01-27`) for validating sentence boundary detection.
- **Important symbols/configuration:**  
  Same `÷`/`×` delimiter model; comments encode Sentence_Break classes (`CR`, `LF`, `Sep`, `Sp`, `Lower`, `Upper`, `OLetter`, `Numeric`, `ATerm`, `STerm`, `Close`, `SContinue`, `Format`, `Extend`, `XX`) and rule IDs (`[4.0]`, `[5.0]`, `[8.0]`, `[8.1]`, `[9.0]`, `[10.0]`, `[11.0]`, `[998.0]`).  
  Includes abbreviation/ellipsis-style cases, CRLF handling, CJK punctuation, and heavy `WORD JOINER` (`2060`) stress tests.
- **Dependencies:** Unicode sentence break algorithm definitions (`SentenceBreakTest.html`, UAX #29) and Qt’s sentence-mode parser.
- **Integration role:** Golden expected boundaries for `QTextBoundaryFinder` sentence mode; prevents regressions in punctuation/whitespace-sensitive segmentation.
- **Risks:**  
  Rule-order sensitivity (especially around `ATerm/STerm + Close + Sp + Upper`).  
  `Format/Extend` handling is subtle and easy to regress.  
  Upstream Unicode format/rule changes may require synchronized test + implementation updates.
- **Study notes:** Prioritize understanding `[998.0]` “continue scanning” behavior versus hard breaks, and compare with grapheme data to avoid conflating boundary models.

