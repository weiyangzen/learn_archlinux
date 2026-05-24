### CHUNK Notes — `sources/gaming/proton/fonts/source-han-sans/cidfont.ps.OTC.SC` (bytes `11010048-11272192`)

- **Purpose:** This chunk is in the deep body of a large CID font resource (`cidfont.ps`), and appears to be raw encoded/compressed glyph-program data rather than human-readable PostScript dictionaries.
- **Important symbols/configuration:** No reliable ASCII-level symbols, keys, or config directives are visible in this slice. It likely sits past metadata/header regions and inside charstring/subroutine payloads.
- **Dependencies:** Interpreted by the font stack (likely FreeType/CFF parser via fontconfig/HarfBuzz in Proton/Wine runtime paths), not by app logic directly.
- **Integration role:** Provides glyph data for Source Han Sans Simplified Chinese (`OTC.SC`) used as CJK fallback/rendering coverage in Proton environments.
- **Risks:**  
  - Byte corruption here can cause missing glyphs, malformed outlines, or renderer/parser failures.  
  - Hard to review semantically in raw form; integrity checks are essential.  
  - Large binary payload impacts package size and load/cache behavior.
- **Study notes:**  
  - Analyze nearby earlier offsets for readable font dictionaries/names (`CIDFontName`, `FDArray`, `CharStrings`) to map structure boundaries.  
  - Use tooling (`strings`, `ftdump`, `otfinfo`, Adobe `tx`/AFDKO dump tools) instead of manual chunk inspection.  
  - Verify checksum/hash stability in the build pipeline to detect silent corruption.
