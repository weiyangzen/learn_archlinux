# Research: sources/gaming/wine/dlls/aero.msstyles/blue_navigation_forward_button_120px.bmp

Source group: `group-018444-406767febb7e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_navigation_forward_button_120px.bmp`

- **Purpose**: Raster sprite sheet for a large (120 px wide) Aero-style navigation forward button icon set.
- **Important symbols/configuration**:
  - BMP signature `BM`, file size `230,538` bytes.
  - DIB header size `124` (`BITMAPV5HEADER`), pixel data offset `138`.
  - Dimensions `120 x 480`, 32-bit color, `BI_BITFIELDS` compression.
  - Channel masks present (`R=0x00FF0000`, `G=0x0000FF00`, `B=0x000000FF`, `A=0xFF000000`), color space tag `BGRs`.
  - Height implies **4 stacked states** (`480 / 120 = 4`).
- **Dependencies**: Consumers need BMP+alpha support (e.g., theme/image loading path in Wine/UI stack).
- **Integration role**: Runtime-ready asset likely paired with the SVG source for editing/regeneration.
- **Risks**:
  - State order is implicit by row position; wrong slicing breaks UI states.
  - Editing BMP directly is error-prone and hard to review.
  - Potential drift from paired SVG if only one is updated.
- **Study notes**: Treat as generated/binary artifact; verify per-row state mapping with neighboring navigation assets.

---

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_navigation_forward_button_120px.svg`

- **Purpose**: Vector source for the 120px forward-button sprite sheet.
- **Important symbols/configuration**:
  - Root id `bitmap:120-32`, `width="120"`, `height="480"`, `viewBox="0 0 31.749 127"`.
  - Four arrow paths total (one top-level + three in transformed group), matching 4 visual states.
  - Colors: `#aeaeae` (gray) and two active blues `#3096fa`, `#2979ff`.
  - Transform `matrix(-1.4839 0 0 1 34.709 0)` mirrors/scales grouped arrows.
- **Dependencies**: SVG renderer/toolchain for authoring and conversion to BMP.
- **Integration role**: Editable canonical design asset corresponding to `blue_navigation_forward_button_120px.bmp`.
- **Risks**:
  - Non-integer transform scale can produce rasterization differences across tools.
  - Mixed top-level path + transformed group increases maintenance complexity.
- **Study notes**: Keep row/state sequence consistent with BMP output; if re-rendering, validate pixel-perfect parity.

---

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_navigation_forward_button_30px.bmp`

- **Purpose**: Raster sprite sheet for a small (30 px wide) Aero navigation forward button icon set.
- **Important symbols/configuration**:
  - BMP signature `BM`, file size `14,538` bytes.
  - DIB header size `124`, pixel data offset `138`.
  - Dimensions `30 x 120`, 32-bit, `BI_BITFIELDS`, `BGRs`.
  - Implies **4 stacked states** (`120 / 30 = 4`).
- **Dependencies**: Same BMP+alpha runtime decode path as other `aero.msstyles` bitmap assets.
- **Integration role**: Small-size runtime counterpart to the 30px SVG source.
- **Risks**:
  - Binary-only diffs reduce review quality.
  - State-slice assumptions (4 equal rows) must match consuming code/resource metadata.
- **Study notes**: Good candidate to regenerate from SVG rather than hand-edit to avoid channel/alpha mistakes.

---

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_navigation_forward_button_30px.svg`

- **Purpose**: Vector source for the 30px forward-button sprite sheet.
- **Important symbols/configuration**:
  - Root id `bitmap:30-32`, `width="30"`, `height="120"`, `viewBox="0 0 7.9375 31.75"`.
  - Four path rows inside one mirrored group: gray, light blue, dark blue, gray.
  - Transform `matrix(-1,0,0,1,7.673,0)` clean horizontal mirror.
- **Dependencies**: SVG tooling/renderers and any local conversion pipeline that emits BMP.
- **Integration role**: Source-of-truth design artifact for the 30px BMP sprite.
- **Risks**:
  - Color/state semantics are encoded only by row order and fill values, not labels.
  - Manual geometry edits can desync alignment across the four states.
- **Study notes**: When comparing with 120px variant, verify intentional differences in transform/scaling and stroke width before normalizing.

