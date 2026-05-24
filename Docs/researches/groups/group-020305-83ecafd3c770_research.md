## `sources/gaming/wine/nls/c_10005.nls`

- **Purpose**: Binary NLS codepage table for Wine. The header bytes include `0x2715` (decimal `10005`), so this is the table for code page 10005 (likely Mac Hebrew, based on CP numbering conventions).
- **Important symbols/config**:  
  - Early region shows identity-style mapping for ASCII (`0x00..0x7F`).  
  - Extended-byte region (`0x80..0xFF`) is a single-byte-to-Unicode mapping table with many non-ASCII glyph entries and replacement `?` fallbacks.  
  - No textual config keys; behavior is driven by table layout and code page ID in header.
- **Dependencies**: Loaded by Wine NLS/locale conversion paths (e.g., multibyte/wide-char conversion logic) when CP `10005` is requested.
- **Integration role**: Data asset in Wine’s `nls/` set; selected at runtime by codepage identifier, not linked as executable code.
- **Risks**:  
  - Corruption/misalignment breaks character conversion or causes mojibake.  
  - Unmappable characters collapse to fallback (`?`), causing lossy round-trips.
- **Study notes**: Treat as structured binary, not text. Best next step is hex-parse against known Windows/Wine NLS layout (header + forward/reverse tables) to validate offsets and fallback behavior.

## `sources/gaming/wine/nls/c_10006.nls`

- **Purpose**: NLS codepage mapping file with header containing `0x2716` (decimal `10006`), corresponding to CP 10006 (likely Mac Greek).
- **Important symbols/config**:  
  - ASCII identity block is visible.  
  - Extended block contains non-ASCII script mappings and sparse/unknown slots represented through fallback placeholders.  
  - Binary-only configuration: table content + CP ID define behavior.
- **Dependencies**: Used by Wine’s character set conversion stack when an app requests CP `10006`.
- **Integration role**: One locale/codepage module in the shared `nls` corpus; enables legacy single-byte encoding compatibility in apps/games.
- **Risks**:  
  - Wrong table content can produce incorrect filenames/UI strings in Greek-encoded applications.  
  - Reverse mapping collisions can make Unicode→codepage conversion non-deterministic or lossy.
- **Study notes**: Compare byte-to-Unicode coverage and fallback density with neighboring `c_10005.nls`/`c_10007.nls` to identify common structure and CP-specific deltas.

## `sources/gaming/wine/nls/c_10007.nls`

- **Purpose**: NLS table for CP `10007`; header includes `0x2717` (decimal `10007`). Visible Unicode values (`0x0410..`) strongly indicate Cyrillic mapping (Mac Cyrillic).
- **Important symbols/config**:  
  - Clear ASCII identity section.  
  - Extended region includes explicit Cyrillic code points (visible `..04` little-endian patterns).  
  - Fallback/replacement paths exist for unsupported Unicode points.
- **Dependencies**: Consumed by Wine runtime conversion APIs for Cyrillic legacy encoding interoperability.
- **Integration role**: Provides encoding bridge for apps expecting CP 10007 byte semantics, especially old game assets/UI text.
- **Risks**:  
  - Any table drift from expected CP mapping causes text corruption in save files, registry keys, or UI rendering.  
  - Lossy fallback may hide data integrity issues until round-trip conversion is needed.
- **Study notes**: This file is the clearest of the three for script identification due to readable Cyrillic codepoint patterns; use it as a structural reference when reverse-engineering the other two.
