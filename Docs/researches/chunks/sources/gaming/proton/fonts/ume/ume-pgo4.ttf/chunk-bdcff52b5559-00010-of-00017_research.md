## CHUNK Research Notes — `sources/gaming/proton/fonts/ume/ume-pgo4.ttf` (bytes `2359296-2621440`)

- **Purpose (from observable context)**: This is a mid/late binary slice of a `.ttf` font asset. Given the path (`proton/fonts/ume`), it is likely part of Proton’s bundled font coverage/fallback set.
- **What is visible in this chunk**: Raw non-text binary only; no readable metadata strings or table names appear in this slice. The repetitive binary patterns are consistent with packed font internals (likely glyph/outlines and/or hinting/program data), not config or source code.
- **Important symbols/configuration**: None directly recoverable from this chunk alone. No explicit constants, table tags (`cmap`, `glyf`, `name`, etc.), version strings, or feature flags are visible in this byte window.
- **Dependencies**: This file depends on the runtime font stack (e.g., FreeType/OS text renderer/fontconfig) to parse and use it. The chunk itself has no standalone executable meaning outside the full TTF structure.
- **Integration role**: As an asset chunk, it contributes to rendered text quality/coverage in Proton environments. Integration is by file presence/path and font loading rules, not by compile-time symbol linkage.
- **Risks / maintenance concerns**:
  - Binary corruption in this region can break glyph rendering or fallback behavior in non-obvious ways.
  - Because this is opaque binary, diffs are hard to review semantically.
  - Asset provenance/licensing and checksum integrity are key control points.
- **Study notes / next steps**:
  - To make this actionable, inspect full-file TTF tables with tooling (`ttx`, `otfinfo`, `fc-scan`, `ftdump`) and map this byte range to a specific table.
  - Record file hash and table-level stats for reproducibility.
  - If doing repo-wide analysis, pair this with where Proton selects/loads this font in config/scripts.
