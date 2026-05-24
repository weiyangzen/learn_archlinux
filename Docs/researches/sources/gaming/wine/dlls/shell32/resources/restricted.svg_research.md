# Research: sources/gaming/wine/dlls/shell32/resources/restricted.svg

Source group: `group-019457-2e81476d6739`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/shell32/resources/recent.svg`
- **Purpose:** Multi-resolution “Recent”/clock-style shell icon source (large vector master plus embedded small raster variants).
- **Important symbols/configuration:** Large `<defs>` block with reusable gradients (`linearGradient*`, `radialGradient*`), grouped icon slots (`id="icon:256-32"`, `icon:48-32`, `icon:32-32`), and multiple `<image xlink:href="data:image/png;base64,...">` fallback assets (`48-8`, `48-4`, `32-8`, `32-4`, `16-32`, `16-8`, `16-4`).
- **Dependencies:** SVG 1.1 namespaces, `xlink` references, gradient IDs reused by shape `style` attributes, and embedded PNG payloads.
- **Integration role:** Acts as a resource-authoring file for `shell32` icon pipelines where different UI sizes/depths are needed.
- **Risks:** Very large inline base64 data and duplicated gradient variants increase diff noise and editing risk; ID-coupling means renaming defs can silently break rendering.
- **Study notes:** Metadata declares CC0 + author/source provenance (Jakub Steiner / jimmac); layout indicates intentional coexistence of vector and legacy bitmap-ready icon variants.

## FILE: `sources/gaming/wine/dlls/shell32/resources/rename.ico`
- **Purpose:** Compiled ICO container for the “rename” icon used directly by Windows-style resource consumers.
- **Important symbols/configuration:** Starts with ICO magic (`00 00 01 00`) and multiple image directory entries; payload includes PNG-compressed top image data plus classic bitmap/palette entries.
- **Dependencies:** Windows ICO parser semantics (directory entries + per-image offsets/sizes), mixed PNG/DIB decoding depending on entry.
- **Integration role:** Runtime-ready counterpart to `rename.svg`, supplying concrete icon bitmaps for explorer/shell contexts.
- **Risks:** Binary-only edits are hard to review; vector/ICO drift is likely if regeneration is manual.
- **Study notes:** Entry pattern is consistent with multi-size + multi-bit-depth packaging (typical 256/48/32/16 families).

## FILE: `sources/gaming/wine/dlls/shell32/resources/rename.svg`
- **Purpose:** Vector authoring source for “rename” icon (disk/save-like glyph) with size-targeted variants.
- **Important symbols/configuration:** Shared gradient defs (`linearGradient6965` and derivatives), explicit icon frames (`icon:256-32`, `icon:48-32`, `icon:32-32`), and embedded PNG variants for lower bit-depth compatibility.
- **Dependencies:** Gradient ID references from `<rect>`/`<path>` styles, SVG/xlink namespaces, embedded base64 images.
- **Integration role:** Canonical editable source from which ICO/baked assets are derived.
- **Risks:** Redundant near-identical gradients (`...1026`, `...1026-0`) and mixed vector/raster sections can cause accidental inconsistency.
- **Study notes:** Metadata is CC0 with creator provenance; geometry is straightforward (rectangles/slot + divider) compared with other icon files.

## FILE: `sources/gaming/wine/dlls/shell32/resources/restricted.ico`
- **Purpose:** Compiled ICO for “restricted/error” style badge icon.
- **Important symbols/configuration:** ICO header + many image records; contains PNG chunk signatures and additional bitmap blocks for alternate depths.
- **Dependencies:** Windows ICO loading behavior across size/depth entries; transparency handling differs by 32-bit alpha vs mask-based entries.
- **Integration role:** Shipping binary icon resource for shell rendering at multiple scales.
- **Risks:** Hard to maintain manually; mismatch risk versus `restricted.svg` if not regenerated from the same source.
- **Study notes:** Structure mirrors other shell icons in this directory: one container, several size/depth representations.

## FILE: `sources/gaming/wine/dlls/shell32/resources/restricted.svg`
- **Purpose:** Vector source for “restricted” icon: red circular error badge plus horizontal bar motif.
- **Important symbols/configuration:** Gradient palette defs (`linearGradient2536`, `2479`, `3957`, shadow `4126`), transformed grouped circle compositions (`g4006*`), size slots (`icon:256-32`, `48-32`, `32-32`) and embedded PNG small variants.
- **Dependencies:** Heavy use of gradient transforms and reused IDs; SVG + xlink + base64 image decoding.
- **Integration role:** Editable master for the restricted/error icon family, feeding binary/icon outputs.
- **Risks:** Many duplicated transformed defs (`...-9`, `...-2`, etc.) increase cognitive load; tiny transform changes can alter appearance subtly across sizes.
- **Study notes:** Metadata attributes Rodney Dawes with contributors; CC0 licensing present, matching redistribution-friendly resource policy.

## FILE: `sources/gaming/wine/dlls/shell32/resources/search.ico`
- **Purpose:** Compiled ICO for the “search” icon set.
- **Important symbols/configuration:** ICO magic and multiple directory entries; payload begins with a large PNG image stream and includes additional lower-size/lower-depth image data blocks.
- **Dependencies:** Standard ICO consumer support for mixed PNG/DIB entries and per-entry offset lookup.
- **Integration role:** Final runtime icon bundle used by shell32 at different icon sizes/views.
- **Risks:** Extremely large binary blob is opaque in code review; easy to regress one subimage while fixing another.
- **Study notes:** Follows the same packaging pattern as `rename.ico`/`restricted.ico`, suggesting a consistent build/export workflow across this resource set.

