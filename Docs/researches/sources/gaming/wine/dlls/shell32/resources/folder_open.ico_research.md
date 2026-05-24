# Research: sources/gaming/wine/dlls/shell32/resources/folder_open.ico

Source group: `group-019448-5356acc9d1d8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/shell32/resources/eject.ico`
- **Purpose:** Compiled Windows `.ico` asset for the Shell32 “eject” icon used at runtime.
- **Important symbols/configuration:** Multi-image icon container with classic icon directory entries for several sizes/bit depths (notably `48x48`, `32x32`, `16x16`, and a PNG-compressed high-res image block).
- **Dependencies:** Standard ICO/BMP/PNG decoding support in Windows/Wine icon loaders.
- **Integration role:** Direct resource payload consumed by Shell32 dialogs/views/menus when requesting the eject icon.
- **Risks:** Binary-only diffs are hard to review; easy to introduce malformed entries or mismatched alpha masks when regenerating.
- **Study notes:** Treat this as generated output; compare against `eject.svg` as the editable source of shape/style intent.

### FILE: `sources/gaming/wine/dlls/shell32/resources/eject.svg`
- **Purpose:** Editable vector master for the eject icon family.
- **Important symbols/configuration:**  
  - Gradient definitions in `<defs>` (`linearGradient4061`, `linearGradient2684`, `linearGradient967`, etc.).  
  - Multiple size targets marked by rect IDs: `icon:256-32`, `icon:48-32`, `icon:32-32`.  
  - Embedded bitmap variants via `<image xlink:href="data:image/png;base64,...">` for indexed/legacy looks (`icon:48-8`, `icon:48-4`, `icon:32-8`, `icon:16-4`, etc.).
- **Dependencies:** SVG 1.1 rendering; `xlink:href` internal references; no external image files.
- **Integration role:** Authoring/reference source for producing `.ico` variants and preserving style consistency across sizes.
- **Risks:** ID-heavy gradient graph can break if IDs are renamed; embedded PNG payloads can drift from vector geometry; metadata suggests mixed-era edits.
- **Study notes:** If modernizing, keep size marker IDs and gradient IDs stable to avoid breaking existing export scripts/manual workflows.

### FILE: `sources/gaming/wine/dlls/shell32/resources/favorites.ico`
- **Purpose:** Compiled `.ico` asset for the Shell32 “favorites” emblem.
- **Important symbols/configuration:** Contains multiple icon images across typical shell sizes/bit depths, including high-color and indexed variants plus PNG-compressed data.
- **Dependencies:** ICO parser and alpha-capable blitter in shell image list pipeline.
- **Integration role:** Runtime icon selected by resource ID/theme logic when favorites/bookmark visuals are requested.
- **Risks:** Palette/alpha mismatch across subimages can cause inconsistent rendering between old and new UI code paths.
- **Study notes:** Keep this synchronized with `favorites.svg`; use image-compare checks per size after regeneration.

### FILE: `sources/gaming/wine/dlls/shell32/resources/favorites.svg`
- **Purpose:** Vector master for favorites icon set (heart-style emblem with shadow/highlight layers).
- **Important symbols/configuration:**  
  - Reused gradient systems (`linearGradient6621`, `linearGradient1697`, `radialGradient3107`, `linearGradient910`).  
  - Size anchors: `icon:256-32`, `icon:48-32`, `icon:32-32`.  
  - Embedded PNGs for low-bit and indexed icon forms (`icon:48-8`, `icon:48-4`, `icon:32-8`, `icon:16-8`, etc.).  
  - Metadata includes creator/license provenance.
- **Dependencies:** SVG renderer + internal base64 image decode; intra-document gradient references.
- **Integration role:** Primary editable design source; supports both scalable path rendering and legacy palette representations.
- **Risks:** Complex duplicated gradient IDs and scaled copies increase maintenance error risk; mixed vector+embedded-bitmap can diverge visually.
- **Study notes:** When editing, validate all three exported size families and both truecolor/indexed representations.

### FILE: `sources/gaming/wine/dlls/shell32/resources/folder.ico`
- **Purpose:** Compiled folder icon resource for Shell32.
- **Important symbols/configuration:** Multi-resolution ICO with `16/32/48` style entries and mixed 32-bit + indexed formats; includes PNG chunk(s) for larger images.
- **Dependencies:** Standard shell icon extraction path and ICO decoder.
- **Integration role:** Core filesystem visual in shell lists/tree/toolbars where folder closed-state icon is needed.
- **Risks:** High usage surface means any corruption is immediately visible; inconsistent per-size artwork causes UI jitter between views.
- **Study notes:** This is a high-impact asset; regression-test all shell zoom levels and classic/legacy display modes after changes.

### FILE: `sources/gaming/wine/dlls/shell32/resources/folder.svg`
- **Purpose:** Vector authoring source for closed folder icon set.
- **Important symbols/configuration:**  
  - Extensive `<defs>` with gradients (`linearGradient6715`, `radialGradient238`, `linearGradient9772`, etc.).  
  - Inkscape metadata/namedview present.  
  - Structured groups for icon sizes, including transformed groups for 48/32 render targets and embedded PNG slots (`icon:16-*`, `icon:32-*`, `icon:48-*`).  
  - Size marker rects (`icon:256-32`, `icon:48-32`, `icon:32-32`).
- **Dependencies:** SVG 1.1 + Inkscape-compatible gradient/id semantics; no external file references due to data URIs.
- **Integration role:** Canonical visual source for regenerated folder `.ico` output and style alignment across color depths.
- **Risks:** Very dense gradient/ref graph; accidental cleanup of “unused-looking” defs may break referenced variants.
- **Study notes:** Preserve ID stability and group structure; run export + pixel diff against existing `.ico` before landing edits.

### FILE: `sources/gaming/wine/dlls/shell32/resources/folder_open.ico`
- **Purpose:** Compiled open-folder icon resource variant for Shell32.
- **Important symbols/configuration:** Same ICO pattern as `folder.ico` (multi-size, multi-bit-depth, PNG-inclusive), but with open-state artwork.
- **Dependencies:** Same shell icon decode/render stack as other `.ico` resources.
- **Integration role:** Used when folder/open-container state is visually represented (tree expansion, navigation state, etc.).
- **Risks:** If not kept visually paired with `folder.ico`, state transitions look inconsistent; binary edits are opaque.
- **Study notes:** Track together with closed-folder icon updates and verify closed/open pair coherence across all embedded sizes.

