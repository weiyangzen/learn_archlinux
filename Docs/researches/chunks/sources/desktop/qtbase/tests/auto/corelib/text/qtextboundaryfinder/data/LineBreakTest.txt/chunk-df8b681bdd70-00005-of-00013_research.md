## `sources/desktop/qtbase/tests/auto/corelib/text/qtextboundaryfinder/data/LineBreakTest.txt` (chunk `00005/00013`)

### Purpose
This chunk is part of a Unicode line-break conformance dataset used by Qt text-boundary tests.  
Each line encodes expected break behavior between code points for `QTextBoundaryFinder` line mode.

### Important symbols / structure
- `×` means **no break** at that boundary.
- `÷` means **break allowed** at that boundary.
- Hex code points define the test sequence (`AC00`, `05BE`, `231A`, `1FFFD`, etc.).
- Comments include:
  - Unicode character names.
  - Line break classes (`H2`, `H3`, `HH`, `HL`, `HY`, `ID`, `OP`, `CL`, `NU`, `PR`, `PO`, `CM`, `ZW`, `WJ`, etc.).
  - Rule IDs like `[7.01]`, `[9.0]`, `[18.0]`, `[21.xx]`, `[23.xx]`, `[24.03]`, `[25.13]`, `[28.0]`, `[30.01]`, `[999.0]`.

### What this chunk specifically covers
- Large cross-product-style cases around:
  - Hangul syllables (`AC00`, `AC01`),
  - Hebrew punctuation/letters (`05BE`, `05D0`),
  - Hyphen (`002D`),
  - Ideographic/emoji-like ID cases (`231A`, reserved `1FFFD`),
  - Plus modifiers/contexts (space `0020`, combining mark `0308`, control/newline chars, punctuation classes).
- Repeated 4-pattern variants are common:
  - base pair,
  - base + space,
  - base + combining mark,
  - base + combining mark + space.

### Dependencies
- Depends on Unicode Line Break property data and rule semantics (UAX #14-aligned behavior).
- Depends on Qt’s test parser for this data format (in `qtextboundaryfinder` autotests).
- Sensitive to Unicode version used by Qt’s generated/bundled test expectations.

### Integration role
- Acts as a golden oracle for line-break boundary decisions.
- Verifies script-mixing behavior (Hangul/Hebrew/Latin-like punctuation/ID/emoji-related and reserved code points).
- Catches regressions when text boundary logic or Unicode tables change.

### Risks / maintenance concerns
- High churn risk across Unicode version bumps (property/rule reclassification can invalidate many lines).
- Reserved/unassigned code point cases (`1FFFD`, `1F8FF`, `EFFFD`) are especially version-sensitive.
- Includes control-like entries (`0000`, CR/LF/NEL, ZWJ/WJ/ZWSP) that can break fragile parsers if handling is not robust.
- File size and combinatorial density can make failures noisy and hard to localize.

### Study notes
- `18.0` appears repeatedly on transitions involving explicit spaces, consistent with space-driven break logic.
- `9.0` repeatedly binds combining marks (`CM`) and joiners.
- Hebrew-specific behavior (`HH`/`HL`) uses distinct rule IDs (`20.1`, `28.0`, `30.01`) and is heavily exercised here.
- `999.0` appears as a fallback/default break marker in many cross-class transitions; treat it as expected rule bucket from generator, not necessarily a literal UAX rule number.
