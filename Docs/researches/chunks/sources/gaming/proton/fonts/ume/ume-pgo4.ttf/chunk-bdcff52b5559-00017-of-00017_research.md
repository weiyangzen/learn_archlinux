## CHUNK Notes: `sources/gaming/proton/fonts/ume/ume-pgo4.ttf` (bytes `4194304-4211736`)

- **Purpose (inferred from path):** Binary TrueType font asset (`.ttf`) likely bundled for Proton/Wine font fallback and text rendering compatibility in games.
- **What this chunk contains:** Non-text binary data from the file tail. The repeated structured byte patterns are consistent with compiled font internals (glyph/program/index data), not source code or readable config.
- **Important symbols/configuration visible here:** None directly readable from raw bytes. No reliable extraction of font-family name, cmap coverage, OpenType features, or hinting settings from this chunk alone.
- **Dependencies:** Consumed by font rasterizers/shapers in the runtime stack (e.g., FreeType/Fontconfig/HarfBuzz via Proton/Wine/Linux graphics stack), but exact call sites are outside this chunk.
- **Integration role:** Static resource file; integration is by packaging/lookup path, not by code symbols in this data segment.
- **Risks:**  
  - Binary corruption risk (single-byte damage can break glyphs/tables).  
  - Large asset size affects distribution footprint.  
  - Licensing/compliance risk if provenance and license metadata are not tracked.  
  - Hard to diff/review manually; requires font-aware tooling.
- **Study notes:**  
  - Use font tools to inspect authoritative metadata and tables: `ttx -l`, `otfinfo -i`, `fc-scan`, `ftdump`.  
  - Validate integrity with checksums and render smoke tests (multilingual glyph coverage, fallback behavior in Proton titles).
