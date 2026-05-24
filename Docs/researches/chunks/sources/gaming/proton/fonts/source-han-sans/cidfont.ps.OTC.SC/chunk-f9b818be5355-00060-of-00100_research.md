### CHUNK Notes — `sources/gaming/proton/fonts/source-han-sans/cidfont.ps.OTC.SC` (bytes `15466496-15728640`)

- **Purpose (inferred from path/name):** This appears to be a binary segment of a Source Han Sans Simplified Chinese CID/OTC font asset used in Proton’s font stack.
- **What is visible in this chunk:** High-entropy binary data with no stable human-readable structure; no clear PostScript/CID operators or declarative config are readable here.
- **Important symbols/configuration:**  
  - No reliable symbols (e.g., `/CIDFontName`, `/FontBBox`, `begincmap`, etc.) are identifiable in this slice.  
  - Repeated byte motifs suggest encoded/compressed/internal table payload, not editable source text.
- **Dependencies / tooling role:** Likely consumed by font tooling/runtime (OpenType/CFF/CID-capable loaders) and packaged as a static resource; this chunk is data-level, not logic-level.
- **Integration role:** Provides part of the glyph/program payload for SC coverage in Proton; probably tied to rendering fallback and CJK text correctness.
- **Risks:**
  - Any byte-level modification can corrupt offsets/checksums/table integrity.
  - Hard to review semantically; regressions would surface only at runtime (missing glyphs, shaping/rendering artifacts).
  - Binary asset diffs are low-auditability and supply-chain sensitive.
- **Study notes / next steps:**
  - Analyze from file header/table directory instead of raw mid-file chunks.
  - Use font-aware tools (`ttx -l`, `otfinfo`, `ots-sanitize`, `fc-scan`) to map this region to a concrete table.
  - Track integrity with hashes and run rendering smoke tests for CJK text after any change.
