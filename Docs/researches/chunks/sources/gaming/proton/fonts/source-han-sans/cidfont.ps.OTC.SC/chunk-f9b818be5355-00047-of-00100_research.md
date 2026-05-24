### CHUNK Notes — `sources/gaming/proton/fonts/source-han-sans/cidfont.ps.OTC.SC` (bytes `12058624-12320768`)

- **What this chunk is:** High-entropy binary-like payload; not human-readable PostScript source in this region.
- **Likely purpose (inference):** Embedded font program data (glyph/charstring/subroutine blocks) rather than declarative metadata.
- **Important symbols/config found:** None reliably extractable from this slice. No stable keys, dictionaries, or readable config tokens are visible.
- **Dependencies implied:** This data is meaningful only when interpreted by a CJK CID/CFF-capable font engine/toolchain (not standalone text parsing).
- **Integration role:** Acts as a low-level asset segment inside the Source Han Sans SC CID font file used by Proton/font fallback packaging.
- **Risks:**  
  - Manual edits here are unsafe and likely to corrupt the font.  
  - Binary diffs are hard to review semantically.  
  - Integrity/format validation is required after any regeneration.
- **Study notes / next steps:**  
  - Use format-aware tools (`otfinfo`, `fonttools/ttx`, `strings`, `file`) to map this offset to actual font tables/charstrings.  
  - Analyze nearby earlier/later offsets for readable headers/table boundaries before drawing behavior conclusions.
