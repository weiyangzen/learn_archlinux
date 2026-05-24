## `sources/desktop/qtbase/src/3rdparty/wasm/DejaVuSans.ttf` (chunk 1/3)

- **Purpose**
  - Binary TrueType/OpenType font asset (`DejaVuSans.ttf`) vendored under Qt’s WASM third-party tree.
  - This chunk clearly includes the SFNT header/table directory and substantial early table payloads.

- **Important symbols/configuration observed**
  - Core font tables present: `head`, `hhea`, `maxp`, `hmtx`, `loca`, `glyf`, `cmap`, `name`, `OS/2`, `post`.
  - OpenType shaping/layout tables present: `GDEF`, `GPOS`, `GSUB`, `MATH`, plus `kern`.
  - Hinting/runtime tables present: `cvt `, `fpgm`, `prep`, `gasp`.
  - Script/language system tags visible in layout data: `arab`, `armn`, `cyrl`, `grek`, `hebr`, `kana`, `latn`, `thai`, etc.
  - Feature tags visible: `aalt`, `ccmp`, `liga`, `locl`, `fina`, `init`, `medi`, `rlig`, `dlig`, `salt`, `kern`, `mark`, `mkmk`.

- **Dependencies**
  - Consumed by font engines (FreeType-like rasterization and HarfBuzz-like shaping in a Qt text stack context).
  - Depends on correct interpretation of OpenType GSUB/GPOS and Unicode cmap mappings by runtime.

- **Integration role (inferred from path)**
  - Likely a bundled fallback/UI font for Qt-on-WASM builds where host fonts may be unavailable or inconsistent.
  - Provides broad script coverage and shaping behavior without external font installation.

- **Risks / maintenance concerns**
  - Binary blob: hard to diff/review; silent regressions possible if replaced.
  - Font updates can alter metrics/kerning/ligatures, causing UI reflow and visual regressions.
  - Licensing/compliance must be tracked separately from source code changes.
  - Since this is only chunk 1, full-file integrity/licensing metadata cannot be fully validated here.

- **Study notes**
  - For deeper verification, inspect full file with `ttx`/FontTools (`ttx -l`, table dumps), `otfinfo`, and `hb-shape` script-specific tests.
  - If replacing/updating, compare: glyph count, cmap coverage, GSUB/GPOS features, ascender/descender/lineGap, and kerning deltas.
