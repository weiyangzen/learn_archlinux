## CHUNK Notes — `sources/gaming/proton/fonts/source-han-sans/cidfont.ps.OTC.SC` (bytes `17563648-17825792`)
- **Purpose:** This appears to be raw binary payload from a Source Han Sans SC CID font asset, most likely glyph/charstring/subroutine data rather than human-authored source.
- **Important symbols/configuration:** No reliable textual symbols or PostScript keys are visible in this chunk. It is high-entropy binary, so fields like `FontName`/`ROS`/`FDArray` cannot be confirmed from this slice.
- **Dependencies:** Likely consumed by the font stack (e.g., FreeType/HarfBuzz/OpenType-CFF-CID path) and depends on external cmap/CMap/table metadata elsewhere in the font package.
- **Integration role:** Serves as low-level font data used by Proton’s bundled Source Han Sans Simplified Chinese coverage for rendering/fallback.
- **Risks:** Byte-level corruption here can produce missing/broken glyphs, shaping failures, or renderer instability. Manual review of this chunk alone is low-signal.
- **Study notes:** Treat as binary artifact; validate via provenance/hash/version checks and full-font tooling (`file`, `otfinfo`/`ttx`/`fc-scan`) plus runtime rendering tests, rather than line-by-line content inspection.
