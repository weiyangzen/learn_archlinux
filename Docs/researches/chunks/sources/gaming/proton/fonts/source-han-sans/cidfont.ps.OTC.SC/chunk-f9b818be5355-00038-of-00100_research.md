## CHUNK `chunk-f9b818be5355-00038-of-00100` (partial binary payload)

Source file: [cidfont.ps.OTC.SC](/home/sansha/Github/learn_archlinux/sources/gaming/proton/fonts/source-han-sans/cidfont.ps.OTC.SC)

- **Purpose**: This file is a DSC Level 3 PostScript CIDFont resource (`SourceHanSansSC-Regular`) used as a large CJK font asset in the Proton font bundle.
- **Chunk nature**: Bytes `9,699,328–9,961,472` are inside the file’s binary font program region, not readable PostScript source. Hex/strings sampling shows high-entropy binary data with only incidental short ASCII fragments.
- **Important symbols/config seen outside this chunk**:
  - `%%BeginResource: CIDFont (SourceHanSansSC-Regular)` at [cidfont.ps.OTC.SC:5](/home/sansha/Github/learn_archlinux/sources/gaming/proton/fonts/source-han-sans/cidfont.ps.OTC.SC:5)
  - `/CIDFontName /SourceHanSansSC-Regular def` at [cidfont.ps.OTC.SC:10](/home/sansha/Github/learn_archlinux/sources/gaming/proton/fonts/source-han-sans/cidfont.ps.OTC.SC:10)
  - `/CIDCount 65535 def` at [cidfont.ps.OTC.SC:30](/home/sansha/Github/learn_archlinux/sources/gaming/proton/fonts/source-han-sans/cidfont.ps.OTC.SC:30)
  - `/FDArray 18 array` at [cidfont.ps.OTC.SC:31](/home/sansha/Github/learn_archlinux/sources/gaming/proton/fonts/source-han-sans/cidfont.ps.OTC.SC:31)
  - `%%BeginData: 26132298 Binary Bytes` and `(Binary) ... StartData` at [cidfont.ps.OTC.SC:525](/home/sansha/Github/learn_archlinux/sources/gaming/proton/fonts/source-han-sans/cidfont.ps.OTC.SC:525)
- **Dependencies**: Renderers/parsers that can consume PostScript CIDFont binary payloads (font stack components in the runtime environment). This chunk itself has no standalone symbols callable by code.
- **Integration role**: Acts as embedded glyph/program data for Simplified Chinese coverage. The runtime likely loads this as font fallback/substitution data for game text rendering.
- **Risks**:
  - Binary-only region is effectively non-diffable for semantic review.
  - Any byte corruption can break glyph rendering or parser behavior.
  - Large asset footprint and parser attack surface (font parsing is historically sensitive).
  - License/compliance must be tracked at asset/package level, not from this chunk.
- **Study notes**:
  - Treat this chunk as opaque font program data; meaningful analysis requires font-specific tooling over the whole file, not raw chunk text.
  - For deeper inspection, focus on file-level structure around `%%BeginData/StartData` boundaries and validate integrity (checksums/render smoke tests) rather than line-level review inside this region.
