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
