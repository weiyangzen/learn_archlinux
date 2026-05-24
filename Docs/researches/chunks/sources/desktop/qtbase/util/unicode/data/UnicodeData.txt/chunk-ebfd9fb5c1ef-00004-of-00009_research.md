### `sources/desktop/qtbase/util/unicode/data/UnicodeData.txt` (chunk `ebfd9fb5c1ef-00004-of-00009`)

**Purpose**
- This chunk is raw Unicode Character Database (UCD) row data used to define per-codepoint core properties.
- It covers late BMP and early supplementary-plane ranges (roughly `A770` through `1084D` in this slice).

**Important symbols / configuration in this chunk**
- Semicolon-delimited UnicodeData schema is present throughout: code point, name, general category, combining class, bidi class, decomposition, numeric fields, case mappings.
- Includes explicit range sentinels:
  - `<Hangul Syllable, First/Last>` (`AC00..D7A3`)
  - Surrogates (`D800..DFFF`)
  - Private Use Area (`E000..F8FF`)
- Heavy use of decomposition tags (`<compat>`, `<font>`, `<isolated>`, `<final>`, `<initial>`, `<medial>`, `<wide>`, `<narrow>`, `<vertical>`, `<small>`).
- Rich case-mapping pairs and cross-script mappings (Latin extensions, Cherokee small letters, Deseret, Osage, Vithkuqi).
- Strong presence of presentation/compatibility blocks:
  - Arabic Presentation Forms (`FB50..FEFC`)
  - Vertical/small/fullwidth/halfwidth forms (`FE10..FFEE`)
  - Variation Selectors (`FE00..FE0F`).

**Dependencies**
- Depends on strict UnicodeData.txt field semantics expected by Unicode parsers/generators.
- In Qt context, this data is typically consumed with other UCD files (case-folding/special-casing/normalization-related inputs) to build runtime Unicode tables.

**Integration role**
- Feeds generated tables for character classification and transforms: category checks, bidi behavior, case conversion, decomposition/normalization behavior, numeric interpretation.
- Supports Qt text stack correctness for complex scripts, legacy presentation forms, and compatibility mappings.

**Risks**
- Manual edits can silently break parser assumptions (field count/order, hex formatting, sentinel ranges).
- Updating only this file without synchronized UCD companion data can create inconsistent normalization/casing behavior.
- Presentation-form and compatibility mappings (especially Arabic forms and fullwidth/halfwidth forms) are sensitive; incorrect mappings can regress rendering/search/comparison logic.
- Chunk starts mid-record (`...ETTER CON...`), so partial-view analysis must avoid assuming full-line context at boundary.

**Study notes**
- This slice is a high-density “behavioral” region: compatibility, shaping-oriented forms, width variants, and many historical scripts.
- Good checkpoints when validating generators:
  - Range expansion (`AC00..D7A3`, surrogate/PUA ranges)
  - Combining class handling (`220/230`, virama-like marks)
  - Case pairs across non-Latin scripts
  - Decomposition tag-specific logic (compat/font/presentation/width).
