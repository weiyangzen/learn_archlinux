# Research: sources/desktop/sddm/data/themes/maya/fonts/OpenSans_CondLight.ttf

Source group: `group-017527-87bd061c5ce4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/sddm/data/themes/maya/fonts/OpenSans_CondLight.ttf`

- **Purpose**
  - Theme-embedded TrueType font used by the SDDM `maya` theme for condensed/light UI text rendering.

- **Important symbols / configuration**
  - Name metadata indicates: **Open Sans Condensed Light**, PostScript name **OpenSans-CondensedLight**, version **1.10** (build 100).
  - Font tables present include core OpenType/TrueType layout and shaping data: `cmap`, `glyf`, `GSUB`, `GPOS`, `kern`, `name`, `OS/2`, `head`, `hhea`, `hmtx`, plus hinting tables (`fpgm`, `prep`, `cvt `).
  - GSUB feature tags visible in dump include `liga`, `locl`, `lnum`, `onum`, `pnum`, `tnum`, `salt`, `ss01`, `ss02`, `ss03`.
  - Glyph inventory and naming suggest broad script support beyond basic Latin (includes Greek, Cyrillic, Vietnamese-related forms/marks, ligatures like `fi`/`fl`).

- **Dependencies**
  - Runtime depends on the display stack’s font renderer (typically FreeType via Qt in SDDM).
  - No source-level code dependency inside this file; it is a binary asset consumed by theme QML/CSS/font declarations.

- **Integration role**
  - Acts as a pinned visual dependency so the login theme gets consistent typography regardless of host-installed system fonts.
  - If theme styles reference this file directly, it overrides fallback fonts and stabilizes spacing/weight in the greeter UI.

- **Risks**
  - **Licensing/compliance:** metadata references Apache License 2.0 and trademark notice; redistribution should keep required notices intact.
  - **Binary maintenance:** hard to diff/review in normal code review; accidental replacement/regression is easy to miss.
  - **Rendering variance:** older/newer FreeType/Qt stacks may still produce subtle kerning/hinting differences.
  - **Security surface:** font parsing is a known attack surface; keep consumers patched.

- **Study notes**
  - For deeper verification, inspect with `ttx`, `otfinfo`, or `fc-scan` to confirm exact coverage, metrics, and OpenType feature behavior used by the theme.
  - Cross-check where this font is referenced in the `maya` theme to determine whether fallback stacks or explicit weight/style mappings are needed.

