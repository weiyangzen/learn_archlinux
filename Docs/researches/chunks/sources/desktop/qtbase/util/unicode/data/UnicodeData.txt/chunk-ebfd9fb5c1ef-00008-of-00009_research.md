## CHUNK Notes — `sources/desktop/qtbase/util/unicode/data/UnicodeData.txt` (`chunk-ebfd9fb5c1ef-00008-of-00009`)

- **Purpose**
  - This chunk is a high-plane slice of Unicode Character Database core records (`UnicodeData.txt`), defining per-code-point metadata used for classification, casing, numeric handling, bidi behavior, and decomposition.
  - It appears to start and end mid-record (first line starts at `...EEN;No...`, last line truncates at `1F7B5`), so it must be interpreted as a partial view, not a standalone valid file.

- **Important symbols/configuration in this chunk**
  - Record schema is the standard semicolon-separated UCD layout: code point, name, general category, combining class, bidi class, decomposition, numeric fields, mirrored flag, and simple case mappings.
  - Heavy use of decomposition tags such as `<font>`, `<compat>`, `<square>`, `<circle>`, `<super>`, `<sub>`, which are important for normalization/compatibility behavior.
  - Strong coverage of categories/classes:
    - Categories: `Lu`, `Ll`, `Lo`, `Lm`, `Mn`, `Nd`, `No`, `So`, `Sm`, `Po`, `Sc`.
    - Bidi classes: `L`, `R`, `AL`, `ON`, `NSM`, `EN`, `ET`.
    - Combining classes include nonzero values (`7`, `220`, `230`, `232`) for mark ordering.
  - Notable blocks represented:
    - Mathematical Alphanumeric Symbols (`1D400+`) with many `<font>` mappings.
    - Sutton SignWriting (`1D800+`, many `So` and `Mn` symbols/modifiers).
    - Multiple newer script blocks (e.g., Adlam with explicit upper/lower mappings).
    - Historic/special numerics (Kaktovik, Mayan, counting rods, Siyaq numbers).
    - Emoji/symbol-heavy ranges (`1F000+`) including Mahjong, Domino, cards, enclosed alphanumerics, regional indicators, and early emoji sets.

- **Dependencies**
  - This file is raw UCD input and depends on Unicode’s canonical data definitions/version.
  - In Qt’s unicode tooling flow, it is typically combined with other UCD files (scripts, properties, breaks, normalization data) when generating runtime unicode tables.

- **Integration role**
  - Feeds generated tables for text engine behavior: `QChar`/Unicode properties, case conversion, numeric value lookup, bidi processing, and normalization-sensitive logic.
  - Also affects regex character classes and any rendering/selection logic that relies on category or combining behavior.

- **Risks**
  - Parsing risks: chunk boundaries split records; semicolon field positions must be preserved exactly.
  - Behavioral risks: compatibility decompositions (`<font>`, `<square>`, etc.) can collapse stylistic distinctions under NFKC/NFKD.
  - Bidi/mark complexity: mixed `R/AL/NSM/EN` data and many combining marks can expose ordering and shaping bugs.
  - Rendering risks: large symbol/script coverage requires font fallback; missing glyph support can look like data bugs.
  - Confusables/security: mathematical styled letters and enclosed forms are visually confusable with base Latin/Greek.

- **Study notes**
  - For quick auditing, verify three pipelines against this chunk: numeric extraction, simple case mapping (especially Adlam), and decomposition handling.
  - Treat this chunk as evidence of broad Unicode-version coverage in the Qt snapshot, especially for supplementary-plane scripts/symbols.
