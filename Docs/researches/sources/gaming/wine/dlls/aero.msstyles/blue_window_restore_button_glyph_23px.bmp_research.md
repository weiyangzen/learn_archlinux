# Research: sources/gaming/wine/dlls/aero.msstyles/blue_window_restore_button_glyph_23px.bmp

Source group: `group-018466-f49176dba579`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/aero.msstyles/blue_window_min_button_glyph_23px.bmp`
- **Purpose:** Raster strip for the blue theme minimize-button glyph at 23px scale.
- **Important symbols/config:** BMP header indicates 32bpp data and dimensions consistent with `23x184` (8 stacked frames).
- **Dependencies:** Consumed by Wine theme/resource loading (Aero msstyles assets); paired semantically with the `23px.svg`.
- **Integration role:** Provides fallback/compiled bitmap form of minimize glyph states.
- **Risks:** BMP/SVG drift; frame-order mismatches can map wrong visual state.
- **Study notes:** Repeated color-byte blocks suggest repeated state rows with mostly sparse/transparent background.

### `sources/gaming/wine/dlls/aero.msstyles/blue_window_min_button_glyph_23px.svg`
- **Purpose:** Vector source for 23px minimize glyph strip.
- **Important symbols/config:** `id="bitmap:23-32"`, `width="23" height="184"`, mirrored `rect` lines (`scale(-1,1)`), palette `#aeaeae`, `#3096fa`, `#2979ff`.
- **Dependencies:** SVG-to-BMP generation pipeline (explicit or manual), msstyles bitmap ID conventions.
- **Integration role:** Canonical editable shape for minimize states at this size.
- **Risks:** Tiny stroke/position edits can shift pixel alignment after rasterization.
- **Study notes:** Layout clearly encodes multiple vertical states rather than one standalone icon.

### `sources/gaming/wine/dlls/aero.msstyles/blue_window_min_button_glyph_26px.bmp`
- **Purpose:** Raster minimize-glyph strip at 26px scale.
- **Important symbols/config:** 32bpp BMP; dimensions align with `26x208` (8-frame vertical atlas).
- **Dependencies:** Theme loader and state-index mapping logic.
- **Integration role:** Runtime-ready bitmap counterpart of `26px.svg`.
- **Risks:** If frame count/order differs from other sizes, state parity breaks across DPI buckets.
- **Study notes:** Byte pattern resembles sparse glyph strokes plus large transparent regions.

### `sources/gaming/wine/dlls/aero.msstyles/blue_window_min_button_glyph_26px.svg`
- **Purpose:** Vector master for 26px minimize glyph states.
- **Important symbols/config:** `id="bitmap:26-32"`, 8 horizontal stroke rows grouped via transform matrix; same 3-state color family repeated.
- **Dependencies:** Consistent resource naming/ID scheme across sizes.
- **Integration role:** Scaled variant keeping same semantic states as smaller/larger glyph atlases.
- **Risks:** Transform matrix changes can introduce non-integer raster positions.
- **Study notes:** More explicit 8-row definition than 23px variant (all rows in one main group).

### `sources/gaming/wine/dlls/aero.msstyles/blue_window_min_button_glyph_32px.bmp`
- **Purpose:** Raster minimize-glyph strip at 32px.
- **Important symbols/config:** 32bpp BMP; dimensions consistent with `32x256` (8 stacked frames).
- **Dependencies:** Same msstyles state indexing used by caption buttons.
- **Integration role:** Medium-size DPI bucket asset.
- **Risks:** Off-by-one frame slicing visually affects hover/pressed mapping.
- **Study notes:** Structure mirrors other sizes, indicating strict multi-size asset parity.

### `sources/gaming/wine/dlls/aero.msstyles/blue_window_min_button_glyph_32px.svg`
- **Purpose:** Vector definition of 32px minimize strip.
- **Important symbols/config:** `id="bitmap:32-32"`, nested groups with slight stroke-width differences, repeated gray/blue rows.
- **Dependencies:** Rasterizer behavior for thin horizontal lines.
- **Integration role:** Editable source preserving state consistency at 32px.
- **Risks:** Mixed stroke widths (`.96695`, `.92196`) can rasterize inconsistently across toolchains.
- **Study notes:** Two state clusters likely correspond to two window-context sets (e.g., active/inactive families).

### `sources/gaming/wine/dlls/aero.msstyles/blue_window_min_button_glyph_39px.bmp`
- **Purpose:** Raster minimize strip at 39px.
- **Important symbols/config:** 32bpp BMP; dimensions consistent with `39x312` (8 frames).
- **Dependencies:** Button-state atlas slicing in theme draw path.
- **Integration role:** Higher-scale DPI asset for minimize glyph.
- **Risks:** Large-size assets magnify any subpixel misalignment introduced upstream.
- **Study notes:** Data repetition pattern matches other minimize glyph BMPs.

### `sources/gaming/wine/dlls/aero.msstyles/blue_window_min_button_glyph_39px.svg`
- **Purpose:** Vector source for 39px minimize strip.
- **Important symbols/config:** `id="bitmap:39-32"`, strong X-scale matrix (`2.4546`) and eight line rects, same 3 core colors.
- **Dependencies:** Accurate matrix handling during export.
- **Integration role:** Produces wide glyph proportions while preserving state palette.
- **Risks:** Aggressive horizontal scaling can blur if rasterization grid-fit is not controlled.
- **Study notes:** Simplified single-group construction versus smaller variants.

### `sources/gaming/wine/dlls/aero.msstyles/blue_window_min_button_glyph_52px.bmp`
- **Purpose:** Raster minimize strip at 52px.
- **Important symbols/config:** 32bpp BMP; dimensions consistent with `52x416` (8 frames).
- **Dependencies:** High-DPI theme rendering paths.
- **Integration role:** Largest provided minimize glyph bitmap tier.
- **Risks:** Biggest file among this set; easiest place for manual-sync mistakes.
- **Study notes:** Repeated bands and sparse data indicate atlas-style layout retained at high size.

### `sources/gaming/wine/dlls/aero.msstyles/blue_window_min_button_glyph_52px.svg`
- **Purpose:** Vector definition for 52px minimize strip.
- **Important symbols/config:** `id="bitmap:52-32"`, outer gray line plus transformed grouped rows, palette unchanged.
- **Dependencies:** Consistent frame ordering with all smaller sizes.
- **Integration role:** Source-of-truth for high-size minimize states.
- **Risks:** Non-uniform stroke widths in grouped rows can produce subtle visual mismatch across states.
- **Study notes:** Geometry scales up while keeping the same 8-state cadence.

### `sources/gaming/wine/dlls/aero.msstyles/blue_window_min_caption.bmp`
- **Purpose:** Raster background/capsule element used by “min” caption-button family.
- **Important symbols/config:** BMP appears 32bpp; dimensions align with SVG (`13x58`).
- **Dependencies:** Theme engine compositing with glyph overlays.
- **Integration role:** Provides rounded button body for at least two vertical states.
- **Risks:** Very subtle edge-tone bytes can be lost by accidental re-encoding/compression changes.
- **Study notes:** Mostly uniform fill with limited decorative edge/detail pixels.

### `sources/gaming/wine/dlls/aero.msstyles/blue_window_min_caption.svg`
- **Purpose:** Vector capsule background for min caption button states.
- **Important symbols/config:** `id="bitmap:13-32"`, two rounded `path` blocks; stroke colors `#909090` and `#aeaeae`, white fill.
- **Dependencies:** Paired with glyph strips to form complete caption button visuals.
- **Integration role:** Encodes two vertical variants (likely different window/button states).
- **Risks:** If paired glyph/frame offsets differ, glyph may appear off-center.
- **Study notes:** Clear two-state vertical stack, unlike 8-state glyph atlases.

### `sources/gaming/wine/dlls/aero.msstyles/blue_window_restore_button_background.bmp`
- **Purpose:** Raster background strip for restore button states.
- **Important symbols/config:** BMP is `24bpp` (not 32bpp like most neighbors), dimensions align with SVG (`5x136`).
- **Dependencies:** State-strip indexing and color-stroke interpretation in renderer.
- **Integration role:** Background-only layer for restore button, likely combined with glyph strip.
- **Risks:** 24bpp/no-alpha behavior may differ from adjacent assets; easy source of compositing inconsistency.
- **Study notes:** Data shows repeated rounded-rect bands matching eight vertical state slots.

### `sources/gaming/wine/dlls/aero.msstyles/blue_window_restore_button_background.svg`
- **Purpose:** Vector state-strip for restore button background.
- **Important symbols/config:** `id="bitmap:5-24"`, white base rect plus 8 rounded stroke-only rects; colors cycle gray/light-blue/blue.
- **Dependencies:** SVG metadata block present but non-functional for rendering.
- **Integration role:** Defines the restore button’s per-state border treatment.
- **Risks:** Stroke-only design can look thinner/thicker depending on rasterizer snapping.
- **Study notes:** Clean 8-state sequence that mirrors minimize glyph palette semantics.

### `sources/gaming/wine/dlls/aero.msstyles/blue_window_restore_button_glyph_13px.bmp`
- **Purpose:** Raster restore glyph strip at 13px.
- **Important symbols/config:** 32bpp BMP; dimensions fit `13x104` (8 frames).
- **Dependencies:** Background strip and state mapping for final button composition.
- **Integration role:** Icon-layer atlas for small restore buttons.
- **Risks:** Very small glyph geometry is sensitive to single-pixel export differences.
- **Study notes:** Byte patterns reflect overlapping square outlines (restore icon motif) in repeated states.

### `sources/gaming/wine/dlls/aero.msstyles/blue_window_restore_button_glyph_13px.svg`
- **Purpose:** Vector source for 13px restore glyph states.
- **Important symbols/config:** `id="bitmap:13-32"`, many tiny rects with mirrored top/left strokes, two repeated 4-state groups.
- **Dependencies:** Precise pixel-grid alignment for crisp 1px strokes.
- **Integration role:** Encodes restore icon outlines per state and per context set.
- **Risks:** Complex micro-rect composition is brittle to automatic SVG optimization.
- **Study notes:** Structure strongly implies 8 vertical states split into two duplicated families.

### `sources/gaming/wine/dlls/aero.msstyles/blue_window_restore_button_glyph_19px.bmp`
- **Purpose:** Raster restore glyph strip at 19px.
- **Important symbols/config:** 32bpp BMP; dimensions align with `19x152` (8-state atlas).
- **Dependencies:** Same state slicing used by background and other size tiers.
- **Integration role:** Medium-small restore icon layer.
- **Risks:** Any mismatch vs `19px.svg` frame heights causes state misrender.
- **Study notes:** Similar repeated sparse strokes as 13px, scaled up.

### `sources/gaming/wine/dlls/aero.msstyles/blue_window_restore_button_glyph_19px.svg`
- **Purpose:** Vector restore glyph strip at 19px.
- **Important symbols/config:** `id="bitmap:19-32"`, rect-based overlapping-window motif, translation block for second state family.
- **Dependencies:** Coordinate consistency between first and translated second half.
- **Integration role:** Editable master for 19px restore icon states.
- **Risks:** Duplicated geometry sections increase chance of one-half-only edits.
- **Study notes:** Explicit `translate(... 20.109)` shows deliberate two-cluster state packing.

### `sources/gaming/wine/dlls/aero.msstyles/blue_window_restore_button_glyph_23px.bmp`
- **Purpose:** Raster restore glyph strip at 23px.
- **Important symbols/config:** 32bpp BMP; dimensions appear consistent with `23x184` (8-frame pattern used across this asset family).
- **Dependencies:** Same msstyles draw pipeline as other restore glyph sizes.
- **Integration role:** Higher-size restore icon layer; likely paired with an unlisted `23px.svg` source.
- **Risks:** No paired SVG in this work item, so traceability/editability is reduced here.
- **Study notes:** Data layout mirrors other restore glyph BMPs (state atlas with repeated stroke blocks).

