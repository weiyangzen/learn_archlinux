## `sources/desktop/qtbase/tests/auto/corelib/text/qchar/data/NormalizationTest.txt` (chunk `00007/00010`)

**Purpose**
- This chunk is normalization test data (not executable code) used to validate Unicode normalization behavior in Qt text handling.
- It heavily exercises **compatibility decomposition/recomposition** and then switches to **canonical combining mark ordering** tests (`@Part2 # Canonical Order Test`).

**Important symbols / structure**
- Record shape is `C1;C2;C3;C4;C5; # comment`, matching Unicode NormalizationTest conventions.
- The first large block in this chunk covers compatibility-heavy characters:
  - Arabic presentation forms and ligatures (`FDF*`, `FE7*`…).
  - Vertical/small/fullwidth/halfwidth compatibility forms (`FE10..`, `FF00..`).
  - Mathematical alphanumeric symbols (`1D400+` ranges) mapping to base Latin/Greek/digits.
  - Enclosed/alternative symbols and CJK compatibility ideographs (`1F1xx`, `2F8xx..2FA1D`).
- `@Part2` starts canonical-order vectors with dense combining-mark permutations (e.g., Hebrew accents, Tibetan signs, overlay marks), intended to verify reordering by combining class.

**Dependencies**
- Depends on Unicode normalization data model and combining-class rules from UCD/UAX #15.
- Test harness must correctly parse:
  - Semicolon-delimited fields.
  - Hex code point sequences (including supplementary plane code points).
  - Inline comments and section markers like `@Part2`.

**Integration role**
- Serves as a golden corpus for `qchar`/normalization unit tests in QtBase.
- Ensures normalization APIs produce expected NFC/NFD/NFKC/NFKD outputs across edge scripts and compatibility mappings.

**Risks / gotchas**
- High risk of parser or normalization regressions with:
  - Astral characters and long multi-codepoint decompositions.
  - Compatibility-only mappings (especially fullwidth/math alphabets/CJK compatibility ideographs).
  - Combining-mark canonical reordering with repeated/near-equal classes.
- Chunk boundaries are mid-file and mid-line (starts/ends truncated), so analysis must not assume local completeness.

**Study notes**
- Treat this as authoritative data-driven behavior, not logic.
- For debugging failures, isolate by section:
  1. compatibility mappings (pre-`@Part2`)
  2. canonical ordering (`@Part2`)  
- Verify test code preserves field ordering semantics and does not normalize comments/whitespace during parse.
