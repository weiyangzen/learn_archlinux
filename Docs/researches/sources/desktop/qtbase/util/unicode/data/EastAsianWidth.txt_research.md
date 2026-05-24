# Research: sources/desktop/qtbase/util/unicode/data/EastAsianWidth.txt

Source group: `group-017496-f9d570fcf95f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/util/unicode/data/EastAsianWidth.txt`

**Purpose**  
Normative Unicode Character Database data file defining `East_Asian_Width` for code points/ranges (Unicode 17.0.0, dated 2025-07-24). It classifies characters for display-cell width behavior (especially CJK vs non-CJK contexts).

**Important symbols / configuration**  
Uses six width classes: `A`, `F`, `H`, `N`, `Na`, `W`.  
Key defaults encoded in header:
- `@missing: 0000..10FFFF; N` (default is `N` unless listed)
- Unassigned code points in CJK blocks default to `W`
- Undesignated code points in Planes 2 and 3 default to `W`  
Format is strict `range_or_codepoint ; property # comments`.

**Dependencies**  
Depends on Unicode standards/data conventions:
- UAX #11 (East Asian Width)
- UAX #44/UCD file format conventions  
Also implicitly depends on tooling in Qt’s Unicode-data pipeline that parses this exact syntax.

**Integration role**  
Acts as source input for generated/runtime width tables in Qt text/layout subsystems (terminal-like alignment, monospaced rendering assumptions, line breaking/column calculations, etc.). This file is data, not executable logic.

**Risks / maintenance concerns**  
- Manual edits are high risk: small range mistakes cause broad rendering regressions.
- Version skew with other Unicode data files can produce inconsistent behavior.
- `A` (Ambiguous) handling is context-sensitive in consumers; wrong policy downstream can break alignment in mixed-locale text.
- Emoji/CJK expansion across Unicode versions means stale data quickly causes width mismatches.

**Study notes**  
- Read header rules first; they define behavior not obvious from individual lines.
- Verify parser correctness for range boundaries, hex parsing, and comments.
- Pay special attention to transitions among `Na/N/A/W/F/H` in punctuation/symbol blocks and CJK/emoji regions.
- Treat file as upstream-synced artifact; prefer regeneration/update scripts over hand-editing.

