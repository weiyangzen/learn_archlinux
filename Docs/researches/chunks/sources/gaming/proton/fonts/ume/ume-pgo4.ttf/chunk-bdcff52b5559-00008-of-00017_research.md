## CHUNK Analysis: `sources/gaming/proton/fonts/ume/ume-pgo4.ttf` (bytes `1835008-2097152`)

- **Purpose:** This slice is binary TrueType payload from a Japanese/CJK font asset; it is data for glyph rendering, not executable app logic.
- **Important symbols/configuration:** No source-level symbols appear in this chunk. The repeated short-field patterns and dense instruction-like byte runs are consistent with TrueType glyph/hint data (likely `glyf` + instruction streams), but table boundaries are not visible in this partial view.
- **Dependencies:** Consumed by font engines (FreeType/Fontconfig stack; in Proton/Wine pipelines this is typically text rasterization fallback). It also depends on a valid TTF table directory and checksums elsewhere in the file.
- **Integration role:** Acts as a static runtime asset enabling CJK glyph coverage and hinted rasterization quality for game/UI text where this font is selected or used as fallback.
- **Risks:**  
  - Chunk-level corruption can break glyph decoding, cause missing/garbled characters, or trigger sanitizer rejection.  
  - Manual byte edits are high risk because offsets/checksums and hint programs must stay consistent.  
  - Partial-chunk review cannot confirm licensing metadata, cmap coverage, or table integrity.
- **Study notes:**  
  - Use `ttx -l ume-pgo4.ttf` to map exact tables and offsets around this byte range.  
  - Run `ots-sanitize` and a FreeType load test to catch structural issues early.  
  - If modification is needed, use `fonttools`/glyph editors and recompile, then diff table checksums and render sample strings (ASCII + Hiragana + Katakana + Kanji).
