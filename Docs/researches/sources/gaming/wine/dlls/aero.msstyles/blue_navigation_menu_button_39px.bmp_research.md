# Research: sources/gaming/wine/dlls/aero.msstyles/blue_navigation_menu_button_39px.bmp

Source group: `group-018447-db969bc9f10d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/aero.msstyles/blue_navigation_menu_button_39px.bmp`
- **Purpose:** Raster sprite sheet for a blue Aero navigation-menu button glyph at 39px width; likely runtime-consumed fallback/target asset.
- **Important config/symbols:** BMP header indicates 32-bit pixel data (`1 x 32 bpp` style family), with embedded `BGRs` color profile marker; filename encodes size variant (`39px`).
- **Dependencies:** Paired with `blue_navigation_menu_button_39px.svg` as source/editable form.
- **Integration role:** Theme resource under `aero.msstyles` used by Wine UI theming pipeline for state-based button rendering.
- **Risks/study notes:** Binary is hard to diff/review; accidental byte-level edits can corrupt sprite alignment or alpha.

### `sources/gaming/wine/dlls/aero.msstyles/blue_navigation_menu_button_39px.svg`
- **Purpose:** Vector master for the 39px navigation menu button sprite.
- **Important config/symbols:** `id="bitmap:39-32"`, `width="39" height="324"` (stacked states), transforms (`matrix(2.9999...)`), and 3 key state colors: `#3096fa`, `#2979ff`, `#aeaeae`.
- **Dependencies:** Converted/exported to the matching BMP variant.
- **Integration role:** Maintains scalable/editable geometry for chevron-like navigation indicator states.
- **Risks/study notes:** Heavy transform use makes manual edits error-prone; subpixel transform changes can alter raster output unexpectedly.

### `sources/gaming/wine/dlls/aero.msstyles/blue_navigation_menu_button_52px.bmp`
- **Purpose:** 52px raster sprite counterpart of the blue navigation menu button.
- **Important config/symbols:** BMP binary resource with 32-bit style layout and encoded size variant (`52px`).
- **Dependencies:** Mirrors geometry/colors from `blue_navigation_menu_button_52px.svg`.
- **Integration role:** Runtime theme asset for larger DPI/size class.
- **Risks/study notes:** Keep parity with SVG and 39px variant to avoid inconsistent visual states.

### `sources/gaming/wine/dlls/aero.msstyles/blue_navigation_menu_button_52px.svg`
- **Purpose:** Vector source for 52px navigation menu button sprite states.
- **Important config/symbols:** `id="bitmap:52-32"`, `width="52" height="432"`, transformed geometry and same 3-state palette (`#3096fa/#2979ff/#aeaeae`).
- **Dependencies:** Produces/aligns with `blue_navigation_menu_button_52px.bmp`.
- **Integration role:** Larger-size theme glyph for the same control family as 39px.
- **Risks/study notes:** Dimension/state stack must stay synchronized with consumers expecting fixed frame order.

### `sources/gaming/wine/dlls/aero.msstyles/blue_radiobutton_13px.bmp`
- **Purpose:** Raster sprite sheet for 13px blue Aero radio button states.
- **Important config/symbols:** 32-bit BMP binary; filename encodes control size (`13px`).
- **Dependencies:** Paired with `blue_radiobutton_13px.svg`.
- **Integration role:** Theme-time/runtime radio button visuals (unselected/selected and color-state variants).
- **Risks/study notes:** Bitmap contains many stacked states; difficult to verify state index mapping without SVG/reference screenshots.

### `sources/gaming/wine/dlls/aero.msstyles/blue_radiobutton_13px.svg`
- **Purpose:** Vector source for 13px radio button state strip.
- **Important config/symbols:** `id="bitmap:13-32"`, `width="13" height="104"` (8 stacked outer rings), ring strokes in `#aeaeae/#3096fa/#2979ff`, inner-dot paths for lower states.
- **Dependencies:** Source for corresponding BMP.
- **Integration role:** Defines stateful radio-button appearance for smallest variant.
- **Risks/study notes:** State ordering appears positional; changing order/spacing breaks lookup by index.

### `sources/gaming/wine/dlls/aero.msstyles/blue_radiobutton_16px.bmp`
- **Purpose:** 16px raster radio button sprite sheet.
- **Important config/symbols:** Binary BMP with likely 8-state vertical strip matching SVG.
- **Dependencies:** Linked to `blue_radiobutton_16px.svg`.
- **Integration role:** Mid-small size radio button for themed controls.
- **Risks/study notes:** Keep anti-aliasing and alpha consistent with neighboring sizes (13/19px) for smooth scaling transitions.

### `sources/gaming/wine/dlls/aero.msstyles/blue_radiobutton_16px.svg`
- **Purpose:** Vector definition of 16px radio button states.
- **Important config/symbols:** `id="bitmap:16-32"`, `width="16" height="128"`, outer `circle` stack and filled inner-dot paths; blue/gray stroke/fill palette reused.
- **Dependencies:** Feeds BMP export.
- **Integration role:** Canonical editable geometry for this size class.
- **Risks/study notes:** Mixed 5px vs 4.5px inner-dot radii in states suggests intentional visual tuning; avoid “normalizing” without visual regression checks.

### `sources/gaming/wine/dlls/aero.msstyles/blue_radiobutton_19px.bmp`
- **Purpose:** 19px raster radio button sprite resource.
- **Important config/symbols:** 32-bit BMP; larger binary due to more pixels and anti-aliased edges.
- **Dependencies:** Derived from or maintained alongside `blue_radiobutton_19px.svg`.
- **Integration role:** Theme asset for another DPI/size step.
- **Risks/study notes:** This size appears less axis-aligned in SVG counterpart; raster edits can drift from vector intent quickly.

### `sources/gaming/wine/dlls/aero.msstyles/blue_radiobutton_19px.svg`
- **Purpose:** Vector source for 19px radio button strip with state variants.
- **Important config/symbols:** `id="bitmap:19-32"`, `width="19" height="152"`, non-uniform transforms (`matrix(1.2106...1.189...)`), ellipse-based rings and transformed inner dots.
- **Dependencies:** Maps to BMP output and theme state indexing.
- **Integration role:** Preserves visual proportions at non-integer scale steps.
- **Risks/study notes:** Non-uniform scaling and fractional geometry are fragile; easy to introduce blur/jaggies when re-exporting.

### `sources/gaming/wine/dlls/aero.msstyles/blue_radiobutton_22px.bmp`
- **Purpose:** 22px raster radio button state strip.
- **Important config/symbols:** BMP binary with 32-bit RGBA-like layout.
- **Dependencies:** Companion to `blue_radiobutton_22px.svg`.
- **Integration role:** Larger control size for themed dialogs/UI.
- **Risks/study notes:** Must preserve exact frame count/ordering for msstyles lookup.

### `sources/gaming/wine/dlls/aero.msstyles/blue_radiobutton_22px.svg`
- **Purpose:** Vector radio button states at 22px.
- **Important config/symbols:** `id="bitmap:22-32"`, `width="22" height="176"`, outer circles plus inner selected dots; last three selected colors grouped via `translate(0 -16)`.
- **Dependencies:** Export path to BMP.
- **Integration role:** Size-specific master maintaining consistent Aero blue semantics.
- **Risks/study notes:** Group translation for dot states is easy to misread; maintain absolute visual row alignment, not just local coordinates.

### `sources/gaming/wine/dlls/aero.msstyles/blue_radiobutton_25px.bmp`
- **Purpose:** 25px raster radio button sprite sheet.
- **Important config/symbols:** High-density BMP binary containing all interaction/selection states.
- **Dependencies:** Mirrors `blue_radiobutton_25px.svg`.
- **Integration role:** Large radio button rendering in themed Windows controls.
- **Risks/study notes:** Large binary churn for tiny visual edits; prefer SVG-first edits plus controlled export.

### `sources/gaming/wine/dlls/aero.msstyles/blue_radiobutton_25px.svg`
- **Purpose:** Editable 25px vector state strip.
- **Important config/symbols:** `id="bitmap:25-32"`, `width="25" height="200"`, `ellipse` rings (`rx/ry=11.5`) and 7.5-radius inner selected dots; palette remains gray/light-blue/dark-blue.
- **Dependencies:** Conversion target is the BMP pair.
- **Integration role:** Primary design source for this size tier.
- **Risks/study notes:** Fractional centers/radii (`12.5`) are deliberate for pixel-centering; snapping to integers can degrade symmetry.

### `sources/gaming/wine/dlls/aero.msstyles/blue_radiobutton_28px.bmp`
- **Purpose:** 28px raster sprite strip for radio button states.
- **Important config/symbols:** BMP binary resource; likely final large-size variant in this set.
- **Dependencies:** Paired with `blue_radiobutton_28px.svg`.
- **Integration role:** Supports largest standard size in this Aero blue radio-button family.
- **Risks/study notes:** Ensure same semantic state order as smaller sizes so style engine mappings stay consistent across DPI.

### `sources/gaming/wine/dlls/aero.msstyles/blue_radiobutton_28px.svg`
- **Purpose:** Vector source for 28px radio button state sprite.
- **Important config/symbols:** `id="bitmap:28-32"`, `width="28" height="224"`, outer `r=13` circles; inner selected states in transformed group (`matrix(1.0667 ... 20.5)`), filled blue/gray variants.
- **Dependencies:** Produces corresponding BMP.
- **Integration role:** Largest editable state master in this work item.
- **Risks/study notes:** Transform-applied inner-dot geometry differs from base circles; verify optical centering after any edits/export changes.

