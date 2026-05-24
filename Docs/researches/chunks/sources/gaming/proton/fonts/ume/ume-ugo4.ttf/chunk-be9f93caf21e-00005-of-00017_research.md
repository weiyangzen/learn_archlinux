## CHUNK Notes: `sources/gaming/proton/fonts/ume/ume-ugo4.ttf` (bytes `1048576-1310720`)

- **Purpose**
  - This is a binary slice of a TrueType font (`.ttf`) asset, likely part of Proton/Wine font fallback for CJK text rendering (path indicates Ume font family).

- **Important symbols / configuration visible in this chunk**
  - No stable human-readable identifiers are visible in this raw chunk.
  - The data is mostly structured binary with repeated short patterns, consistent with internal font table payloads (likely glyph/hinting-related regions at this offset), but exact table boundaries are not discernible from this slice alone.

- **Dependencies**
  - Runtime consumers are font/text stacks (e.g., FreeType/HarfBuzz/fontconfig via Wine/Proton), not normal source compilation.
  - Any licensing/packaging metadata is outside this byte range.

- **Integration role**
  - Acts as a static asset loaded at runtime for text shaping/rasterization.
  - In Proton contexts, such fonts typically prevent missing-glyph issues and improve East Asian script coverage in Windows games.

- **Risks**
  - Binary corruption risk: single-byte damage can break glyph rendering or cause font load failures.
  - Reviewability risk: opaque binary diffs make regressions hard to audit.
  - Supply/compliance risk: font license provenance must be tracked separately from raw bytes.

- **Study notes**
  - For meaningful analysis, inspect the full file with font tooling (`ttx`, `otfinfo`, `ftdump`) to map this range to specific tables (`glyf`, `loca`, `cmap`, `GSUB/GPOS`, `fpgm/prep`).
  - Prefer checksum validation and table-level diffing over raw-byte diffing when changes occur.
