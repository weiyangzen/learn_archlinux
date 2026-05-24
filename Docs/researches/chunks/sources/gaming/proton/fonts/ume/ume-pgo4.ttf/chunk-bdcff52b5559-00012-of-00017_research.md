### CHUNK Research Notes — `sources/gaming/proton/fonts/ume/ume-pgo4.ttf` (bytes `2883584-3145728`)

- **Purpose (from path + content):** This is a binary TrueType font asset (`.ttf`) under Proton font resources, likely used for in-game/UI text rendering and fallback coverage (inference from `gaming/proton/fonts/ume`).
- **What this chunk appears to contain:** Middle-of-file binary data with highly repetitive, structured byte patterns and many short repeated blocks; this is consistent with glyph-related table payloads and/or hinting/program data rather than metadata/name strings.
- **Important symbols/configuration visible:** No source-level symbols, constants, or text config keys are directly readable in this slice. No obvious table headers are visible in this range, so exact table identity cannot be confirmed from chunk alone.
- **Dependencies:** Consumed by font rasterizers (e.g., FreeType-class stack) via TrueType table offsets/checksums. Upstream integration likely goes through Proton/Wine font loading and system font fallback logic.
- **Integration role:** Font binary is a deploy-time data dependency; runtime code expects strict TTF structure. This range likely contributes directly to many glyph render paths.
- **Risks:**  
  - Binary corruption here can silently break subsets of glyphs or hinting behavior.  
  - Single-byte edits can invalidate offsets/checksums and make the whole font unusable.  
  - Binary diffs are low-signal for review; regressions are hard to detect without render tests.
- **Study notes:**  
  - Use `ttx -l ume-pgo4.ttf` to list tables, then map this byte window to table boundaries.  
  - Dump candidate tables (`glyf`, `loca`, `cmap`, `prep`, `fpgm`) for readable inspection.  
  - Validate with `ftvalid`/`ots-sanitize` and compare glyph raster output before/after any change.
