## CHUNK `chunk-f9b818be5355-00080-of-00100` (`sources/gaming/proton/fonts/source-han-sans/cidfont.ps.OTC.SC`)

- **What this chunk appears to be:** High-entropy binary payload from a large CJK font source file, not human-readable PostScript text in this window (bytes `20,709,376–20,971,520`).
- **Likely purpose:** Stores glyph/program data for Source Han Sans SC in OTC/CIDFont packaging, used to provide Simplified Chinese glyph coverage.
- **Important symbols/configuration visible here:** None reliably extractable. No stable plain-text operators, table tags, or config keys are visible in this chunk.
- **Dependencies/integration role:** Consumed by font tooling/runtime (likely FreeType/HarfBuzz/fontconfig/Wine/Proton font path). This file is an asset dependency rather than executable app logic.
- **Risks:**  
  - Binary corruption is hard to detect by inspection and can cause missing/garbled glyph rendering.  
  - Repository diffs are noisy and non-reviewable at chunk level.  
  - Manual edits are unsafe; must use font-aware tooling.
- **Study notes / next steps:**  
  - Inspect full file with `file`, `strings`, `otfinfo`, and `fonttools/ttx` to identify container/tables.  
  - Verify checksums and glyph/table integrity before/after any transformation.  
  - Treat chunk-level gibberish as expected for compressed/encoded font internals; analysis must be done at whole-file/table level.
