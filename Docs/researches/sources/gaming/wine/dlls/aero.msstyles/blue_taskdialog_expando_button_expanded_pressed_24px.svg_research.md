# Research: sources/gaming/wine/dlls/aero.msstyles/blue_taskdialog_expando_button_expanded_pressed_24px.svg

Source group: `group-018454-d5e991a7ed25`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/aero.msstyles/blue_spin_glyph_right_4px.svg`
- **Purpose/role:** Vector source for a tiny right-pointing spin glyph sprite (stacked state variants).
- **Key symbols/config:** `id="bitmap:4-32"`, two dark baseline chevrons plus blue/white/gray variants in grouped paths.
- **Dependencies/integration:** Theme asset consumed by `aero.msstyles` build/runtime; paired with size-specific BMP assets.
- **Risks/study notes:** Tiny coordinate edits can blur edges; preserve color semantics and pixel alignment.

### `sources/gaming/wine/dlls/aero.msstyles/blue_spin_glyph_right_6px.bmp`
- **Purpose/role:** Rasterized 6px right spin glyph sprite for runtime/theme consumption.
- **Key symbols/config:** Binary BMP sprite data (state rows baked into pixels).
- **Dependencies/integration:** Binary counterpart to `blue_spin_glyph_right_6px.svg`.
- **Risks/study notes:** Opaque in diffs and merge-prone; prefer editing SVG then regenerating BMP.

### `sources/gaming/wine/dlls/aero.msstyles/blue_spin_glyph_right_6px.svg`
- **Purpose/role:** Vector master for 6px right spin glyph states.
- **Key symbols/config:** `id="bitmap:6-32"`, scaled transform group, state fills `#3096fa`, `#fff`, `#aeaeae`.
- **Dependencies/integration:** Defines geometry/colors that should match BMP output.
- **Risks/study notes:** Transform matrix adds subtle scaling risk; verify raster snap after edits.

### `sources/gaming/wine/dlls/aero.msstyles/blue_spin_glyph_right_9px.bmp`
- **Purpose/role:** Raster 9px right spin glyph sprite.
- **Key symbols/config:** Embedded multi-state pixel data in BMP.
- **Dependencies/integration:** Output counterpart of `blue_spin_glyph_right_9px.svg`.
- **Risks/study notes:** Hard to review manually; keep SVG/BMP synchronized.

### `sources/gaming/wine/dlls/aero.msstyles/blue_spin_glyph_right_9px.svg`
- **Purpose/role:** Vector source for larger right spin glyph states.
- **Key symbols/config:** `id="bitmap:9-32"`, increased viewBox/height, repeated chevron pairs for state rows.
- **Dependencies/integration:** Used to generate or verify matching BMP sprite.
- **Risks/study notes:** Larger size exposes anti-aliasing inconsistencies if stroke/fill offsets change.

### `sources/gaming/wine/dlls/aero.msstyles/blue_spin_glyph_up_11px.bmp`
- **Purpose/role:** Raster up-pointing spin glyph sprite at 11px.
- **Key symbols/config:** Binary BMP with stacked state variants.
- **Dependencies/integration:** Raster pair of `blue_spin_glyph_up_11px.svg`.
- **Risks/study notes:** Binary-only edits are risky; update via SVG pipeline.

### `sources/gaming/wine/dlls/aero.msstyles/blue_spin_glyph_up_11px.svg`
- **Purpose/role:** Vector source for up spin glyph, multiple states.
- **Key symbols/config:** `id="bitmap:11-32"`, mirrored diagonal path pairs forming up chevrons; blue/white/gray state fills.
- **Dependencies/integration:** Theme glyph atlas component.
- **Risks/study notes:** Orientation is encoded by path order/sign; easy to accidentally flip.

### `sources/gaming/wine/dlls/aero.msstyles/blue_spin_glyph_up_14px.bmp`
- **Purpose/role:** Raster 14px up spin glyph sprite.
- **Key symbols/config:** BMP state atlas pixels.
- **Dependencies/integration:** Counterpart to `blue_spin_glyph_up_14px.svg`.
- **Risks/study notes:** Large binary payload increases churn in VCS.

### `sources/gaming/wine/dlls/aero.msstyles/blue_spin_glyph_up_14px.svg`
- **Purpose/role:** Vector master for 14px up spin glyph states.
- **Key symbols/config:** `id="bitmap:14-32"`, repeated path blocks for normal/highlight/white/disabled tones.
- **Dependencies/integration:** Should visually align with adjacent size variants.
- **Risks/study notes:** Keep proportional spacing consistent with 11/18/21/28px siblings.

### `sources/gaming/wine/dlls/aero.msstyles/blue_spin_glyph_up_18px.bmp`
- **Purpose/role:** Raster 18px up spin glyph state sprite.
- **Key symbols/config:** BMP binary data for multi-row state rendering.
- **Dependencies/integration:** Generated/paired from `blue_spin_glyph_up_18px.svg`.
- **Risks/study notes:** Manual binary modification is impractical.

### `sources/gaming/wine/dlls/aero.msstyles/blue_spin_glyph_up_18px.svg`
- **Purpose/role:** Vector source for 18px up spin glyph.
- **Key symbols/config:** `id="bitmap:18-32"`, larger geometry with same blue/white/gray state convention.
- **Dependencies/integration:** Part of DPI/scale-specific theme asset set.
- **Risks/study notes:** Any color drift breaks cross-state consistency.

### `sources/gaming/wine/dlls/aero.msstyles/blue_spin_glyph_up_21px.bmp`
- **Purpose/role:** Raster 21px up spin glyph state sprite.
- **Key symbols/config:** BMP atlas-style pixel blocks.
- **Dependencies/integration:** Binary counterpart for `blue_spin_glyph_up_21px.svg`.
- **Risks/study notes:** Keep in sync with vector source and neighboring sizes.

### `sources/gaming/wine/dlls/aero.msstyles/blue_spin_glyph_up_21px.svg`
- **Purpose/role:** Vector master for 21px up spin glyph states.
- **Key symbols/config:** `id="bitmap:21-32"`, enlarged up-chevron paths for stacked states.
- **Dependencies/integration:** Selected by theme metrics for specific control sizes.
- **Risks/study notes:** Coordinate precision matters for crisp diagonals.

### `sources/gaming/wine/dlls/aero.msstyles/blue_spin_glyph_up_28px.bmp`
- **Purpose/role:** Raster 28px up spin glyph sprite.
- **Key symbols/config:** High-size BMP state atlas.
- **Dependencies/integration:** Bitmap counterpart to `blue_spin_glyph_up_28px.svg`.
- **Risks/study notes:** Big binary with low readability; test visual output after regeneration.

### `sources/gaming/wine/dlls/aero.msstyles/blue_spin_glyph_up_28px.svg`
- **Purpose/role:** Largest vector up spin glyph state source in this set.
- **Key symbols/config:** `id="bitmap:28-32"`, path pairs for neutral/blue/white/gray states.
- **Dependencies/integration:** Used in high-size/DPI spin controls.
- **Risks/study notes:** Maintain consistent stroke illusion across all up-size variants.

### `sources/gaming/wine/dlls/aero.msstyles/blue_spin_glyph_up_7x20px.bmp`
- **Purpose/role:** Raster compact up glyph sprite (7x20 layout).
- **Key symbols/config:** BMP with tightly packed state rows.
- **Dependencies/integration:** Pair for `blue_spin_glyph_up_7x20px.svg`.
- **Risks/study notes:** Small art is most sensitive to one-pixel misalignment.

### `sources/gaming/wine/dlls/aero.msstyles/blue_spin_glyph_up_7x20px.svg`
- **Purpose/role:** Vector source for 7x20 up glyph states.
- **Key symbols/config:** `id="bitmap:7-32"`, repeated path pairs with blue/white/gray fills.
- **Dependencies/integration:** Used for narrow spin-button variants.
- **Risks/study notes:** Shares `bitmap:7-32` id naming style with other 7px asset; avoid id confusion in tooling.

### `sources/gaming/wine/dlls/aero.msstyles/blue_spin_glyph_up_7x24px.bmp`
- **Purpose/role:** Raster compact up glyph sprite (7x24 layout).
- **Key symbols/config:** BMP binary state atlas.
- **Dependencies/integration:** Binary pair to `blue_spin_glyph_up_7x24px.svg`.
- **Risks/study notes:** Similar to 7x20; easy to mix up during replacement.

### `sources/gaming/wine/dlls/aero.msstyles/blue_spin_glyph_up_7x24px.svg`
- **Purpose/role:** Vector source for 7x24 up glyph states.
- **Key symbols/config:** `id="bitmap:7-32"` again, altered geometry/spacing for taller atlas.
- **Dependencies/integration:** Alternative size variant for same control family.
- **Risks/study notes:** Duplicate id across files can confuse automated asset indexing.

### `sources/gaming/wine/dlls/aero.msstyles/blue_status_background.bmp`
- **Purpose/role:** Tiny raster background tile for status area.
- **Key symbols/config:** 3x4 24-bit BMP-like tile content.
- **Dependencies/integration:** Raster pair with `blue_status_background.svg`.
- **Risks/study notes:** Minimal dimensions make off-by-one border artifacts likely.

### `sources/gaming/wine/dlls/aero.msstyles/blue_status_background.svg`
- **Purpose/role:** Vector definition of status background tile.
- **Key symbols/config:** `id="bitmap:3-24"`, gray top line plus `#f5f5f5` fill rect.
- **Dependencies/integration:** Repeated/tiled in status UI zones.
- **Risks/study notes:** Border/fill order controls separator visibility.

### `sources/gaming/wine/dlls/aero.msstyles/blue_status_pane.bmp`
- **Purpose/role:** Raster status pane strip asset.
- **Key symbols/config:** 3x15 BMP with vertical line motif.
- **Dependencies/integration:** Binary counterpart of `blue_status_pane.svg`.
- **Risks/study notes:** Simple asset but easy to desync shade from other status elements.

### `sources/gaming/wine/dlls/aero.msstyles/blue_status_pane.svg`
- **Purpose/role:** Vector status pane strip.
- **Key symbols/config:** `id="bitmap:3-32"`, central gray rect (`#aeaeae`) on transparent/white field.
- **Dependencies/integration:** Works as separator/edge in status-pane styling.
- **Risks/study notes:** Single-rect asset; x-offset defines perceived centering.

### `sources/gaming/wine/dlls/aero.msstyles/blue_tab_background.bmp`
- **Purpose/role:** Large raster tab background fill (10x600).
- **Key symbols/config:** Mostly uniform white pixel data.
- **Dependencies/integration:** Raster representation of `blue_tab_background.svg`.
- **Risks/study notes:** Huge repeated data; low semantic value, high diff noise.

### `sources/gaming/wine/dlls/aero.msstyles/blue_tab_background.svg`
- **Purpose/role:** Vector base fill for tab backgrounds.
- **Key symbols/config:** `id="bitmap:10-24"`, single white full-size rect.
- **Dependencies/integration:** Background layer behind tab items/panes.
- **Risks/study notes:** Very simple; accidental color change has broad UI impact.

### `sources/gaming/wine/dlls/aero.msstyles/blue_tab_item.bmp`
- **Purpose/role:** Raster tab item sprite with multiple states.
- **Key symbols/config:** 5x95 BMP containing stacked rounded capsule states/borders.
- **Dependencies/integration:** Binary equivalent of complex `blue_tab_item.svg`.
- **Risks/study notes:** Dense state packing is hard to verify in binary form.

### `sources/gaming/wine/dlls/aero.msstyles/blue_tab_item.svg`
- **Purpose/role:** Master vector sprite for tab item visuals across states.
- **Key symbols/config:** `id="bitmap:5-24"`, many small rects/rotated rects for borders/highlights; colors include `#f5f5f5`, `#aeaeae`, `#3096fa`, `#2979ff`.
- **Dependencies/integration:** Core tab skin atlas used for normal/hover/selected/pressed-like states.
- **Risks/study notes:** Highly manual pixel-art-in-SVG; tiny coordinate changes can break corners.

### `sources/gaming/wine/dlls/aero.msstyles/blue_tab_item_left.bmp`
- **Purpose/role:** Raster left-side tab item sprite variant.
- **Key symbols/config:** Binary sprite comparable dimensions to `blue_tab_item.bmp`.
- **Dependencies/integration:** Pair for `blue_tab_item_left.svg`.
- **Risks/study notes:** Likely near-duplicate content; duplication increases maintenance cost.

### `sources/gaming/wine/dlls/aero.msstyles/blue_tab_item_left.svg`
- **Purpose/role:** Vector tab item atlas tuned for left-side orientation/composition order.
- **Key symbols/config:** Same `bitmap:5-24` family, rearranged groups and state blocks.
- **Dependencies/integration:** Used where left-edge tab rendering differs from center/right.
- **Risks/study notes:** Shares many primitives with other tab_item files; drift risk between variants.

### `sources/gaming/wine/dlls/aero.msstyles/blue_tab_item_right.bmp`
- **Purpose/role:** Raster right-side tab item sprite variant.
- **Key symbols/config:** 5x95 BMP binary atlas.
- **Dependencies/integration:** Counterpart to `blue_tab_item_right.svg`.
- **Risks/study notes:** Similarity with left/base assets can hide subtle orientation regressions.

### `sources/gaming/wine/dlls/aero.msstyles/blue_tab_item_right.svg`
- **Purpose/role:** Vector tab item atlas for right-edge usage.
- **Key symbols/config:** Same primitive palette; ordering emphasizes right-side composition.
- **Dependencies/integration:** Complements left/base tab item assets for full tab strip rendering.
- **Risks/study notes:** Minor coordinate differences matter at 1px boundaries.

### `sources/gaming/wine/dlls/aero.msstyles/blue_tab_pane_edge.bmp`
- **Purpose/role:** Raster pane-edge tile (48x48).
- **Key symbols/config:** Rounded-border tile baked into BMP pixels.
- **Dependencies/integration:** Bitmap pair of `blue_tab_pane_edge.svg`.
- **Risks/study notes:** Large repeated binary block is opaque for code review.

### `sources/gaming/wine/dlls/aero.msstyles/blue_tab_pane_edge.svg`
- **Purpose/role:** Vector rounded pane-edge frame.
- **Key symbols/config:** `id="bitmap:48-24"`, outer white rounded rect + inner gray-stroked rounded rect.
- **Dependencies/integration:** Used for tab pane container border treatment.
- **Risks/study notes:** Radius/stroke interplay defines edge softness; keep consistent with tab item borders.

### `sources/gaming/wine/dlls/aero.msstyles/blue_taskdialog_expando_button_expanded_hover_19px.bmp`
- **Purpose/role:** Raster sprite for 19px expanded expando button in hover state.
- **Key symbols/config:** Circular button with hover-blue accents baked in pixels.
- **Dependencies/integration:** Binary pair to corresponding SVG.
- **Risks/study notes:** State-specific raster should stay color-consistent across all sizes.

### `sources/gaming/wine/dlls/aero.msstyles/blue_taskdialog_expando_button_expanded_hover_19px.svg`
- **Purpose/role:** Vector expanded+hover expando icon/button (small).
- **Key symbols/config:** White circle/ellipse, blue stroke `#3096fa`, upward chevron-like pair (expanded).
- **Dependencies/integration:** Task Dialog expando control state asset.
- **Risks/study notes:** Expanded orientation must stay opposite of non-expanded hover set.

### `sources/gaming/wine/dlls/aero.msstyles/blue_taskdialog_expando_button_expanded_hover_24px.bmp`
- **Purpose/role:** Raster 24px expanded-hover expando button.
- **Key symbols/config:** BMP state image with anti-aliased ring/chevron.
- **Dependencies/integration:** Pair with 24px SVG.
- **Risks/study notes:** Keep ring thickness progression smooth relative to 19/29px.

### `sources/gaming/wine/dlls/aero.msstyles/blue_taskdialog_expando_button_expanded_hover_24px.svg`
- **Purpose/role:** Vector 24px expanded-hover expando asset.
- **Key symbols/config:** Blue-stroked white circle, blue upward chevron paths.
- **Dependencies/integration:** Size variant in taskdialog expando set.
- **Risks/study notes:** Path scaling should preserve chevron visual weight.

### `sources/gaming/wine/dlls/aero.msstyles/blue_taskdialog_expando_button_expanded_hover_29px.bmp`
- **Purpose/role:** Raster 29px expanded-hover expando button.
- **Key symbols/config:** BMP with circular border and blue icon.
- **Dependencies/integration:** Rasterized from/to match 29px SVG.
- **Risks/study notes:** Anti-aliasing differences can show across DPI tiers.

### `sources/gaming/wine/dlls/aero.msstyles/blue_taskdialog_expando_button_expanded_hover_29px.svg`
- **Purpose/role:** Vector 29px expanded-hover expando.
- **Key symbols/config:** `circle` + blue chevron, stroke `#3096fa`.
- **Dependencies/integration:** Mid-size state asset for task dialogs.
- **Risks/study notes:** Maintain consistent center alignment when scaling.

### `sources/gaming/wine/dlls/aero.msstyles/blue_taskdialog_expando_button_expanded_hover_33px.bmp`
- **Purpose/role:** Raster 33px expanded-hover expando.
- **Key symbols/config:** BMP circular control sprite.
- **Dependencies/integration:** Pair with 33px SVG source.
- **Risks/study notes:** Size jump can reveal mismatch in stroke-width interpolation.

### `sources/gaming/wine/dlls/aero.msstyles/blue_taskdialog_expando_button_expanded_hover_33px.svg`
- **Purpose/role:** Vector 33px expanded-hover expando.
- **Key symbols/config:** Ellipse/circle, blue stroke and upward chevron paths.
- **Dependencies/integration:** Task dialog theme atlas entry.
- **Risks/study notes:** Ensure same hue and stroke family as other hover sizes.

### `sources/gaming/wine/dlls/aero.msstyles/blue_taskdialog_expando_button_expanded_hover_38px.bmp`
- **Purpose/role:** Raster 38px expanded-hover expando.
- **Key symbols/config:** BMP with thicker ring representation.
- **Dependencies/integration:** Counterpart of 38px SVG.
- **Risks/study notes:** Binary asset is large/noisy; validate by visual diff.

### `sources/gaming/wine/dlls/aero.msstyles/blue_taskdialog_expando_button_expanded_hover_38px.svg`
- **Purpose/role:** Vector 38px expanded-hover expando.
- **Key symbols/config:** `circle` with stroke-width `.52917`, blue chevron.
- **Dependencies/integration:** Larger control size for task dialog scaling.
- **Risks/study notes:** Stroke doubles vs smaller sizes; keep consistent progression.

### `sources/gaming/wine/dlls/aero.msstyles/blue_taskdialog_expando_button_expanded_hover_43px.bmp`
- **Purpose/role:** Raster 43px expanded-hover expando.
- **Key symbols/config:** Large BMP state sprite.
- **Dependencies/integration:** Pair for 43px SVG.
- **Risks/study notes:** Memory/diff cost higher; prefer source-driven generation.

### `sources/gaming/wine/dlls/aero.msstyles/blue_taskdialog_expando_button_expanded_hover_43px.svg`
- **Purpose/role:** Vector 43px expanded-hover expando.
- **Key symbols/config:** Blue ring and upward chevron, white center.
- **Dependencies/integration:** High-size variant in expando asset family.
- **Risks/study notes:** Maintain geometric center to avoid jitter during state transitions.

### `sources/gaming/wine/dlls/aero.msstyles/blue_taskdialog_expando_button_expanded_hover_48px.bmp`
- **Purpose/role:** Raster 48px expanded-hover expando.
- **Key symbols/config:** Largest BMP in this hover-expanded subset.
- **Dependencies/integration:** Should reflect 48px SVG exactly.
- **Risks/study notes:** Largest art most visibly affected by off-tone blues.

### `sources/gaming/wine/dlls/aero.msstyles/blue_taskdialog_expando_button_expanded_hover_48px.svg`
- **Purpose/role:** Vector 48px expanded-hover expando.
- **Key symbols/config:** `circle` radius `6.0857`, stroke `#3096fa`, upward chevron.
- **Dependencies/integration:** Top-end scale asset for task dialog expando.
- **Risks/study notes:** Keep proportional icon-to-ring ratio consistent across sizes.

### `sources/gaming/wine/dlls/aero.msstyles/blue_taskdialog_expando_button_expanded_normal_19px.bmp`
- **Purpose/role:** Raster 19px expanded expando in normal state.
- **Key symbols/config:** Neutral-gray border/icon state.
- **Dependencies/integration:** Pair to `...expanded_normal_19px.svg`.
- **Risks/study notes:** Must differ from hover only by color/state, not geometry.

### `sources/gaming/wine/dlls/aero.msstyles/blue_taskdialog_expando_button_expanded_normal_19px.svg`
- **Purpose/role:** Vector normal-state expanded expando (small).
- **Key symbols/config:** White fill, gray stroke/icon `#aeaeae`, upward chevron.
- **Dependencies/integration:** Default taskdialog expando state asset.
- **Risks/study notes:** Neutral gray should remain distinct from disabled tones elsewhere.

### `sources/gaming/wine/dlls/aero.msstyles/blue_taskdialog_expando_button_expanded_normal_24px.bmp`
- **Purpose/role:** Raster 24px expanded normal expando.
- **Key symbols/config:** BMP neutral-ring/chevron sprite.
- **Dependencies/integration:** Binary pair to 24px normal SVG.
- **Risks/study notes:** Keep anti-aliasing consistent with hover/pressed siblings.

### `sources/gaming/wine/dlls/aero.msstyles/blue_taskdialog_expando_button_expanded_normal_24px.svg`
- **Purpose/role:** Vector 24px expanded normal expando.
- **Key symbols/config:** Gray stroke/icon (`#aeaeae`), white interior.
- **Dependencies/integration:** Normal-state atlas member.
- **Risks/study notes:** Geometry should match hover/pressed exactly for smooth transitions.

### `sources/gaming/wine/dlls/aero.msstyles/blue_taskdialog_expando_button_expanded_normal_29px.bmp`
- **Purpose/role:** Raster 29px expanded normal expando.
- **Key symbols/config:** BMP gray-state ring and chevron.
- **Dependencies/integration:** Pair for 29px SVG.
- **Risks/study notes:** Binary duplication across states increases drift risk.

### `sources/gaming/wine/dlls/aero.msstyles/blue_taskdialog_expando_button_expanded_normal_29px.svg`
- **Purpose/role:** Vector 29px expanded normal expando.
- **Key symbols/config:** Gray-stroked circle and upward gray chevron.
- **Dependencies/integration:** Used when expando expanded but not hovered/pressed.
- **Risks/study notes:** Ensure state mapping in theme points to this neutral palette.

### `sources/gaming/wine/dlls/aero.msstyles/blue_taskdialog_expando_button_expanded_normal_33px.bmp`
- **Purpose/role:** Raster 33px expanded normal expando.
- **Key symbols/config:** BMP neutral variant.
- **Dependencies/integration:** Counterpart of 33px SVG.
- **Risks/study notes:** Large binary makes subtle accidental changes hard to catch.

### `sources/gaming/wine/dlls/aero.msstyles/blue_taskdialog_expando_button_expanded_normal_33px.svg`
- **Purpose/role:** Vector 33px expanded normal expando.
- **Key symbols/config:** Gray stroke/icon, white center, upward chevron.
- **Dependencies/integration:** Mid-large neutral state asset.
- **Risks/study notes:** Keep color token (`#aeaeae`) aligned with theme-wide neutral borders.

### `sources/gaming/wine/dlls/aero.msstyles/blue_taskdialog_expando_button_expanded_normal_38px.bmp`
- **Purpose/role:** Raster 38px expanded normal expando.
- **Key symbols/config:** BMP with thicker neutral ring.
- **Dependencies/integration:** Matches 38px normal SVG.
- **Risks/study notes:** Potential halo differences versus hover/pressed at same size.

### `sources/gaming/wine/dlls/aero.msstyles/blue_taskdialog_expando_button_expanded_normal_38px.svg`
- **Purpose/role:** Vector 38px expanded normal expando.
- **Key symbols/config:** Gray stroke width `.52917`, gray upward chevron.
- **Dependencies/integration:** Larger neutral expanded state.
- **Risks/study notes:** Stroke-width parity with hover/pressed is important for animationless switching.

### `sources/gaming/wine/dlls/aero.msstyles/blue_taskdialog_expando_button_expanded_normal_43px.bmp`
- **Purpose/role:** Raster 43px expanded normal expando.
- **Key symbols/config:** Large neutral BMP sprite.
- **Dependencies/integration:** Pair for 43px normal SVG.
- **Risks/study notes:** Check for consistent ring contrast at large sizes.

### `sources/gaming/wine/dlls/aero.msstyles/blue_taskdialog_expando_button_expanded_normal_43px.svg`
- **Purpose/role:** Vector 43px expanded normal expando.
- **Key symbols/config:** Gray ring/chevron on white circle.
- **Dependencies/integration:** High-size neutral state in task dialog controls.
- **Risks/study notes:** Preserve precise center to avoid directional bias.

### `sources/gaming/wine/dlls/aero.msstyles/blue_taskdialog_expando_button_expanded_normal_48px.bmp`
- **Purpose/role:** Raster 48px expanded normal expando.
- **Key symbols/config:** Largest normal-state BMP sprite.
- **Dependencies/integration:** Counterpart of 48px normal SVG.
- **Risks/study notes:** Biggest binary state; regeneration workflow should be deterministic.

### `sources/gaming/wine/dlls/aero.msstyles/blue_taskdialog_expando_button_expanded_normal_48px.svg`
- **Purpose/role:** Vector 48px expanded normal expando.
- **Key symbols/config:** White circle, gray stroke/icon, upward chevron.
- **Dependencies/integration:** Top-size neutral expanded asset.
- **Risks/study notes:** Keep exact geometry synced with hover/pressed 48px files.

### `sources/gaming/wine/dlls/aero.msstyles/blue_taskdialog_expando_button_expanded_pressed_19px.bmp`
- **Purpose/role:** Raster 19px expanded expando in pressed state.
- **Key symbols/config:** Stronger blue accent state in BMP.
- **Dependencies/integration:** Pair to pressed 19px SVG.
- **Risks/study notes:** Pressed state should differ by color intensity, not icon position.

### `sources/gaming/wine/dlls/aero.msstyles/blue_taskdialog_expando_button_expanded_pressed_19px.svg`
- **Purpose/role:** Vector pressed expanded expando (small).
- **Key symbols/config:** Stroke/icon `#2979ff`, white fill, upward chevron.
- **Dependencies/integration:** Press interaction visual for expanded state.
- **Risks/study notes:** Blue token differs from hover (`#3096fa`); keep intentional hierarchy.

### `sources/gaming/wine/dlls/aero.msstyles/blue_taskdialog_expando_button_expanded_pressed_24px.bmp`
- **Purpose/role:** Raster 24px expanded pressed expando.
- **Key symbols/config:** BMP pressed-state ring/chevron.
- **Dependencies/integration:** Pair for 24px pressed SVG.
- **Risks/study notes:** Avoid accidental substitution with hover assets (very similar geometry).

### `sources/gaming/wine/dlls/aero.msstyles/blue_taskdialog_expando_button_expanded_pressed_24px.svg`
- **Purpose/role:** Vector 24px expanded pressed expando.
- **Key symbols/config:** White circle, `#2979ff` stroke and upward chevron.
- **Dependencies/integration:** Pressed state in taskdialog expanded branch.
- **Risks/study notes:** Color consistency across all pressed sizes is key UX cue.

### `sources/gaming/wine/dlls/aero.msstyles/blue_taskdialog_expando_button_expanded_pressed_29px.bmp`
- **Purpose/role:** Raster 29px expanded pressed expando.
- **Key symbols/config:** BMP pressed palette state.
- **Dependencies/integration:** Counterpart of 29px pressed SVG.
- **Risks/study notes:** State matrix grows combinatorially; naming accuracy is critical.

### `sources/gaming/wine/dlls/aero.msstyles/blue_taskdialog_expando_button_expanded_pressed_29px.svg`
- **Purpose/role:** Vector 29px expanded pressed expando.
- **Key symbols/config:** `#2979ff` ring/icon, upward chevron geometry.
- **Dependencies/integration:** Pressed + expanded + size variant entry.
- **Risks/study notes:** Keep orientation matching expanded family (not collapsed family).

### `sources/gaming/wine/dlls/aero.msstyles/blue_taskdialog_expando_button_expanded_pressed_33px.bmp`
- **Purpose/role:** Raster 33px expanded pressed expando.
- **Key symbols/config:** BMP with pressed color emphasis.
- **Dependencies/integration:** Pair for 33px pressed SVG.
- **Risks/study notes:** Binary drift likely if only one size updated.

### `sources/gaming/wine/dlls/aero.msstyles/blue_taskdialog_expando_button_expanded_pressed_33px.svg`
- **Purpose/role:** Vector 33px expanded pressed expando.
- **Key symbols/config:** White center, `#2979ff` stroke/icon, upward chevron.
- **Dependencies/integration:** Larger pressed-state atlas item.
- **Risks/study notes:** Ensure same stroke scaling pattern as other 33px button states.

### `sources/gaming/wine/dlls/aero.msstyles/blue_taskdialog_expando_button_expanded_pressed_38px.bmp`
- **Purpose/role:** Raster 38px expanded pressed expando.
- **Key symbols/config:** High-detail BMP pressed ring.
- **Dependencies/integration:** Pair to 38px pressed SVG.
- **Risks/study notes:** Large binary size; review by rendered image, not text diff.

### `sources/gaming/wine/dlls/aero.msstyles/blue_taskdialog_expando_button_expanded_pressed_38px.svg`
- **Purpose/role:** Vector 38px expanded pressed expando.
- **Key symbols/config:** Thick `#2979ff` stroke circle, upward chevron.
- **Dependencies/integration:** Pressed state for larger dialog DPI bucket.
- **Risks/study notes:** Maintain ring thickness parity with hover/normal 38px.

### `sources/gaming/wine/dlls/aero.msstyles/blue_taskdialog_expando_button_expanded_pressed_43px.bmp`
- **Purpose/role:** Raster 43px expanded pressed expando.
- **Key symbols/config:** BMP pressed-state sprite.
- **Dependencies/integration:** Counterpart to 43px pressed SVG.
- **Risks/study notes:** High-volume pixel data; regression spotting requires visual tooling.

### `sources/gaming/wine/dlls/aero.msstyles/blue_taskdialog_expando_button_expanded_pressed_43px.svg`
- **Purpose/role:** Vector 43px expanded pressed expando.
- **Key symbols/config:** White fill, `#2979ff` ring/icon, upward chevron.
- **Dependencies/integration:** Large pressed asset in expanded branch.
- **Risks/study notes:** Keep color token stable for accessibility/feedback consistency.

### `sources/gaming/wine/dlls/aero.msstyles/blue_taskdialog_expando_button_expanded_pressed_48px.bmp`
- **Purpose/role:** Raster 48px expanded pressed expando.
- **Key symbols/config:** Largest pressed BMP state.
- **Dependencies/integration:** Pair with 48px pressed SVG.
- **Risks/study notes:** Cross-size consistency (19→48) should be checked as a set.

### `sources/gaming/wine/dlls/aero.msstyles/blue_taskdialog_expando_button_expanded_pressed_48px.svg`
- **Purpose/role:** Vector 48px expanded pressed expando.
- **Key symbols/config:** `#2979ff` stroked circle and upward chevron at max size.
- **Dependencies/integration:** Top-scale pressed expanded icon for task dialog.
- **Risks/study notes:** Preserve geometry exactly with only palette swaps across state variants.

### `sources/gaming/wine/dlls/aero.msstyles/blue_taskdialog_expando_button_hover_19px.bmp`
- **Purpose/role:** Raster 19px non-expanded hover expando button.
- **Key symbols/config:** BMP blue-hover ring with downward chevron orientation.
- **Dependencies/integration:** Pair to hover 19px SVG.
- **Risks/study notes:** Easy confusion with expanded-hover (same colors, opposite chevron).

### `sources/gaming/wine/dlls/aero.msstyles/blue_taskdialog_expando_button_hover_19px.svg`
- **Purpose/role:** Vector non-expanded hover expando (small).
- **Key symbols/config:** Blue stroke `#3096fa`; chevron paths oriented downward (collapsed state).
- **Dependencies/integration:** Task dialog collapsed expando hover state.
- **Risks/study notes:** Orientation direction is the functional state signal; don’t invert accidentally.

### `sources/gaming/wine/dlls/aero.msstyles/blue_taskdialog_expando_button_hover_24px.bmp`
- **Purpose/role:** Raster 24px collapsed hover expando.
- **Key symbols/config:** BMP hover-blue ring/down chevron.
- **Dependencies/integration:** Pair for hover 24px SVG.
- **Risks/study notes:** Similar file names across expanded/non-expanded sets can cause miswiring.

### `sources/gaming/wine/dlls/aero.msstyles/blue_taskdialog_expando_button_hover_24px.svg`
- **Purpose/role:** Vector 24px collapsed hover expando.
- **Key symbols/config:** Blue stroke and downward chevron paths.
- **Dependencies/integration:** Hover state asset for unexpanded task dialog sections.
- **Risks/study notes:** Ensure path direction stays opposite of expanded-hover 24px.

### `sources/gaming/wine/dlls/aero.msstyles/blue_taskdialog_expando_button_hover_29px.bmp`
- **Purpose/role:** Raster 29px collapsed hover expando.
- **Key symbols/config:** BMP with hover-blue palette and down chevron.
- **Dependencies/integration:** Binary pair to 29px hover SVG.
- **Risks/study notes:** Validate this isn’t swapped with expanded-hover during packaging.

### `sources/gaming/wine/dlls/aero.msstyles/blue_taskdialog_expando_button_hover_29px.svg`
- **Purpose/role:** Vector 29px collapsed hover expando.
- **Key symbols/config:** Circle stroke `#3096fa`, downward chevron.
- **Dependencies/integration:** Size-specific collapsed hover state.
- **Risks/study notes:** Keep center and spacing identical to expanded counterparts.

### `sources/gaming/wine/dlls/aero.msstyles/blue_taskdialog_expando_button_hover_33px.bmp`
- **Purpose/role:** Raster 33px collapsed hover expando.
- **Key symbols/config:** BMP ring and downward chevron pixels.
- **Dependencies/integration:** Pair with 33px hover SVG.
- **Risks/study notes:** Large binary diff surface; visual regression testing recommended.

### `sources/gaming/wine/dlls/aero.msstyles/blue_taskdialog_expando_button_hover_33px.svg`
- **Purpose/role:** Vector 33px collapsed hover expando.
- **Key symbols/config:** Blue ring with downward chevron path pair.
- **Dependencies/integration:** Mid-large collapsed hover asset.
- **Risks/study notes:** Color and orientation must align with 19/24/29/38/43 sets.

### `sources/gaming/wine/dlls/aero.msstyles/blue_taskdialog_expando_button_hover_38px.bmp`
- **Purpose/role:** Raster 38px collapsed hover expando.
- **Key symbols/config:** BMP with thicker ring/down-chevron.
- **Dependencies/integration:** Pair to 38px hover SVG.
- **Risks/study notes:** Ensure stroke appearance matches vector thickness after rasterization.

### `sources/gaming/wine/dlls/aero.msstyles/blue_taskdialog_expando_button_hover_38px.svg`
- **Purpose/role:** Vector 38px collapsed hover expando.
- **Key symbols/config:** `#3096fa` stroked circle, downward chevron, larger stroke width.
- **Dependencies/integration:** Large hover state for collapsed expando.
- **Risks/study notes:** Keep ring weight consistent with expanded-hover 38px variant.

### `sources/gaming/wine/dlls/aero.msstyles/blue_taskdialog_expando_button_hover_43px.bmp`
- **Purpose/role:** Raster 43px collapsed hover expando.
- **Key symbols/config:** Large BMP hover sprite with down chevron.
- **Dependencies/integration:** Pair for 43px hover SVG.
- **Risks/study notes:** Potential confusion with pressed/expanded sets due close naming/palette.

### `sources/gaming/wine/dlls/aero.msstyles/blue_taskdialog_expando_button_hover_43px.svg`
- **Purpose/role:** Vector 43px collapsed hover expando.
- **Key symbols/config:** Blue ring, white center, downward chevron paths.
- **Dependencies/integration:** High-size collapsed hover icon in taskdialog theme.
- **Risks/study notes:** Verify state transition coherence with normal/pressed collapsed assets (not shown here).

