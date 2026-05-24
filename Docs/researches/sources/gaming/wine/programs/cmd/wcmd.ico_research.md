# Research: sources/gaming/wine/programs/cmd/wcmd.ico

Source group: `group-020342-99894783883f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/programs/cmd/wcmd.ico`

- **Purpose**: Multi-resolution Windows icon container for `cmd` (Wine `wcmd`) UI/resource usage.
- **Important symbols/configuration**:
  - Standard ICO directory header with many entries (multiple sizes and bit depths).
  - Includes classic bitmap-icon payloads (4-bit/8-bit/32-bit variants) and a **PNG-compressed** icon payload (visible `PNG` chunk in the dump).
  - Carries embedded PNG metadata timestamps (`2013-03-27T15:56:48+01:00`).
- **Dependencies**:
  - Consumed by Windows/Wine icon resource loaders.
  - PNG-in-ICO requires loaders that support Vista-style ICO PNG frames.
- **Integration role**:
  - Final packaged binary icon asset likely bound into the `wcmd` executable/resources.
  - Provides fallback quality across old/new render paths via multiple pixel formats.
- **Risks**:
  - Binary-only editing is error-prone; easy to desync from source art (`wcmd.svg`).
  - Loader edge cases on very old icon readers if PNG frame handling is incomplete.
  - Asset bloat/duplication from many embedded variants.
- **Study notes**:
  - Treat this as generated/distribution artifact; prefer editing `wcmd.svg` and regenerating ICO.
  - If changing branding, verify all target sizes (16/32/48/256) and color depths render correctly.

---

### `sources/gaming/wine/programs/cmd/wcmd.svg`

- **Purpose**: Authoring/master artwork for the `wcmd` icon set, combining vector drawing plus embedded raster previews/export variants.
- **Important symbols/configuration**:
  - Inkscape-authored SVG (`inkscape:version="0.48.3.1"`), canvas `632x272`.
  - Heavy `<defs>` block with many gradients/filters (`linearGradient*`, `radialGradient*`, `filter3391`, `filter3436`) and many duplicated IDs/collected aliases.
  - Multiple embedded base64 PNG `<image>` nodes (`icon:16-*`, `icon:32-*`, `icon:48-*`) plus vector groups (`g3405`, `g4719`, scaled `g3228`) and placeholder rects (`icon:48-32`, `icon:32-32`, `icon:256-32`).
  - Uses legacy `xlink:href` and extensive Inkscape/Sodipodi metadata.
- **Dependencies**:
  - Requires SVG renderer with gradient/filter support for faithful display.
  - Editing is best done in Inkscape due to tool-specific metadata/structure.
- **Integration role**:
  - Source design file used to produce icon sizes and likely regenerate `.ico`.
  - Encodes both editable vector composition and pre-baked raster snapshots for specific sizes.
- **Risks**:
  - Large duplicated defs and mixed vector/raster content make maintenance complex.
  - Hand-editing IDs/gradient refs is fragile; broken references can silently degrade rendering.
  - Embedded raster blocks can become stale relative to vector edits.
- **Study notes**:
  - For refactors, map active `id` references before cleanup; many defs may be historical leftovers.
  - If modernizing, consider reducing duplicate defs and documenting the export pipeline to keep SVG/ICO synchronized.

