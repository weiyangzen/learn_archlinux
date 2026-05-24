### CHUNK Notes — `sources/gaming/proton/fonts/source-han-sans/cidfont.ps.OTC.SC` (bytes `18350080-18612224`)

- **Purpose (from observable data):** This slice is a dense binary segment of the Source Han Sans SC CIDFont resource, likely part of glyph/program payload rather than human-readable PostScript declarations.
- **Important symbols/configuration:** No parseable PostScript/CID keywords are visible in this range (for example, no obvious `/CIDFontName`, `/FDArray`, `/CharStrings`, `/CMap` markers). The data looks like encoded/compressed/encrypted font program bytes.
- **Dependencies:** This content is meaningful only when parsed by font tooling/renderers (for example FreeType/font backends used by Proton/Linux font stack), not by line-oriented source readers.
- **Integration role:** This chunk likely contributes to rendered Simplified Chinese glyph outlines/instructions in Proton’s bundled Source Han Sans path.
- **Risks in this region:**  
  - High-opacity binary region is hard to review manually for mapping/hinting correctness.  
  - Any byte corruption here can cause missing/garbled glyphs or parser failures.  
  - Security/robustness depends on downstream font parser hardening against malformed tables/streams.
- **Study notes / next verification steps:**  
  - Inspect nearby non-binary boundaries for structural keys (`strings`/table headers) to anchor where this block sits in the font object.  
  - Use font-aware dump tools to map this offset to a concrete table/index/subroutine block.  
  - Validate file integrity (checksum/hash) before deeper semantic analysis.
