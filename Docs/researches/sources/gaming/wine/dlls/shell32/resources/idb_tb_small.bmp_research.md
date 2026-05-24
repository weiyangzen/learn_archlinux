# Research: sources/gaming/wine/dlls/shell32/resources/idb_tb_small.bmp

Source group: `group-019450-7be05c398169`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/shell32/resources/idb_tb_small.bmp`
- **Purpose:** Binary BMP resource; filename strongly suggests a *small toolbar bitmap strip* for `shell32`.
- **Important symbols/configuration:** Starts with `BM` (BMP signature) and a DIB header; appears to be uncompressed pixel data with alpha-like bytes (likely 32-bit).
- **Dependencies:** Consumed via Windows resource loading paths (`shell32` resource tables / image lists), not code-linked symbols.
- **Integration role:** Static UI sprite asset used by shell UI components that need legacy bitmap-based toolbar imagery.
- **Risks:** Hard to diff/review in source control, easy to break alignment/transparency when editing, and possible visual regressions on DPI/scaling if strip geometry is altered.
- **Study notes:** Confirm exact dimensions/bit depth with a BMP parser and find the `.rc`/resource ID that binds this bitmap to a specific toolbar.

### `sources/gaming/wine/dlls/shell32/resources/image.ico`
- **Purpose:** Multi-image ICO for “image/picture” shell icon.
- **Important symbols/configuration:** ICO header indicates **10 embedded images**; content includes PNG-compressed high-res data plus classic BMP-style icon entries for smaller sizes/bit depths.
- **Dependencies:** Used by shell icon extraction APIs and icon cache; depends on ICO container compatibility across Windows icon loaders.
- **Integration role:** Runtime fallback chain for different icon sizes and color depths (e.g., 256/48/32/16, multiple bpp variants).
- **Risks:** Inconsistent appearance between embedded variants, stale low-bpp entries, and subtle alpha/mask issues in non-32bpp fallbacks.
- **Study notes:** Validate all frames with an icon inspector and compare against `image.svg` as the likely canonical design source.

### `sources/gaming/wine/dlls/shell32/resources/image.svg`
- **Purpose:** Vector master/source artwork for the “Generic Image” icon family.
- **Important symbols/configuration:**  
  - Metadata names creator **Jakub Steiner** and CC0/public-domain licensing.  
  - Large `<defs>` block with many gradients (`linearGradient*`, `radialGradient*`) and reused IDs.  
  - Explicit marker rectangles like `id="icon:256-32"`, `icon:48-32`, `icon:32-32`, `icon:16-32`.  
  - Includes embedded base64 PNG `<image>` elements (likely pre-rendered legacy variants).
- **Dependencies:** SVG renderer/tooling (historically Inkscape-style output), `xlink` namespace usage, downstream icon export pipeline.
- **Integration role:** Authoring artifact that defines visual structure and likely feeds generated `.ico` resources.
- **Risks:** Complex transformed gradients and duplicated style blocks are brittle; embedded raster payloads can drift from vector edits; `xlink` usage is legacy SVG syntax.
- **Study notes:** Treat as source-of-truth for style, but verify whether build process regenerates ICOs automatically or uses checked-in raster snapshots.

### `sources/gaming/wine/dlls/shell32/resources/internet.ico`
- **Purpose:** Multi-image ICO for an “internet” shell icon.
- **Important symbols/configuration:** ICO container with **10 entries** and mixed encodings (PNG block for large frame + BMP/palette-based smaller frames including lower bit depths).
- **Dependencies:** Same shell icon extraction/cache path as other `shell32` icon resources; relies on correct AND/XOR mask behavior for legacy modes.
- **Integration role:** Provides icon fidelity across environments that request different dimensions or color capabilities.
- **Risks:** Cross-frame visual mismatch, low-bpp dithering artifacts, and mask/alignment regressions if any frame is replaced independently.
- **Study notes:** Compare frame set consistency against `image.ico`; test rendered output at 16/32/48/256 sizes and in reduced-color scenarios.

