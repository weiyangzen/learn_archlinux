# Research: sources/gaming/proton/fonts/noto/NotoSansTeluguUI-Regular.ttf

Source group: `group-017936-39529aeb1099`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/proton/fonts/noto/NotoSansTeluguUI-Regular.ttf`

- **Purpose**: UI-focused Telugu TrueType font (`Noto Sans Telugu UI Regular`) used for glyph coverage and complex-script shaping in Telugu text.
- **Important symbols/configuration**: Contains core OpenType tables (`cmap`, `glyf`, `GDEF`, `GPOS`, `GSUB`, `OS/2`, `name`, `head`, `hhea`, `hmtx`, `loca`, `maxp`). Script/lang tags include `DFLT` and `tel2`; feature tags visible include `abvm`, `dist`, `kern`, `mark`. `name` metadata shows version `2.001`, Google/Monotype attribution, and OFL 1.1 licensing text.
- **Dependencies**: Requires standard font stack support (`freetype`) plus OpenType shaping (`harfbuzz`) to correctly apply Telugu substitutions/positioning.
- **Integration role**: Acts as a fallback/primary Telugu UI asset in Proton’s bundled Noto set so Telugu strings render consistently even when host fonts are missing.
- **Risks**: Binary asset is hard to diff/review; accidental replacement can silently break shaping. Complex-script correctness depends on `GSUB/GPOS` behavior in the runtime shaper. License text indicates OFL obligations must be preserved in redistribution.
- **Study notes**: For deeper validation, inspect with `ttx/fonttools` and run shaping checks for Telugu matra/halant/conjunct sequences against HarfBuzz output.

## FILE: `sources/gaming/proton/fonts/noto/NotoSansThaana-Regular.ttf`

- **Purpose**: Thaana-script TrueType font (`Noto Sans Thaana Regular`) for Dhivehi/Thaana rendering.
- **Important symbols/configuration**: Includes `cmap`, `glyf`, `GDEF`, `GPOS`, `OS/2`, `name`, `head`, `hhea`, `hmtx`, `loca`, `maxp` (and signature table entry). `name` metadata shows version `2.000`, Google attribution, and OFL 1.1 text. `cmap`/glyph names indicate Thaana block coverage (`U+0780..U+07B1`) plus Arabic punctuation/digits (`U+060C/U+061B/U+061F`, `U+0660..U+066C`) and a few format controls.
- **Dependencies**: Same runtime path: rasterization via `freetype`, shaping/mark handling via `harfbuzz`.
- **Integration role**: Provides bundled Thaana coverage inside Proton’s Noto fallback pack, reducing dependence on system-installed fonts for Dhivehi UI/text.
- **Risks**: Font is binary-only and difficult to code-review; updates can alter metrics/line breaks and punctuation behavior. Missing/incorrect shaping support in engine can still cause mark-placement issues despite font availability.
- **Study notes**: Confirm final coverage and feature behavior with `ttx` dump + HarfBuzz shaping tests on representative Thaana strings (including combining marks and mixed punctuation/digits).

