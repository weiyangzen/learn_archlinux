# Research: sources/gaming/wine/dlls/shell32/resources/netdrive2.svg

Source group: `group-019454-7cd12d971216`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/shell32/resources/netdrive2.svg`
- **Purpose:** SVG source sheet for a “network drive” icon variant (appears to be disconnected/error state via red `X` badge), containing multiple size/depth exports in one file.
- **Important symbols/config:**
  - `id="icon:<size>-<depth>"` markers (`16/32/48/256` with `-4/-8/-32`) define sub-assets or placeholders.
  - Large `<defs>` block with many `linearGradient`/`radialGradient` IDs; repeated/scaled variants support different icon sizes.
  - Embedded raster fallbacks via `<image xlink:href="data:image/png;base64,...">` for low-color variants.
  - Vector master composition in grouped nodes (`g3327`, `g3706`, `g1090`) with explicit transforms.
- **Dependencies:** SVG render pipeline + `xlink` data-URI support; likely consumed by Wine resource/icon generation tooling.
- **Integration role:** Acts as authoring/source asset for Shell32 icon resources, bridging classic indexed-color icon variants and modern high-color/vector-derived outputs.
- **Risks:**
  - Heavy ID/gradient duplication increases maintenance risk (easy to break references).
  - Mixed embedded PNG + vector can cause visual drift between variants.
  - Legacy `xlink:href` usage may require compatibility handling in strict SVG2 tooling.
- **Study notes:** Good example of Wine icon workflow: one canvas encodes multiple resolutions and bit-depth targets plus hand-tuned low-color assets.

---

### `sources/gaming/wine/dlls/shell32/resources/network.ico`
- **Purpose:** Packed Windows `.ico` file for the network icon family used at runtime.
- **Important symbols/config:**
  - ICO header indicates multi-image container (`00 00 01 00 ...`, count appears to be 10 images).
  - Dump shows mixed formats inside: at least one PNG-compressed icon image (`PNG`/`IHDR` present, including a `256x256` PNG block) plus classic BMP/XOR+AND style icon entries.
  - Multiple size/depth variants are present (16/32/48 and different color depths inferred from directory bytes and bitmap/palette data).
- **Dependencies:** Windows/Wine icon loader behavior for ICO directory parsing, PNG-in-ICO support, and legacy indexed formats.
- **Integration role:** Final distributable icon resource consumed by Shell32/resource loading paths; likely generated from SVG/art sources.
- **Risks:**
  - Binary asset is hard to diff/review manually; corruption is easy to miss in code review.
  - Size/depth consistency issues can appear if generation pipeline updates only some entries.
- **Study notes:** Treat this as build output/artifact-level data; source-of-truth edits should happen in SVG/source art, then regenerate.

---

### `sources/gaming/wine/dlls/shell32/resources/network.svg`
- **Purpose:** Primary vector source for the “network” icon set, with metadata/licensing and multi-size/depth layout.
- **Important symbols/config:**
  - Metadata includes attribution (`Jakub Steiner`), source URL, and CC0 license declaration.
  - Extensive `<defs>` with reusable gradients (`linearGradient*`, `radialGradient*`) and many duplicated/scaled IDs for different target sizes.
  - `icon:*` anchors (`icon:256-32`, `icon:48-32`, `icon:32-32`, `icon:16-*`) define output slots.
  - Mix of vector-drawn assets and embedded PNGs (`icon:48-8`, `48-4`, `32-8`, `32-4`, `16-8`, `16-4`, etc.) for indexed-color compatibility.
- **Dependencies:** Inkscape-style SVG features, data-URI image embedding, and downstream icon extraction/generation scripts.
- **Integration role:** Source asset feeding icon compilation for Shell32 network visuals across legacy and modern display modes.
- **Risks:**
  - Very high structural complexity and repeated defs make refactoring brittle.
  - Potential mismatch between vector high-color variants and embedded low-color PNG variants.
  - Coordinate-transform-heavy layout can cause accidental misalignment when editing.
- **Study notes:** This file is both design source and variant manifest; safest edits are localized and validated by regenerating all icon sizes/depths and visual diffing outputs.

