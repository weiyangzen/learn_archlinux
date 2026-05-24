### CHUNK Research Notes — `sources/gaming/proton/fonts/ume/ume-pgo4.ttf` (bytes `3145728-3407872`)

- **Purpose**
  - This chunk is part of a binary TrueType font (`.ttf`) used in Proton’s bundled font set, likely for broad glyph coverage (including CJK text) in games/UI.

- **Important symbols/configuration observed**
  - No human-readable source symbols are present in this slice; data is binary with repeated structured byte patterns.
  - Repetition suggests dense glyph/program data blocks (likely outline/hint-related table content rather than metadata headers).
  - The visible pseudo-text fragments are decoding artifacts, not stable identifiers.

- **Dependencies**
  - Consumed by font engines (typically FreeType/HarfBuzz stack in Linux/Wine/Proton runtime paths).
  - Indirectly depends on shaping/rasterization behavior in the host graphics/text pipeline.

- **Integration role**
  - Acts as a runtime asset, not executable app logic.
  - Provides rendering fallback/coverage so Proton titles can display multilingual text consistently.

- **Risks**
  - Binary corruption in this region can cause missing glyphs, rendering artifacts, or font-load failures.
  - Malformed-font parsing remains a security surface in rasterizers.
  - Large embedded font assets can affect startup/load I/O and memory pressure.

- **Study notes / next steps**
  - Map this byte range to exact TTF tables (`ttx -l` or equivalent) to confirm whether it is in `glyf`/`loca`/hint tables.
  - Run a sanitizer (`ots-sanitize`) and checksum validation to detect structural issues.
  - If optimizing, evaluate subsetting/compression only after confirming required glyph coverage for Proton targets.
