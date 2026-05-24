## CHUNK: `sources/base-system/glibc/localedata/unicode-gen/UnicodeData.txt` (bytes 0–262144)

### Purpose
This chunk is the front portion of Unicode’s core character property table, used as source input for glibc’s Unicode/localedata generation pipeline. It defines per-code-point metadata for classification, case mapping, bidi behavior, numeric values, and decomposition.

### Important symbols/configuration in this chunk
- Record format is semicolon-delimited with fixed positional fields (code point, name, general category, canonical combining class, bidi class, decomposition, numeric fields, mirrored flag, legacy names/comments, simple case mappings).
- Key property families present:
  - General categories: `Cc`, `Lu`, `Ll`, `Lt`, `Lo`, `Mn`, `Mc`, `Nd`, `No`, `Po`, `Sm`, `Sc`, etc.
  - Bidi classes: `L`, `R`, `AL`, `AN`, `EN`, `NSM`, `BN`, etc.
  - Canonical combining classes: many nonzero values in combining mark ranges (e.g., `0300+`).
  - Decomposition mappings including tagged forms like `<compat>`, `<noBreak>`, `<fraction>`, `<super>`.
  - Simple case mappings (upper/lower/title fields), including many one-to-one script mappings.
- Script/range coverage in this slice starts at control/ASCII and continues through major early blocks (Latin, Greek, Cyrillic, Armenian, Hebrew, Arabic and extensions, Indic scripts, Thai/Lao, Tibetan, Myanmar, Georgian, Hangul Jamo, Ethiopic, Cherokee, beginning of Canadian Syllabics).

### Dependencies
- Consumed by parsers/generators in `glibc/localedata/unicode-gen` that build libc locale/ctype-related Unicode tables.
- Semantically coupled to other UCD-derived inputs (normalization/special-casing related data) even though only `UnicodeData.txt` is shown here.

### Integration role
- Acts as foundational source-of-truth rows from which generated tables derive:
  - character class behavior,
  - case conversion baselines,
  - numeric interpretation,
  - bidi and combining-mark metadata.
- This chunk is especially impactful because it includes core Latin + many script blocks, so parser correctness here affects wide language coverage.

### Risks
- Parser fragility: empty fields are common; positional parsing must stay exact.
- Case-mapping limits: `UnicodeData.txt` simple mappings are not full contextual/special casing.
- Decomposition/combining errors can corrupt normalization-related behavior downstream.
- Bidi/control-property misreads can cause rendering/security-sensitive issues.
- Version skew risk if this file and other Unicode-derived inputs are not kept in sync.

### Study notes
- Validate parser assumptions with representative tricky rows:
  - compatibility decompositions (`<compat>`),
  - no-break mappings (`00A0`),
  - combining marks with nonzero CCC (`0300+`),
  - contextual-sensitive scripts (Greek final sigma appears as separate code point),
  - right-to-left scripts with `AL`/`R` and `AN`.
- For later analysis, cross-check generated outputs against these fields instead of names alone; names are descriptive, properties drive behavior.
