# Research: sources/gaming/wine/dlls/aero.msstyles/blue_scrollbar_gripper_horizontal_20px.bmp

Source group: `group-018450-beab0d0d9a7d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_scrollbar_arrow_glyphs_52px.bmp`
- **Purpose:** Raster sprite sheet for 52px scrollbar arrow glyphs (multiple states/directions packed vertically).
- **Important symbols/config:** BMP signature `BM`; DIB header size `0x7C` (BITMAPV5-style); width `52`, height `1040`; `32bpp`; compression `3` (`BI_BITFIELDS`); `BGRs` colorspace tag.
- **Dependencies:** Consumed by Windows-style theme resource loading in Wine’s `aero.msstyles` asset set.
- **Integration role:** Runtime bitmap counterpart of the same-named SVG; dimensions match the vector source exactly.
- **Risks:** Raster/vector drift if edited independently; bitfield/alpha interpretation differences can cause visual artifacts.
- **Study notes:** Height/width implies ~20 stacked 52x52 cells; likely one state per cell.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_scrollbar_arrow_glyphs_52px.svg`
- **Purpose:** Editable vector master for the 52px arrow-glyph sprite atlas.
- **Important symbols/config:** Root `id="bitmap:52-32"` encodes target bitmap width/bpp intent; canvas `52x1040`; heavy use of `<path>` pairs to form chevrons; grouped transforms/mirroring; key fills `#3096fa`, `#fff`, `#aeaeae`.
- **Dependencies:** SVG tooling for authoring/export; paired BMP for runtime.
- **Integration role:** Authoring source that maps to the raster atlas used by theme rendering.
- **Risks:** Dense manual path coordinates and transform nesting are brittle; color constants are hardcoded (no shared token system).
- **Study notes:** Contains both orientations and state colors (normal/hover/disabled-like variants).

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_scrollbar_arrows.bmp`
- **Purpose:** Raster sprite sheet for small scrollbar arrow button backgrounds/borders/states.
- **Important symbols/config:** Width `17`, height `340`; `24bpp`; uncompressed (`BI_RGB`-style); `BGRs` tag present; repeated pixel bands indicate stacked state tiles.
- **Dependencies:** Theme image consumption path in Wine msstyles handling.
- **Integration role:** Runtime bitmap corresponding to `blue_scrollbar_arrows.svg`.
- **Risks:** No alpha channel at 24bpp (edge blending depends on background assumptions); manual raster updates are hard to diff/review.
- **Study notes:** `340 / 17 = 20` suggests 20 stacked 17x17 state cells.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_scrollbar_arrows.svg`
- **Purpose:** Vector source for 17px arrow-button sprite atlas.
- **Important symbols/config:** `id="bitmap:17-24"` (target bpp intent 24); rounded `<rect>` tiles with repeated Y offsets; border colors `#aeaeae`/`#3096fa`; fill highlights `#2979ff`; full-canvas base fill `#fefefe`.
- **Dependencies:** SVG editor/export workflow; paired BMP for runtime.
- **Integration role:** Encodes per-state button frame styling used to generate/maintain bitmap atlas.
- **Risks:** Large repeated rect blocks invite copy/paste mistakes; visual-state ordering is implicit (not documented in-file).
- **Study notes:** Clear state palette progression (neutral, hover-outline blue, active fill blue, disabled-like gray).

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_scrollbar_gripper_horizontal_10px.bmp`
- **Purpose:** Raster asset slot for 10px horizontal scrollbar gripper states.
- **Important symbols/config:** Width `10`, height `45`; `32bpp`; `BI_BITFIELDS`; header includes `BGRs`.
- **Dependencies:** Theme bitmap loading path.
- **Integration role:** Runtime bitmap for this size class.
- **Risks:** Pixel body appears near-empty/zeroed (likely transparent placeholder); behavior depends on fallback assets or non-image rendering.
- **Study notes:** Verify whether this asset is intentionally blank versus incomplete export.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_scrollbar_gripper_horizontal_10px.svg`
- **Purpose:** Vector placeholder/source declaration for 10px horizontal gripper.
- **Important symbols/config:** `id="bitmap:10-32"`, canvas `10x45`; no drawing nodes.
- **Dependencies:** None beyond potential export tooling.
- **Integration role:** Metadata-only SVG paired with BMP.
- **Risks:** Empty SVG cannot regenerate visible art; source-of-truth ambiguity (BMP-only vs intentionally blank).
- **Study notes:** Treat as placeholder unless neighboring themes show expected gripper graphics.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_scrollbar_gripper_horizontal_12px.bmp`
- **Purpose:** Raster asset slot for 12px horizontal gripper.
- **Important symbols/config:** Width `12`, height `55`; `32bpp`; `BI_BITFIELDS`; `BGRs`.
- **Dependencies:** Theme bitmap consumers.
- **Integration role:** Runtime size variant.
- **Risks:** Data appears mostly empty/transparent; may rely on fallback or indicate missing artwork.
- **Study notes:** Compare with other theme packs to confirm intended visibility.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_scrollbar_gripper_horizontal_12px.svg`
- **Purpose:** Vector placeholder/source declaration for 12px gripper.
- **Important symbols/config:** `id="bitmap:12-32"`, canvas `12x55`; no shapes.
- **Dependencies:** Optional export tooling only.
- **Integration role:** Paired metadata file for bitmap asset naming/size.
- **Risks:** No vector content to audit or regenerate; easy to assume coverage that does not exist.
- **Study notes:** Document as intentionally empty if confirmed by upstream theme semantics.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_scrollbar_gripper_horizontal_16px.bmp`
- **Purpose:** Raster asset slot for 16px horizontal gripper.
- **Important symbols/config:** Width `16`, height `70`; `32bpp`; `BI_BITFIELDS`; `BGRs`.
- **Dependencies:** Wine theme image path.
- **Integration role:** Runtime size-specific gripper texture.
- **Risks:** Appears largely zeroed/transparent; potential dead asset or fallback dependency.
- **Study notes:** Check whether UI actually draws a gripper for this style/size in practice.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_scrollbar_gripper_horizontal_16px.svg`
- **Purpose:** Vector placeholder/source declaration for 16px gripper.
- **Important symbols/config:** `id="bitmap:16-32"`, canvas `16x70`; empty body.
- **Dependencies:** None at runtime.
- **Integration role:** Naming/size anchor matching BMP.
- **Risks:** Empty source increases maintenance uncertainty.
- **Study notes:** If future edits are needed, this file currently provides no geometric baseline.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_scrollbar_gripper_horizontal_20px.bmp`
- **Purpose:** Raster asset slot for 20px horizontal gripper.
- **Important symbols/config:** Width `20`, height `90`; `32bpp`; `BI_BITFIELDS`; `BGRs`.
- **Dependencies:** Theme rendering bitmap load path.
- **Integration role:** Largest horizontal gripper size variant in this set.
- **Risks:** Appears mostly transparent/empty like other gripper BMPs; could mask missing-art regressions.
- **Study notes:** Validate whether all horizontal gripper size variants are intentionally blank by design.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_scrollbar_gripper_horizontal_20px.svg`
- **Purpose:** Vector placeholder/source declaration for 20px gripper.
- **Important symbols/config:** `id="bitmap:20-32"`, canvas `20x90`; no paths/rects.
- **Dependencies:** None beyond potential conversion tooling.
- **Integration role:** Structural pair to BMP file for size/bpp mapping.
- **Risks:** Empty vector prevents deterministic re-export of visible content.
- **Study notes:** Mark as “empty template” in documentation to reduce confusion during theme edits.

