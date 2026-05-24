## `sources/gaming/proton/fonts/noto/NotoSansSymbols2-Regular.ttf` (chunk 3/3)

**Purpose**
- Binary TrueType asset providing broad symbol/pictograph coverage for UI/text fallback.
- This chunk shows mostly glyph data plus metadata/index tables near file end.

**Important symbols/configuration seen in this chunk**
- Font identity strings are present:
  - `Noto Sans Symbols2 Regular`
  - Version `2.003`
  - Copyright `Google Inc.`
  - Designer/vendor `Monotype`
  - License text references `SIL Open Font License 1.1`.
- OpenType feature/table markers visible: `DFLT`, `ccmp`, `mark`, `mkmk`.
- Large glyph-name/cmap inventory appears (`uniXXXX`, `u1FXXXX`), including:
  - arrows, geometric shapes, bullets, boxes/triangles
  - weather/astronomy symbols
  - chess/card/domino/mahjong-like symbol blocks
  - braille patterns (`uni28xx`)
  - many supplemental pictograph codepoints (`1Fxxx`, `1FAxx`, etc.)
- Combining keycap-related entries are visible (`20E3`, `20E2`, dotted-circle/keycap style names).

**Dependencies**
- Consumed by font stack/renderers (e.g., FreeType/fontconfig/HarfBuzz pipeline in Linux/Proton environments).
- No code-level dependency declarations inside the file; it is a standalone font binary.

**Integration role**
- Likely part of Proton/Noto fallback font set to prevent missing-glyph boxes in games/launchers/chat overlays and symbol-heavy UI.
- Complements text fonts by covering Unicode symbol planes not handled by standard Latin/CJK fonts.

**Risks**
- Binary asset: hard to diff/review manually; accidental corruption is easy.
- Rendering variance across stacks if fontconfig fallback order differs.
- Monochrome symbol font: may not satisfy color-emoji expectations.
- License compliance must be preserved when redistributing/modifying package contents.

**Study notes**
- For accurate table-level inspection: `ttx -l NotoSansSymbols2-Regular.ttf` and `ttx -t cmap -t name -t GSUB -t GPOS ...`.
- For runtime validation: `fc-scan`, `hb-view`, and missing-glyph/fallback tests in target Proton runtime.
