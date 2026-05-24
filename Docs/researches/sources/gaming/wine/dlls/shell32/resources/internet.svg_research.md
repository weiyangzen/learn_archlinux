# Research: sources/gaming/wine/dlls/shell32/resources/internet.svg

Source group: `group-019451-c95e29bad3ba`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/shell32/resources/internet.svg`
- **Purpose**: Master SVG asset for the Shell32 “internet/globe” icon set, with multiple target sizes in one canvas.
- **Important symbols/config**:
  - Large `<defs>` block with many `linearGradient`/`radialGradient` IDs (many duplicated with suffixes like `-6`, `-9`, etc.).
  - Size markers via transparent rects: `icon:256-32`, `icon:48-32`, `icon:32-32`.
  - Vector globe rendered repeatedly at different transforms/scales; also embedded raster `<image>` variants (`icon:48-8`, `icon:48-4`, `icon:32-8`, `icon:32-4`, `icon:16-32`, `icon:16-8`, `icon:16-4`).
  - Metadata declares creator/contributor and CC0 license.
- **Dependencies**: SVG 1.1 renderer with gradients, transforms, and `xlink:href` support; no code dependencies.
- **Integration role**: Source-of-truth artwork used alongside/for generating ICO-style multi-depth resource variants consumed by Shell32.
- **Risks**:
  - Heavy gradient-ID duplication increases chance of broken references during edits.
  - Embedded PNG payloads can drift from vector appearance.
  - Legacy `xlink` usage may need care in newer toolchains.
- **Study notes**: Start by mapping `icon:*` IDs to size slots, then trace one globe layer pair (`g4136` shadow vs `g3216` colored fill) to understand reuse.

---

### `sources/gaming/wine/dlls/shell32/resources/log_off.ico`
- **Purpose**: Compiled Windows ICO resource for “log off,” bundling multiple resolutions/bit-depths.
- **Important symbols/config**:
  - ICO header indicates **10 images**.
  - Mixed payload types: PNG chunks (including a large image entry) plus classic DIB/palette-style entries.
  - Includes multiple size tiers (48/32/16 families are visible in directory bytes) and low-color variants.
- **Dependencies**: Windows-compatible ICO decoder/loader (alpha + palette + mask handling).
- **Integration role**: Runtime icon resource used where raster ICO assets are required (Explorer/UI/resource loading paths).
- **Risks**:
  - Binary format is hard to diff/review manually.
  - Easy to desync from corresponding SVG source during updates.
  - Palette/AND-mask mistakes can produce artifacts on legacy render paths.
- **Study notes**: Extract frames with an ICO tool and compare per-size outputs against `log_off.svg` to detect drift.

---

### `sources/gaming/wine/dlls/shell32/resources/log_off.svg`
- **Purpose**: Master SVG for “log off” icon artwork (monitor/sheet + red exit arrow motif), with multi-size layout on one canvas.
- **Important symbols/config**:
  - Extensive gradient/filter defs (`linearGradient*`, `radialGradient*`, `filter6451` Gaussian blur).
  - Core shapes: panel rectangles (`rect9828*`), shading paths (`path9852*`, `path9866*`), arrow group (`g6455*` with `path8643`).
  - Size slot rects: `icon:256-32`, `icon:48-32`, `icon:32-32`.
  - Embedded PNG alternates for indexed-depth slots (`icon:48-8/4`, `32-8/4`, `16-32/8/4`).
  - Metadata includes CC0 licensing and source attribution.
- **Dependencies**: SVG renderer supporting gradients, filters, transforms, and embedded base64 PNG images.
- **Integration role**: Editable source asset that mirrors ICO multi-depth deliverables for Shell32 resources.
- **Risks**:
  - Repeated cloned defs with suffixed IDs are error-prone during refactors.
  - Embedded raster variants can become stale vs vector edits.
  - Filter/gradient differences across renderers can shift appearance.
- **Study notes**: Track one size pipeline end-to-end (e.g., 48 slot: `rect9828-2` + `g6455-9` + `icon:48-*`) before touching defs globally.

---

### `sources/gaming/wine/dlls/shell32/resources/menu.ico`
- **Purpose**: Compiled ICO for “menu” icon, containing multiple fallback resolutions and color depths.
- **Important symbols/config**:
  - ICO header again indicates **10 images**.
  - Contains at least one PNG-encoded large frame plus multiple smaller bitmap/palette entries.
  - Directory bytes show mixed bpp classes (32-bit and indexed/legacy forms) across 48/32/16-style tiers.
- **Dependencies**: ICO loader that supports both PNG-in-ICO and DIB/palette variants.
- **Integration role**: Shell32 raster icon resource for menu-related UI surfaces and compatibility paths.
- **Risks**:
  - Binary-only maintenance is fragile; difficult to audit semantic changes.
  - Variant inconsistency across subimages can cause size-dependent visual mismatch.
  - Legacy indexed entries are easy to break when regenerating.
- **Study notes**: Enumerate and render each subimage first; verify consistency (shape, palette, alpha edge quality) across all included sizes/depths.

