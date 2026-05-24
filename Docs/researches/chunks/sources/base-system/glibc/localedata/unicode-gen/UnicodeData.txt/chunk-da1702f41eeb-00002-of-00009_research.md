## CHUNK Notes — `sources/base-system/glibc/localedata/unicode-gen/UnicodeData.txt` (bytes 262144–524288)

### Purpose
This chunk is a middle slice of the Unicode Character Database core table (`UnicodeData.txt`), used as source data for glibc’s Unicode/localedata generation pipeline. It defines per-code-point properties that downstream generators use for classification, case mapping, normalization-related decomposition metadata, numeric values, and bidi behavior.

### Important symbols / configuration observed
- **Record format**: semicolon-separated fields per code point (`Code;Name;General_Category;Canonical_Combining_Class;Bidi_Class;Decomposition;Numeric...;Bidi_Mirrored;...;Upper;Lower;Title`).
- **Major ranges in this chunk**:
  - `U+1400`+ Canadian Syllabics and extensions.
  - Ogham, Runic, Philippine scripts (Tagalog/Hanunoo/Buhid/Tagbanwa), Khmer, Mongolian, Limbu, Tai Le, New Tai Lue, Tai Tham, Balinese, Sundanese, Batak, Lepcha, Ol Chiki.
  - Extended combining marks (`U+1AB0+`, `U+1DC0+`), extended Latin/Greek case blocks (`U+1E00+`, `U+1F00+`).
  - Spaces/format controls (`U+2000+`), punctuation/symbol blocks, currency signs (`U+20A0+`), arrows/math operators (`U+2190+`, `U+2200+`), technical/box drawing/geometric/dingbat ranges (`U+2300+` onward).
- **Decomposition tags present**: `<compat>`, `<super>`, `<sub>`, `<circle>`, `<font>`, `<fraction>`, `<noBreak>`.
- **Case mapping-heavy areas**: Greek extended and Latin extended entries with explicit upper/lower/title mappings.
- **Combining class-heavy areas**: many `Mn/Me` entries with CCC values like `220`, `230`, etc.
- **Bidi/control-sensitive entries**: ZWJ/ZWNJ, bidi embedding/override/isolate controls (`U+200B..U+206F`).

### Dependencies
- Depends on the UnicodeData schema/version expected by glibc `unicode-gen` tooling.
- Practically coupled with other UCD inputs in such pipelines (for behavior not fully expressible in `UnicodeData.txt` alone), though this chunk itself is only this file’s rows.

### Integration role in glibc
- Feeds generated locale/ctype-related tables: character classes, case conversions, script-sensitive behavior, bidi/format control classification, and normalization decomposition metadata used by Unicode-aware processing in libc/locales.

### Risks / caveats
- **Chunk boundary truncation**: starts/ends mid-stream (first line appears partial; last line ends at `2761;`), so parsing this chunk alone is incomplete.
- **Field-position sensitivity**: empty fields are common; parser must preserve column positions.
- **Canonical vs compatibility decomposition confusion** can cause wrong normalization/collation behavior if misinterpreted.
- **Control/format characters** (ZWJ, bidi isolates/overrides) are easy to mishandle and can create text-security/rendering issues.

### Study notes
- Treat this as authoritative per-code-point metadata, not prose.
- For analysis, focus on:
  - `General_Category` for classification.
  - `CCC + Decomposition` for normalization logic.
  - `Upper/Lower/Title` for case conversion.
  - `Bidi_Class + format controls` for display/security-sensitive handling.
- Validate any conclusions against full-file context because this is only chunk `00002/00009`.
