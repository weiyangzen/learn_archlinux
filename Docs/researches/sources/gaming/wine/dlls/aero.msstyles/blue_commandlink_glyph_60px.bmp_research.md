# Research: sources/gaming/wine/dlls/aero.msstyles/blue_commandlink_glyph_60px.bmp

Source group: `group-018435-a12ebe16247c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/aero.msstyles/blue_commandlink_glyph_60px.bmp`
- **Purpose**: Raster sprite strip for the blue Aero command-link glyph at the 60px size tier.
- **Important symbols/configuration**:
  - BMP header: `60 x 300`, `32bpp`, `BITFIELDS` compression (`biCompression=3`), pixel data offset `138`.
  - Height `300 = 60 * 5`, matching a 5-state vertical strip.
- **Dependencies**:
  - Referenced in [`aero.rc`](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/aero.msstyles/aero.rc:328) as `ImageFile5 = blue_commandlink_glyph_60px.bmp`.
  - Embedded as resource in [`aero.rc`](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/aero.msstyles/aero.rc:3214).
  - Paired source vector is `blue_commandlink_glyph_60px.svg` (listed in [`Makefile.in`](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/aero.msstyles/Makefile.in:49)).
- **Integration role**: Runtime bitmap consumed by the msstyles resource set for one command-link glyph size bucket.
- **Risks**: Binary-only edits are hard to review; easy to drift from SVG source; alpha/bitfield handling can vary across converters/renderers.
- **Study notes**: Treat as generated/consumable artifact; validate by checking strip row count and per-row color/state against SVG.

### `sources/gaming/wine/dlls/aero.msstyles/blue_commandlink_glyph_60px.svg`
- **Purpose**: Authoring source for the 60px glyph sprite.
- **Important symbols/configuration**:
  - `<svg id="bitmap:60-32" width="60" height="300" viewBox="0 0 15.875 79.376">`.
  - One `<g>` transform: `matrix(2 0 0 2 ...)`.
  - Five repeated arrow `<path>` shapes at different Y offsets (state frames).
  - Fill sequence: `#3096fa`, `#3096fa`, `#2979ff`, `#aeaeae`, `#3096fa`.
- **Dependencies**: Included in [`Makefile.in`](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/aero.msstyles/Makefile.in:49), implying build-time conversion into BMP.
- **Integration role**: Canonical editable definition for this size variant; upstream of the BMP resource.
- **Risks**: Manual path/transform edits can break frame alignment; incorrect color ordering can swap visual states.
- **Study notes**: Keep geometry identical across frames except vertical offsets and fill colors; this preserves consistent hit/optical balance across states.

### `sources/gaming/wine/dlls/aero.msstyles/blue_commandlink_glyph_67px.bmp`
- **Purpose**: Raster sprite strip for the 67px command-link glyph tier.
- **Important symbols/configuration**:
  - BMP header: `67 x 335`, `32bpp`, `BITFIELDS`, pixel data offset `138`.
  - Height `335 = 67 * 5`, again a 5-state vertical strip.
- **Dependencies**:
  - Referenced in [`aero.rc`](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/aero.msstyles/aero.rc:329) as `ImageFile6 = blue_commandlink_glyph_67px.bmp`.
  - Embedded in [`aero.rc`](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/aero.msstyles/aero.rc:3217).
  - Paired with `blue_commandlink_glyph_67px.svg` (listed in [`Makefile.in`](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/aero.msstyles/Makefile.in:50)).
- **Integration role**: Next size step above 60px for DPI/scale-specific theme rendering.
- **Risks**: Same binary drift risk as other BMPs; size-tier mismatch in rc mapping would cause wrong glyph scale in UI.
- **Study notes**: Verify this asset stays visually proportional with adjacent tiers (`60px`, `75px`) and preserves state ordering.

### `sources/gaming/wine/dlls/aero.msstyles/blue_commandlink_glyph_67px.svg`
- **Purpose**: Vector source for the 67px glyph sprite.
- **Important symbols/configuration**:
  - `<svg id="bitmap:67-32" width="67" height="335" viewBox="0 0 17.727 88.637">`.
  - `<g>` transform: `matrix(2.3333 0 0 2.3333 ...)`.
  - Five arrow `<path>` entries with the same state color sequence as 60px.
- **Dependencies**: Listed in [`Makefile.in`](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/aero.msstyles/Makefile.in:50) for build inclusion.
- **Integration role**: Editable master for the 67px bitmap resource, aligned with the multi-size command-link glyph family.
- **Risks**: Decimal transform values (`2.3333`) can introduce subtle rasterization differences if conversion settings change.
- **Study notes**: When modifying, check both SVG geometry and produced BMP row boundaries to avoid anti-aliasing shifts between states/sizes.

