### CHUNK Notes — `sources/gaming/proton/fonts/ume/ume-pgo4.ttf` (bytes `2097152-2359296`)

- **Purpose (inferred from path/file type):** This is a mid-file slice of a TrueType font asset (`.ttf`) used under Proton’s bundled fonts (`ume-pgo4`, a Ume P Gothic variant) for glyph rendering/fallback.
- **What this chunk contains:** Binary, highly structured/repetitive data with no readable source symbols; patterns suggest dense table payload (likely glyph/hinting-related regions), not human-authored text/config.
- **Important symbols/configuration visible here:** None in a code sense. No table tags (`cmap`, `name`, etc.) are visible in this slice, so exact subtable attribution cannot be confirmed from chunk alone.
- **Dependencies:** Parsed by font stack components (e.g., FreeType/fontconfig/Pango/Wine/Proton text rendering path). This file is data-only and depends on strict TTF table integrity.
- **Integration role:** Provides multilingual/CJK glyph coverage for Proton runtime environments; helps avoid missing-glyph boxes and layout fallback failures in games/apps expecting system fonts.
- **Risks:**
  - Direct byte edits are high-risk: offsets/checksums across SFNT tables can desynchronize and corrupt rendering.
  - Corruption in this region could impact many glyphs at once (not isolated behavior).
  - Asset replacement with non-metric-compatible fonts can cause UI clipping/spacing regressions.
  - Large font assets can add load/cache overhead in constrained prefixes.
- **Study notes / next validation steps:**
  - Map this byte range to exact SFNT table offsets (`ttx -l` or equivalent) before any modification.
  - If changes are required, regenerate via font toolchain instead of hex editing.
  - Run font sanity checks (`ots-sanitize`/FreeType validation) and render smoke tests for CJK-heavy UI paths.
