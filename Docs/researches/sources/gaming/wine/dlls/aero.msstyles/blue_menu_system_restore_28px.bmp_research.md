# Research: sources/gaming/wine/dlls/aero.msstyles/blue_menu_system_restore_28px.bmp

Source group: `group-018440-45719419d51a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_menu_system_restore_14px.svg`
- **Purpose**: Vector source for a 14px “system restore” menu glyph in Aero blue theme, likely containing two visual states stacked vertically.
- **Important symbols/config**:
  - `id="bitmap:14-32"` hints mapping to a themed bitmap slot.
  - `width="14" height="26"` and `viewBox="0 0 3.7041 6.8792"` show compact coordinate space with scaling.
  - Uses two tone states: active black (`#000`) and disabled gray (`#aeaeae`).
  - Geometry is built from one outlined square (`rect`) plus L-corner bars (`path`), duplicated with Y offset.
- **Dependencies**: SVG-capable asset pipeline and Wine theme resource packaging.
- **Integration role**: Smallest size variant; establishes baseline proportions reused in larger sizes.
- **Risks**: Fractional coordinates/strokes can rasterize differently across tools; easy state misalignment when manually editing.
- **Study notes**: Treat this as the canonical shape template when checking larger-size consistency.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_menu_system_restore_17px.bmp`
- **Purpose**: Rasterized 17px themed icon asset for runtime use.
- **Important symbols/config**:
  - BMP header indicates `17x30`, 32bpp (`biBitCount=32`), `BI_BITFIELDS`-style compression (`biCompression=3`), V5-like header size `124`.
  - Contains `BGRs` color-space tag (sRGB profile signaling in BMP V4/V5 fields).
- **Dependencies**: Theme loader expecting exact bitmap dimensions/format; paired with 17px SVG source.
- **Integration role**: Runtime bitmap companion to `blue_menu_system_restore_17px.svg`.
- **Risks**: Binary file is hard to review in diffs; can drift from SVG if regenerated inconsistently.
- **Study notes**: Verify it matches SVG-rendered output pixel-for-pixel (especially disabled gray state).

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_menu_system_restore_17px.svg`
- **Purpose**: Vector definition of the 17px restore glyph.
- **Important symbols/config**:
  - `id="bitmap:17-32"`, `width="17" height="30"`, `viewBox="0 0 4.4978 7.9375"`.
  - Same motif as 14px: top black state + lower gray state via duplicated paths.
  - Stroke widths (`.26458`, `.52917`) preserve visual weight scaling.
- **Dependencies**: Same SVG-to-theme asset flow as other size variants.
- **Integration role**: 17px size tier for DPI/style scaling.
- **Risks**: Manual coordinate edits can break symmetry between top/bottom state blocks.
- **Study notes**: Compare ratios against 14px and 22px to confirm predictable scaling progression.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_menu_system_restore_22px.bmp`
- **Purpose**: Raster runtime asset for 22px size.
- **Important symbols/config**:
  - Header indicates `22x40`, 32bpp, BITFIELDS/V5-style metadata.
  - Large zero-filled regions and repeated runs suggest two vertically stacked state frames.
- **Dependencies**: Theme renderer and icon atlas/resource index expecting fixed dimensions.
- **Integration role**: Mid-size bitmap variant paired with 22px SVG.
- **Risks**: Bitmap/SVG mismatch not human-obvious in code review.
- **Study notes**: Use image diff tooling rather than textual diff for validation.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_menu_system_restore_22px.svg`
- **Purpose**: 22px vector source of the restore menu symbol.
- **Important symbols/config**:
  - `id="bitmap:22-32"`, `width="22" height="40"`, `viewBox="0 0 5.8207 10.583"`.
  - Enlarged box/corner geometry; black and gray states split vertically.
  - Uses `transform` group for shared offset between state layers.
- **Dependencies**: Consistent rasterization settings to keep stroke crispness.
- **Integration role**: Source for 22px bitmap and likely documentation-quality editing target.
- **Risks**: Stroke thickness (`.79375` outer rect) can alias if export settings differ.
- **Study notes**: Validate outer-rect and corner-bar spacing against 17/28px neighbors.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_menu_system_restore_28px.bmp`
- **Purpose**: Raster icon for 28px variant.
- **Important symbols/config**:
  - Header implies `28x52`, 32bpp, BI_BITFIELDS-like compressed format.
  - Data pattern suggests duplicated state rows (enabled/disabled) in one bitmap.
- **Dependencies**: msstyles resource mapping and Wine UI controls consuming this slot.
- **Integration role**: Larger UI scaling step between 22px and 34px assets.
- **Risks**: High binary churn if regenerated with different tool versions.
- **Study notes**: Confirm palette fidelity (`#000` and `#aeaeae`) after conversion.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_menu_system_restore_28px.svg`
- **Purpose**: Vector source for 28px restore glyph.
- **Important symbols/config**:
  - `id="bitmap:28-32"`, `width="28" height="52"`, `viewBox="0 0 7.4082 13.758"`.
  - Notable thicker strokes (`1.3229`) and larger corner bars for high-size readability.
- **Dependencies**: Shared styling conventions across `aero.msstyles` icon set.
- **Integration role**: Canonical editable representation for 28px raster target.
- **Risks**: Non-integer transformed positions may create off-by-1 raster artifacts.
- **Study notes**: Check that scaling remains geometric (not manually distorted) from 22px.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_menu_system_restore_34px.bmp`
- **Purpose**: Rasterized 34px restore icon.
- **Important symbols/config**:
  - Header indicates `34x60`, 32bpp, V5-class header footprint.
  - Binary body includes large repeated spans consistent with shape fills and transparent background.
- **Dependencies**: Downstream theme resource parser; expects exact frame dimensions.
- **Integration role**: High-DPI menu icon tier.
- **Risks**: Any accidental metadata/header change can break loader compatibility.
- **Study notes**: Header/bitfield consistency should be checked alongside other BMP siblings.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_menu_system_restore_34px.svg`
- **Purpose**: Vector source for the 34px variant.
- **Important symbols/config**:
  - `id="bitmap:34-32"`, `width="34" height="60"`, `viewBox="0 0 8.9957 15.875"`.
  - Uses translated group `transform="translate(.52909 .52917)"`, unlike some smaller variants with near-zero X offset.
  - Maintains two-state design with black top and gray bottom.
- **Dependencies**: Consistent raster export path to 34px BMP.
- **Integration role**: Larger-size source used to keep icon legible at DPI upscales.
- **Risks**: Slight transform differences across files can introduce subtle misregistration.
- **Study notes**: Compare group transform conventions across 28/34/44px files.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_menu_system_restore_44px.bmp`
- **Purpose**: Largest raster icon in this set (44px width tier).
- **Important symbols/config**:
  - Header indicates `44x80`, 32bpp, BITFIELDS/V5-style extended BMP.
  - Very large repeated blocks indicate thick strokes and broad transparent margins.
- **Dependencies**: Theme lookup table mapping this exact bitmap slot for high-DPI rendering.
- **Integration role**: Top-end size asset for large scaling scenarios.
- **Risks**: Biggest binary payload; easiest place for unnoticed visual drift and file bloat.
- **Study notes**: Prioritize visual regression testing at this size; aliasing issues are most visible here.

### FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_menu_system_restore_44px.svg`
- **Purpose**: Vector master for 44px restore icon.
- **Important symbols/config**:
  - `id="bitmap:44-32"`, `width="44" height="80"`, `viewBox="0 0 11.641 21.167"`.
  - Thick outer stroke (`1.8521`) and expanded corner bars keep shape readable.
  - Two vertically separated states remain encoded via black and gray fill/stroke usage.
- **Dependencies**: Same themed asset generation path; paired directly with 44px BMP.
- **Integration role**: Highest-resolution editable source in this restore-icon family.
- **Risks**: Inconsistent stroke scaling vs smaller assets can make family look uneven.
- **Study notes**: Use this file to verify proportional scaling curve across all sizes (14→44).

