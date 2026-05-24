## `sources/base-system/glibc/localedata/charmaps/SHIFT_JISX0213` (chunk `00001/00002`)

### Purpose
Defines a glibc charmap for `SHIFT_JISX0213`, mapping Unicode code points (`<U....>`) to 1-byte/2-byte encoded byte sequences for locale compilation and iconv-style conversion.

### Important symbols/configuration in this chunk
- Header directives:
  - `<code_set_name> SHIFT_JISX0213`
  - `<comment_char> %`
  - `<escape_char> /`
  - `<mb_cur_min> 1`, `<mb_cur_max> 2` (variable-width encoding, 1–2 bytes)
- `CHARMAP` section format:
  - `<Uxxxx> /xHH` or `/xHH/xHH` plus optional character name/class.
- Notable mapping traits visible here:
  - ASCII-like single-byte area includes Shift-JIS quirks:
    - `0x5C -> U+00A5 (YEN SIGN)` (not backslash)
    - `0x7E -> U+203E (OVERLINE)`
  - Halfwidth Katakana block (`0xA1`–`0xDF`) mapped to `U+FF61`..`U+FF9F`.
  - Large two-byte mappings (`0x81..`, `0x82..`, etc.) for punctuation, kana, Greek/Cyrillic, symbols, and extensive CJK.
  - Includes compatibility/supplementary characters (`U+FAxx`, `U+2000B`, etc.).
  - `%`-prefixed commented sequence mappings (e.g., decomposed voiced/semi-voiced forms), indicating intentionally disabled or documentary entries.

### Dependencies
- Consumed by glibc locale tooling (`localedef`) and conversion infrastructure using charmaps.
- Semantically depends on Unicode code point definitions and JIS X 0213 / Shift_JISX0213 mapping conventions.
- Practical behavior depends on locale definitions that reference this charmap.

### Integration role
Acts as a source-of-truth mapping file in glibc localedata for building Japanese locales and enabling charset conversion paths involving `SHIFT_JISX0213`.

### Risks / gotchas
- Known legacy ambiguity risks:
  - Yen/backslash confusion (`0x5C`)
  - Wave dash/fullwidth tilde and similar punctuation normalization mismatches.
- Presence of compatibility ideographs and supplementary CJK can cause round-trip or normalization surprises across systems.
- Commented-out composed mappings suggest potential differences between expected composed behavior and actual converter output.
- This is only chunk 1: file is truncated mid-entry (`<U97...`), so completeness/terminator validation is not possible from this chunk alone.

### Study notes
- In chunk 2, verify:
  - `END CHARMAP` and structural closure.
  - Remaining lead-byte ranges and whether all byte slots are uniquely assigned.
  - Any duplicate Unicode targets or duplicate byte sequences affecting reversible conversion.
- Compare tricky punctuation mappings against modern Unicode/JIS expectations before changing anything.
