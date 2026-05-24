# Research: sources/gaming/wine/dlls/aero.msstyles/blue_combobox_dropdownbutton_right_glyph_14px.svg

Source group: `group-018434-a3a647926b02`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/aero.msstyles/blue_combobox_dropdownbutton_right_glyph_14px.bmp`
- **Purpose:** Raster asset for a 14px-wide right-side combobox dropdown glyph in the blue Aero theme.
- **Important symbols/config:** BMP binary (`BM`), appears 32bpp with alpha-style data and palette/header fields (`BGRs` block present).
- **Dependencies:** Loaded by Wine theme/style resource handling for `aero.msstyles`.
- **Integration role:** Runtime bitmap counterpart to the SVG variant for this exact size.
- **Risks:** SVG/BMP drift (shape or color), unclear alpha premultiplication behavior across render paths.
- **Study notes:** Compare pixel output against the 14px SVG for exact state-row alignment and antialiasing.

### `sources/gaming/wine/dlls/aero.msstyles/blue_combobox_dropdownbutton_right_glyph_14px.svg`
- **Purpose:** Vector source for the 14px combobox right dropdown glyph across multiple visual states.
- **Important symbols/config:** `id="bitmap:14-32"`, `width="14" height="40"`, stacked chevron paths; state colors include `#3096fa`, `#fff`, `#aeaeae`.
- **Dependencies:** SVG tooling/rasterization pipeline; Wine msstyles asset packaging.
- **Integration role:** Canonical editable source used to generate/validate BMP.
- **Risks:** State order is implicit by vertical stacking; easy to break by reordering path groups.
- **Study notes:** Map each stacked row to UI states (normal/hot/pressed/disabled) before edits.

### `sources/gaming/wine/dlls/aero.msstyles/blue_combobox_dropdownbutton_right_glyph_17px.bmp`
- **Purpose:** 17px-size raster glyph for combobox dropdown button (right side).
- **Important symbols/config:** BMP binary, likely 32bpp; larger geometry than 14px variant.
- **Dependencies:** Wine theming resource loader.
- **Integration role:** Size-specific bitmap fallback/runtime asset.
- **Risks:** Inconsistent stroke thickness versus adjacent sizes.
- **Study notes:** Diff visual weight against 14/21/27px series to maintain scaling consistency.

### `sources/gaming/wine/dlls/aero.msstyles/blue_combobox_dropdownbutton_right_glyph_17px.svg`
- **Purpose:** Vector master for 17px combobox dropdown right glyph states.
- **Important symbols/config:** `id="bitmap:17-32"`, `width="17" height="52"`, transformed/scaled chevrons and 3 color rows.
- **Dependencies:** Same msstyles SVG->BMP workflow.
- **Integration role:** Editable source aligned to 17px density bucket.
- **Risks:** Non-integer transforms can introduce raster fuzz.
- **Study notes:** Validate snapped edges after export at exact target DPI.

### `sources/gaming/wine/dlls/aero.msstyles/blue_combobox_dropdownbutton_right_glyph_21px.bmp`
- **Purpose:** 21px raster dropdown glyph (right-aligned combobox button).
- **Important symbols/config:** BMP with expanded canvas/state stack.
- **Dependencies:** Wine theme bitmap consumption.
- **Integration role:** Runtime asset for larger control scale.
- **Risks:** Per-size manual divergence from intended vector geometry.
- **Study notes:** Verify same state count/order as sibling sizes.

### `sources/gaming/wine/dlls/aero.msstyles/blue_combobox_dropdownbutton_right_glyph_21px.svg`
- **Purpose:** 21px SVG source for the same combobox dropdown glyph.
- **Important symbols/config:** `id="bitmap:21-32"`, `width="21" height="60"`, repeated paired paths, colors `#3096fa/#fff/#aeaeae`.
- **Dependencies:** Resource pipeline and msstyles mapping.
- **Integration role:** Source of truth for 21px rendering.
- **Risks:** Transform scale (`matrix(2.9999...)`) can cause subtle aliasing differences.
- **Study notes:** Keep shape proportions consistent with 27px variant.

### `sources/gaming/wine/dlls/aero.msstyles/blue_combobox_dropdownbutton_right_glyph_27px.bmp`
- **Purpose:** 27px raster variant of combobox right dropdown glyph.
- **Important symbols/config:** Large BMP payload due to bigger dimensions/state rows.
- **Dependencies:** Wine style resource loader.
- **Integration role:** High-size UI scale asset.
- **Risks:** File is harder to inspect/review manually than SVG.
- **Study notes:** Prefer editing SVG then regenerating BMP to avoid binary-only drift.

### `sources/gaming/wine/dlls/aero.msstyles/blue_combobox_dropdownbutton_right_glyph_27px.svg`
- **Purpose:** 27px vector source for dropdown glyph states.
- **Important symbols/config:** `id="bitmap:27-32"`, `width="27" height="80"`, outer grouped paths and scaled state rows.
- **Dependencies:** SVG renderer/exporter.
- **Integration role:** Master geometry for largest listed combobox glyph size.
- **Risks:** Nested grouping/transform hierarchy increases edit error risk.
- **Study notes:** Flatten mental model: top group defines outline, lower group defines per-state fills.

### `sources/gaming/wine/dlls/aero.msstyles/blue_combobox_dropdownbutton_right_glyph_9px.bmp`
- **Purpose:** Small (9px) raster dropdown glyph for compact combobox layouts.
- **Important symbols/config:** BMP, likely 32bpp; minimal pixel budget.
- **Dependencies:** Wine theming at small scale.
- **Integration role:** Prevents poor downscaling from larger assets.
- **Risks:** Most sensitive to blur and one-pixel misalignment.
- **Study notes:** Pixel-level comparison is mandatory for this size.

### `sources/gaming/wine/dlls/aero.msstyles/blue_combobox_dropdownbutton_right_glyph_9px.svg`
- **Purpose:** 9px SVG source for tiny combobox dropdown glyph states.
- **Important symbols/config:** `id="bitmap:9-32"`, `width="9" height="20"`, compact chevron paths, same blue/white/gray state color convention.
- **Dependencies:** Rasterization/export tooling.
- **Integration role:** Source for smallest state sprite.
- **Risks:** Fractional path coordinates in tiny canvases can degrade crispness.
- **Study notes:** Ensure output matches intended 1px strokes after export.

### `sources/gaming/wine/dlls/aero.msstyles/blue_combobox_readonly.bmp`
- **Purpose:** Raster sprite for read-only combobox styling in blue Aero.
- **Important symbols/config:** BMP appears **24bpp** (header indicates `0x18`), includes long vertical state strip.
- **Dependencies:** Wine control theme painter.
- **Integration role:** Used for read-only combobox background/border state visuals.
- **Risks:** 24bpp (no alpha channel) may limit blending expectations.
- **Study notes:** Confirm whether opaque background is intentional for read-only mode.

### `sources/gaming/wine/dlls/aero.msstyles/blue_combobox_readonly.svg`
- **Purpose:** Vector source for read-only combobox state rectangles.
- **Important symbols/config:** `id="bitmap:7-24"`, `width="7" height="84"`, base fill `#f5f5f5`, four rounded-rect strokes (`#aeaeae`, `#3096fa`, `#2979ff`, `#aeaeae`).
- **Dependencies:** msstyles state mapping + raster export.
- **Integration role:** Defines border color changes across read-only states.
- **Risks:** State-to-color mapping ambiguity without explicit labels.
- **Study notes:** Document which y-segment corresponds to each UX state.

### `sources/gaming/wine/dlls/aero.msstyles/blue_commandlink.bmp`
- **Purpose:** Raster sprite for command-link control background/border in blue theme.
- **Important symbols/config:** BMP binary, very tall strip; likely multiple vertically stacked states.
- **Dependencies:** Wine command-link theming path.
- **Integration role:** Runtime texture for control chrome across interaction states.
- **Risks:** Large binary difficult to diff; easy accidental corruption.
- **Study notes:** Treat paired SVG as authoritative for edits.

### `sources/gaming/wine/dlls/aero.msstyles/blue_commandlink.svg`
- **Purpose:** Vector definition of command-link bordered state slices.
- **Important symbols/config:** `id="bitmap:11-32"`, `width="11" height="294"`, rounded `rect` strokes at distinct Y ranges; colors `#3096fa`, `#2979ff`.
- **Dependencies:** SVG export + msstyles state indexing.
- **Integration role:** Encodes state-strip geometry for command-link control.
- **Risks:** Missing explicit labels for each rectangle/state.
- **Study notes:** Build a state index table from rectangle Y offsets.

### `sources/gaming/wine/dlls/aero.msstyles/blue_commandlink_glyph_30px.bmp`
- **Purpose:** 30px raster command-link arrow glyph strip.
- **Important symbols/config:** BMP 32bpp-style payload with multi-state vertical layout.
- **Dependencies:** Wine glyph lookup for command links.
- **Integration role:** Runtime icon for command-link arrow in one size bucket.
- **Risks:** Per-size icon inconsistency if edited independently.
- **Study notes:** Keep geometry synced with 37/45/52 variants.

### `sources/gaming/wine/dlls/aero.msstyles/blue_commandlink_glyph_30px.svg`
- **Purpose:** Vector command-link arrow glyph, 30px size, multiple states.
- **Important symbols/config:** `id="bitmap:30-32"`, `width="30" height="150"`, five arrow `path`s; fills include `#3096fa`, `#2979ff`, `#aeaeae`.
- **Dependencies:** Export pipeline and state mapping.
- **Integration role:** Source for 30px icon state strip.
- **Risks:** Arrow path repeated manually; copy/paste errors can desync one state.
- **Study notes:** Consider scripted generation for repeated state paths.

### `sources/gaming/wine/dlls/aero.msstyles/blue_commandlink_glyph_37px.bmp`
- **Purpose:** 37px raster command-link glyph strip.
- **Important symbols/config:** Large BMP with stacked state arrows.
- **Dependencies:** Same theming consumer path.
- **Integration role:** Mid-large scale glyph asset.
- **Risks:** Binary-only edits are not reviewable.
- **Study notes:** Validate against 37px SVG output checksum/pixel diff.

### `sources/gaming/wine/dlls/aero.msstyles/blue_commandlink_glyph_37px.svg`
- **Purpose:** 37px vector arrow glyph strip for command links.
- **Important symbols/config:** `id="bitmap:37-32"`, `width="37" height="185"`, global transform `matrix(1.25...)`, five state arrows.
- **Dependencies:** SVG transform handling in exporter.
- **Integration role:** Scaled variant between 30 and 45px families.
- **Risks:** Transform + path coordinates can create export variance across tools.
- **Study notes:** Prefer testing with the exact exporter used in this repo/toolchain.

### `sources/gaming/wine/dlls/aero.msstyles/blue_commandlink_glyph_45px.bmp`
- **Purpose:** 45px raster command-link glyph state strip.
- **Important symbols/config:** Very large 32bpp BMP payload.
- **Dependencies:** Wine msstyles asset loading.
- **Integration role:** Larger DPI/scale command-link arrow resource.
- **Risks:** Accidental file bloat/regression if regenerated with different BMP encoder settings.
- **Study notes:** Track encoder determinism if CI verifies binary outputs.

### `sources/gaming/wine/dlls/aero.msstyles/blue_commandlink_glyph_45px.svg`
- **Purpose:** 45px vector command-link arrow states.
- **Important symbols/config:** `id="bitmap:45-32"`, `width="45" height="225"`, five large arrow paths; state colors include active blue, pressed blue, disabled gray.
- **Dependencies:** Vector export and msstyles part/state mapping.
- **Integration role:** High-scale canonical source.
- **Risks:** Order of paths encodes state sequence implicitly.
- **Study notes:** Add external documentation mapping path order to control states.

### `sources/gaming/wine/dlls/aero.msstyles/blue_commandlink_glyph_52px.bmp`
- **Purpose:** 52px raster command-link glyph strip (largest in this set).
- **Important symbols/config:** BMP with maximum dimensions among provided glyph BMPs.
- **Dependencies:** Wine theme renderer for large-scale UI.
- **Integration role:** Final size tier for command-link arrow icon states.
- **Risks:** High chance of subtle anti-alias mismatch versus sibling sizes.
- **Study notes:** Compare stem/arrowhead proportions against 45px/37px.

### `sources/gaming/wine/dlls/aero.msstyles/blue_commandlink_glyph_52px.svg`
- **Purpose:** Vector source for 52px command-link arrow state strip.
- **Important symbols/config:** `id="bitmap:52-32"`, `width="52" height="260"`, transformed group `matrix(1.73...)`, five state arrows (`#3096fa`, `#2979ff`, `#aeaeae`).
- **Dependencies:** Transform-aware rasterization.
- **Integration role:** Largest canonical vector asset for this glyph family.
- **Risks:** Non-uniform visual weight if transform differs from lower sizes’ scaling strategy.
- **Study notes:** Normalize stroke/shape perception across all command-link glyph size buckets before UI-wide updates.

