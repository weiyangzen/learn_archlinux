### `sources/desktop/qtbase/src/3rdparty/wasm/DejaVuSans.ttf` (chunk `00003/00003`, bytes `524288-757076`)

- **Purpose**
  - Binary TrueType font asset (`DejaVu Sans`, style `Book`, version `2.37`) bundled in Qt’s WASM third-party tree for UI/text fallback rendering.

- **What this chunk shows (partial-file evidence)**
  - Large blocks of binary glyph/program/index data (non-human-readable TTF internals).
  - Extensive glyph name/index lists (`uniXXXX`, script/math/symbol names), indicating broad Unicode coverage.
  - Embedded metadata strings: family/style names, version, project URL (`dejavu.sourceforge.net`), and copyright/license text.
  - Embedded license text references Bitstream Vera + Arev-derived material and DejaVu public-domain change notes.

- **Important symbols/configuration visible**
  - Font identity strings: `DejaVu Sans`, `Book`, `DejaVuSans`, `Version 2.37`.
  - Very large glyph repertoire (Latin extensions, Greek, Cyrillic, Arabic, Armenian, math operators, arrows, box drawing, braille, private-use glyphs, etc.).
  - Presence of many Arabic contextual-form glyph names (`.init/.medi/.fina`) suggests shaping-support assets are present in the font data.

- **Dependencies / consumers**
  - Consumed by font engines (Qt text stack/Freetype/browser font rendering in WASM deployments).
  - Not source code; downstream behavior depends on text shaping stack and platform font fallback policy.

- **Integration role**
  - Acts as a bundled deterministic font resource for Qt-on-WASM builds, reducing host-font variability and providing broad glyph fallback.

- **Risks**
  - **License compliance risk** if notices/attribution are omitted in redistribution.
  - **Binary integrity risk**: accidental byte edits corrupt the font.
  - **Payload size risk**: full Unicode coverage increases WASM package size/startup transfer.
  - **Rendering variance risk** across shaping engines for complex scripts.

- **Study notes / next checks**
  - Use `ttx`, `otfinfo`, or `ftdump` on the full file to inspect exact table structure (`name`, `cmap`, `GSUB/GPOS`, `OS/2`, etc.).
  - Verify checksums/hash and confirm attribution text is included in packaging docs.
  - If size-sensitive, evaluate font subsetting for required scripts while preserving shaping tables.
