## `sources/base-system/glibc/localedata/cmn_TW.UTF-8.in` (chunk `3c6e4374d86d-00008-of-00010`)

### Purpose
This chunk is a large Han-character mapping table inside the `cmn_TW.UTF-8` locale source.  
Each row maps a literal character to a Unicode code point token, with a long numeric annotation that appears to encode sort/collation ordering metadata (likely stroke- or structure-based keys).

### Important symbols / format
- Row shape is consistent:  
  `字形 ; <U...> # 数字串`
- `;` separates glyph and `<U...>` codepoint form.
- `#` introduces a numeric key/comment.
- Numeric keys are mostly digits `1..5`, with strong shared prefixes across related characters, suggesting hierarchical ordering buckets.
- Includes BMP and non-BMP ideographs (`<U000xxxxx>`), plus many traditional forms and compatibility/rare extensions.

### Dependencies
- Depends on glibc locale data grammar and `localedef` processing.
- Depends on Unicode repertoire coverage used by locale/charmap handling.
- Downstream behavior likely ties into locale-sensitive collation/sort functions (`strcoll`, `strxfrm`) when this locale is active.

### Integration role
- Acts as part of the locale’s Han ordering dataset, not executable code.
- Provides deterministic ordering metadata for very large CJK sets in `cmn_TW.UTF-8`.
- This chunk is clearly mid-table continuation (not a boundary section), and ends in a truncated final line due to chunk cut.

### Risks
- High fragility: single-line corruption can silently alter collation behavior.
- Duplicate/missing entries or malformed `<U...>` tokens can cause locale build/runtime issues.
- Manual edits are error-prone because ordering keys are dense and pattern-based.
- Truncation at chunk end (`... # 32`) confirms partial context; correctness must be validated against full file.

### Study notes
- Treat as generated/curated data, not hand-maintained prose.
- Validate changes with `localedef` and locale sort regression tests on representative Han strings.
- If researching ordering logic, compare prefix families in numeric keys (many clusters share long common prefixes) to infer grouping strategy.

