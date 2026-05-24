## CHUNK Notes: `sources/base-system/glibc/localedata/unicode-gen/UnicodeData.txt` (chunk-da1702f41eeb-00005-of-00009)

**Purpose**
- This chunk is a raw slice of Unicode Character Database `UnicodeData.txt` records, used as authoritative per-code-point metadata.
- It spans mostly supplementary-plane scripts/symbols (roughly `U+1084E` through `U+13141` in this slice), including many historic scripts and numerics.

**Important symbols/configuration in this chunk**
- Record format is semicolon-delimited UnicodeData fields: code point, name, general category, combining class, bidi class, decomposition, numeric fields, mirroring flag, case mappings.
- High-frequency categories in this slice: `Lo` (letters), `Mn`/`Mc` (combining marks), `Nd`/`No`/`Nl` (numeric classes), `Po`/`So` (punctuation/symbols), plus `Lu`/`Ll` for scripts with case.
- Strong bidi coverage appears: `R`, `AL`, `AN`, `L`, `NSM`, `ON`, relevant for shaping/order behavior in RTL and mixed scripts.
- Case-mapping-bearing scripts are present (for example Old Hungarian, Garay, Warang Citi), with explicit uppercase/lowercase mapping fields.
- Numeric semantics are rich: decimal digits, additive numbers, and fractions (for example Rumi, Meroitic, Cuneiform numerics, Tamil fractions).

**Dependencies**
- Depends on Unicode UCD schema and exact field ordering for parser correctness.
- Consumed by glibc `localedata/unicode-gen` tooling (outside this chunk) to derive generated locale/ctype/unicode property artifacts.
- Implicit dependency on the specific Unicode version shipped with this file.

**Integration role in glibc**
- Feeds generation of character-property tables used by libc classification/case/numeric behavior in wide-char and locale-sensitive paths.
- Supplies script-specific combining and bidi properties that influence text processing outcomes even when scripts are rare.
- Supports compatibility with newly encoded scripts and symbols without hardcoding per-script logic in libc sources.

**Risks / gotchas**
- Chunk starts mid-record (`...ARAMAIC LETTER NUN`), so chunk-level consumers must not assume line 1 is complete.
- Parser bugs around empty fields, decomposition sequences, or optional case mappings can silently corrupt generated tables.
- Numeric field handling is nontrivial due to mixed forms (integers, fractions, large additive values).
- RTL/AL/AN property misinterpretation can cause regressions in classification and downstream locale behavior.
- Unicode-version drift across related data files can produce inconsistent generated outputs.

**Study notes**
- Use this slice to validate parser handling of:
  - case mappings (`Lu`/`Ll` pairs),
  - combining classes (`0`, `7`, `9`, `220`, `230`),
  - bidi diversity (`R`/`AL`/`AN`/`NSM`/`ON`),
  - numeric variants (`Nd` vs `No` vs `Nl`, fractional numeric values).
- This chunk is property-dense and good for regression tests because it mixes many edge-case scripts in one span.
