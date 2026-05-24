# Research: sources/gaming/wine/dlls/aero.msstyles/blue_explorer_listview_item_selected_not_focus.svg

Source group: `group-018436-b9dd0a38dabd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/aero.msstyles/blue_commandlink_glyph_75px.bmp`
- **Purpose/role:** Raster sprite sheet for blue command-link arrow glyph states in Aero theme.
- **Important symbols/config:** BMP header indicates ~`75x375`, `32bpp` (alpha-capable), consistent with vertically stacked state frames.
- **Dependencies/risks/study notes:** Depends on msstyles asset lookup by size/state; high risk of state-order mismatch against SVG/source and consumers if frame order changes.

### `sources/gaming/wine/dlls/aero.msstyles/blue_commandlink_glyph_75px.svg`
- **Purpose/role:** Vector source for the same command-link sprite strip.
- **Important symbols/config:** `id="bitmap:75-32"`, `width=75`, `height=375`; 5 repeated arrow paths with state colors (`#3096fa`, `#2979ff`, `#aeaeae`).
- **Dependencies/risks/study notes:** Should rasterize to the BMP layout; key study point is frame-to-state mapping (normal/hot/pressed/disabled/defaulted-like variants).

### `sources/gaming/wine/dlls/aero.msstyles/blue_edit_background_1x12px.bmp`
- **Purpose/role:** 1px-wide vertical edit-control background strip (12px variant) for tiling/stretching.
- **Important symbols/config:** `1x12`, `24bpp`; simple color data (white + light gray transition line).
- **Dependencies/risks/study notes:** Used with size-specific edit backgrounds; risk is subtle off-by-one seam when tiled/scaled.

### `sources/gaming/wine/dlls/aero.msstyles/blue_edit_background_1x12px.svg`
- **Purpose/role:** Vector master for 12px edit background strip.
- **Important symbols/config:** `id="bitmap:1-24"`, white base rect + stroked `#f5f5f5` line region.
- **Dependencies/risks/study notes:** Must match paired BMP exactly; tiny coordinate/stroke-width changes can alter antialiasing.

### `sources/gaming/wine/dlls/aero.msstyles/blue_edit_background_1x15px.bmp`
- **Purpose/role:** 15px-height edit background strip asset.
- **Important symbols/config:** `1x15`, `24bpp`; same palette pattern as other edit background strips.
- **Dependencies/risks/study notes:** Variant-specific sizing avoids runtime scaling artifacts; risk is inconsistent center highlight across sizes.

### `sources/gaming/wine/dlls/aero.msstyles/blue_edit_background_1x15px.svg`
- **Purpose/role:** Vector source for 15px strip.
- **Important symbols/config:** White fill plus `#f5f5f5` stroked band around mid-height.
- **Dependencies/risks/study notes:** Keep geometry proportional with other size variants to preserve visual continuity.

### `sources/gaming/wine/dlls/aero.msstyles/blue_edit_background_1x18px.bmp`
- **Purpose/role:** 18px edit background strip raster.
- **Important symbols/config:** `1x18`, `24bpp`; monotone white with subtle gray accent.
- **Dependencies/risks/study notes:** Part of a family of size-specific assets; risk is divergent tone causing “jump” between control heights.

### `sources/gaming/wine/dlls/aero.msstyles/blue_edit_background_1x18px.svg`
- **Purpose/role:** Vector source for 18px edit strip.
- **Important symbols/config:** Base white rect; centered accent region with `#f5f5f5` stroke/fill behavior.
- **Dependencies/risks/study notes:** Verify rasterization parity with BMP to prevent thin-line blur.

### `sources/gaming/wine/dlls/aero.msstyles/blue_edit_background_1x24px.bmp`
- **Purpose/role:** 24px edit background strip raster.
- **Important symbols/config:** `1x24`, `24bpp`; includes a thicker central light-gray band.
- **Dependencies/risks/study notes:** Used for taller edit controls; risk is inconsistent midpoint placement relative to text baseline.

### `sources/gaming/wine/dlls/aero.msstyles/blue_edit_background_1x24px.svg`
- **Purpose/role:** Vector source for 24px strip.
- **Important symbols/config:** White background plus explicit middle `#f5f5f5` rectangle.
- **Dependencies/risks/study notes:** Easier to reason about than stroke-based variants; keep this as reference when harmonizing other heights.

### `sources/gaming/wine/dlls/aero.msstyles/blue_edit_background_1x6px.bmp`
- **Purpose/role:** 6px compact edit background strip raster.
- **Important symbols/config:** `1x6`, `24bpp`; minimal white/gray line treatment.
- **Dependencies/risks/study notes:** Most fragile for antialiasing due to tiny height; tiny edits are visually significant.

### `sources/gaming/wine/dlls/aero.msstyles/blue_edit_background_1x6px.svg`
- **Purpose/role:** Vector source for 6px strip.
- **Important symbols/config:** White base and very thin stroked gray separator.
- **Dependencies/risks/study notes:** Validate final raster at 1:1 pixels; stroke snapping matters.

### `sources/gaming/wine/dlls/aero.msstyles/blue_edit_border_hscroll.bmp`
- **Purpose/role:** Edit border sprite for horizontal-scroll variant.
- **Important symbols/config:** `5x20`, `24bpp`; 4 stacked border boxes (normal/hot/focused/disabled-like colors).
- **Dependencies/risks/study notes:** Consumed by stateful border rendering; risk if frame order differs from msstyles state indices.

### `sources/gaming/wine/dlls/aero.msstyles/blue_edit_border_hscroll.svg`
- **Purpose/role:** Vector master for `hscroll` border sprite.
- **Important symbols/config:** `id="bitmap:5-24"`; white fill + stroke colors `#aeaeae`, `#3096fa`, `#2979ff`, `#aeaeae`.
- **Dependencies/risks/study notes:** Geometry identical to sibling border assets; good candidate for dedup review.

### `sources/gaming/wine/dlls/aero.msstyles/blue_edit_border_hvscroll.bmp`
- **Purpose/role:** Edit border sprite for combined horizontal+vertical scroll context.
- **Important symbols/config:** Binary appears identical layout/content to other `*_scroll` border BMPs.
- **Dependencies/risks/study notes:** Duplicate assets can drift over time; if one updates, all equivalents should be revalidated.

### `sources/gaming/wine/dlls/aero.msstyles/blue_edit_border_hvscroll.svg`
- **Purpose/role:** Vector border sprite for `hvscroll`.
- **Important symbols/config:** Same 4-frame, same dimensions/colors as `hscroll`.
- **Dependencies/risks/study notes:** Intentional duplication likely tied to resource keys, not image differences.

### `sources/gaming/wine/dlls/aero.msstyles/blue_edit_border_noscroll.bmp`
- **Purpose/role:** Edit border sprite for no-scroll edit fields.
- **Important symbols/config:** `5x20` state strip; visually same palette/structure as other border variants.
- **Dependencies/risks/study notes:** Functional distinction is by filename/resource key; visual divergence would be accidental regression.

### `sources/gaming/wine/dlls/aero.msstyles/blue_edit_border_noscroll.svg`
- **Purpose/role:** Vector source for no-scroll border states.
- **Important symbols/config:** Identical rect stack and stroke colors to other border SVGs.
- **Dependencies/risks/study notes:** Keep synchronized with all scroll variants unless design intentionally forks.

### `sources/gaming/wine/dlls/aero.msstyles/blue_edit_border_vscroll.bmp`
- **Purpose/role:** Edit border sprite for vertical-scroll variant.
- **Important symbols/config:** Same `5x20` multi-state border raster pattern.
- **Dependencies/risks/study notes:** State color consistency critical for focus/hover affordance accessibility.

### `sources/gaming/wine/dlls/aero.msstyles/blue_edit_border_vscroll.svg`
- **Purpose/role:** Vector master for vscroll border states.
- **Important symbols/config:** 4 stacked bordered squares, white interior, blue/focus/gray strokes.
- **Dependencies/risks/study notes:** Can be used as canonical readable definition for all four border BMP siblings.

### `sources/gaming/wine/dlls/aero.msstyles/blue_explorer_listview_item_hot.bmp`
- **Purpose/role:** Explorer listview “hot” row overlay tile.
- **Important symbols/config:** `7x7`, `32bpp`; uniform semi-transparent blue fill.
- **Dependencies/risks/study notes:** Alpha level is the behavior-defining parameter; wrong alpha shifts hover contrast dramatically.

### `sources/gaming/wine/dlls/aero.msstyles/blue_explorer_listview_item_hot.svg`
- **Purpose/role:** Vector definition of hot-row overlay.
- **Important symbols/config:** Single rect `fill="#3096fa"` with `fill-opacity=".15686"` (~40/255).
- **Dependencies/risks/study notes:** Used as tiny repeatable tile; check blending against varied backgrounds.

### `sources/gaming/wine/dlls/aero.msstyles/blue_explorer_listview_item_hot_selected.bmp`
- **Purpose/role:** Overlay for item that is both hot and selected.
- **Important symbols/config:** `7x7`, `32bpp`; stronger blue alpha than plain hot/selected.
- **Dependencies/risks/study notes:** Must sit between hover and hard-selection visual intensity.

### `sources/gaming/wine/dlls/aero.msstyles/blue_explorer_listview_item_hot_selected.svg`
- **Purpose/role:** Vector source for hot+selected tile.
- **Important symbols/config:** `fill="#3096fa"` with `fill-opacity=".62745"` (~160/255).
- **Dependencies/risks/study notes:** High opacity can obscure text/alternate row striping if applied too broadly.

### `sources/gaming/wine/dlls/aero.msstyles/blue_explorer_listview_item_selected.bmp`
- **Purpose/role:** Selected-row overlay tile (focused selection state).
- **Important symbols/config:** `7x7`, `32bpp`; medium blue transparency.
- **Dependencies/risks/study notes:** Serves core selection feedback; ensure contrast with hot-selected and not-focus variants.

### `sources/gaming/wine/dlls/aero.msstyles/blue_explorer_listview_item_selected.svg`
- **Purpose/role:** Vector source for selected-row overlay.
- **Important symbols/config:** `fill-opacity=".31373"` (~80/255) on `#3096fa`.
- **Dependencies/risks/study notes:** This opacity is a key tuning value for Aero-like look.

### `sources/gaming/wine/dlls/aero.msstyles/blue_explorer_listview_item_selected_not_focus.bmp`
- **Purpose/role:** Unfocused selection overlay tile.
- **Important symbols/config:** `7x7`, `32bpp`; gray low-alpha fill.
- **Dependencies/risks/study notes:** Prevents selected rows from appearing active when control/window loses focus.

### `sources/gaming/wine/dlls/aero.msstyles/blue_explorer_listview_item_selected_not_focus.svg`
- **Purpose/role:** Vector source for unfocused selected overlay.
- **Important symbols/config:** `fill="#aeaeae"` with `fill-opacity=".15686"`.
- **Dependencies/risks/study notes:** Gray hue aligns with disabled/inactive visual language across theme.

### `sources/gaming/wine/dlls/aero.msstyles/blue_explorer_treeview_glyph_16px.bmp`
- **Purpose/role:** Treeview expand/collapse glyph sprite (16px scale).
- **Important symbols/config:** `16x32`, `32bpp`; two vertically stacked glyph states with anti-aliased alpha edges.
- **Dependencies/risks/study notes:** Must align to pixel grid; tiny shifts blur chevrons.

### `sources/gaming/wine/dlls/aero.msstyles/blue_explorer_treeview_glyph_16px.svg`
- **Purpose/role:** Vector source for 16px normal glyph states.
- **Important symbols/config:** `id="bitmap:16-32"`; four path strokes composing two chevrons; top paths include `fill="#aeaeae"` on one state.
- **Dependencies/risks/study notes:** Vertical stacking implies state multiplexing in one bitmap; state index assumptions are critical.

### `sources/gaming/wine/dlls/aero.msstyles/blue_explorer_treeview_glyph_20px.bmp`
- **Purpose/role:** 20px-scale normal treeview glyph sprite.
- **Important symbols/config:** `20x40`, `32bpp`; same geometry family scaled from 16px asset.
- **Dependencies/risks/study notes:** Cross-size consistency matters more than exact vector math differences.

### `sources/gaming/wine/dlls/aero.msstyles/blue_explorer_treeview_glyph_20px.svg`
- **Purpose/role:** Vector source for 20px normal glyph.
- **Important symbols/config:** `id="bitmap:20-32"`; same 4-path pattern, neutral gray fill on upper-state pair.
- **Dependencies/risks/study notes:** Study proportional scaling between 16/20/24/etc. to detect manual drift.

### `sources/gaming/wine/dlls/aero.msstyles/blue_explorer_treeview_glyph_24px.bmp`
- **Purpose/role:** 24px normal treeview glyph sprite.
- **Important symbols/config:** `24x48`, `32bpp`, anti-aliased strokes.
- **Dependencies/risks/study notes:** Larger sizes expose asymmetry defects that are hidden at 16px.

### `sources/gaming/wine/dlls/aero.msstyles/blue_explorer_treeview_glyph_24px.svg`
- **Purpose/role:** Vector source for 24px normal glyph.
- **Important symbols/config:** `id="bitmap:24-32"`; two state glyphs, gray on one pair.
- **Dependencies/risks/study notes:** Keep line thickness progression consistent with other scales.

### `sources/gaming/wine/dlls/aero.msstyles/blue_explorer_treeview_glyph_32px.bmp`
- **Purpose/role:** 32px normal treeview glyph sprite.
- **Important symbols/config:** `32x64`, `32bpp`; larger anti-aliased chevrons.
- **Dependencies/risks/study notes:** Resource size impacts memory more than tiny assets; still minor overall.

### `sources/gaming/wine/dlls/aero.msstyles/blue_explorer_treeview_glyph_32px.svg`
- **Purpose/role:** Vector source for 32px normal glyph.
- **Important symbols/config:** `id="bitmap:32-32"`; same structural 4 paths, gray fill on upper pair.
- **Dependencies/risks/study notes:** Good baseline for checking hot variant deltas (color-only expected).

### `sources/gaming/wine/dlls/aero.msstyles/blue_explorer_treeview_glyph_40px.bmp`
- **Purpose/role:** 40px normal treeview glyph sprite.
- **Important symbols/config:** `40x80`, `32bpp`; two stacked states.
- **Dependencies/risks/study notes:** Large raster should remain crisp when directly sampled (no extra scaling).

### `sources/gaming/wine/dlls/aero.msstyles/blue_explorer_treeview_glyph_40px.svg`
- **Purpose/role:** Vector source for 40px normal glyph.
- **Important symbols/config:** `id="bitmap:40-32"`; 4-path chevron composition with gray-filled pair.
- **Dependencies/risks/study notes:** Confirms design language is geometric, not icon-font based.

### `sources/gaming/wine/dlls/aero.msstyles/blue_explorer_treeview_glyph_48px.bmp`
- **Purpose/role:** 48px normal treeview glyph sprite.
- **Important symbols/config:** `48x96`, `32bpp`; alpha-heavy anti-aliased edges.
- **Dependencies/risks/study notes:** Higher resolution reduces stair-stepping; verify parity with SVG rasterizer output.

### `sources/gaming/wine/dlls/aero.msstyles/blue_explorer_treeview_glyph_48px.svg`
- **Purpose/role:** Vector source for 48px normal glyph.
- **Important symbols/config:** `id="bitmap:48-32"` with grouped paths; neutral gray on one state.
- **Dependencies/risks/study notes:** Grouping style differs slightly from some siblings but geometry intent matches.

### `sources/gaming/wine/dlls/aero.msstyles/blue_explorer_treeview_glyph_64px.bmp`
- **Purpose/role:** 64px normal treeview glyph sprite.
- **Important symbols/config:** `64x128`, `32bpp`; largest normal-scale variant in this set.
- **Dependencies/risks/study notes:** Most sensitive to proportional inconsistencies; ideal reference for inspecting shape symmetry.

### `sources/gaming/wine/dlls/aero.msstyles/blue_explorer_treeview_glyph_64px.svg`
- **Purpose/role:** Vector source for 64px normal glyph.
- **Important symbols/config:** `id="bitmap:64-32"`; same two-state stacked chevrons, gray fill on upper-state pair.
- **Dependencies/risks/study notes:** Verify all size variants are mathematically scaled, not manually redrawn.

### `sources/gaming/wine/dlls/aero.msstyles/blue_explorer_treeview_hot_glyph_16px.bmp`
- **Purpose/role:** 16px “hot” (hover/active) treeview glyph sprite.
- **Important symbols/config:** `16x32`, `32bpp`; colorized counterpart of normal glyph.
- **Dependencies/risks/study notes:** Should differ from normal mostly by color treatment, not shape.

### `sources/gaming/wine/dlls/aero.msstyles/blue_explorer_treeview_hot_glyph_16px.svg`
- **Purpose/role:** Vector source for 16px hot glyph.
- **Important symbols/config:** Same path geometry as normal file, wrapped in `fill="#3096fa"` group.
- **Dependencies/risks/study notes:** Direct geometry reuse reduces risk; color token consistency is the key check.

### `sources/gaming/wine/dlls/aero.msstyles/blue_explorer_treeview_hot_glyph_20px.bmp`
- **Purpose/role:** 20px hot treeview glyph sprite.
- **Important symbols/config:** `20x40`, `32bpp`; anti-aliased blue glyph states.
- **Dependencies/risks/study notes:** Must track normal 20px shapes to avoid state “jump” on hover.

### `sources/gaming/wine/dlls/aero.msstyles/blue_explorer_treeview_hot_glyph_20px.svg`
- **Purpose/role:** Vector source for 20px hot glyph.
- **Important symbols/config:** Same 4-path pattern as normal 20px, but all paths blue.
- **Dependencies/risks/study notes:** Study alongside normal to ensure only stylistic delta is color.

### `sources/gaming/wine/dlls/aero.msstyles/blue_explorer_treeview_hot_glyph_24px.bmp`
- **Purpose/role:** 24px hot treeview glyph sprite.
- **Important symbols/config:** `24x48`, `32bpp`; state-stacked blue glyphs.
- **Dependencies/risks/study notes:** Hover responsiveness depends on clean asset swapping at identical bounds.

### `sources/gaming/wine/dlls/aero.msstyles/blue_explorer_treeview_hot_glyph_24px.svg`
- **Purpose/role:** Vector source for 24px hot glyph.
- **Important symbols/config:** Same coordinates as normal 24px file, all paths `#3096fa`.
- **Dependencies/risks/study notes:** Keep synchronized with normal glyph after any geometry change.

### `sources/gaming/wine/dlls/aero.msstyles/blue_explorer_treeview_hot_glyph_32px.bmp`
- **Purpose/role:** 32px hot treeview glyph sprite.
- **Important symbols/config:** `32x64`, `32bpp`; larger blue chevrons with alpha antialiasing.
- **Dependencies/risks/study notes:** Large-size hover assets make color mismatch more noticeable.

### `sources/gaming/wine/dlls/aero.msstyles/blue_explorer_treeview_hot_glyph_32px.svg`
- **Purpose/role:** Vector source for 32px hot glyph.
- **Important symbols/config:** Geometry clone of normal 32px with blue fill group.
- **Dependencies/risks/study notes:** This pair is a good regression test for geometry parity tooling.

### `sources/gaming/wine/dlls/aero.msstyles/blue_explorer_treeview_hot_glyph_40px.bmp`
- **Purpose/role:** 40px hot treeview glyph sprite.
- **Important symbols/config:** `40x80`, `32bpp`; blue two-state stacked icon.
- **Dependencies/risks/study notes:** Must remain pixel-aligned with normal 40px bitmap to avoid jitter on state change.

### `sources/gaming/wine/dlls/aero.msstyles/blue_explorer_treeview_hot_glyph_40px.svg`
- **Purpose/role:** Vector source for 40px hot glyph.
- **Important symbols/config:** Same path coordinates as normal 40px, blue group fill.
- **Dependencies/risks/study notes:** No 48/64 hot SVGs in this work item; check elsewhere in repo for full hot-size coverage.

