## CHUNK Research Notes: `sources/gaming/proton/fonts/ume/ume-ugo4.ttf` (bytes `524288-786432`)

- **Purpose (inferred from file path + binary profile):** This is part of a TrueType font asset (`.ttf`) used in Proton’s font stack, likely for Japanese/CJK rendering fallback.
- **What this chunk appears to contain:** Dense non-text binary with repeated short opcode-like patterns and coordinate-like value runs, consistent with **glyph outline/hinting-heavy regions** (commonly `glyf` data plus related offsets/instructions).  
- **Important symbols/configuration visible in chunk:** No reliable human-readable symbols or table names appear in this slice; it is raw encoded font data rather than declarative config.
- **Dependencies:** This data is interpreted by the runtime font pipeline (typically `fontconfig` -> `FreeType` -> shaping/rendering layers such as HarfBuzz/Pango/DirectWrite compatibility in Proton/Wine).
- **Integration role:** Provides drawable glyph shapes and possibly hint programs needed for legible text in games/UI where this font is selected or used as fallback.
- **Risks in this region:**
  - Binary corruption here can cause missing/garbled glyphs, crashes in strict font parsers, or rendering regressions.
  - If this region is in `glyf`/hint bytecode, damage may affect only specific codepoint ranges, making bugs intermittent.
  - Large CJK font assets can increase load/memory footprint in constrained runtime contexts.
- **Study notes / next verification steps:**
  - Dump full table map and checksums with `ttx -l` or `otfinfo -t`.
  - Decompile to XML (`ttx`) and inspect which tables overlap this byte range.
  - Validate with `ftvalid`/`ftdump` and run targeted render tests for CJK codepoints.
  - Confirm licensing/redistribution metadata from `name`/`OS/2` tables in the full font, since not visible in this chunk.
