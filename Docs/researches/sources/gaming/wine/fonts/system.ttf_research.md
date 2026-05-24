# Research: sources/gaming/wine/fonts/system.ttf

Source group: `group-019910-71c19aee6904`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/fonts/system.sfd`

- **Purpose**
  - Source-of-truth FontForge SplineFontDB for the Wine **System** bold bitmap-style font (`FamilyName: System`, `Weight: Bold`, `Version: 001.000`).
  - Contains both high-level font metadata and per-glyph definitions, plus embedded bitmap strike data.

- **Important symbols / configuration**
  - `UComments` has many `#pragma makedep font ...` directives mapping to generated `.fon` targets (`vgasys.fon`, `cvgasys.fon`, `hvgasys.fon`, etc.) across multiple codepages (1250–1257, 874, 932, 936, 949, 950).
  - `OnlyBitmaps: 1`, `Encoding: UnicodeBmp`, `BeginChars: 65536 549`: bitmap-focused Unicode BMP font with 549 glyph entries.
  - OpenType lookups:
    - `liga` lookups for Latin/default composition.
    - `frac` lookup for diagonal fractions (`onehalf`, `onequarter`, `threequarters` via `slash`/`fraction`).
  - Includes Latin + extended Latin + Cyrillic (`afii100xx`), Greek, Hebrew (`afii576xx`), symbols, and control/private-use mappings.
  - Two bitmap strikes are embedded near file end (`BitmapFont: 16 ...`, `BitmapFont: 18 ...`).

- **Dependencies**
  - Authored in FontForge (`SplineFontDB: 3.0`, metadata references FontForge).
  - Depends on Wine’s font build pipeline consuming `#pragma makedep` comments to produce legacy `.fon` artifacts.

- **Integration role**
  - Canonical editable source likely used to regenerate shipping bitmap/system font binaries for Wine compatibility with classic Windows UI text rendering and locale-specific font variants.

- **Risks**
  - Large, hand-maintained legacy asset; easy to break codepage compatibility or glyph mapping.
  - Many control/placeholder glyphs (`NameMe-*`, `uni00xx`) and script-specific `afii*` names are fragile.
  - Some unusual width values (very large/negative in parts) suggest legacy encoding quirks; normalization by modern tools could cause regressions.

- **Study notes**
  - Treat `UComments` build directives as part of the API surface.
  - Validate changes by regenerating all referenced `.fon` outputs and checking codepage coverage.
  - Prioritize diffing cmap/glyph indices and GSUB ligature behavior after edits.

---

### `sources/gaming/wine/fonts/system.ttf`

- **Purpose**
  - Compiled binary TrueType/OpenType output of the same **System** font source for runtime use.

- **Important symbols / configuration**
  - Table set includes `EBDT/EBLC/EBSC` (embedded bitmap strikes/scaling), `cmap`, `glyf`, `loca`, `hmtx`, `head/hhea/maxp`, plus `GSUB/GPOS/GDEF`.
  - Name/license metadata matches SFD: Wine vendor, authors, LGPL text, FontForge generation strings, `Version 001.000`.
  - Embedded glyph naming block still shows many Unicode/AFII/script glyph identifiers and control mappings.

- **Dependencies**
  - Consumed by font engines (e.g., FreeType stack used by Wine/host) via standard OpenType tables.
  - Build dependency is effectively the SFD + FontForge conversion/export process.

- **Integration role**
  - Runtime-distributed artifact used by Wine for system-font fallback/compatibility, especially for bitmap-like UI rendering and multilingual coverage.

- **Risks**
  - Binary file is opaque and hard to review manually; accidental corruption is easy.
  - Editing directly is unsafe; should be regenerated from SFD to preserve table consistency.
  - Table-level changes can silently affect shaping (`GSUB/GPOS`), glyph fallback (`cmap`), or bitmap strike selection (`EBDT/EBLC/EBSC`).

- **Study notes**
  - For research/debugging, inspect with `ttx`/fonttools rather than raw hex dumps.
  - Keep SFD as authoritative; verify TTF reproducibility and checksum/table stability after rebuilds.


