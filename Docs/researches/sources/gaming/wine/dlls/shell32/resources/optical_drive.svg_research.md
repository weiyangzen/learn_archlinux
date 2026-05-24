# Research: sources/gaming/wine/dlls/shell32/resources/optical_drive.svg

Source group: `group-019455-6786ede9aaf5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/shell32/resources/optical_disc.ico`
- **Purpose:** Compiled Windows icon bundle for the optical disc shell asset in `shell32`.
- **Important symbols/config:** ICO directory indicates multiple image entries (multi-size, multi-bit-depth). Payload includes both classic BMP-style icon frames and PNG-compressed frames (visible `PNG` chunk).
- **Dependencies:** Consumed by Windows icon loading paths in Wine shell resource code; likely generated from the paired SVG plus rasterization/export tooling.
- **Integration role:** Runtime asset for file-manager/UI surfaces that request optical-disc imagery at different sizes/color depths.
- **Risks:** Binary-only diffs are hard to review; easy to ship stale sizes/bit-depth variants; palette/alpha regressions may only show on legacy code paths.
- **Study notes:** If validating correctness, inspect with an ICO parser to enumerate exact frame sizes/depths and compare against expected `16/32/48/256` coverage.

---

### `sources/gaming/wine/dlls/shell32/resources/optical_disc.svg`
- **Purpose:** Source art for optical disc icon family, including large vector rendering and smaller-size variants.
- **Important symbols/config:**  
  - Many `<linearGradient>`/`<radialGradient>` definitions (`aigrd*`, `linearGradient*`, `radialGradient*`).  
  - Size anchors via transparent rects like `id="icon:256-32"`, `icon:48-32`, `icon:32-32`.  
  - Embedded fallback/reference PNG images (`<image xlink:href="data:image/png;base64,...">`) for 48/32/16 variants and reduced-color forms.
- **Dependencies:** SVG renderer/export pipeline (Inkscape-style IDs/transforms); downstream ICO generation workflow.
- **Integration role:** Canonical editable source for optical disc visuals used to produce shipped raster/icon assets.
- **Risks:** Large duplicated gradient definitions and many near-duplicate IDs increase maintenance risk; embedded PNGs can drift from vector source; accidental ID edits can break fills.
- **Study notes:** Treat this as a multi-icon canvas/sprite sheet, not a single isolated drawing; preserve `icon:*` rect conventions during edits.

---

### `sources/gaming/wine/dlls/shell32/resources/optical_drive.ico`
- **Purpose:** Compiled icon bundle for optical drive device imagery.
- **Important symbols/config:** ICO header shows many frames; includes low-color and high-color variants (4-bit/8-bit/32-bit style entries) across multiple resolutions; contains a PNG-compressed frame block.
- **Dependencies:** Shell icon resource loading in Wine; generated artifacts likely tied to `optical_drive.svg`.
- **Integration role:** Provides compatible icon output across legacy and modern display paths (different size/depth requests).
- **Risks:** Binary regeneration can reorder/recompress frames, causing noisy diffs; old palette frames may diverge visually from alpha frames.
- **Study notes:** Verify frame table consistency with tooling before/after edits; check especially small-size legibility and alpha edges.

---

### `sources/gaming/wine/dlls/shell32/resources/optical_drive.svg`
- **Purpose:** Editable vector source for optical drive icon set with multiple exported target sizes.
- **Important symbols/config:**  
  - Extensive `<defs>` for shading/material gradients (`linearGradient6715`, `radialGradient2171`, etc.).  
  - Inkscape metadata/namedview preserved.  
  - Explicit icon slots: `icon:256-32`, `icon:48-32`, `icon:32-32`; embedded PNGs for indexed-color variants (`icon:*-(4|8)`).
- **Dependencies:** Inkscape-compatible SVG features, Wine asset export workflow.
- **Integration role:** Master design file used to derive ICO frames and preserve visual consistency across size tiers.
- **Risks:** Heavy duplication of gradients/IDs (some auto-generated) raises chance of accidental broken references; embedded PNGs inflate file size and may become stale.
- **Study notes:** When refactoring, keep IDs stable or update all `url(#...)` links; test-render at 16/32/48 and 256-equivalent scale.

---

### `sources/gaming/wine/dlls/shell32/resources/play.ico`
- **Purpose:** Compiled “play/media start” icon bundle for shell/UI usage.
- **Important symbols/config:** Multi-image ICO with mixed encodings; includes PNG payload and several classic bitmap frames for compatibility.
- **Dependencies:** Wine `shell32` icon/resource consumers; export from corresponding `play.svg`.
- **Integration role:** Supplies playback action icon at requested resolution/depth in explorer-like UI and file associations.
- **Risks:** Action icons are sensitive to contrast at small sizes; mismatched frame updates can produce inconsistent appearance between 16/32/48/256 requests.
- **Study notes:** Run visual diff per frame size after regeneration; verify edge anti-aliasing and triangle centering.

---

### `sources/gaming/wine/dlls/shell32/resources/play.svg`
- **Purpose:** Vector source for play-button icon family, including large master and smaller variants.
- **Important symbols/config:**  
  - Core triangle paths (`path3375`, `path2479`, `path2481`) with highlight/shadow layering.  
  - Gradient stack (`linearGradient5075`, `radialGradient2314`, etc.) for metallic/soft shading.  
  - Canvas markers `icon:256-32`, `icon:48-32`, `icon:32-32` plus embedded PNGs for 48/32/16 indexed/raster variants.
- **Dependencies:** SVG gradient rendering and Inkscape-style structure; ICO generation scripts/tools.
- **Integration role:** Master artwork controlling all shipped play icon raster derivatives.
- **Risks:** Duplicate gradient IDs with suffixes (`-0`, `-6`, `-7`) can confuse manual edits; embedded PNG snapshots can disagree with vector edits if not regenerated.
- **Study notes:** Preserve geometric simplicity of the play triangle for small-size clarity; verify that stroke/inner highlight still reads at 16px exports.

