# Research: sources/gaming/wine/dlls/aero.msstyles/blue_toolbar_buttons_split_dropdown_glyph_14px.bmp

Source group: `group-018455-2b16fff63726`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `blue_taskdialog_expando_button_hover_48px.bmp`
- **Purpose:** Hover-state raster for Task Dialog expando button (48 px variant).
- **Key config/symbols:** 32-bit BMP payload; dimensions align with SVG (`48x53` canvas equivalent).
- **Dependencies/integration/risks/study:** Paired with `...hover_48px.svg`; consumed by Aero msstyles resource mapping. Risk: BMP/SVG drift in color/edge AA.

### `blue_taskdialog_expando_button_hover_48px.svg`
- **Purpose:** Vector source for hover expando button.
- **Key config/symbols:** `id="bitmap:48-32"`, white circle, `#3096fa` stroke and chevron paths.
- **Dependencies/integration/risks/study:** Likely canonical editable source for generated BMP. Validate state-color consistency against pressed/normal sets.

### `blue_taskdialog_expando_button_normal_19px.bmp`
- **Purpose:** Normal-state expando button raster, 19 px size class.
- **Key config/symbols:** BMP asset; bitmap-only (no semantic symbols).
- **Dependencies/integration/risks/study:** Paired with `...normal_19px.svg`; used for non-hover/non-pressed state. Risk: per-size visual mismatch.

### `blue_taskdialog_expando_button_normal_19px.svg`
- **Purpose:** Vector normal-state expando button (small size).
- **Key config/symbols:** `id="bitmap:19-32"`, white fill, `#aeaeae` border/chevrons.
- **Dependencies/integration/risks/study:** Theme state baseline for other sizes; ensure exact geometry scaling parity.

### `blue_taskdialog_expando_button_normal_24px.bmp`
- **Purpose:** Normal-state raster, 24 px size class.
- **Key config/symbols:** BMP representation of circular button + chevron.
- **Dependencies/integration/risks/study:** Derived from SVG; risk is anti-aliasing differences vs neighboring sizes.

### `blue_taskdialog_expando_button_normal_24px.svg`
- **Purpose:** Vector normal-state expando button (24 px).
- **Key config/symbols:** `id="bitmap:24-32"`, white interior, gray `#aeaeae` stroke/chevrons.
- **Dependencies/integration/risks/study:** Used by size-based theme lookup; check that radius/stroke scale is monotonic vs 19/29.

### `blue_taskdialog_expando_button_normal_29px.bmp`
- **Purpose:** Normal-state raster, 29 px.
- **Key config/symbols:** BMP, no metadata beyond header/pixels.
- **Dependencies/integration/risks/study:** Companion to SVG; palette/edge should match normal-state family.

### `blue_taskdialog_expando_button_normal_29px.svg`
- **Purpose:** Vector normal-state button (29 px).
- **Key config/symbols:** `id="bitmap:29-32"`, circle + dual-path chevron in `#aeaeae`.
- **Dependencies/integration/risks/study:** Maintains middle-size interpolation in set; verify coordinates preserve centered glyph.

### `blue_taskdialog_expando_button_normal_33px.bmp`
- **Purpose:** Normal-state raster, 33 px.
- **Key config/symbols:** BMP binary texture.
- **Dependencies/integration/risks/study:** Should remain visually equivalent to SVG with correct gamma.

### `blue_taskdialog_expando_button_normal_33px.svg`
- **Purpose:** Vector normal expando button (33 px).
- **Key config/symbols:** `id="bitmap:33-32"`, ellipse/circle form, gray border and chevrons.
- **Dependencies/integration/risks/study:** Part of multi-DPI set; risk if one size uses slightly different stroke weights.

### `blue_taskdialog_expando_button_normal_38px.bmp`
- **Purpose:** Normal-state raster, 38 px.
- **Key config/symbols:** BMP with rendered antialias.
- **Dependencies/integration/risks/study:** Generated/rendered pair with SVG; QA at fractional scaling recommended.

### `blue_taskdialog_expando_button_normal_38px.svg`
- **Purpose:** Vector normal-state 38 px button.
- **Key config/symbols:** `id="bitmap:38-32"`, white fill + `#aeaeae` stroke, gray chevrons.
- **Dependencies/integration/risks/study:** Integrated by state/size selectors in msstyles; compare to 43/48 for geometric continuity.

### `blue_taskdialog_expando_button_normal_43px.bmp`
- **Purpose:** Normal-state raster, 43 px.
- **Key config/symbols:** BMP-only artifact.
- **Dependencies/integration/risks/study:** Companion to SVG; drift risk if edited manually.

### `blue_taskdialog_expando_button_normal_43px.svg`
- **Purpose:** Vector normal-state 43 px expando icon.
- **Key config/symbols:** `id="bitmap:43-32"`, `#aeaeae` stroke/chevrons.
- **Dependencies/integration/risks/study:** Ensures large-size rendering; verify button ring thickness vs 48 px.

### `blue_taskdialog_expando_button_normal_48px.bmp`
- **Purpose:** Normal-state raster, largest listed size (48 px).
- **Key config/symbols:** BMP render matching 48x53 asset footprint.
- **Dependencies/integration/risks/study:** Must align with hover/pressed 48 px states to avoid flicker.

### `blue_taskdialog_expando_button_normal_48px.svg`
- **Purpose:** Vector normal-state 48 px expando.
- **Key config/symbols:** `id="bitmap:48-32"`, white fill, gray border/glyph.
- **Dependencies/integration/risks/study:** Baseline for 48 px state transitions; verify color only changes across states.

### `blue_taskdialog_expando_button_pressed_19px.bmp`
- **Purpose:** Pressed-state raster, 19 px.
- **Key config/symbols:** BMP with blue-toned ring/glyph shading.
- **Dependencies/integration/risks/study:** Paired pressed SVG; risk of inconsistent pressed feedback if gamma differs.

### `blue_taskdialog_expando_button_pressed_19px.svg`
- **Purpose:** Vector pressed-state 19 px expando.
- **Key config/symbols:** `#2979ff` stroke and chevrons.
- **Dependencies/integration/risks/study:** Pressed visual contract; compare against hover (`#3096fa`) and normal (`#aeaeae`).

### `blue_taskdialog_expando_button_pressed_24px.bmp`
- **Purpose:** Pressed-state raster, 24 px.
- **Key config/symbols:** BMP bitmap state frame.
- **Dependencies/integration/risks/study:** Needs exact shape alignment with normal/hover 24 px to prevent jump.

### `blue_taskdialog_expando_button_pressed_24px.svg`
- **Purpose:** Vector pressed-state 24 px.
- **Key config/symbols:** `id="bitmap:24-32"`, white fill + `#2979ff` border/chevrons.
- **Dependencies/integration/risks/study:** State-specific color swap only; geometry should match normal variant.

### `blue_taskdialog_expando_button_pressed_29px.bmp`
- **Purpose:** Pressed-state raster, 29 px.
- **Key config/symbols:** BMP binary asset.
- **Dependencies/integration/risks/study:** Companion to SVG; watch AA differences at medium sizes.

### `blue_taskdialog_expando_button_pressed_29px.svg`
- **Purpose:** Vector pressed-state 29 px.
- **Key config/symbols:** Blue (`#2979ff`) circular stroke + chevrons.
- **Dependencies/integration/risks/study:** Included in state ladder used by themed controls.

### `blue_taskdialog_expando_button_pressed_33px.bmp`
- **Purpose:** Pressed-state raster, 33 px.
- **Key config/symbols:** BMP with heavy pixel data.
- **Dependencies/integration/risks/study:** Should be regenerated from SVG on edits; avoid hand-editing BMP.

### `blue_taskdialog_expando_button_pressed_33px.svg`
- **Purpose:** Vector pressed-state 33 px.
- **Key config/symbols:** Same geometry as normal/hover with pressed blue stroke.
- **Dependencies/integration/risks/study:** Confirms state-color separation strategy in this theme pack.

### `blue_taskdialog_expando_button_pressed_38px.bmp`
- **Purpose:** Pressed-state raster, 38 px.
- **Key config/symbols:** Bitmap texture.
- **Dependencies/integration/risks/study:** Pair with SVG; verify visual parity on high-DPI scaling.

### `blue_taskdialog_expando_button_pressed_38px.svg`
- **Purpose:** Vector pressed-state 38 px.
- **Key config/symbols:** `#2979ff` ring/chevron, white interior.
- **Dependencies/integration/risks/study:** Integrated by state/size mapping in task dialog theme resources.

### `blue_taskdialog_expando_button_pressed_43px.bmp`
- **Purpose:** Pressed-state raster, 43 px.
- **Key config/symbols:** BMP payload only.
- **Dependencies/integration/risks/study:** Should remain synchronized with `...pressed_43px.svg`.

### `blue_taskdialog_expando_button_pressed_43px.svg`
- **Purpose:** Vector pressed-state 43 px.
- **Key config/symbols:** `id="bitmap:43-32"` with `#2979ff` outline/glyph.
- **Dependencies/integration/risks/study:** Large-button pressed feedback asset.

### `blue_taskdialog_expando_button_pressed_48px.bmp`
- **Purpose:** Pressed-state raster, 48 px.
- **Key config/symbols:** Largest pressed bitmap.
- **Dependencies/integration/risks/study:** Must align exactly with normal/hover 48 to avoid animation jitter.

### `blue_taskdialog_expando_button_pressed_48px.svg`
- **Purpose:** Vector pressed-state 48 px.
- **Key config/symbols:** White circle + `#2979ff` stroke and chevrons.
- **Dependencies/integration/risks/study:** Key source for large pressed control icon.

### `blue_taskdialog_footnote_separator.bmp`
- **Purpose:** Tiny raster separator tile for task dialog footnote area.
- **Key config/symbols:** 1x2 BMP (24-bit), minimal two-tone data.
- **Dependencies/integration/risks/study:** Tiled/stretched in UI; one-pixel mistakes are highly visible.

### `blue_taskdialog_footnote_separator.svg`
- **Purpose:** Vector source for footnote separator tile.
- **Key config/symbols:** `id="bitmap:1-24"`, top gray line `#aeaeae`, lower panel `#f5f5f5`.
- **Dependencies/integration/risks/study:** Same design as `secondary_panel`; potential duplication for intentional aliasing.

### `blue_taskdialog_secondary_panel.bmp`
- **Purpose:** Raster tile for task dialog secondary panel background/separator.
- **Key config/symbols:** 1x2 BMP; appears byte-identical in concept to footnote separator.
- **Dependencies/integration/risks/study:** Duplication may be deliberate for semantic resource keys.

### `blue_taskdialog_secondary_panel.svg`
- **Purpose:** Vector source of secondary panel tile.
- **Key config/symbols:** Same geometry/colors as footnote separator SVG.
- **Dependencies/integration/risks/study:** Semantic duplicate; risk is one gets changed without the other.

### `blue_toolbar_buttons.bmp`
- **Purpose:** Toolbar button state strip bitmap (multiple vertical state frames).
- **Key config/symbols:** 7x144 BMP atlas-like strip.
- **Dependencies/integration/risks/study:** Must coordinate with state slicing logic and `blue_toolbar_buttons.svg`.

### `blue_toolbar_buttons.svg`
- **Purpose:** Vector definition of toolbar button border states.
- **Key config/symbols:** `id="bitmap:7-32"`, rounded rects; normal/hover use `#3096fa`, pressed variants `#2979ff`.
- **Dependencies/integration/risks/study:** Vertical frame packing is implicit; incorrect y positions break state extraction.

### `blue_toolbar_buttons_split.bmp`
- **Purpose:** Split-button left/main segment state strip raster.
- **Key config/symbols:** 6x144 BMP strip.
- **Dependencies/integration/risks/study:** Works with split-button composition; must align with dropdown segment assets.

### `blue_toolbar_buttons_split.svg`
- **Purpose:** Vector state strip for split-button main segment.
- **Key config/symbols:** `id="bitmap:6-32"`, narrow rounded rects with hover/pressed color differentiation.
- **Dependencies/integration/risks/study:** Combined with split-dropdown asset at runtime; width mismatch causes seam artifacts.

### `blue_toolbar_buttons_split_dropdown.bmp`
- **Purpose:** Split-button dropdown-segment state strip raster.
- **Key config/symbols:** 5x144 BMP strip.
- **Dependencies/integration/risks/study:** Must visually match `...split.bmp` for joined control.

### `blue_toolbar_buttons_split_dropdown.svg`
- **Purpose:** Vector state strip for split-button dropdown segment.
- **Key config/symbols:** `id="bitmap:5-32"`, same state colors with narrower width.
- **Dependencies/integration/risks/study:** Depends on consistent corner radii with left segment.

### `blue_toolbar_buttons_split_dropdown_glyph_11px.bmp`
- **Purpose:** Raster glyph strip for split-dropdown arrows at 11 px scale class.
- **Key config/symbols:** 11x72 BMP, multi-state chevrons.
- **Dependencies/integration/risks/study:** Pairs with corresponding SVG; state ordering must match button strip ordering.

### `blue_toolbar_buttons_split_dropdown_glyph_11px.svg`
- **Purpose:** Vector glyph state strip (11 px).
- **Key config/symbols:** `id="bitmap:11-32"`, transform-scaled chevrons; colors `#3096fa`, `#2979ff`, and disabled `#aeaeae`.
- **Dependencies/integration/risks/study:** Heavy use of transforms; subtle edits can misalign per-frame arrows.

### `blue_toolbar_buttons_split_dropdown_glyph_14px.bmp`
- **Purpose:** Raster glyph strip at 14 px class.
- **Key config/symbols:** 14x96 BMP.
- **Dependencies/integration/risks/study:** Same semantic frames as 11 px, larger scale.

### `blue_toolbar_buttons_split_dropdown_glyph_14px.svg`
- **Purpose:** Vector glyph strip (14 px).
- **Key config/symbols:** `id="bitmap:14-32"`, transform matrix widens/scales base chevron geometry.
- **Dependencies/integration/risks/study:** Keep proportional scaling coherent with 11/17/21/28 sets.

### `blue_toolbar_buttons_split_dropdown_glyph_17px.bmp`
- **Purpose:** Raster glyph strip at 17 px class.
- **Key config/symbols:** 17x120 BMP.
- **Dependencies/integration/risks/study:** Similar frame semantics; verify interpolation at non-integer DPI.

### `blue_toolbar_buttons_split_dropdown_glyph_17px.svg`
- **Purpose:** Vector glyph strip (17 px).
- **Key config/symbols:** `id="bitmap:17-32"`, further scaling via `matrix(1.9784...)`.
- **Dependencies/integration/risks/study:** Transform chain complexity is a maintenance risk.

### `blue_toolbar_buttons_split_dropdown_glyph_21px.bmp`
- **Purpose:** Raster glyph strip at 21 px class.
- **Key config/symbols:** 21x144 BMP.
- **Dependencies/integration/risks/study:** Used for larger toolbar metrics.

### `blue_toolbar_buttons_split_dropdown_glyph_21px.svg`
- **Purpose:** Vector glyph strip (21 px).
- **Key config/symbols:** `id="bitmap:21-32"`, `matrix(2.4439...)` scaling.
- **Dependencies/integration/risks/study:** Ensure state frame y offsets still match strip slicing contract.

### `blue_toolbar_buttons_split_dropdown_glyph_28px.bmp`
- **Purpose:** Raster glyph strip at 28 px class.
- **Key config/symbols:** 28x192 BMP.
- **Dependencies/integration/risks/study:** Largest split-dropdown glyph atlas in this set.

### `blue_toolbar_buttons_split_dropdown_glyph_28px.svg`
- **Purpose:** Vector glyph strip (28 px).
- **Key config/symbols:** `id="bitmap:28-32"`, largest transform scale (`matrix(3.2584...)`).
- **Dependencies/integration/risks/study:** Big asset height increases chance of frame index mistakes.

### `blue_toolbar_buttons_split_dropdown_glyph_7px.bmp`
- **Purpose:** Raster glyph strip at 7 px class.
- **Key config/symbols:** 7x48 BMP, compact multi-state arrows.
- **Dependencies/integration/risks/study:** Small-size aliasing risk is highest; compare rendered legibility.

### `blue_toolbar_buttons_split_dropdown_glyph_7px.svg`
- **Purpose:** Vector glyph strip (7 px).
- **Key config/symbols:** `id="bitmap:7-32"`, explicit paths for all state frames; includes gray disabled row.
- **Dependencies/integration/risks/study:** Minimal geometry tolerance; tiny coordinate edits can break shape.

### `blue_toolbar_buttons_split_dropdown_glyph_9px.bmp`
- **Purpose:** Raster glyph strip at 9 px class.
- **Key config/symbols:** 9x40 BMP.
- **Dependencies/integration/risks/study:** Mid-small glyph set between 7 and 11 classes.

### `blue_toolbar_buttons_split_dropdown_glyph_9px.svg`
- **Purpose:** Vector glyph strip (9 px).
- **Key config/symbols:** `id="bitmap:9-32"`, transformed chevrons with state color groups.
- **Dependencies/integration/risks/study:** Frame ordering consistency across all glyph sizes is critical.

### `blue_toolbar_dropdown_button_glyph_11px.bmp`
- **Purpose:** Raster glyph strip for non-split toolbar dropdown button (11 px).
- **Key config/symbols:** 11x72 BMP.
- **Dependencies/integration/risks/study:** Content appears equivalent to split-dropdown glyph 11 px; likely shared visual.

### `blue_toolbar_dropdown_button_glyph_11px.svg`
- **Purpose:** Vector glyph strip (11 px) for regular dropdown button.
- **Key config/symbols:** Same structure/colors/transforms as split-dropdown 11 px.
- **Dependencies/integration/risks/study:** Duplicate source risk; edits should be mirrored if intentional parity is required.

### `blue_toolbar_dropdown_button_glyph_14px.bmp`
- **Purpose:** Raster glyph strip for regular dropdown (14 px).
- **Key config/symbols:** 14x96 BMP.
- **Dependencies/integration/risks/study:** Appears same visual family as split dropdown glyph counterpart.

### `blue_toolbar_dropdown_button_glyph_14px.svg`
- **Purpose:** Vector glyph strip (14 px) for regular dropdown.
- **Key config/symbols:** Mirrors split-dropdown 14 px transform-based construction.
- **Dependencies/integration/risks/study:** Duplication increases maintenance surface.

### `blue_toolbar_dropdown_button_glyph_17px.bmp`
- **Purpose:** Raster glyph strip for regular dropdown (17 px).
- **Key config/symbols:** 17x120 BMP.
- **Dependencies/integration/risks/study:** Should match related button-state strip frame semantics.

### `blue_toolbar_dropdown_button_glyph_17px.svg`
- **Purpose:** Vector glyph strip (17 px) for regular dropdown.
- **Key config/symbols:** Same transform scaffold and color-state encoding as split counterpart.
- **Dependencies/integration/risks/study:** Consider factoring generation if repo tooling exists.

### `blue_toolbar_dropdown_button_glyph_7px.bmp`
- **Purpose:** Raster glyph strip for regular dropdown (7 px).
- **Key config/symbols:** 7x48 BMP tiny arrow atlas.
- **Dependencies/integration/risks/study:** Smallest size; visual QA at 1x DPI essential.

### `blue_toolbar_dropdown_button_glyph_7px.svg`
- **Purpose:** Vector glyph strip (7 px) for regular dropdown.
- **Key config/symbols:** Same explicit multi-row path layout as split-dropdown 7 px.
- **Dependencies/integration/risks/study:** Another likely duplicate asset namespace for semantic lookup.

### `blue_toolbar_dropdown_button_glyph_9px.bmp`
- **Purpose:** Raster glyph strip for regular dropdown (9 px).
- **Key config/symbols:** 9x40 BMP.
- **Dependencies/integration/risks/study:** Should remain synchronized with SVG and with split equivalent if visual parity intended.

### `blue_toolbar_dropdown_button_glyph_9px.svg`
- **Purpose:** Vector glyph strip (9 px) for regular dropdown.
- **Key config/symbols:** Transform-based chevrons; normal/hover/pressed/disabled colors.
- **Dependencies/integration/risks/study:** Validate per-frame y offsets vs runtime state index table.

### `blue_toolbar_separator_horizontal.bmp`
- **Purpose:** Raster horizontal toolbar separator tile.
- **Key config/symbols:** 6x5 BMP containing a centered gray pixel-line marker.
- **Dependencies/integration/risks/study:** Tiny asset likely tiled; off-by-one placement becomes obvious.

### `blue_toolbar_separator_horizontal.svg`
- **Purpose:** Vector horizontal separator.
- **Key config/symbols:** `id="bitmap:6-32"`, single `#aeaeae` rect with rotation transform.
- **Dependencies/integration/risks/study:** Orientation encoded via transform; easier to misread during edits.

### `blue_toolbar_separator_vertical.bmp`
- **Purpose:** Raster vertical toolbar separator tile.
- **Key config/symbols:** 5x6 BMP counterpart to horizontal separator.
- **Dependencies/integration/risks/study:** Must keep stroke tone consistent with horizontal variant.

### `blue_toolbar_separator_vertical.svg`
- **Purpose:** Vector vertical separator.
- **Key config/symbols:** `id="bitmap:5-32"`, centered gray rect (`#aeaeae`).
- **Dependencies/integration/risks/study:** Simple asset; regression risk is mostly accidental recolor/offset.

### `blue_tooltip_ballon.bmp`
- **Purpose:** Raster base tooltip balloon body (note filename uses `ballon` spelling).
- **Key config/symbols:** 9x22, 24-bit BMP; white interior with gray border.
- **Dependencies/integration/risks/study:** Works with stem assets to compose full tooltip shape.

### `blue_tooltip_ballon.svg`
- **Purpose:** Vector tooltip body tile.
- **Key config/symbols:** `id="bitmap:9-24"`, white rectangle, gray `#aeaeae` stroke.
- **Dependencies/integration/risks/study:** Base panel styling should match stem edges exactly.

### `blue_tooltip_ballon_stem_21px.bmp`
- **Purpose:** Raster tooltip stem atlas (21 px class), multiple stem orientations/placements.
- **Key config/symbols:** Large BMP with dense pixel-art edge encoding.
- **Dependencies/integration/risks/study:** High complexity; most fragile asset in this subset for manual edits.

### `blue_tooltip_ballon_stem_21px.svg`
- **Purpose:** Vector tooltip stem atlas (21 px), with multiple triangular stems and mirrored variants.
- **Key config/symbols:** `id="bitmap:21-32"`; many tiny rect/path units in `#aeaeae` + white fills to emulate pixel-perfect border.
- **Dependencies/integration/risks/study:** Frame packing and symmetry are key; any coordinate shift can break one orientation only.

### `blue_tooltip_ballon_stem_26px.bmp`
- **Purpose:** Raster tooltip stem atlas for larger 26 px class.
- **Key config/symbols:** Very large BMP with repeated geometric blocks and mirrored sections.
- **Dependencies/integration/risks/study:** Same role as 21 px but expanded; highest risk of desync with SVG generation.

### `blue_tooltip_ballon_stem_26px.svg`
- **Purpose:** Vector tooltip stem atlas (26 px) with top/bottom/left/right-like stem permutations.
- **Key config/symbols:** `id="bitmap:26-32"`; extensive pixel-cell path list, white fill interiors, gray border pixels.
- **Dependencies/integration/risks/study:** Complex manual structure suggests generation/tooling would reduce errors; validate all stem orientations in runtime tooltip placements.



