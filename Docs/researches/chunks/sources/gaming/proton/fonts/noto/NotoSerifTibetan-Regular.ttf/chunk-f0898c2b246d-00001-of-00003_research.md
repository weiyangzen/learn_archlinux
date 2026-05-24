## CHUNK: `sources/gaming/proton/fonts/noto/NotoSerifTibetan-Regular.ttf` (bytes `0-262144`)

- **Purpose:** Binary OpenType/TrueType font asset (Tibetan serif regular face) intended for text rendering coverage in Proton’s bundled Noto font set.
- **Important symbols/configuration observed:**  
  `DSIG`, `GDEF`, `GPOS`, `GSUB`, `OS/2`, `cmap`, `glyf`, `head`, `hhea`, `hmtx`, `loca`, `maxp`, `name`, `post`, and `GOOG` table tags are present in the sfnt directory.
- **What this implies technically:**  
  `glyf` + `loca` indicates TrueType outlines; `GSUB/GPOS/GDEF` indicates OpenType shaping support; `cmap` and metrics tables (`hhea/hmtx/OS/2`) drive glyph mapping and layout metrics.
- **Dependencies:**  
  Consumed by font engines/shapers in the Proton stack (e.g., FreeType/HarfBuzz via Wine/Linux font plumbing). Correct behavior depends on these table formats being valid.
- **Integration role in repo:**  
  Static runtime resource under `sources/gaming/proton/fonts/noto/`; likely used as a fallback/coverage font to avoid missing glyphs for Tibetan script in game/UI text paths.
- **Risks:**  
  Binary corruption (git filters/manual edits), table checksum/signature invalidation, or replacing with a variant that changes metrics/shaping can cause clipped text, fallback churn, or script-shaping regressions.
- **Study notes (next checks):**  
  Run `ttx -l`/`otfinfo` for full table metadata, `fc-scan` for exposed family/style fields, and `ots-sanitize` for structural validation. Since this is chunk `1/3`, full coverage/feature confirmation requires parsing the complete file, not raw chunk bytes alone.
