## CHUNK `chunk-bdcff52b5559-00015-of-00017` (`ume-pgo4.ttf`, bytes `3670016-3932160`)

- **Purpose (inferred):** This is a late-file binary slice of a TrueType font used under Proton (`sources/gaming/proton/fonts/ume/ume-pgo4.ttf`), likely part of dense glyph/hinting/table payload rather than metadata.
- **Important symbols/config in this chunk:** No stable human-readable symbols are present. The repeated control-like byte patterns and short recurring sequences suggest encoded font internals (likely compiled glyph/table data), not declarative config.
- **Dependencies:** Interpreted by font rasterizers/parsers (e.g., FreeType / platform font stacks) that Proton/Wine rely on for text rendering.
- **Integration role:** Acts as a runtime font asset for game/UI text fallback/rendering (especially CJK coverage, inferred from UME naming), not executable app code.
- **Risks:**  
  - Byte corruption here can cause missing/garbled glyphs or parser rejection.  
  - Malformed font data can trigger parser edge cases/security issues in downstream font engines.  
  - Binary diffs are hard to review; accidental edits are high-risk.
- **Study notes:**  
  - Map this byte range to exact TTF tables first (`ttx -l`, `ftdump`, `otfinfo`) before deeper analysis.  
  - Verify table checksums and offsets against the font directory.  
  - If investigating rendering bugs, correlate this range with glyph IDs via `loca/glyf` mapping rather than raw byte inspection.
