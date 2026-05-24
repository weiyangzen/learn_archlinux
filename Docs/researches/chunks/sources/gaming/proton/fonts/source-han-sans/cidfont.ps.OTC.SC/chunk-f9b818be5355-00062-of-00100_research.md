### CHUNK Notes — `sources/gaming/proton/fonts/source-han-sans/cidfont.ps.OTC.SC` (bytes `15990784-16252928`)

- **Purpose (inferred):** This chunk is part of a large CJK font asset (`Source Han Sans`, SC variant) used by Proton’s font stack; likely glyph/program/index payload rather than editable source logic.
- **What the chunk contains:** The byte slice is high-entropy binary data with no readable PostScript/CID directives in this window. It appears to be encoded/compressed font-internal blocks.
- **Important symbols/config visible here:** No stable symbolic names, keys, or human-readable configuration fields are visible in this chunk.
- **Dependencies:** Depends on the font parser/render stack (e.g., FreeType/fontconfig path in runtime) that can decode this binary format; this chunk is not self-describing in plain text.
- **Integration role:** Serves as immutable font data consumed at runtime for glyph lookup/rendering (likely SC glyph coverage and related tables/subroutines).
- **Risks:**  
  - Binary corruption in this region would likely cause missing glyphs, fallback rendering, or parser failures.  
  - Manual edits are unsafe without format-aware tooling/checksums/table rebuild.
- **Study notes:**  
  - Treat as binary artifact, not code.  
  - For meaningful inspection, use font tools (`otfinfo`, `ttx/fonttools`, `ftdump`, `strings`) on the whole file, not raw chunk text.  
  - Validate with load/render smoke tests after any upstream font update.
