### CHUNK Notes — `sources/gaming/proton/fonts/source-han-sans/cidfont.ps.OTC.SC` (bytes `4718592–4980736`)

- **Purpose (from chunk evidence):** This region is high-entropy binary data, not readable PostScript/CID text. In context, it is most likely part of embedded glyph/program payload for the Source Han Sans SC font asset used by Proton’s font bundle.
- **Important symbols/configuration:** No stable textual tokens, table names, or config directives are visible in this slice. Repeating byte motifs appear, but they are not semantically decodable here.
- **Dependencies:** This data is expected to be consumed by font parsers/renderers (for example FreeType/HarfBuzz-class tooling in the Proton/Wine stack), not by repo-local source logic directly.
- **Integration role:** Acts as a static font resource for CJK text rendering/fallback in Proton’s packaged fonts, likely ensuring Simplified Chinese glyph coverage.
- **Risks:**  
  - Corruption in this byte range could cause font parse/load failures.  
  - Partial corruption may produce missing/incorrect glyph rendering for some CJK codepoints.  
  - Binary blobs are hard to diff/review, so silent damage is easy to miss without validation tooling.
- **Study notes / next checks:**  
  - Validate full file structure with font tooling (`file`, `otfinfo`, `fonttools/ttx`) on the complete file, not this chunk alone.  
  - Inspect earlier chunks/header for format markers and table directory metadata.  
  - Add checksum/integrity checks in the research pipeline to catch accidental blob mutation.
