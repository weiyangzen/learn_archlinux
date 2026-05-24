# Research: sources/desktop/qtbase/src/widgets/doc/images/paintsystem-stylepainter.png

Source group: `group-014767-b5e8fc540d89`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/src/widgets/doc/images/modelview-combobox.png`
- **Purpose:** Raster doc image for model/view + combobox behavior (inferred from filename).
- **Key data:** PNG bitmap; IHDR indicates ~`120x26`.
- **Dependencies / integration:** Consumed as static image by Qt Widgets documentation build/output.
- **Risks:** Binary-only asset; no theme adaptation, no searchable text, harder diff/review.
- **Study notes:** Find where it is referenced in docs (`rg "modelview-combobox"`).

### FILE: `sources/desktop/qtbase/src/widgets/doc/images/modelview-header.png`
- **Purpose:** Raster diagram/screenshot for model/view header concepts.
- **Key data:** PNG bitmap; IHDR ~`370x140`.
- **Dependencies / integration:** Static doc image in Widgets docs.
- **Risks:** Same raster drawbacks; potential drift vs code/API changes.
- **Study notes:** Check surrounding qdoc text for what “header” concept it explains.

### FILE: `sources/desktop/qtbase/src/widgets/doc/images/modelview-models.png`
- **Purpose:** Raster version of model types diagram (list/table/tree).
- **Key data:** PNG bitmap; IHDR ~`618x332`.
- **Dependencies / integration:** Likely fallback/rendered asset alongside SVG equivalent.
- **Risks:** Duplicate-source risk if both PNG and SVG are edited independently.
- **Study notes:** Compare with `modelview-models.svg` to identify source-of-truth policy.

### FILE: `sources/desktop/qtbase/src/widgets/doc/images/modelview-models.svg`
- **Purpose:** Vector diagram of List/Table/Tree model structures.
- **Important symbols/config:** CSS classes: `.line-style`, `.text-style`, `.italic-style`, `.bold-style`, `.item-style`; theme selectors for `.dark`, `[data-theme="dark"]`, `[data-theme="light"]`; explicit labels like `row = n`, `column = n`, `Root item`.
- **Dependencies / integration:** Inline/theme-aware doc rendering; paired with PNG raster asset.
- **Risks:** Uses Arial hardcoded; manual coordinates are fragile; duplicated theme rules.
- **Study notes:** Candidate canonical source for the corresponding PNG export.

### FILE: `sources/desktop/qtbase/src/widgets/doc/images/modelview-overview.png`
- **Purpose:** Raster overview diagram for model/view/delegate architecture.
- **Key data:** PNG bitmap; IHDR ~`146x257`.
- **Dependencies / integration:** Static docs image.
- **Risks:** Not accessible/searchable; can become inconsistent with SVG counterpart.
- **Study notes:** Validate against `modelview-overview.svg` before edits.

### FILE: `sources/desktop/qtbase/src/widgets/doc/images/modelview-overview.svg`
- **Purpose:** Vector model-view-delegate interaction diagram.
- **Important symbols/config:** Classes for line/fill/text plus semantic classes `.view-style`, `.delegate-style`, `.model-style`; theme selectors for dark/light; labeled arrows “Rendering”, “Editing”.
- **Dependencies / integration:** Theme-aware SVG in docs; PNG companion exists.
- **Risks:** Repeated CSS blocks; manual geometry edits are error-prone.
- **Study notes:** If visual updates are needed, edit SVG first and regenerate PNG.

### FILE: `sources/desktop/qtbase/src/widgets/doc/images/modelview-roles.png`
- **Purpose:** Raster image for model/view “roles” explanation.
- **Key data:** PNG bitmap; IHDR ~`379x265`.
- **Dependencies / integration:** Static docs illustration.
- **Risks:** No text extraction; hard to maintain semantic accuracy over time.
- **Study notes:** Locate qdoc section discussing roles and confirm current role naming.

### FILE: `sources/desktop/qtbase/src/widgets/doc/images/modelview-tablemodel.png`
- **Purpose:** Raster table-model structure diagram.
- **Key data:** PNG bitmap; IHDR ~`150x303`.
- **Dependencies / integration:** Static docs image; SVG twin exists.
- **Risks:** PNG/SVG divergence risk.
- **Study notes:** Cross-check with `modelview-tablemodel.svg`.

### FILE: `sources/desktop/qtbase/src/widgets/doc/images/modelview-tablemodel.svg`
- **Purpose:** Vector table model diagram.
- **Important symbols/config:** `.line-style/.text-style/.italic-style/.bold-style`; dark/light theme selectors; row/column labels and dashed continuation boxes.
- **Dependencies / integration:** Theme-aware docs rendering; PNG fallback/companion.
- **Risks:** Hardcoded Arial; duplicated styling logic across files.
- **Study notes:** Could extract shared SVG style conventions for consistency.

### FILE: `sources/desktop/qtbase/src/widgets/doc/images/modelview-treemodel.png`
- **Purpose:** Raster tree-model structure diagram.
- **Key data:** PNG bitmap; IHDR ~`150x332`.
- **Dependencies / integration:** Static docs image with SVG counterpart.
- **Risks:** Raster maintenance burden; possible stale diagram.
- **Study notes:** Compare against `modelview-treemodel.svg`.

### FILE: `sources/desktop/qtbase/src/widgets/doc/images/modelview-treemodel.svg`
- **Purpose:** Vector tree model hierarchy diagram.
- **Important symbols/config:** Same style class pattern; dark/light selectors; labels for root and row indices; dashed continuation branches.
- **Dependencies / integration:** Theme-aware docs asset, paired with PNG.
- **Risks:** Coordinate-heavy manual edits; possible mismatch with table/list diagram conventions.
- **Study notes:** Keep branch semantics aligned with model index docs text.

### FILE: `sources/desktop/qtbase/src/widgets/doc/images/modelview.png`
- **Purpose:** General model/view concept raster image (likely icon/overview tile).
- **Key data:** PNG bitmap; IHDR ~`150x150`.
- **Dependencies / integration:** Static docs graphic.
- **Risks:** Binary-only; unclear provenance (no editable vector in this item list).
- **Study notes:** Check whether an original source (SVG/XCF) exists elsewhere.

### FILE: `sources/desktop/qtbase/src/widgets/doc/images/msgbox1.png`
- **Purpose:** Message-box screenshot (example state 1).
- **Key data:** PNG with EXIF/XMP “Screenshot”; metadata shows `520x392` (IHDR appears half-scale, suggesting HiDPI capture).
- **Dependencies / integration:** Documentation example screenshot.
- **Risks:** UI screenshots age quickly with style/theme/platform changes.
- **Study notes:** Verify which platform/style this screenshot targets.

### FILE: `sources/desktop/qtbase/src/widgets/doc/images/msgbox2.png`
- **Purpose:** Message-box screenshot (example state 2).
- **Key data:** EXIF/XMP `520x624`; screenshot metadata present.
- **Dependencies / integration:** Docs screenshot sequence.
- **Risks:** Same visual drift risk; DPI/scaling inconsistencies across assets.
- **Study notes:** Confirm intended ordering/flow among `msgbox1..4`.

### FILE: `sources/desktop/qtbase/src/widgets/doc/images/msgbox3.png`
- **Purpose:** Message-box screenshot (example state 3, likely wide layout).
- **Key data:** EXIF/XMP `1006x256`; screenshot metadata present.
- **Dependencies / integration:** Docs example asset.
- **Risks:** Potential platform-specific rendering assumptions baked into docs.
- **Study notes:** Check if this corresponds to a specific button arrangement example.

### FILE: `sources/desktop/qtbase/src/widgets/doc/images/msgbox4.png`
- **Purpose:** Message-box screenshot (example state 4).
- **Key data:** EXIF/XMP `1006x500`; screenshot metadata present.
- **Dependencies / integration:** Docs screenshot set.
- **Risks:** Sequence consistency and style/version drift.
- **Study notes:** Ensure captions in qdoc still match visual content.

### FILE: `sources/desktop/qtbase/src/widgets/doc/images/painting-examples.png`
- **Purpose:** Raster image for painting examples section.
- **Key data:** PNG bitmap; IHDR ~`150x150`.
- **Dependencies / integration:** Static docs illustration.
- **Risks:** No editable vector source visible here; difficult incremental update.
- **Study notes:** Locate source generation path if redraws are needed.

### FILE: `sources/desktop/qtbase/src/widgets/doc/images/paintsystem-icon.png`
- **Purpose:** Small icon for paint system docs/topic.
- **Key data:** PNG bitmap; IHDR ~`103x104`.
- **Dependencies / integration:** Likely used as compact emblem in docs pages.
- **Risks:** Small raster icon can blur on high DPI if not scaled carefully.
- **Study notes:** Check if multiple resolution variants are expected.

### FILE: `sources/desktop/qtbase/src/widgets/doc/images/paintsystem-stylepainter.png`
- **Purpose:** Raster image for style painter example.
- **Key data:** PNG bitmap; IHDR ~`494x66`.
- **Dependencies / integration:** Documentation visual aid.
- **Risks:** Aspect ratio is banner-like; susceptible to clipping if layout assumptions change.
- **Study notes:** Verify rendering in generated HTML/PDF outputs.

### FILE: `sources/desktop/qtbase/src/widgets/doc/images/pangesture.png`
- **Purpose:** Raster image for pan-gesture docs.
- **Key data:** PNG bitmap; IHDR ~`150x150`; Inkscape metadata present.
- **Dependencies / integration:** Static gesture illustration in docs.
- **Risks:** If gesture APIs/examples changed, image meaning may drift.
- **Study notes:** Confirm alignment with current gesture terminology and code samples.

