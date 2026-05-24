## Chunk Notes: `sources/desktop/qtbase/tests/auto/corelib/text/qtextboundaryfinder/data/LineBreakTest.txt` (bytes `1572864-1835008`)

- **Purpose:** This chunk is part of the Unicode line-break conformance corpus used by Qt’s `QTextBoundaryFinder` tests. It encodes expected break/no-break decisions for many code point pairs (and short contexts).
- **Format/Symbols:** `×` means *no line break*, `÷` means *line break allowed*. Each test line includes hex code points plus an inline comment with Unicode names, line break classes, and rule IDs like `[7.01]`, `[21.04]`, `[999.0]`.
- **What this chunk focuses on:** Repeated combinatorial cases around leading classes/code points including `11A8` (Hangul JT), `1160` (Hangul JV), `000A` (LF), `0085` (NEL), `3005` (NS), `203C` (NS), and later `0030` (NU), combined with spaces, combining marks (`0308`), punctuation, Hangul Jamo/syllables, emoji-related classes, and reserved/unassigned code points.
- **Important configuration signals in data:**  
  - Rule tags in comments appear to map expected behavior to specific UAX #14 rules (plus catch-all `999.0` cases).  
  - Hard-break behavior is explicitly exercised (`LF`, `NEL`, `CR`, `BK`) with rule IDs like `[5.03]`/`[5.04]`.  
  - East Asian and emoji-adjacent class variants are present (`OP_EastAsian`, `PR_EastAsian`, `ID_ExtPictUnassigned`, etc.).
- **Dependencies:** This data depends on Unicode line break class assignments and the UAX #14 rule set version used by Qt’s generator/parser. Test harness code must parse the `×/÷ + hex + comment` grammar correctly.
- **Integration role:** Serves as a golden, machine-readable oracle for regression/conformance tests in Qt Core text boundary logic; failures typically indicate rule-engine changes, Unicode data drift, or parser mismatches.
- **Risks:**  
  - Unicode-version skew (data vs runtime tables) can create widespread false failures.  
  - Because this is generated dense matrix data, manual edits are error-prone and hard to review.  
  - Comment-side metadata (`mEastAsian`, `ExtPictUnassigned`, etc.) can change across Unicode updates, affecting downstream tooling that relies on exact text.
- **Study notes:**  
  - Treat this as generated conformance input, not hand-maintained logic.  
  - For debugging, isolate by first code point/class block (as this chunk naturally does) and compare failing rule IDs first.  
  - Pay attention to context variants with `0308` and `0020`; many expected outcomes pivot on those intermediates rather than only the pair endpoints.
