## CHUNK Research Notes — `sources/gaming/proton/fonts/ume/ume-ugo4.ttf` (bytes `786432-1048576`)

- **Purpose (observed):** This chunk is binary TrueType font payload, not source text. It appears to be dense table/glyph-related data used at runtime for rendering.
- **Important symbols/configuration:** No human-readable symbol names or declarative config are visible in this slice. The repeated short structured patterns suggest encoded font records (likely glyph/program/metrics-related blocks), but exact table identity cannot be confirmed from this raw view alone.
- **Dependencies:** This data is consumed by the font rasterization/shaping stack (e.g., FreeType/Fontconfig/HarfBuzz in Linux/Proton paths), not by application code directly.
- **Integration role:** In `sources/gaming/proton/fonts/ume/`, this file likely acts as a bundled fallback/UI font asset for Proton game environments (especially CJK-heavy text coverage), loaded by the OS/proton font pipeline.
- **Risks:**  
  - Byte-level corruption here can cause missing/garbled glyphs, hinting artifacts, or font load failure.  
  - Manual editing is high-risk without font tooling (`ttx`, `fonttools`, validators).  
  - Large repeated binary blocks imply many glyph/program entries; a localized corruption may only affect a subset of characters, making regressions hard to detect.
- **Study notes:**  
  - Treat this as opaque asset data in repo-level code research.  
  - For deeper analysis, inspect with `fonttools/ttx` to map offsets to concrete TTF tables (`glyf`, `loca`, `prep`, `fpgm`, etc.) and identify exactly which structures fall in this byte range.
