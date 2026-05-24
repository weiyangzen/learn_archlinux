# Research: sources/gaming/wine/dlls/comdlg32/pd32_nocollate.svg

Source group: `group-018544-2b54136b86a4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/comdlg32/pd32_collate.ico`
- **Purpose:** Compiled Windows icon asset for the “collate” print-dialog option (`pd32` naming aligns with print dialog imagery in `comdlg32`).
- **Important symbols/config:** Standard ICO container (`ICONDIR`) with **3 images**; dump indicates a **76×24** icon family with multiple bit depths (indexed + higher-color variant).
- **Dependencies:** Consumed by Windows/Wine icon/resource loading; no code symbols, but tied to resource scripts and UI assets.
- **Integration role:** Runtime-ready bitmap counterpart to `pd32_collate.svg`; used where pre-rendered icon formats are required.
- **Risks:** Binary-only edits are opaque, hard to review, and easy to desync from SVG source.
- **Study notes:** Treat as generated artifact; verify all contained sizes/bit-depth variants stay present after regeneration.

### `sources/gaming/wine/dlls/comdlg32/pd32_collate.svg`
- **Purpose:** Editable source artwork for the collate icon family.
- **Important symbols/config:** `icon:76-32` viewport plus embedded preview rasters `icon:76-8` / `icon:76-4`; main geometry in `g4417` with multiple `rect`/`path` paper-sheet motifs and many `radialGradient*` defs.
- **Dependencies:** Inkscape-oriented SVG metadata/namespaces; embedded base64 PNG blocks used for lower-color previews.
- **Integration role:** Human-maintained source likely used to derive/update `.ico` variants.
- **Risks:** Large duplicated gradient defs increase maintenance noise; embedded PNG previews can drift from vector edits.
- **Study notes:** If changing visuals, confirm consistency across vector shape and embedded 8/4-bit preview images.

### `sources/gaming/wine/dlls/comdlg32/pd32_landscape.ico`
- **Purpose:** Compiled icon for print “landscape orientation”.
- **Important symbols/config:** ICO with **3 entries**; includes **32×32** variants across multiple bit depths (32-bit + indexed forms visible in dump structure).
- **Dependencies:** Loaded as resource/icon data by comdlg32 UI layers.
- **Integration role:** Runtime icon paired with `pd32_landscape.svg`.
- **Risks:** Palette/alpha behavior may differ between bit-depth variants; regressions can hide in one subimage only.
- **Study notes:** Validate all three embedded formats after regeneration, not just the 32-bit one.

### `sources/gaming/wine/dlls/comdlg32/pd32_landscape.svg`
- **Purpose:** Editable source for landscape icon.
- **Important symbols/config:** 128×48 canvas containing `icon:32-32` frame, plus embedded `icon:32-8` and `icon:32-4`; vector core in `g2864` uses rotated page geometry and stylized glyph path `text9976`.
- **Dependencies:** SVG gradients (`radialGradient2871/2873/2876`, `linearGradient2878`) and embedded PNG data URIs.
- **Integration role:** Authoring source for icon variants consumed as ICO/bitmap resources.
- **Risks:** Orientation is partly transform-driven (`matrix(0,1,-1,0,...)`), which is easy to break during manual edits.
- **Study notes:** Preserve `icon:*` IDs; tooling may rely on these logical slices.

### `sources/gaming/wine/dlls/comdlg32/pd32_nocollate.ico`
- **Purpose:** Compiled icon for “no collate” print option.
- **Important symbols/config:** ICO with **3 subimages** at **76×24** and mixed bit depths; contains alpha and indexed/palette representations.
- **Dependencies:** Standard icon/resource consumption path in UI/resource subsystem.
- **Integration role:** Binary delivery artifact corresponding to `pd32_nocollate.svg`.
- **Risks:** Very large binary payload; visual diffs in VCS are impractical and error-prone.
- **Study notes:** Keep this synchronized with SVG and verify appearance under low-color modes (8/4-bit entries).

### `sources/gaming/wine/dlls/comdlg32/pd32_nocollate.svg`
- **Purpose:** Editable vector source for no-collate icon set.
- **Important symbols/config:** `icon:76-32` frame + embedded previews (`icon:76-8`, `icon:76-4`); artwork in `g3319` with several sheet groups and strokes indicating uncollated ordering.
- **Dependencies:** Heavy Inkscape metadata and a very large `<defs>` block (many repeated gradients/perspectives); embedded PNG data URIs.
- **Integration role:** Source-of-truth candidate for regenerating runtime icon binaries.
- **Risks:** Extremely bloated defs section increases merge conflicts and accidental breakage; many unused-looking gradients complicate auditing.
- **Study notes:** Good cleanup target: reduce duplicate defs and document which gradient IDs are actually referenced.

### `sources/gaming/wine/dlls/comdlg32/pd32_portrait.ico`
- **Purpose:** Compiled icon for print “portrait orientation”.
- **Important symbols/config:** ICO container with **3** 32×32 entries across bit depths; includes 32-bit and indexed representations.
- **Dependencies:** Standard Windows icon decoding path.
- **Integration role:** Runtime bitmap asset matched to `pd32_portrait.svg`.
- **Risks:** Multi-format icon can render inconsistently across color-depth paths if not regenerated together.
- **Study notes:** Regression checks should include transparency edges and low-color fallback quality.

### `sources/gaming/wine/dlls/comdlg32/pd32_portrait.svg`
- **Purpose:** Editable source artwork for portrait icon.
- **Important symbols/config:** Vector frame `icon:32-32`, embedded bitmap previews `icon:32-8`/`icon:32-4`; primary geometry in `g2875` with upright page rectangle and glyph path `text9976`.
- **Dependencies:** Gradient defs (`radialGradient2881/2883/2885`, `linearGradient2887`) plus embedded PNGs.
- **Integration role:** Authoring source paired with portrait ICO output.
- **Risks:** Embedded preview PNGs can become stale after vector tweaks; minor gradient edits can significantly shift legacy-theme appearance.
- **Study notes:** Preserve geometry and ID conventions parallel to `pd32_landscape.svg` for consistent resource processing and maintenance.

