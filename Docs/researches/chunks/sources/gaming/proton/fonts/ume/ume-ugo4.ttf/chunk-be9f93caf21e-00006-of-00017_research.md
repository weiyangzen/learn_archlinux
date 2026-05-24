### CHUNK `chunk-be9f93caf21e-00006-of-00017`  
**Source:** `sources/gaming/proton/fonts/ume/ume-ugo4.ttf`  
**Bytes:** `1310720-1572864`

- **Purpose (inferred from path):** This is a packaged TrueType font asset (`.ttf`) under Proton’s gaming font bundle, likely used for runtime text rendering/fallback (especially non-Latin scripts).
- **What this chunk contains:** Raw binary payload with repeated structured byte patterns and no stable human-readable identifiers. The repeated opcode-like sequences are consistent with embedded glyph/outlines and/or TrueType hinting/program data rather than app logic or config text.
- **Important symbols/config in this chunk:** None directly extractable from this byte slice alone (no reliable table names, family strings, or feature tags visible here).
- **Dependencies:** Consumed by font stack components (e.g., FreeType/fontconfig/HarfBuzz and game/UI text renderers) rather than linked code modules.
- **Integration role:** Static data asset loaded by the text pipeline; impacts glyph availability, shaping/raster quality, and fallback behavior in Proton-distributed environments.
- **Risks:**  
  - Corruption in this region could break glyph rendering or cause missing characters.  
  - Hinting/program corruption can degrade readability at small sizes.  
  - Font asset changes can introduce coverage regressions for specific locales/scripts.
- **Study notes / next verification steps:**  
  - Inspect table map/offsets with `ttx -l` or `otfinfo --info`.  
  - Dump and validate checksums/metadata (`ftdump`, `fc-scan`).  
  - Compare against known-good hash/version to detect silent binary drift.
