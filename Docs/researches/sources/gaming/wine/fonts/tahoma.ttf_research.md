# Research: sources/gaming/wine/fonts/tahoma.ttf

Source group: `group-019911-2bf7d3dae314`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/fonts/tahoma.ttf`

- **Purpose**: Binary TrueType font asset (`Tahoma` / `WineTahoma`, `Regular`) used to provide a Tahoma-compatible face in Wine environments where Microsoft’s original Tahoma is unavailable.
- **Important symbols/configuration**:
  - Font metadata in `name` table shows `Wine Tahoma Regular`, version `0.001`, `WineTahoma`, and `http://www.winehq.org`.
  - Core TTF/OpenType tables visible: `cmap`, `glyf`, `head`, `hhea`, `hmtx`, `loca`, `maxp`, `name`, `post`, `OS/2`, `GSUB`, `GPOS`, `GDEF`, `cvt `, `gasp`, plus embedded bitmap-related `EBDT/EBLC`.
  - Feature tags present include shaping/typography features such as `liga`, `rlig`, `init`, `medi`, `fina`, `frac`, and positioning marks (`mark`, `mkmk`, `kern` context appears in table data).
  - Glyph naming/coverage strings indicate broad script support (Latin extensions, Cyrillic `afii*`, Arabic contextual forms `uniFE**`/`uni06**`, Hebrew script tag presence).
- **Dependencies**:
  - Consumed by font engines (e.g., FreeType + Wine text stack).  
  - No source-level code dependencies; this is a pure binary asset.
- **Integration role**:
  - Acts as a drop-in UI/document font fallback to improve compatibility for Windows-targeted games/apps running under Wine.
  - Supports text shaping paths needed by multilingual UI strings through GSUB/GPOS data.
- **Risks**:
  - **License/compliance risk**: embedded notices reference Bitstream Vera lineage and LGPL terms; redistribution must preserve obligations.
  - **Rendering fidelity risk**: metrics/kerning/hinting may differ from Microsoft Tahoma, causing layout shifts or UI clipping in strict pixel layouts.
  - **Binary integrity risk**: any accidental byte-level edits can invalidate table offsets/checksums and break loading.
  - **Complex-script risk**: Arabic/Hebrew shaping relies on correct GSUB/GPOS behavior; engine differences can surface regressions.
- **Study notes**:
  - Treat as immutable binary in normal code changes.
  - For deeper audit, inspect with `ttx`/FontTools (`ttx -l`, table dumps) and compare metrics (`OS/2`, `hhea`, `hmtx`) against expected Tahoma behavior.

