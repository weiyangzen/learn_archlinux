## `sources/desktop/qtbase/util/unicode/data/UnicodeData.txt` (chunk `00001/00009`, bytes `0-262144`)

- **Purpose:** Canonical Unicode Character Database payload (`UnicodeData.txt`) used as raw input for Unicode property/table generation. This chunk spans early planes from C0 controls through major script blocks (Latin, Greek, Cyrillic, Armenian, Hebrew, Arabic, Indic scripts, Thai/Lao/Tibetan, Myanmar, Georgian, Hangul Jamo, Ethiopic, Cherokee, start of Canadian Syllabics).

- **Important symbols/configuration (record schema):**
  - Semicolon-delimited fields per code point.
  - Core fields visible here: code point, name, general category (`Lu`, `Ll`, `Mn`, `Nd`, `Lo`, etc.), canonical combining class, bidi class (`L`, `R`, `AL`, `NSM`, `ON`, `AN`, `EN`, ...), decomposition mapping (canonical or tagged compatibility like `<compat>`, `<super>`, `<fraction>`, `<noBreak>`), decimal/digit/numeric values, mirrored flag (`Y/N`), old/alias names, and simple uppercase/lowercase/titlecase mappings.
  - Examples of semantically critical data in this chunk:
    - Case pairs and simple mappings (`0041`↔`0061`, Greek/Cyrillic/Armenian pairs).
    - Combining mark ordering classes (`0300`+ with class 230, Hebrew/Arabic marks with varied classes).
    - Bidi-sensitive classes and punctuation for RTL scripts.
    - Compatibility decompositions (e.g., ligatures, spacing marks, superscripts, vulgar fractions).

- **Dependencies:** Depends on Unicode standard UCD conventions and versioned data format; downstream generators/parsers in Qt must parse exact field positions and decomposition tags correctly.

- **Integration role in repo:** Found under `qtbase/util/unicode/data`, so this file is a foundational data source for Qt Unicode tables used by text handling features (classification, casing, normalization-related mappings, bidi-related metadata, numeric parsing support).

- **Risks / gotchas:**
  - **Parsing fragility:** fixed-column semicolon parsing must handle empty fields correctly.
  - **Semantic confusion:** canonical decomposition vs compatibility decomposition must not be conflated.
  - **Case handling limits:** file provides simple case mappings; full case folding/contextual rules are elsewhere.
  - **Bidi/combining correctness:** incorrect use of bidi class or combining class can break rendering/normalization behavior.
  - **Chunk truncation:** this excerpt ends mid-line (`1410`), so no conclusions about completeness/order beyond chunk boundary.

- **Study notes for next chunks:**
  - Confirm Unicode version metadata from surrounding files/generator scripts.
  - Track how Qt transforms this file into generated headers/tables.
  - Verify whether range compression/special-casing logic is applied outside `UnicodeData.txt` (likely in companion UCD files).
