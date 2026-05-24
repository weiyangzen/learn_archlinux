# Research: sources/gaming/wine/dlls/aero.msstyles/blue_scrollbar_upper_track_horizontal.svg

Source group: `group-018453-5b25a090ae8c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/aero.msstyles/blue_scrollbar_resizebox_grip_64px.bmp`
- **Purpose:** Raster sprite for the resize-grip visual in the blue Aero theme.
- **Important symbols/config:** BMP header indicates 64px-wide asset with large stacked content; 32-bit style bitmap format is used.
- **Dependencies/integration:** Runtime bitmap counterpart to the same-name SVG; consumed by Wine’s msstyles theming resources.
- **Risks/study notes:** Very sensitive to frame slicing; keep byte-level bitmap output synchronized with SVG edits.

### `sources/gaming/wine/dlls/aero.msstyles/blue_scrollbar_resizebox_grip_64px.svg`
- **Purpose:** Vector source for the 64px resize-grip sprite sheet.
- **Important symbols/config:** `id="bitmap:64-32"`, repeated `<rect>` dots with mirror transforms; uniform `#bdbdbd` dot color.
- **Dependencies/integration:** Source-of-truth style asset that is exported to BMP for actual theme loading.
- **Risks/study notes:** The repeated mirrored blocks imply multiple states/orientations; exact state mapping is external.

### `sources/gaming/wine/dlls/aero.msstyles/blue_scrollbar_thumb_horizontal.bmp`
- **Purpose:** Raster horizontal scrollbar thumb strip.
- **Important symbols/config:** 20px width, 24-bit BMP; contains stacked state visuals.
- **Dependencies/integration:** Paired with `blue_scrollbar_thumb_horizontal.svg`; used by scrollbar-part rendering in the theme.
- **Risks/study notes:** 24-bit output has no alpha channel; edge anti-aliasing relies on baked colors.

### `sources/gaming/wine/dlls/aero.msstyles/blue_scrollbar_thumb_horizontal.svg`
- **Purpose:** Vector template for horizontal thumb states.
- **Important symbols/config:** `id="bitmap:20-24"`, five rounded-rect bands; key colors `#aeaeae`, `#3096fa`, `#2979ff`, `#fefefe`.
- **Dependencies/integration:** Defines per-state stroke/fill styling before BMP export.
- **Risks/study notes:** Vertical stacking encodes state variants; consuming code must crop exact band boundaries.

### `sources/gaming/wine/dlls/aero.msstyles/blue_scrollbar_thumb_vertical.bmp`
- **Purpose:** Raster vertical scrollbar thumb strip.
- **Important symbols/config:** 17px width, 24-bit BMP; stacked multi-state content.
- **Dependencies/integration:** Runtime asset generated from the sibling SVG.
- **Risks/study notes:** Narrow width makes off-by-one sampling artifacts more visible.

### `sources/gaming/wine/dlls/aero.msstyles/blue_scrollbar_thumb_vertical.svg`
- **Purpose:** Vector source for vertical thumb states.
- **Important symbols/config:** `id="bitmap:17-24"`, rotated rounded rectangles; same neutral/hover/active palette family.
- **Dependencies/integration:** Vertical counterpart of horizontal thumb styling.
- **Risks/study notes:** Uses `transform="rotate(90)"`; orientation bugs can appear if export tooling changes transform handling.

### `sources/gaming/wine/dlls/aero.msstyles/blue_scrollbar_upper_track_horizontal.bmp`
- **Purpose:** Raster upper-track tile for horizontal scrollbar track.
- **Important symbols/config:** 1px-wide 24-bit BMP intended for horizontal repetition.
- **Dependencies/integration:** Tiny repeating texture tile for themed track painting.
- **Risks/study notes:** Any single-pixel color mismatch propagates across long tracks.

### `sources/gaming/wine/dlls/aero.msstyles/blue_scrollbar_upper_track_horizontal.svg`
- **Purpose:** Vector definition of the 1px horizontal upper-track tile.
- **Important symbols/config:** `id="bitmap:1-24"`, single `<rect>` with `fill="#f5f5f5"` and `stroke="#0091ea"` plus dasharray.
- **Dependencies/integration:** Encodes subtle blue edge treatment for track.
- **Risks/study notes:** Dasharray-driven stroke on 1px asset is exporter-sensitive.

### `sources/gaming/wine/dlls/aero.msstyles/blue_scrollbar_upper_track_vertical.bmp`
- **Purpose:** Raster upper-track tile for vertical scrollbar track.
- **Important symbols/config:** 14x5 24-bit BMP; flat repeated strip content.
- **Dependencies/integration:** Used as vertical-track texture segment.
- **Risks/study notes:** Must match horizontal track tone/edge for consistent cross-axis look.

### `sources/gaming/wine/dlls/aero.msstyles/blue_scrollbar_upper_track_vertical.svg`
- **Purpose:** Vector source for vertical upper-track tile.
- **Important symbols/config:** `id="bitmap:14-24"`, single stroked rect with same `#f5f5f5`/`#0091ea` pattern.
- **Dependencies/integration:** Vertical orientation companion of horizontal track tile.
- **Risks/study notes:** Small geometry amplifies rounding differences during rasterization.

### `sources/gaming/wine/dlls/aero.msstyles/blue_spin_background_down.bmp`
- **Purpose:** Raster background strip for spin-button control (down-oriented group).
- **Important symbols/config:** 8x64, 24-bit BMP; four stacked rounded-rect states.
- **Dependencies/integration:** Paired with down SVG; used behind spin glyphs.
- **Risks/study notes:** State alignment must match glyph sprite rows exactly.

### `sources/gaming/wine/dlls/aero.msstyles/blue_spin_background_down.svg`
- **Purpose:** Vector source for down spin background states.
- **Important symbols/config:** `id="bitmap:8-24"`, four rounded rects; uses `#aeaeae`, `#3096fa`, `#2979ff`, `#fff`.
- **Dependencies/integration:** Shared styling model with up/left/right spin backgrounds.
- **Risks/study notes:** Appears to encode normal/hover/pressed/disabled style stack; mapping confirmed elsewhere.

### `sources/gaming/wine/dlls/aero.msstyles/blue_spin_background_left.bmp`
- **Purpose:** Raster spin background strip for left-oriented button layout.
- **Important symbols/config:** 7x64, 24-bit BMP; stacked state blocks.
- **Dependencies/integration:** Companion to left SVG and left arrow glyph sets.
- **Risks/study notes:** Narrow button geometry can clip if crop rectangles are off.

### `sources/gaming/wine/dlls/aero.msstyles/blue_spin_background_left.svg`
- **Purpose:** Vector source for left spin background states.
- **Important symbols/config:** `id="bitmap:7-24"`, four stacked rounded rects, same state color palette.
- **Dependencies/integration:** Ensures left-side spin visuals align with right/up/down families.
- **Risks/study notes:** x-position differs from right variant; avoid accidental mirroring when editing.

### `sources/gaming/wine/dlls/aero.msstyles/blue_spin_background_right.bmp`
- **Purpose:** Raster spin background strip for right-oriented button layout.
- **Important symbols/config:** 7x64, 24-bit BMP.
- **Dependencies/integration:** Used with right arrow glyph sprites.
- **Risks/study notes:** Should remain symmetric with left variant except horizontal offsets.

### `sources/gaming/wine/dlls/aero.msstyles/blue_spin_background_right.svg`
- **Purpose:** Vector source for right spin background states.
- **Important symbols/config:** `id="bitmap:7-24"`, same four-state stack; small x-offset change from left file.
- **Dependencies/integration:** Right-side companion in spin button theme set.
- **Risks/study notes:** Keep left/right pair visually balanced to avoid asymmetric control chrome.

### `sources/gaming/wine/dlls/aero.msstyles/blue_spin_background_up.bmp`
- **Purpose:** Raster spin background strip for up-oriented group.
- **Important symbols/config:** 8x64, 24-bit BMP.
- **Dependencies/integration:** Used for up button state backgrounds.
- **Risks/study notes:** Must stay consistent with down background except intended orientation/state ordering.

### `sources/gaming/wine/dlls/aero.msstyles/blue_spin_background_up.svg`
- **Purpose:** Vector source for up spin background states.
- **Important symbols/config:** `id="bitmap:8-24"`, four rounded-rect bands with neutral/blue/pressed/neutral styling.
- **Dependencies/integration:** Visual base layer under up-arrow glyph sprites.
- **Risks/study notes:** Similarity with down file suggests shared templates; easy to introduce duplicated-but-wrong state order.

### `sources/gaming/wine/dlls/aero.msstyles/blue_spin_glyph_down_11px.bmp`
- **Purpose:** 11px raster down-arrow glyph sprite.
- **Important symbols/config:** 32-bit BMP with alpha; multiple vertically stacked arrow states.
- **Dependencies/integration:** Bitmap export of the 11px down glyph SVG.
- **Risks/study notes:** Alpha premultiplication/edge blending is critical for crisp small glyph rendering.

### `sources/gaming/wine/dlls/aero.msstyles/blue_spin_glyph_down_11px.svg`
- **Purpose:** Vector source for 11px down glyph states.
- **Important symbols/config:** `id="bitmap:11-32"`, four chevron pairs; fills transition default/blue/white/gray.
- **Dependencies/integration:** Part of size-specific down-glyph family for DPI/control-size variants.
- **Risks/study notes:** Path coordinates are tiny; numeric rounding can shift visual centering.

### `sources/gaming/wine/dlls/aero.msstyles/blue_spin_glyph_down_14px.bmp`
- **Purpose:** 14px raster down-arrow glyph sprite.
- **Important symbols/config:** 32-bit BMP; larger anti-aliased state stack than 11px variant.
- **Dependencies/integration:** Runtime counterpart to 14px SVG.
- **Risks/study notes:** Keep visual stroke weight progression consistent across size ladder.

### `sources/gaming/wine/dlls/aero.msstyles/blue_spin_glyph_down_14px.svg`
- **Purpose:** Vector 14px down-glyph source.
- **Important symbols/config:** `id="bitmap:14-32"`, same four-state palette pattern as other down glyphs.
- **Dependencies/integration:** Used when control metrics require medium-size arrows.
- **Risks/study notes:** Ensure this stays proportional with 11/18/21/28px variants.

### `sources/gaming/wine/dlls/aero.msstyles/blue_spin_glyph_down_18px.bmp`
- **Purpose:** 18px raster down-arrow glyph sprite.
- **Important symbols/config:** 32-bit BMP with more pixel detail and antialias data.
- **Dependencies/integration:** Exported from 18px SVG for larger controls/high DPI.
- **Risks/study notes:** Larger assets expose inconsistencies between state colors more clearly.

### `sources/gaming/wine/dlls/aero.msstyles/blue_spin_glyph_down_18px.svg`
- **Purpose:** Vector 18px down-glyph definition.
- **Important symbols/config:** `id="bitmap:18-32"`, chevron paths scaled up; blue/white/gray state fills.
- **Dependencies/integration:** Mid-large size tier in down glyph family.
- **Risks/study notes:** Keep chevron angle/spacing aligned with smaller and larger siblings.

### `sources/gaming/wine/dlls/aero.msstyles/blue_spin_glyph_down_21px.bmp`
- **Purpose:** 21px raster down-arrow glyph sprite.
- **Important symbols/config:** 32-bit BMP, high-detail state stack.
- **Dependencies/integration:** Output of 21px SVG for large spin/button variants.
- **Risks/study notes:** Large glyphs make subpixel export differences obvious.

### `sources/gaming/wine/dlls/aero.msstyles/blue_spin_glyph_down_21px.svg`
- **Purpose:** Vector 21px down-glyph source.
- **Important symbols/config:** `id="bitmap:21-32"`, grouped transform plus four state rows.
- **Dependencies/integration:** Bridges 18px and 28px design scales.
- **Risks/study notes:** Includes `translate` transform; keep export pipeline transform-safe.

### `sources/gaming/wine/dlls/aero.msstyles/blue_spin_glyph_down_28px.bmp`
- **Purpose:** 28px raster down-arrow glyph sprite.
- **Important symbols/config:** 32-bit BMP; largest down-arrow variant with extensive alpha data.
- **Dependencies/integration:** Large-control/DPI down glyph resource.
- **Risks/study notes:** Biggest chance of mismatch if any size-specific manual edits are made.

### `sources/gaming/wine/dlls/aero.msstyles/blue_spin_glyph_down_28px.svg`
- **Purpose:** Vector 28px down-glyph source.
- **Important symbols/config:** `id="bitmap:28-32"`, large chevron paths; state rows inside transformed group.
- **Dependencies/integration:** Top size tier for down arrow styling.
- **Risks/study notes:** Maintain same state color semantics as smaller down glyphs.

### `sources/gaming/wine/dlls/aero.msstyles/blue_spin_glyph_down_7x16px.bmp`
- **Purpose:** Compact 7x16 raster down-glyph sprite.
- **Important symbols/config:** 32-bit BMP; tiny multi-state stack optimized for narrow controls.
- **Dependencies/integration:** Smallest down-glyph runtime asset.
- **Risks/study notes:** Tiny assets are most prone to blur if antialias export settings drift.

### `sources/gaming/wine/dlls/aero.msstyles/blue_spin_glyph_down_7x16px.svg`
- **Purpose:** Vector source for 7x16 down glyph.
- **Important symbols/config:** `id="bitmap:7-32"`, very short chevron segments across four state rows.
- **Dependencies/integration:** Used for compact UI metrics.
- **Risks/study notes:** Minimal geometry means even one-coordinate change is visually significant.

### `sources/gaming/wine/dlls/aero.msstyles/blue_spin_glyph_down_7x24px.bmp`
- **Purpose:** Narrow 7x24 raster down-glyph sprite.
- **Important symbols/config:** 32-bit BMP; taller than 7x16 while keeping same width.
- **Dependencies/integration:** Alternate compact height variant.
- **Risks/study notes:** Height variant must preserve identical state ordering and color coding.

### `sources/gaming/wine/dlls/aero.msstyles/blue_spin_glyph_down_7x24px.svg`
- **Purpose:** Vector source for 7x24 down-glyph states.
- **Important symbols/config:** `id="bitmap:7-32"`, four chevron rows with scaled spacing.
- **Dependencies/integration:** Companion to 7x16 and larger down sizes.
- **Risks/study notes:** Same ID family as 7x16; avoid accidental resource collision in tooling.

### `sources/gaming/wine/dlls/aero.msstyles/blue_spin_glyph_left_12px.bmp`
- **Purpose:** 12px raster left-arrow glyph sprite.
- **Important symbols/config:** 32-bit BMP; stacked states with alpha.
- **Dependencies/integration:** Generated from left 12px SVG; directional companion to right/down sets.
- **Risks/study notes:** Left glyph quality depends on mirrored geometry consistency.

### `sources/gaming/wine/dlls/aero.msstyles/blue_spin_glyph_left_12px.svg`
- **Purpose:** Vector 12px left-glyph source.
- **Important symbols/config:** Two base paths plus transformed group (`matrix(-1.1975...)`) for state rows.
- **Dependencies/integration:** Left orientation built partly through transform-based mirroring logic.
- **Risks/study notes:** Negative-scale transforms are fragile in some SVG-to-BMP pipelines.

### `sources/gaming/wine/dlls/aero.msstyles/blue_spin_glyph_left_15px.bmp`
- **Purpose:** 15px raster left-arrow glyph sprite.
- **Important symbols/config:** 32-bit BMP, mid-size left state stack.
- **Dependencies/integration:** Runtime asset for 15px control metrics.
- **Risks/study notes:** Must align with right 15px counterpart for directional parity.

### `sources/gaming/wine/dlls/aero.msstyles/blue_spin_glyph_left_15px.svg`
- **Purpose:** Vector 15px left-glyph definition.
- **Important symbols/config:** Uses same transformed mirrored group pattern as 12px variant.
- **Dependencies/integration:** Part of left-arrow size progression.
- **Risks/study notes:** Mirroring + scaling matrix (`-1.1975`) requires careful coordinate edits.

### `sources/gaming/wine/dlls/aero.msstyles/blue_spin_glyph_left_18px.bmp`
- **Purpose:** 18px raster left-arrow glyph sprite.
- **Important symbols/config:** 32-bit BMP with larger antialias gradients.
- **Dependencies/integration:** Export target for 18px left SVG.
- **Risks/study notes:** Larger sprite rows increase chance of off-row extraction bugs.

### `sources/gaming/wine/dlls/aero.msstyles/blue_spin_glyph_left_18px.svg`
- **Purpose:** Vector 18px left-glyph source.
- **Important symbols/config:** Base left paths plus `matrix(-1.7963...)` transformed state rows.
- **Dependencies/integration:** High-size left variant used with larger spin controls.
- **Risks/study notes:** Non-1 scale factors across axes can subtly distort stroke perception.

### `sources/gaming/wine/dlls/aero.msstyles/blue_spin_glyph_left_24px.bmp`
- **Purpose:** 24px raster left-arrow glyph sprite.
- **Important symbols/config:** 32-bit BMP; largest left-arrow set in this group.
- **Dependencies/integration:** Large-control left glyph bitmap resource.
- **Risks/study notes:** Any mismatch with right 24px is obvious in bidirectional controls.

### `sources/gaming/wine/dlls/aero.msstyles/blue_spin_glyph_left_24px.svg`
- **Purpose:** Vector 24px left-glyph source.
- **Important symbols/config:** Large geometry, transformed group `matrix(-2.1954...)`, blue/white/gray state fills.
- **Dependencies/integration:** Mirrors right 24px design language.
- **Risks/study notes:** High scaling factors magnify export rounding differences.

### `sources/gaming/wine/dlls/aero.msstyles/blue_spin_glyph_left_4px.bmp`
- **Purpose:** 4px raster left-arrow mini-glyph sprite.
- **Important symbols/config:** 32-bit BMP with very tiny arrow geometry.
- **Dependencies/integration:** Minimal-size variant for dense UI cases.
- **Risks/study notes:** At 4px width, one pixel shift changes perceived direction/weight.

### `sources/gaming/wine/dlls/aero.msstyles/blue_spin_glyph_left_4px.svg`
- **Purpose:** Vector mini left-glyph source.
- **Important symbols/config:** `id="bitmap:4-32"`, mirrored group with near-1 negative scale (`-.99786`).
- **Dependencies/integration:** Tiny-size counterpart of left glyph family.
- **Risks/study notes:** Near-unity negative scaling can introduce fractional-coordinate artifacts.

### `sources/gaming/wine/dlls/aero.msstyles/blue_spin_glyph_left_6px.bmp`
- **Purpose:** 6px raster left-arrow glyph sprite.
- **Important symbols/config:** 32-bit BMP, compact multi-state stack.
- **Dependencies/integration:** Fits between 4px and 9px tiers.
- **Risks/study notes:** Needs consistent color/state semantics despite size jump.

### `sources/gaming/wine/dlls/aero.msstyles/blue_spin_glyph_left_6px.svg`
- **Purpose:** Vector 6px left-glyph source.
- **Important symbols/config:** Mirrored group with `matrix(-.7484...)`; four state rows.
- **Dependencies/integration:** Size-specific source in left direction set.
- **Risks/study notes:** Non-intuitive mirror scale can mislead manual editing.

### `sources/gaming/wine/dlls/aero.msstyles/blue_spin_glyph_left_9px.bmp`
- **Purpose:** 9px raster left-arrow glyph sprite.
- **Important symbols/config:** 32-bit BMP, intermediate-size antialiased states.
- **Dependencies/integration:** Runtime variant for medium-small controls.
- **Risks/study notes:** Must remain visually consistent with both 6px and 12px variants.

### `sources/gaming/wine/dlls/aero.msstyles/blue_spin_glyph_left_9px.svg`
- **Purpose:** Vector 9px left-glyph source.
- **Important symbols/config:** Base chevron paths plus mirrored state group (`matrix(-.99786...)`).
- **Dependencies/integration:** Central size tier for left-oriented glyphs.
- **Risks/study notes:** Similar structure to other sizes enables templating but invites copy/paste mistakes.

### `sources/gaming/wine/dlls/aero.msstyles/blue_spin_glyph_right_12px.bmp`
- **Purpose:** 12px raster right-arrow glyph sprite.
- **Important symbols/config:** 32-bit BMP with stacked right-facing states.
- **Dependencies/integration:** Directional mirror counterpart to left 12px.
- **Risks/study notes:** Keep per-state brightness and antialiasing symmetric with left version.

### `sources/gaming/wine/dlls/aero.msstyles/blue_spin_glyph_right_12px.svg`
- **Purpose:** Vector 12px right-glyph source.
- **Important symbols/config:** Positive transform matrix (`1.1975`) for state rows; same blue/white/gray fills.
- **Dependencies/integration:** Right-oriented glyph family source.
- **Risks/study notes:** Directional path order changes can affect winding/fill on some converters.

### `sources/gaming/wine/dlls/aero.msstyles/blue_spin_glyph_right_15px.bmp`
- **Purpose:** 15px raster right-arrow glyph sprite.
- **Important symbols/config:** 32-bit BMP, medium-size right-arrow states.
- **Dependencies/integration:** Paired with right 15px SVG and left 15px set.
- **Risks/study notes:** Check mirrored pixel parity against left equivalent after regeneration.

### `sources/gaming/wine/dlls/aero.msstyles/blue_spin_glyph_right_15px.svg`
- **Purpose:** Vector 15px right-glyph source.
- **Important symbols/config:** Base right-facing chevrons plus transformed state group; consistent four-state color coding.
- **Dependencies/integration:** Size tier in right-arrow family.
- **Risks/study notes:** Same geometry logic as left 15px but with opposite orientation; easy to desync.

### `sources/gaming/wine/dlls/aero.msstyles/blue_spin_glyph_right_18px.bmp`
- **Purpose:** 18px raster right-arrow glyph sprite.
- **Important symbols/config:** 32-bit BMP with richer antialias transitions.
- **Dependencies/integration:** Used in larger spin/navigation controls.
- **Risks/study notes:** High-detail bitmap can expose imperfect SVG mirror transforms.

### `sources/gaming/wine/dlls/aero.msstyles/blue_spin_glyph_right_18px.svg`
- **Purpose:** Vector 18px right-glyph source.
- **Important symbols/config:** Right-facing base paths and `matrix(1.7963...)` transformed state rows.
- **Dependencies/integration:** Companion to left 18px and other right sizes.
- **Risks/study notes:** Large transform multiplier means coordinate edits should be validated by raster diff.

### `sources/gaming/wine/dlls/aero.msstyles/blue_spin_glyph_right_24px.bmp`
- **Purpose:** 24px raster right-arrow glyph sprite.
- **Important symbols/config:** 32-bit BMP; largest right-arrow sprite in this set.
- **Dependencies/integration:** High-size runtime glyph resource for right direction.
- **Risks/study notes:** Must visually match left 24px apart from orientation.

### `sources/gaming/wine/dlls/aero.msstyles/blue_spin_glyph_right_24px.svg`
- **Purpose:** Vector 24px right-glyph source.
- **Important symbols/config:** Large right-facing chevrons with `matrix(2.1954...)` state group; four state colors.
- **Dependencies/integration:** Top size tier of right-arrow assets.
- **Risks/study notes:** Large-scale transformed geometry is most likely to diverge if hand-tuned.

### `sources/gaming/wine/dlls/aero.msstyles/blue_spin_glyph_right_4px.bmp`
- **Purpose:** 4px raster right-arrow mini-glyph sprite.
- **Important symbols/config:** 32-bit BMP with tiny stacked state arrows.
- **Dependencies/integration:** Minimal-size right-direction glyph resource.
- **Risks/study notes:** This file appears to have no paired SVG in the provided manifest chunk; verify source-of-truth location before edits.

