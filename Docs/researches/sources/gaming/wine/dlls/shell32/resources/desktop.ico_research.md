# Research: sources/gaming/wine/dlls/shell32/resources/desktop.ico

Source group: `group-019446-02ed97c2e27e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/shell32/resources/copy.svg`

- **Purpose:** Master SVG sheet for the Shell32 “copy” icon family across sizes.
- **Important symbols/configuration:**  
  - Canvas `632x272`; explicit size markers like `id="icon:256-32"`, `icon:48-32`, `icon:32-32`, `icon:16-32`, plus `-8`/`-4` variants.  
  - Large `<defs>` block with many duplicated `linearGradient`/`radialGradient` IDs for scale-specific rendering.  
  - Main geometry in grouped layers (`g4268`, `g12863`, scaled clones) building a two-page “copy” motif.
  - Embedded PNG data URIs for some small-size variants.
- **Dependencies:** SVG 1.1 + `xlink` references; relies on consumers that parse ID-tagged icon slots.
- **Integration role:** Source-of-truth artwork used in Wine Shell32 resource generation/packaging for copy icons.
- **Risks:** High gradient/ID duplication, difficult manual edits, vector/raster divergence at small sizes, deprecated `xlink` usage.
- **Study notes:** Metadata indicates original GNOME-era art and CC0/public-domain licensing context (creator/contributor fields present).

---

## `sources/gaming/wine/dlls/shell32/resources/delete.ico`

- **Purpose:** Compiled Windows ICO container for “delete” icon runtime use.
- **Important symbols/configuration:**  
  - ICO header + multi-image directory entries (multiple sizes/bit depths).  
  - Contains both classic BMP/DIB icon payloads and PNG-compressed icon payloads (visible `PNG` chunk signatures).  
  - Includes AND/XOR-mask style bitmap data for legacy depth entries.
- **Dependencies:** Windows icon loader semantics (directory offsets, per-image format parsing).
- **Integration role:** Direct binary asset consumed by Shell32/resource tables for delete icon display without SVG tooling.
- **Risks:** Opaque binary diffs, easy-to-break offsets if edited incorrectly, potential mismatch with `delete.svg` source revisions.
- **Study notes:** Treat as generated/authoritative binary output; validate with icon extraction tools before/after any regeneration.

---

## `sources/gaming/wine/dlls/shell32/resources/delete.svg`

- **Purpose:** Master SVG sheet for “delete” (trash can) icon family across multiple sizes and visual depths.
- **Important symbols/configuration:**  
  - Inkscape-authored (`0.92.3`) with extensive `<defs>` gradient library and many `inkscape:collect` duplicates.  
  - Size slot markers: `icon:48-32`, `icon:32-32`, `icon:16-32` and paired `-8`/`-4` raster variants.  
  - Vector composition groups (`layer1`, `layer1-6`, `g1339`) for different size tiers; includes highlight/shadow, lid, body, and red indicator detail.  
  - Embedded PNG data URIs for compact-size representations.
- **Dependencies:** SVG renderer with gradient + transform support; ID-based extraction tooling in build pipeline.
- **Integration role:** Editable design source that likely feeds/generated-matches ICO resources for Shell32 delete icon.
- **Risks:** Very large/duplicated defs, ID sprawl, difficult hand-maintenance, possible inconsistency between vector slots and embedded PNG slots.
- **Study notes:** Good candidate for normalization/minification if tooling allows, but only with strict visual regression checks.

---

## `sources/gaming/wine/dlls/shell32/resources/desktop.ico`

- **Purpose:** Compiled ICO container for desktop-related Shell32 icon set.
- **Important symbols/configuration:**  
  - Multi-entry ICO with several resolutions (`16/32/48` and larger) and multiple bit depths (`4/8/32` bpp).  
  - Includes raw bitmap icon data plus PNG-compressed image payloads (PNG signature visible in stream).  
  - Contains palette-based entries and mask data for compatibility.
- **Dependencies:** Standard Windows `.ico` decoding behavior.
- **Integration role:** Runtime icon resource consumed directly by Wine Shell32 for desktop icon rendering at varied DPI/quality targets.
- **Risks:** Binary-only maintenance burden, high chance of accidental corruption in manual edits, drift risk versus any upstream editable source.
- **Study notes:** For research/debugging, parse with an ICO inspector to map each directory slot (size/depth/compression) to actual rendered output.

