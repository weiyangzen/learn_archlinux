### CHUNK Notes — `sources/gaming/proton/fonts/source-han-sans/cidfont.ps.OTC.SC` (bytes `23592960-23855104`)

- **Purpose**
  - This chunk is from a large binary font asset (Source Han Sans, SC variant), likely part of Proton’s bundled CJK font coverage for Simplified Chinese text rendering.

- **Observed symbols/configuration**
  - The chunk is non-text binary; no readable PostScript operators, table names, or config keys are visible in this slice.
  - Repeated byte motifs appear, but they are not semantically interpretable without decoding/parsing the font container.

- **Dependencies**
  - Runtime consumers are typically font stack components (e.g., FreeType/fontconfig/HarfBuzz path in Linux/Proton environments), not application logic.
  - Build/research tooling needed for meaningful inspection: `fonttools/ttx`, `otfinfo`, `fc-scan`, `strings`, checksum tools.

- **Integration role**
  - Acts as static data payload in Proton’s font bundle, enabling glyph fallback/coverage for CJK UI and game text.
  - Integrated via filesystem/font discovery rather than code-level symbol linkage.

- **Risks**
  - **Binary corruption risk:** any byte-level modification can silently break glyph decoding or shaping.
  - **Coverage regressions:** replacing/subsetting can remove needed CJK glyphs.
  - **Performance/storage:** large font assets increase package size and font scan/load overhead.
  - **Licensing/compliance:** redistribution must remain aligned with Source Han Sans licensing terms.

- **Study notes**
  - This chunk alone is not sufficient for structural reverse-reading; treat as opaque until parsed with font-aware tools.
  - For deeper research, extract metadata/tables from the whole file (checksums, table directory, cmap/GSUB/GPOS presence, glyph count, language coverage) and diff against known-good upstream builds.
