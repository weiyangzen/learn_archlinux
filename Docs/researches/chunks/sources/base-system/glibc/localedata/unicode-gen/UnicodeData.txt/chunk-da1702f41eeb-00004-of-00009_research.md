## `sources/base-system/glibc/localedata/unicode-gen/UnicodeData.txt` (chunk `00004/00009`)

### Purpose
This chunk is part of the Unicode Character Database master table that glibc’s `unicode-gen` pipeline uses to derive character properties (classification, case behavior, bidi behavior, decomposition/numeric metadata) for locale and wide-character runtime data.

### Important Symbols / Configuration in This Chunk
- **Record format** is semicolon-delimited `UnicodeData.txt` rows:  
  `CodePoint;Name;GeneralCategory;CanonicalCombiningClass;BidiClass;Decomposition;...;SimpleUpper;SimpleLower;SimpleTitle`.
- **High-value property patterns shown here**:
  - Case mappings (`Lu`/`Ll`) across many scripts (e.g., Cherokee small letters mapping to U+13xx capitals, Deseret/Osage/Vithkuqi pairs).
  - Compatibility decomposition tags like `<compat>`, `<font>`, `<wide>`, `<narrow>`, `<vertical>`, `<small>`, and Arabic shaping tags `<isolated>/<final>/<initial>/<medial>`.
  - Numeric fields for historic/compatibility numbers (Aegean, Greek acrophonic, Coptic epact, etc.).
  - Special range sentinels like `<Hangul Syllable, First/Last>`, surrogate ranges, and private-use ranges.
- **Major block coverage in this slice**:
  - Latin Extended additions, many Indic/SE Asian scripts, Hangul extensions.
  - CJK compatibility ideographs (`F900+`), Arabic Presentation Forms (`FB50–FEFC`), half/fullwidth forms (`FF00+`).
  - Start of many SMP historic scripts (`10000+`).

### Dependencies
- Primary dependency is Unicode UCD semantics: parsers must interpret all fields and decomposition tags correctly.
- In glibc generation, this data is typically cross-used with other Unicode inputs (case folding/special casing/block/script/property files) to build coherent locale/ctype tables.

### Integration Role
- Feeds generated libc data used by:
  - character class decisions (`isw*` family),
  - case conversion (`towupper`/`towlower`),
  - bidi/category-sensitive behavior in text processing,
  - normalization-related compatibility/canonical decomposition metadata in generator outputs.

### Risks / Pitfalls
- **Chunk boundary truncation**: first and last lines are partial (`...ETTER CON...`, `...IMPERIA...`), so this slice alone is not parse-safe.
- **Range semantics** (`First/Last`) must be expanded correctly; treating them as ordinary single code points is wrong.
- **Compatibility vs canonical decomposition** must be distinguished to avoid normalization/collation bugs.
- **Presentation forms** (Arabic shaping, fullwidth/halfwidth) can be mishandled if consumers assume modern preferred forms only.
- **Surrogate/private-use entries** should not be treated as assignable abstract characters in normal text classification logic.

### Study Notes
- This chunk is a dense “property stress test”: it includes casing, bidi, numeric values, decomposition tags, script diversity, and compatibility/presentation-heavy zones.
- For parser validation, good checkpoints in this slice are:
  - Hangul `First/Last` range markers,
  - Arabic presentation blocks with positional tags,
  - FFxx fullwidth/halfwidth mappings,
  - case-paired SMP scripts (Deseret/Osage/Vithkuqi).
