# Research: sources/base-system/glibc/localedata/charmaps/SHIFT_JISX0213

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/glibc/localedata/charmaps/SHIFT_JISX0213`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/glibc/localedata/charmaps/SHIFT_JISX0213/chunk-be4ccc51bbdd-00001-of-00002_research.md` |
| 2 | 262144-381706 | `Docs/researches/chunks/sources/base-system/glibc/localedata/charmaps/SHIFT_JISX0213/chunk-be4ccc51bbdd-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-be4ccc51bbdd-00001-of-00002`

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

### Chunk 2: `chunk-be4ccc51bbdd-00002-of-00002`

## `sources/base-system/glibc/localedata/charmaps/SHIFT_JISX0213` (chunk 2/2)

- **Purpose:** Final portion of the glibc charmap for `SHIFT_JISX0213`, mapping encoded byte pairs to Unicode code points and ending with width rules used by locale generation/runtime character handling.
- **Important symbols/configuration:**  
  - Mapping records follow `<Uxxxx> /xHH/xHH <CJK>` (or named compatibility tags), covering dense CJK ranges plus many supplementary-plane code points (`<U0002....>`).  
  - Includes many `CJK COMPATIBILITY IDEOGRAPH-...` mappings (`<UF9..>`, `<UFA..>`), which are compatibility-sensitive and important for round-trip behavior.  
  - Ends with `END CHARMAP`, then `WIDTH` table:
    - `<U3000>...<U6ECC> 2`
    - `<U6F3E>...<U0002A6B2> 2`
    - `END WIDTH`
- **Dependencies:** Parsed by glibc localedata tools (`localedef`) and used by conversion/ctype logic (e.g., multibyte conversion and display width behavior in locale-aware programs).
- **Integration role:** Defines the high end of the SHIFT_JISX0213 repertoire and width semantics so generated locales can decode bytes to Unicode and report East Asian wide characters correctly.
- **Risks / quality concerns:**  
  - Chunk starts mid-stream (`64> /xe8/xd0 ...`), so first visible record appears truncated in this partial view; cannot conclude file corruption from chunk alone.  
  - Heavy use of compatibility ideographs and supplementary characters increases risk of non-round-trip behavior if any mapping is altered.  
  - Width ranges are broad and have an apparent boundary split (`...U6ECC` then `U6F3E...`); this may be intentional but is a sensitive area for terminal alignment regressions.
- **Study notes:**  
  - Byte lead ranges in this section (`0xE8` through `0xFC`) indicate later extension blocks of the encoding.  
  - Presence of many rare/extension CJK points suggests this tail is mostly JIS X 0213 extended repertoire coverage rather than common-use kana/basic kanji.
