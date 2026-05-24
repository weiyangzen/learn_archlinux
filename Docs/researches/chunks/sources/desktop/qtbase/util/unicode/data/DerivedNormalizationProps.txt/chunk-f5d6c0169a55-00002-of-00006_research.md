## CHUNK Notes — `sources/desktop/qtbase/util/unicode/data/DerivedNormalizationProps.txt` (bytes 262144–524288)

### Purpose
This chunk is a large segment of **`NFKC_CF`** mappings (Normalization Form KC + CaseFold). It defines how many Unicode code points normalize/casefold into canonical comparison forms, often ASCII-ish or lowercase/multi-codepoint sequences.

### Important symbols / data format
- Record shape: `codepoint-or-range ; NFKC_CF; mapping ; # category/name`
- `NFKC_CF` is the key property in this chunk.
- Left side can be single code points (`1E9E`) or ranges (`2000..200A`).
- Right side can be:
  - empty (maps to nothing / removed in fold context, e.g. many `Cf`)
  - single code point
  - multi-codepoint expansions (`1E9E -> 0073 0073`, ligatures, compatibility forms).
- Comments carry Unicode general class hints (`L&`, `Lo`, `Mn`, `Cf`, `So`, etc.) and names.

### What this chunk mainly covers
- Massive script casefold blocks: Cyrillic, Armenian, Georgian, Latin extended, Greek extended, Cherokee, Coptic, Glagolitic.
- Compatibility decomposition-heavy areas:
  - enclosed/circled forms, squared units, Roman numerals, telegraph/date symbols
  - spaces/punctuation compatibility (`2000..200A -> 0020`, ellipsis/dot leaders, primes)
  - Hangul compatibility jamo mappings
  - CJK compatibility ideographs (`F900..FAxx`)
  - Arabic presentation forms and ligatures (`FBxx`, `FCxx`, `FDxx`) mapped to base letters/sequences.

### Dependencies
- Depends on Unicode normalization/casefold semantics (UAX #15 + Unicode data model).
- Intended to be consumed by a Unicode data parser/generator in Qt’s unicode tooling pipeline, not hand-maintained logic.

### Integration role
- Serves as authoritative input data for normalization/casefold tables used at runtime for text comparison, search/indexing, identifier handling, and canonicalization behavior across scripts.

### Risks / gotchas
- **Many-to-many mappings**: assuming 1:1 character transform will break.
- **Length-changing folds**: can alter string length/order-sensitive logic.
- **Removals/ignorable chars** (`Cf` empty mappings) can affect security, tokenization, and cursor/index math.
- **Compatibility flattening** (enclosed/squared/ligature forms) can collapse visually distinct text.
- **Version drift**: Unicode updates can change mappings; stale generated tables cause inconsistent behavior.

### Study notes
- Treat this as generated reference data; verify parser handles:
  - ranges,
  - empty mappings,
  - multi-codepoint outputs,
  - supplementary-plane code points.
- For downstream audits, high-value test cases are in this chunk: Greek extended folds, `1E9E`, compatibility spaces, Arabic presentation ligatures, and CJK compatibility ideographs.
