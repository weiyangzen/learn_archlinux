### CHUNK: `sources/gaming/proton/fonts/ume/ume-pgo4.ttf` (bytes `3407872-3670016`)

- **Purpose (inferred from path):** This is a TrueType font asset (`.ttf`) under Proton’s bundled fonts, likely for East Asian/CJK text coverage in games.
- **What this chunk contains:** Raw binary font data from a late file offset; no human-readable metadata, names, or config strings are visible in this slice.
- **Important symbols/configuration in this chunk:**  
  - No explicit symbolic identifiers are readable here (no table labels or names in plain text).  
  - Repetitive byte patterns suggest encoded glyph/program/table payloads, but exact table attribution cannot be confirmed from this chunk alone.
- **Dependencies:** Consumed by font/rendering stacks (e.g., FreeType/fontconfig/HarfBuzz in Linux/Proton runtime), not directly executable source code.
- **Integration role:** Acts as a static resource that Proton can use for font fallback/substitution so Windows games display missing glyphs correctly on Linux.
- **Risks:**  
  - **Integrity risk:** Corruption in this region could break glyph rendering or cause fallback failures.  
  - **Security risk:** Malformed font data can trigger parser vulnerabilities in font engines.  
  - **Maintenance risk:** License/version/provenance cannot be validated from this binary slice.
- **Study notes / next checks:** Use table-level inspection (`ttx -l`, `otfinfo`, `fc-scan`) and checksum/hash verification to map this offset to specific font tables and verify health/licensing metadata.
