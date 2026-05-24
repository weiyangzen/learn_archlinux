# Research: sources/gaming/wine/dlls/aero.msstyles/blue_tooltip_ballon_stem_84px.svg

Source group: `group-018458-33fdbb1da617`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_tooltip_ballon_stem_84px.bmp`
- **Purpose:** Compiled bitmap asset for the Aero tooltip “balloon stem” at 84px scale (filename keeps legacy `ballon` spelling).
- **Important symbols/configuration:** BMP header indicates 32-bit pixels with bitfield-style encoding (`BI_BITFIELDS`-style layout) and a tall sprite-strip layout; dimensions align with the paired SVG (`84x504`, i.e., 6 stacked 84x84 tiles).
- **Dependencies:** Loaded by Wine’s `aero.msstyles` theme resource path; visually paired with `blue_tooltip_ballon_stem_84px.svg` as editable/source form.
- **Integration role:** Runtime raster used by tooltip rendering for stem variants (different orientation/state tiles packed vertically).
- **Risks:** Binary-only edits are error-prone; easy to desync from SVG source; alpha/edge artifacts can appear if exported with wrong channel handling.
- **Study notes:** Treat this as generated output; validate by extracting tiles and comparing each tile against SVG render.

## FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_tooltip_ballon_stem_84px.svg`
- **Purpose:** Editable vector/pixel-grid master for the 84px tooltip stem sprite sheet.
- **Important symbols/configuration:** `id="bitmap:84-32"`, `width="84"`, `height="504"`, `viewBox="0 0 22.227 133.35"`; many `0.26459` unit paths map to 1px at 96 DPI; repeated white/gray path blocks define anti-aliased edges and fills across stacked tiles.
- **Dependencies:** Source for the corresponding BMP; depends only on standard SVG primitives/metadata.
- **Integration role:** Human-maintainable source from which raster theme assets can be regenerated.
- **Risks:** Extremely verbose path list is hard to diff/review; tiny coordinate edits can break pixel alignment; wrong export DPI changes final raster size.
- **Study notes:** Understand it as pixel-art encoded in SVG paths, not freeform vector art; inspect in 1:1 pixel mode.

## FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_tooltip_close_16px.bmp`
- **Purpose:** 16px tooltip close-button bitmap strip for Aero style.
- **Important symbols/configuration:** 32-bit BMP; dimensions align to a 3-state vertical strip (`16x48` = normal/hover/pressed).
- **Dependencies:** Paired with `blue_tooltip_close_16px.svg`; consumed by msstyles renderer.
- **Integration role:** Runtime close glyph for smallest tooltip-close control size.
- **Risks:** State order mismatch (normal/hover/pressed) can cause incorrect interaction visuals.
- **Study notes:** Verify tile order top-to-bottom against SVG colors (`#aeaeae`, `#ff1744`, `#d50000`).

## FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_tooltip_close_16px.svg`
- **Purpose:** Source SVG for 16px close icon states.
- **Important symbols/configuration:** `id="bitmap:16-32"`, `width="16"`, `height="48"`; three identical “X” paths stacked vertically with fills:
  - gray `#aeaeae` (normal)
  - bright red `#ff1744` (hover)
  - dark red `#d50000` (pressed/active)
- **Dependencies:** Base geometry reused conceptually by larger close-icon SVGs.
- **Integration role:** Canonical geometry/color definition for close icon states.
- **Risks:** Color changes here propagate interaction semantics; accidental path offset breaks hit-target centering.
- **Study notes:** This is the reference shape other sizes scale from.

## FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_tooltip_close_20px.bmp`
- **Purpose:** 20px raster close-button strip.
- **Important symbols/configuration:** 32-bit BMP; expected `20x60` vertical 3-state packing.
- **Dependencies:** Generated/paired with `blue_tooltip_close_20px.svg`.
- **Integration role:** Medium-size tooltip close button asset.
- **Risks:** Scaling/export differences versus 16px master can produce uneven stroke thickness.
- **Study notes:** Compare per-state anti-aliasing consistency with 16/24/28/32 variants.

## FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_tooltip_close_20px.svg`
- **Purpose:** Editable 20px close-button states.
- **Important symbols/configuration:** `id="bitmap:20-32"`, `width="20"`, `height="60"`; three stacked “X” paths, same state colors as 16px.
- **Dependencies:** Shares same icon logic as other close SVG sizes.
- **Integration role:** Size-specific source when exact pixel fit is needed at 20px.
- **Risks:** If not derived consistently from base proportions, cross-size visual rhythm drifts.
- **Study notes:** Good checkpoint for whether project uses explicit redraw vs transform scaling at each size.

## FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_tooltip_close_24px.bmp`
- **Purpose:** 24px close-button bitmap strip.
- **Important symbols/configuration:** 32-bit BMP; expected `24x72` 3-state stack.
- **Dependencies:** Paired with `blue_tooltip_close_24px.svg`.
- **Integration role:** Larger tooltip-close asset for higher-density layouts.
- **Risks:** Raster export can blur diagonals if pixel grid isn’t aligned post-scale.
- **Study notes:** Validate pixel snapping on the diagonal strokes of the “X”.

## FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_tooltip_close_24px.svg`
- **Purpose:** 24px SVG source for close states.
- **Important symbols/configuration:** `id="bitmap:24-32"`, `width="24"`, `height="72"`; uses `transform="matrix(1.5,0,0,1.5,...)` around base 16px geometry.
- **Dependencies:** Directly depends on base-shape proportions being stable.
- **Integration role:** Scaled variant maintaining shape parity with 16px icon.
- **Risks:** Transform-based scaling may produce different aliasing than hand-tuned redraw.
- **Study notes:** Confirms a mixed strategy in this asset family (some native-sized, some transformed).

## FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_tooltip_close_28px.bmp`
- **Purpose:** 28px close-button raster strip.
- **Important symbols/configuration:** 32-bit BMP; expected `28x84` 3-state stack.
- **Dependencies:** Paired with `blue_tooltip_close_28px.svg`.
- **Integration role:** High-size close icon for tooltip variants.
- **Risks:** Any mismatch with SVG transform factor leads to wrong physical icon weight.
- **Study notes:** Check visual consistency against 24px and 32px in the same UI background.

## FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_tooltip_close_28px.svg`
- **Purpose:** 28px editable close-state icon source.
- **Important symbols/configuration:** `id="bitmap:28-32"`, `width="28"`, `height="84"`; `transform="matrix(1.75 0 0 1.75 ...)"` scales the base glyph; same 3 fill colors/state ordering.
- **Dependencies:** Same base “X” path reused across sizes.
- **Integration role:** Intermediate scaled source for 28px target.
- **Risks:** Non-integer scale factor can make edge antialiasing sensitive on export.
- **Study notes:** Useful for testing whether build pipeline preserves subpixel transforms deterministically.

## FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_tooltip_close_32px.bmp`
- **Purpose:** 32px close-button raster strip.
- **Important symbols/configuration:** 32-bit BMP; expected `32x96` 3-state strip.
- **Dependencies:** Paired with `blue_tooltip_close_32px.svg`.
- **Integration role:** Largest close icon in this provided subset (excluding 36px pair SVG not provided).
- **Risks:** Large-size icons expose any asymmetry in the base path more clearly.
- **Study notes:** Compare center alignment of the three states to avoid “jump” on hover/press.

## FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_tooltip_close_32px.svg`
- **Purpose:** 32px source SVG for close states.
- **Important symbols/configuration:** `id="bitmap:32-32"`, `width="32"`, `height="96"`; `transform="matrix(2 0 0 2 ...)"` uses exact 2x scaling of base 16px geometry.
- **Dependencies:** Built from same 3-path color/state pattern.
- **Integration role:** Clean doubled-size reference, likely easiest to keep visually crisp.
- **Risks:** If this is exported with filtering enabled, 2x sharpness benefit can be lost.
- **Study notes:** Best candidate for validating “ideal” scaling behavior in toolchain.

## FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_tooltip_close_36px.bmp`
- **Purpose:** 36px close-button raster strip for Aero tooltip UI.
- **Important symbols/configuration:** 32-bit BMP; dimensions implied by pattern are `36x108` (3 states vertically).
- **Dependencies:** Should correspond to a 36px SVG/source asset, but that SVG is not included in this work item.
- **Integration role:** Highest-size close glyph variant in this sequence.
- **Risks:** Missing paired SVG in the provided set makes provenance/rebuild path unclear; binary-only maintenance risk is highest here.
- **Study notes:** Locate/confirm `blue_tooltip_close_36px.svg` elsewhere in repo to avoid one-off manual BMP edits.

