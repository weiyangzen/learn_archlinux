## CHUNK: `sources/desktop/qtbase/util/unicode/data/UnicodeData.txt` (bytes `1310720-1572864`)

### Purpose
This chunk is a Unicode Character Database slice (semicolon-delimited records) defining code point properties for large hieroglyphic ranges, mainly Egyptian Hieroglyphs and the start of Anatolian Hieroglyphs. It is data, not executable logic.

### Important Symbols / Configuration
- Record shape matches `UnicodeData.txt` entries: `codepoint;name;general_category;combining_class;bidi_class;...`.
- Dominant properties in this chunk:
  - `Lo` (Letter, other) for most hieroglyph signs.
  - `Cf` (Format) for Egyptian layout/control signs (e.g., joiners, segment/enclosure controls around `U+13430`+).
  - `Mn` (Nonspacing Mark) for modifiers (e.g., mirror/damaged markers like `U+13440`, `U+13447`+), with bidi `NSM`.
- Major ranges visible:
  - Egyptian Hieroglyph named signs (`U+13142` onward, Gardiner-style names).
  - Egyptian controls/modifiers (`U+13430`+).
  - Large extended Egyptian runs named as `EGYPTIAN HIEROGLYPH-XXXXX` (algorithmic-style naming).
  - Anatolian Hieroglyph block begins at `U+14400` with `ANATOLIAN HIEROGLYPH A001...`.
- The leading `;;;;;` appears to be chunk-boundary artifact or partial line context, not meaningful data by itself.

### Dependencies
- Depends on Unicode data format conventions and parser correctness for fixed-field semicolon records.
- Downstream tools in Qt’s `util/unicode` pipeline likely consume this file to generate runtime Unicode property tables.

### Integration Role
This chunk supplies authoritative per-codepoint metadata used by generated Unicode tables (character class, combining behavior, bidi behavior). Those generated tables are then used by text processing layers (classification, normalization-related logic, bidi-sensitive handling, regex/property checks).

### Risks
- Misparsing `Cf`/`Mn` hieroglyph controls can break rendering/layout behavior for specialized scripts.
- Treating algorithmic-looking names (`...-13XXX`) as unassigned/placeholder is risky; they are explicit database entries here.
- Unicode version drift can cause behavior mismatches if generator code and data file versions are not kept aligned.
- Chunk-only review cannot validate cross-file invariants (version tags, range completeness, generator assumptions).

### Study Notes
- Verify how the local Qt unicode generator maps `Lo/Cf/Mn` + bidi classes into internal tables.
- Check adjacent chunks for range boundaries and any `<..., First>/<..., Last>` style range records.
- Confirm the Unicode version used by this repository’s `UnicodeData.txt` against generated artifacts to avoid stale-table regressions.
